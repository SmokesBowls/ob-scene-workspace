#!/usr/bin/env python3
"""Mechanical acceptance gate for the trusted Godot 4 OSP v0.1 adapter."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


REPORT_PREFIX = "OSP_GODOT_ADAPTER_REPORT="
ACCEPTED_OSP_NORMALIZED_SHA256 = "102f450e52e32cae3ec320aad918c51d22254353acef03ff0265cdc3715a7589"
ACCEPTED_FIXTURE_SHA256 = {
    "adapter/sample/Mini Arena/Models/GLB format/Textures/colormap.png.import": "4135f42860415a26302577a553fd924718e5c8b64bec00b5273faa76afbff8d4",
    "adapter/sample/Mini Arena/Models/GLB format/banner.glb.import": "8e2c0944b1b52fa41a23b830433e6ba2362193db8a4324060a9344fbf3f8e9ee",
    "adapter/sample/Mini Arena/Models/GLB format/bricks.glb.import": "19e4f167c1684dc35f0a169302a28f036e3542d31b48b5235c900c01489c2efd",
    "adapter/sample/Mini Arena/Models/GLB format/column.glb.import": "e6f8ecc2ab4b862c320f0ea5b27e4759940f9635117360f6835b13215d5ef944",
    "adapter/sample/Mini Arena/Models/GLB format/statue.glb.import": "cfdc811e62864873e39ba75bc32cbf5413afd2ea85432f42abaaed8353aa287f",
    "adapter/sample/Mini Arena/Models/GLB format/tree.glb.import": "576736dfb64a041907a40a595369603ef49cbb450faf32cae250dae0099df52f",
    "donor/sample/Mini Arena/Models/GLB format/Textures/colormap.png": "cdc845e1c8704c69d87dbf872c9004b470fc838f4b2830fb7e4fc4a530c80e10",
    "donor/sample/Mini Arena/Models/GLB format/banner.glb": "96e1cf7924fcc871be0e7e182c9b918de381b9783ca9e96922f8db62af384056",
    "donor/sample/Mini Arena/Models/GLB format/bricks.glb": "fd1d2c033c7db8b7352ac1becdab447d09cabcc11c73adf9bb6790f9680eaa86",
    "donor/sample/Mini Arena/Models/GLB format/colormap.tres": "e5ac8f9e691813bcb21e744d1a2f7b094b00b585c4d6524112f398fa8fc8ac31",
    "donor/sample/Mini Arena/Models/GLB format/column.glb": "5c815b5fd43d613a21afddaaa90dc2f90b80e31f03dbdde98921cb7424e836c0",
    "donor/sample/Mini Arena/Models/GLB format/statue.glb": "5ba8ecba963f6b3ec974809e2bf0b615da7e2701cd0efc6a3c0e946efb147397",
    "donor/sample/Mini Arena/Models/GLB format/tree.glb": "f8632c9758a78f60aa4ca68bf0e5ac972770167a5608e179293a12552d8fc2ef",
    "donor/scenes/main-environment.tres": "985f31bd57a06bb25be774a0992b72077467a02d4eaf4a31b1eeda324193e098",
}
REQUIRED_ADAPTER_FILES = ("README.md", "project.godot", "main.gd", "osp_loader.gd")
FORBIDDEN_RUNTIME_MARKERS = ("SCRIPT ERROR:", "ERROR:", "OSP_GODOT_ADAPTER_ERROR=")


class GodotAdapterValidationError(ValueError):
    """Raised when adapter acceptance fails closed."""


def _pinned_paths(workspace: Path, fixture_root: Path) -> dict[str, Path]:
    adapter_root = workspace / "adapters" / "godot-4"
    paths: dict[str, Path] = {}
    for identity in ACCEPTED_FIXTURE_SHA256:
        if identity.startswith("donor/"):
            paths[identity] = fixture_root / identity.removeprefix("donor/")
        else:
            paths[identity] = adapter_root / identity.removeprefix("adapter/")
    return paths


def _validate_fixture_hash_pins(workspace: Path, fixture_root: Path) -> None:
    mismatches: dict[str, dict[str, str]] = {}
    for identity, path in _pinned_paths(workspace, fixture_root).items():
        if not path.is_file():
            mismatches[identity] = {
                "expected": ACCEPTED_FIXTURE_SHA256[identity],
                "actual": "<missing>",
            }
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        expected = ACCEPTED_FIXTURE_SHA256[identity]
        if actual != expected:
            mismatches[identity] = {"expected": expected, "actual": actual}
    if mismatches:
        raise GodotAdapterValidationError(
            f"fixture resource hash pin mismatch: {mismatches}"
        )


def _donor_snapshot(
    workspace: Path, fixture_root: Path
) -> dict[str, tuple[int, int, int, int, str]]:
    snapshot: dict[str, tuple[int, int, int, int, str]] = {}
    for identity, path in _pinned_paths(workspace, fixture_root).items():
        if not identity.startswith("donor/"):
            continue
        stat = path.stat()
        snapshot[identity] = (
            stat.st_mode,
            stat.st_size,
            stat.st_mtime_ns,
            stat.st_ctime_ns,
            hashlib.sha256(path.read_bytes()).hexdigest(),
        )
    return snapshot


def _load_osp_gate(workspace: Path):
    path = workspace / "gates" / "validate_osp_v0_1.py"
    spec = importlib.util.spec_from_file_location("validate_osp_v0_1", path)
    if spec is None or spec.loader is None:
        raise GodotAdapterValidationError(f"unable to load OSP gate: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _strict_json(path: Path) -> Any:
    def reject_duplicate(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise GodotAdapterValidationError(
                    f"duplicate JSON key in {path}: {key}"
                )
            result[key] = value
        return result

    def reject_constant(value: str) -> None:
        raise GodotAdapterValidationError(
            f"non-finite JSON constant in {path}: {value}"
        )

    try:
        return json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=reject_duplicate,
            parse_constant=reject_constant,
        )
    except GodotAdapterValidationError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise GodotAdapterValidationError(f"unable to parse JSON {path}: {exc}") from exc


def _validate_adapter_files(adapter_root: Path) -> None:
    missing = [
        str(adapter_root / name)
        for name in REQUIRED_ADAPTER_FILES
        if not (adapter_root / name).is_file()
    ]
    if missing:
        raise GodotAdapterValidationError(f"missing adapter files: {missing}")


def _validate_fixture_mounts(adapter_root: Path, fixture_root: Path) -> None:
    source_models = fixture_root / "sample/Mini Arena/Models/GLB format"
    mounted_models = adapter_root / "sample/Mini Arena/Models/GLB format"
    expected = {
        mounted_models / "banner.glb": source_models / "banner.glb",
        mounted_models / "column.glb": source_models / "column.glb",
        mounted_models / "tree.glb": source_models / "tree.glb",
        mounted_models / "bricks.glb": source_models / "bricks.glb",
        mounted_models / "statue.glb": source_models / "statue.glb",
        mounted_models / "colormap.tres": source_models / "colormap.tres",
        mounted_models / "Textures/colormap.png": source_models / "Textures/colormap.png",
        adapter_root / "scenes/main-environment.tres": fixture_root / "scenes/main-environment.tres",
    }
    if (adapter_root / "sample").is_symlink() or (adapter_root / "scenes").is_symlink():
        raise GodotAdapterValidationError(
            "fixture mount roots must be local directories, not broad donor symlinks"
        )
    for mount, target in expected.items():
        if not mount.is_symlink():
            raise GodotAdapterValidationError(
                f"fixture resource mount must be a file-scoped symlink: {mount}"
            )
        try:
            actual = mount.resolve(strict=True)
            wanted = target.resolve(strict=True)
        except OSError as exc:
            raise GodotAdapterValidationError(
                f"fixture root or mount is unresolved: {mount}: {exc}"
            ) from exc
        if actual != wanted:
            raise GodotAdapterValidationError(
                f"fixture resource mount mismatch: {mount} -> {actual}, expected {wanted}"
            )

    import_sidecars = [
        "banner.glb.import",
        "column.glb.import",
        "tree.glb.import",
        "bricks.glb.import",
        "statue.glb.import",
        "Textures/colormap.png.import",
    ]
    for relative in import_sidecars:
        local = mounted_models / relative
        donor = source_models / relative
        if not local.is_file() or local.is_symlink():
            raise GodotAdapterValidationError(
                f"local fixture import metadata is missing or linked: {local}"
            )
        if local.read_bytes() != donor.read_bytes():
            raise GodotAdapterValidationError(
                f"local fixture import metadata drifted from donor evidence: {local}"
            )


def _fixture_uri_path(uri: str, fixture_root: Path) -> Path:
    prefix = "fixture://kenney-mini-arena/"
    if not uri.startswith(prefix):
        raise GodotAdapterValidationError(f"unsupported fixture resource URI: {uri}")
    relative = uri[len(prefix) :]
    if relative.startswith("models/"):
        return fixture_root / "sample/Mini Arena/Models/GLB format" / relative[7:]
    if relative.startswith("materials/"):
        return fixture_root / "sample/Mini Arena/Models/GLB format" / relative[10:]
    if relative.startswith("environments/"):
        return fixture_root / "scenes" / relative[13:]
    raise GodotAdapterValidationError(f"unsupported fixture resource URI: {uri}")


def _validate_fixture_files(package: dict[str, Any], fixture_root: Path) -> None:
    missing = []
    for resource in package["resources"]:
        path = _fixture_uri_path(resource["uri"], fixture_root)
        if not path.is_file():
            missing.append(str(path))
    if missing:
        raise GodotAdapterValidationError(
            f"fixture root is missing declared resources: {missing}"
        )


def _run_command(command: list[str], *, timeout: int, cwd: Path) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            command,
            cwd=cwd,
            text=True,
            capture_output=True,
            check=False,
            timeout=timeout,
            env={**os.environ, "GODOT_AUDIO_DRIVER": "Dummy"},
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise GodotAdapterValidationError(
            f"Godot command failed to execute: {command}: {exc}"
        ) from exc


def _ensure_import_cache(godot_binary: str, adapter_root: Path) -> None:
    completed = _run_command(
        [
            godot_binary,
            "--headless",
            "--editor",
            "--path",
            str(adapter_root),
            "--import",
        ],
        timeout=300,
        cwd=adapter_root,
    )
    if completed.returncode != 0:
        raise GodotAdapterValidationError(
            "Godot fixture import failed:\n" + completed.stdout + completed.stderr
        )


def _run_adapter(
    *,
    godot_binary: str,
    adapter_root: Path,
    package_path: Path,
    raw_sha256: str,
    visual: bool,
) -> tuple[dict[str, Any], str]:
    command = [godot_binary]
    if visual:
        command.extend(
            [
                "--display-driver",
                "x11",
                "--rendering-method",
                "gl_compatibility",
            ]
        )
    else:
        command.append("--headless")
    command.extend(
        [
            "--path",
            str(adapter_root),
            "--script",
            "res://main.gd",
            "--",
            "--adapter-gate",
            f"--osp-path={package_path}",
            f"--expected-raw-sha256={raw_sha256}",
        ]
    )
    if visual:
        command.append("--visual-proof")

    completed = _run_command(command, timeout=180, cwd=adapter_root)
    combined = completed.stdout + completed.stderr
    if completed.returncode != 0:
        raise GodotAdapterValidationError(
            f"Godot adapter exited {completed.returncode}:\n{combined}"
        )
    runtime_errors = [marker for marker in FORBIDDEN_RUNTIME_MARKERS if marker in combined]
    if runtime_errors:
        raise GodotAdapterValidationError(
            f"Godot adapter emitted runtime errors {runtime_errors}:\n{combined}"
        )

    report_lines = [
        line[len(REPORT_PREFIX) :]
        for line in completed.stdout.splitlines()
        if line.startswith(REPORT_PREFIX)
    ]
    if len(report_lines) != 1:
        raise GodotAdapterValidationError(
            f"expected one adapter report, got {len(report_lines)}:\n{combined}"
        )
    try:
        report = json.loads(report_lines[0])
    except json.JSONDecodeError as exc:
        raise GodotAdapterValidationError(
            f"adapter report is not valid JSON: {exc}"
        ) from exc
    return report, combined


def _expected_hierarchy(package: dict[str, Any]) -> dict[str, str | None]:
    hierarchy: dict[str, str | None] = {package["scene"]["root"]["id"]: None}
    for node in package["scene"]["nodes"]:
        hierarchy[node["id"]] = node["parent_id"]
    return hierarchy


def _expected_transforms(package: dict[str, Any]) -> dict[str, dict[str, Any]]:
    declarations = [package["scene"]["root"], *package["scene"]["nodes"]]
    expected: dict[str, dict[str, Any]] = {}
    for declaration in declarations:
        transform = declaration["transform"]
        expected[declaration["id"]] = {
            "position": transform["position"],
            "rotation_degrees": transform["rotation"]["degrees"],
            "rotation_order": transform["rotation"]["order"],
            "scale": transform["scale"],
        }
    return expected


def _numeric_equal(actual: Any, expected: Any, tolerance: float = 5e-5) -> bool:
    if isinstance(expected, dict):
        return (
            isinstance(actual, dict)
            and set(actual) == set(expected)
            and all(_numeric_equal(actual[key], value, tolerance) for key, value in expected.items())
        )
    if isinstance(expected, list):
        return (
            isinstance(actual, list)
            and len(actual) == len(expected)
            and all(_numeric_equal(left, right, tolerance) for left, right in zip(actual, expected))
        )
    if isinstance(expected, (int, float)) and not isinstance(expected, bool):
        return isinstance(actual, (int, float)) and abs(float(actual) - float(expected)) <= tolerance
    return actual == expected


def _validate_runtime_report(
    report: dict[str, Any],
    package: dict[str, Any],
    expected: dict[str, Any],
    raw_sha256: str,
    *,
    visual: bool,
) -> None:
    expected_counts = {
        key: value for key, value in expected.items() if key != "normalized_sha256"
    }
    if report.get("raw_package_sha256") != raw_sha256:
        raise GodotAdapterValidationError("runtime raw package hash mismatch")
    if report.get("package_id") != package["package_id"]:
        raise GodotAdapterValidationError("runtime package identity mismatch")
    if report.get("counts") != expected_counts:
        raise GodotAdapterValidationError(
            f"runtime acceptance counts mismatch: {report.get('counts')}"
        )
    if report.get("resolved_resource_count") != len(package["resources"]):
        raise GodotAdapterValidationError("runtime resource resolution count mismatch")

    expected_hierarchy = _expected_hierarchy(package)
    hierarchy_match = report.get("hierarchy") == expected_hierarchy
    report["hierarchy_match"] = hierarchy_match
    if not hierarchy_match:
        raise GodotAdapterValidationError("runtime hierarchy does not match package")

    expected_transforms = _expected_transforms(package)
    transform_match = _numeric_equal(report.get("local_transforms"), expected_transforms)
    report["local_transform_match"] = transform_match
    if not transform_match:
        raise GodotAdapterValidationError("runtime local transforms do not match package")

    declarations = [package["scene"]["root"], *package["scene"]["nodes"]]
    expected_visibility = {
        declaration["id"]: declaration["visible"] for declaration in declarations
    }
    visibility_match = report.get("visibility") == expected_visibility
    report["visibility_match"] = visibility_match
    if not visibility_match:
        raise GodotAdapterValidationError("runtime visibility does not match package")

    expected_asset_bindings = {
        node["id"]: node["resource_id"]
        for node in package["scene"]["nodes"]
        if node["kind"] == "asset_instance"
    }
    asset_binding_match = (
        report.get("asset_resource_bindings") == expected_asset_bindings
    )
    report["asset_resource_binding_match"] = asset_binding_match
    if not asset_binding_match:
        raise GodotAdapterValidationError("runtime asset resource bindings do not match package")

    primitive_declaration = next(
        node for node in package["scene"]["nodes"] if node["kind"] == "primitive"
    )
    expected_primitive_state = {
        "mesh_class": "BoxMesh",
        "dimensions": primitive_declaration["primitive"]["dimensions"],
        "material_is_null": primitive_declaration["primitive"]["material_binding_id"] is None,
    }
    primitive_match = _numeric_equal(
        report.get("primitive_state"), expected_primitive_state
    )
    report["primitive_state_match"] = primitive_match
    if not primitive_match:
        raise GodotAdapterValidationError("runtime primitive state does not match package")

    camera_declaration = next(
        node for node in package["scene"]["nodes"] if node["kind"] == "camera"
    )
    camera = camera_declaration["camera"]
    expected_camera_state = {
        "projection": camera["projection"],
        "fov_degrees": camera["fov_degrees"],
        "near": camera["near"],
        "far": camera["far"],
        "cull_mask": camera["cull_mask"],
        "current": camera["activation"] == "primary",
    }
    camera_match = _numeric_equal(report.get("camera_state"), expected_camera_state)
    report["camera_state_match"] = camera_match
    if not camera_match:
        raise GodotAdapterValidationError("runtime camera state does not match package")

    light_declaration = next(
        node
        for node in package["scene"]["nodes"]
        if node["kind"] == "directional_light"
    )
    light = light_declaration["light"]
    expected_light_state = {
        "color": light["color"],
        "energy": light["energy"],
        "indirect_energy": light["indirect_energy"],
        "shadow_enabled": light["shadow"]["enabled"],
        "shadow_opacity": light["shadow"]["opacity"],
        "cull_mask": light["cull_mask"],
    }
    light_match = _numeric_equal(report.get("light_state"), expected_light_state)
    report["light_state_match"] = light_match
    if not light_match:
        raise GodotAdapterValidationError("runtime light state does not match package")

    expected_environment_state = {
        "world_environment_count": 1,
        "resource_instance_match": True,
    }
    environment_match = report.get("environment_state") == expected_environment_state
    report["environment_binding_match"] = environment_match
    if not environment_match:
        raise GodotAdapterValidationError("runtime environment binding does not match package")

    exact_values = {
        "package_authored_script_count": 0,
        "required_runtime_service_count": 0,
        "trusted_adapter_script_count": 2,
        "collision_node_count": 0,
        "shared_material_identity_count": 1,
        "material_override_count": 0,
        "floor_mesh_class": "BoxMesh",
    }
    mismatches = {
        key: {"expected": value, "actual": report.get(key)}
        for key, value in exact_values.items()
        if report.get(key) != value
    }
    if mismatches:
        raise GodotAdapterValidationError(
            f"runtime semantic acceptance mismatch: {mismatches}"
        )

    if visual:
        render = report.get("render", {})
        if render.get("width", 0) < 640 or render.get("height", 0) < 360:
            raise GodotAdapterValidationError(f"render dimensions are insufficient: {render}")
        if render.get("sampled_color_count", 0) < 8:
            raise GodotAdapterValidationError(f"render is insufficiently varied: {render}")
        if render.get("non_background_sample_count", 0) < 16:
            raise GodotAdapterValidationError(f"render contains no scene footprint: {render}")


def validate_adapter(
    *,
    workspace: Path | str,
    package_path: Path | str,
    expected_path: Path | str,
    fixture_root: Path | str,
    godot_binary: str = "godot",
    visual: bool = True,
) -> dict[str, Any]:
    workspace = Path(workspace).resolve()
    package_path = Path(package_path).resolve()
    expected_path = Path(expected_path).resolve()
    fixture_root = Path(fixture_root).resolve()
    adapter_root = workspace / "adapters" / "godot-4"
    schema_path = workspace / "contracts" / "osp-v0.1" / "ob_scene_package.v0.1.schema.json"

    _validate_adapter_files(adapter_root)
    _validate_fixture_mounts(adapter_root, fixture_root)

    osp_gate = _load_osp_gate(workspace)
    try:
        osp_result = osp_gate.validate_package_files(
            package_path,
            schema_path,
            expected_path,
        )
    except Exception as exc:
        raise GodotAdapterValidationError(f"OSP acceptance failed: {exc}") from exc

    package = _strict_json(package_path)
    expected = _strict_json(expected_path)
    _validate_fixture_files(package, fixture_root)
    raw_sha256 = hashlib.sha256(package_path.read_bytes()).hexdigest()

    _ensure_import_cache(godot_binary, adapter_root)
    runtime_report, _runtime_output = _run_adapter(
        godot_binary=godot_binary,
        adapter_root=adapter_root,
        package_path=package_path,
        raw_sha256=raw_sha256,
        visual=visual,
    )
    _validate_runtime_report(
        runtime_report,
        package,
        expected,
        raw_sha256,
        visual=visual,
    )

    return {
        "valid": True,
        "adapter": "godot-4-v0.1",
        "osp_normalized_sha256": osp_result["normalized_sha256"],
        "raw_package_sha256": raw_sha256,
        "visual_proof": visual,
        "runtime": runtime_report,
    }


def _parser() -> argparse.ArgumentParser:
    workspace = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=workspace)
    parser.add_argument(
        "--package",
        type=Path,
        default=workspace / "fixtures/kenney-mini-arena/mini_arena.osp.json",
    )
    parser.add_argument(
        "--expected",
        type=Path,
        default=workspace / "fixtures/kenney-mini-arena/expected_counts.json",
    )
    parser.add_argument("--fixture-root", type=Path, default=Path("/mnt/data-drive/kenny"))
    parser.add_argument("--godot", default="godot")
    parser.add_argument("--no-visual", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        result = validate_adapter(
            workspace=args.workspace,
            package_path=args.package,
            expected_path=args.expected,
            fixture_root=args.fixture_root,
            godot_binary=args.godot,
            visual=not args.no_visual,
        )
    except GodotAdapterValidationError as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
