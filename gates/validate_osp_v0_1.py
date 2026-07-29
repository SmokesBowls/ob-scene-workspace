#!/usr/bin/env python3
"""Mechanical validator for the narrow Ob-Scene Package v0.1 boundary."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


WORKSPACE = Path(__file__).resolve().parents[1]
DEFAULT_PACKAGE = WORKSPACE / "fixtures" / "kenney-mini-arena" / "mini_arena.osp.json"
DEFAULT_SCHEMA = WORKSPACE / "contracts" / "osp-v0.1" / "ob_scene_package.v0.1.schema.json"
DEFAULT_EXPECTED = WORKSPACE / "fixtures" / "kenney-mini-arena" / "expected_counts.json"
EXPECTED_COUNT_KEYS = {
    "scene_roots",
    "asset_instances",
    "unique_asset_identities",
    "tree_instances",
    "cameras",
    "directional_lights",
    "environments",
    "generated_primitives",
    "attached_scripts",
    "required_runtime_services",
}
EXPECTED_ACCEPTANCE_KEYS = EXPECTED_COUNT_KEYS | {"normalized_sha256"}


class OSPValidationError(ValueError):
    """Raised when a package fails the v0.1 mechanical boundary."""


def _object_without_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise OSPValidationError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_nonstandard_constant(value: str) -> None:
    raise OSPValidationError(f"non-finite JSON number is forbidden: {value}")


def strict_load_json(path: Path | str) -> Any:
    """Parse one JSON file while rejecting duplicate keys and NaN/Infinity."""

    source = Path(path)
    try:
        return json.loads(
            source.read_text(encoding="utf-8"),
            object_pairs_hook=_object_without_duplicate_keys,
            parse_constant=_reject_nonstandard_constant,
        )
    except OSPValidationError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise OSPValidationError(f"JSON parsing failed for {source}: {exc}") from exc


def normalized_package_bytes(package: Any) -> bytes:
    """Return the v0.1 normalized JSON bytes used by the package hash."""

    try:
        text = json.dumps(
            package,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
    except (TypeError, ValueError) as exc:
        raise OSPValidationError(f"package cannot be normalized: {exc}") from exc
    return text.encode("utf-8")


def normalized_package_hash(package: Any) -> str:
    return hashlib.sha256(normalized_package_bytes(package)).hexdigest()


def _schema_path(error: Any) -> str:
    return ".".join(str(part) for part in error.absolute_path) or "<root>"


def _reject_external_schema_references(schema: Any) -> None:
    def walk(value: Any, path: tuple[str, ...]) -> None:
        if isinstance(value, dict):
            for keyword in ("$ref", "$dynamicRef"):
                reference = value.get(keyword)
                if isinstance(reference, str) and not reference.startswith("#"):
                    location = ".".join(path + (keyword,)) or keyword
                    raise OSPValidationError(
                        f"external schema reference is forbidden at {location}: {reference}"
                    )
            for key, child in value.items():
                walk(child, path + (str(key),))
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, path + (str(index),))

    walk(schema, ())


def _validate_schema(package: Any, schema: dict[str, Any]) -> None:
    _reject_external_schema_references(schema)
    try:
        Draft202012Validator.check_schema(schema)
        errors = sorted(
            Draft202012Validator(schema).iter_errors(package),
            key=lambda item: (list(item.absolute_path), item.message),
        )
    except OSPValidationError:
        raise
    except Exception as exc:
        raise OSPValidationError(f"package schema resolution failed: {exc}") from exc

    if errors:
        first = errors[0]
        raise OSPValidationError(
            f"schema validation failed at {_schema_path(first)}: {first.message}"
        )


def _require_unique(values: list[str], label: str) -> None:
    seen: set[str] = set()
    for value in values:
        if value in seen:
            raise OSPValidationError(f"duplicate {label} ID: {value}")
        seen.add(value)


def _validate_identifiers(package: dict[str, Any]) -> None:
    resources = package["resources"]
    root = package["scene"]["root"]
    nodes = package["scene"]["nodes"]

    resource_ids = [resource["id"] for resource in resources]
    node_ids = [node["id"] for node in nodes]
    _require_unique(resource_ids, "resource")
    _require_unique(node_ids, "node")

    all_ids = [package["package_id"], package["scene"]["id"], root["id"], *resource_ids, *node_ids]
    _require_unique(all_ids, "global")


def _validate_hierarchy(package: dict[str, Any]) -> None:
    root_id = package["scene"]["root"]["id"]
    nodes = package["scene"]["nodes"]
    node_ids = {node["id"] for node in nodes}
    parent_by_id = {node["id"]: node["parent_id"] for node in nodes}
    valid_parents = node_ids | {root_id}

    for node_id, parent_id in parent_by_id.items():
        if parent_id not in valid_parents:
            raise OSPValidationError(
                f"unknown parent ID for node {node_id}: {parent_id}"
            )
        if parent_id == node_id:
            raise OSPValidationError(f"hierarchy cycle: node {node_id} parents itself")

    for start in node_ids:
        visited: set[str] = set()
        current = start
        while current != root_id:
            if current in visited:
                raise OSPValidationError(f"hierarchy cycle detected from node {start}")
            visited.add(current)
            current = parent_by_id[current]


def _require_resource_kind(
    resource_by_id: dict[str, dict[str, Any]],
    resource_id: str,
    expected_kind: str,
    context: str,
) -> None:
    resource = resource_by_id.get(resource_id)
    if resource is None:
        raise OSPValidationError(
            f"unknown resource reference in {context}: {resource_id}"
        )
    if resource["kind"] != expected_kind:
        raise OSPValidationError(
            f"resource kind mismatch in {context}: {resource_id} is "
            f"{resource['kind']}, expected {expected_kind}"
        )


def _validate_resource_references(package: dict[str, Any]) -> None:
    resources = package["resources"]
    resource_by_id = {resource["id"]: resource for resource in resources}
    asset_nodes = [
        node
        for node in package["scene"]["nodes"]
        if node["kind"] == "asset_instance"
    ]
    shared_material_ids = {node["material_binding_id"] for node in asset_nodes}
    if len(shared_material_ids) != 1:
        raise OSPValidationError(
            "asset instances must reuse exactly one shared material binding"
        )

    for resource in resources:
        for dependency_id in resource["dependencies"]:
            if dependency_id not in resource_by_id:
                raise OSPValidationError(
                    f"unknown resource dependency for {resource['id']}: {dependency_id}"
                )

    for node in package["scene"]["nodes"]:
        context = f"node {node['id']}"
        if node["kind"] == "asset_instance":
            _require_resource_kind(resource_by_id, node["resource_id"], "model", context)
            _require_resource_kind(
                resource_by_id,
                node["material_binding_id"],
                "material",
                f"material binding on {context}",
            )
            model_resource = resource_by_id[node["resource_id"]]
            if node["material_binding_id"] not in model_resource["dependencies"]:
                raise OSPValidationError(
                    f"model material dependency is incomplete for {context}: "
                    f"{node['material_binding_id']}"
                )
            if node["material_override_id"] is not None:
                _require_resource_kind(
                    resource_by_id,
                    node["material_override_id"],
                    "material",
                    f"material override on {context}",
                )
        elif node["kind"] == "primitive":
            material_id = node["primitive"]["material_binding_id"]
            if material_id is not None:
                _require_resource_kind(
                    resource_by_id, material_id, "material", f"primitive {node['id']}"
                )
        elif node["kind"] == "camera":
            _require_resource_kind(
                resource_by_id,
                node["camera"]["environment_binding_id"],
                "environment",
                f"camera {node['id']}",
            )
        elif node["kind"] == "environment_binding":
            _require_resource_kind(
                resource_by_id,
                node["resource_id"],
                "environment",
                f"environment binding {node['id']}",
            )

    bound_environment_ids = {
        node["resource_id"]
        for node in package["scene"]["nodes"]
        if node["kind"] == "environment_binding"
    }
    for node in package["scene"]["nodes"]:
        if node["kind"] != "camera":
            continue
        camera_environment_id = node["camera"]["environment_binding_id"]
        if camera_environment_id not in bound_environment_ids:
            raise OSPValidationError(
                f"camera environment is not selected by a scene environment binding: "
                f"{node['id']} -> {camera_environment_id}"
            )


def _finite_vector(values: list[float], context: str) -> None:
    if len(values) != 3:
        raise OSPValidationError(f"malformed transform vector at {context}")
    if not all(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) for value in values):
        raise OSPValidationError(f"non-finite transform value at {context}")


def _validate_coordinate_system(package: dict[str, Any]) -> None:
    coordinate_system = package["coordinate_system"]
    up_axis = coordinate_system["up_axis"]
    forward_axis = coordinate_system["forward_axis"]
    if up_axis[-1] == forward_axis[-1]:
        raise OSPValidationError(
            f"coordinate axes must be orthogonal: up_axis={up_axis}, "
            f"forward_axis={forward_axis}"
        )


def _validate_numeric_semantics(package: dict[str, Any]) -> None:
    root = package["scene"]["root"]
    elements = [(root["id"], root), *[(node["id"], node) for node in package["scene"]["nodes"]]]
    for element_id, element in elements:
        transform = element["transform"]
        _finite_vector(transform["position"], f"{element_id}.position")
        _finite_vector(transform["rotation"]["degrees"], f"{element_id}.rotation")
        _finite_vector(transform["scale"], f"{element_id}.scale")

    for node in package["scene"]["nodes"]:
        if node["kind"] == "primitive":
            dimensions = node["primitive"]["dimensions"]
            _finite_vector(dimensions, f"{node['id']}.dimensions")
            if any(value <= 0 for value in dimensions):
                raise OSPValidationError(
                    f"primitive dimensions must be positive: {node['id']}"
                )
        elif node["kind"] == "camera":
            camera = node["camera"]
            if not camera["near"] < camera["far"]:
                raise OSPValidationError(
                    f"camera near must be less than far: {node['id']}"
                )


def _validate_closed_world_sets(package: dict[str, Any]) -> None:
    _require_unique(package["attached_scripts"], "attached script")
    _require_unique(package["required_runtime_services"], "runtime service")


def count_package(package: dict[str, Any]) -> dict[str, int]:
    nodes = package["scene"]["nodes"]
    asset_nodes = [node for node in nodes if node["kind"] == "asset_instance"]
    return {
        "scene_roots": 1,
        "asset_instances": len(asset_nodes),
        "unique_asset_identities": len({node["resource_id"] for node in asset_nodes}),
        "tree_instances": sum(node["resource_id"] == "asset.tree" for node in asset_nodes),
        "cameras": sum(node["kind"] == "camera" for node in nodes),
        "directional_lights": sum(node["kind"] == "directional_light" for node in nodes),
        "environments": sum(node["kind"] == "environment_binding" for node in nodes),
        "generated_primitives": sum(node["kind"] == "primitive" for node in nodes),
        "attached_scripts": len(package["attached_scripts"]),
        "required_runtime_services": len(package["required_runtime_services"]),
    }


def _validate_expected_acceptance(
    actual_counts: dict[str, int],
    actual_hash: str,
    expected: dict[str, Any] | None,
) -> None:
    if expected is None:
        return
    if set(expected) != EXPECTED_ACCEPTANCE_KEYS:
        missing = sorted(EXPECTED_ACCEPTANCE_KEYS - set(expected))
        extra = sorted(set(expected) - EXPECTED_ACCEPTANCE_KEYS)
        raise OSPValidationError(
            f"expected acceptance keys mismatch; missing={missing}, extra={extra}"
        )
    mismatches = {
        key: {"expected": expected[key], "actual": actual_counts[key]}
        for key in sorted(EXPECTED_COUNT_KEYS)
        if expected[key] != actual_counts[key]
    }
    if mismatches:
        raise OSPValidationError(f"acceptance count mismatch: {mismatches}")
    expected_hash = expected["normalized_sha256"]
    if not isinstance(expected_hash, str) or len(expected_hash) != 64:
        raise OSPValidationError("expected normalized SHA-256 must be 64 hex characters")
    try:
        int(expected_hash, 16)
    except ValueError as exc:
        raise OSPValidationError(
            "expected normalized SHA-256 must be hexadecimal"
        ) from exc
    if actual_hash != expected_hash:
        raise OSPValidationError(
            f"acceptance hash mismatch: expected={expected_hash}, actual={actual_hash}"
        )


def validate_package(
    package: Any,
    *,
    schema: dict[str, Any],
    expected_counts: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Validate a parsed package and return deterministic acceptance evidence."""

    _validate_schema(package, schema)
    _validate_identifiers(package)
    _validate_hierarchy(package)
    _validate_resource_references(package)
    _validate_coordinate_system(package)
    _validate_numeric_semantics(package)
    _validate_closed_world_sets(package)
    counts = count_package(package)
    package_hash = normalized_package_hash(package)
    _validate_expected_acceptance(counts, package_hash, expected_counts)
    return {
        "valid": True,
        "osp_version": package["osp_version"],
        "package_id": package["package_id"],
        "counts": counts,
        "normalized_sha256": package_hash,
        "normalization": "utf8-json-sort-keys-compact-v0.1",
    }


def validate_package_files(
    package_path: Path | str,
    schema_path: Path | str,
    expected_counts_path: Path | str | None = None,
) -> dict[str, Any]:
    package = strict_load_json(package_path)
    schema = strict_load_json(schema_path)
    expected = (
        strict_load_json(expected_counts_path)
        if expected_counts_path is not None
        else None
    )
    return validate_package(package, schema=schema, expected_counts=expected)


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--expected", type=Path, default=DEFAULT_EXPECTED)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        result = validate_package_files(args.package, args.schema, args.expected)
    except OSPValidationError as exc:
        print(
            json.dumps(
                {"valid": False, "error": str(exc)},
                ensure_ascii=False,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
