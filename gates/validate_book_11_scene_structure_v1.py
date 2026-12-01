#!/usr/bin/env python3
"""Read-only validator for the Book 11 scene-structure admission chain."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import jsonschema
import yaml


EXPECTED_CHAPTERS = [f"ch{i:03d}" for i in range(60, 67)]
COVERAGE_POLICY = {
    "unit": "non_blank_source_lines_outside_declared_metadata",
    "require_exactly_once": True,
    "allow_unassigned_blank_lines": True,
    "allow_overlaps": False,
    "allow_non_blank_gaps": False,
    "bs_participates_in_partition_ownership": False,
}
EXPECTED_OVERLAYS = {
    "ch060-sn02-bs01": ("ch060", "ch060-sn02"),
    "ch062-sn01-bs01": ("ch062", "ch062-sn01"),
    "ch065-sn04-bs01": ("ch065", "ch065-sn04"),
}
EXPECTED_NODE_IDS = {
    "ch060": {"ch060-sn01", "ch060-sn02", "ch060-sn03"},
    "ch061": {"ch061-sn01", "ch061-sn02", "ch061-sn03"},
    "ch062": {"ch062-sn01"},
    "ch063": {"ch063-sn01", "ch063-nar01"},
    "ch064": {"ch064-sn01", "ch064-sn02", "ch064-sn03", "ch064-sn04"},
    "ch065": {"ch065-sn01", "ch065-sn02", "ch065-sn03", "ch065-sn04"},
    "ch066": {
        "ch066-sn01",
        "ch066-sn02",
        "ch066-sn03",
        "ch066-sn04",
        "ch066-sn04-ns01",
        "ch066-sn04-ns01-ns01",
    },
}
CHAPTER_FIELDS = {
    "book",
    "chapter_id",
    "contract",
    "coverage",
    "editorial_notes",
    "excluded_as_chapter_metadata",
    "nodes",
    "overlays",
    "sequence",
    "source_file",
    "source_sha256",
    "source_total_lines",
    "title",
}
NODE_REQUIRED_FIELDS = {
    "file",
    "id",
    "order",
    "parent_id",
    "sha256",
    "source_file",
    "source_spans",
    "title",
    "type",
    "word_count",
}
NODE_ALLOWED_FIELDS = NODE_REQUIRED_FIELDS | {"classification_rationale", "routing"}
OVERLAY_FIELDS = {
    "file",
    "id",
    "order",
    "parent_sn_id",
    "sha256",
    "source_file",
    "source_spans",
    "title",
    "type",
    "word_count",
}
SUBCHAPTER = re.compile(r"^\*\*Subchapter\s+\d+\s*:", re.IGNORECASE)


class Book11ValidationError(ValueError):
    pass


class _UniqueKeyLoader(yaml.SafeLoader):
    pass


def _construct_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise Book11ValidationError(f"duplicate key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


_UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping
)


def _object_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Book11ValidationError(f"duplicate key: {key}")
        result[key] = value
    return result


def _reject_json_constant(value: str) -> None:
    raise Book11ValidationError(f"invalid JSON constant: {value}")


def _load_json_bytes(data: bytes, role: str) -> dict[str, Any]:
    try:
        value = json.loads(
            data.decode("utf-8"),
            object_pairs_hook=_object_pairs,
            parse_constant=_reject_json_constant,
        )
    except Book11ValidationError:
        raise
    except Exception as exc:
        raise Book11ValidationError(f"invalid JSON {role}: {exc}") from exc
    if not isinstance(value, dict):
        raise Book11ValidationError(f"manifest root must be object: {role}")
    return value


def _load_json(path: Path) -> dict[str, Any]:
    return _load_json_bytes(path.read_bytes(), str(path))


def _load_yaml(path: Path) -> dict[str, Any]:
    try:
        value = yaml.load(path.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)
    except Book11ValidationError:
        raise
    except Exception as exc:
        raise Book11ValidationError(f"invalid YAML {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise Book11ValidationError(f"manifest root must be mapping: {path}")
    return value


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _require_keys(record: dict[str, Any], keys: set[str], role: str) -> None:
    missing = sorted(keys - set(record))
    if missing:
        raise Book11ValidationError(f"{role}: required fields missing: {missing}")


def _reject_unknown_fields(record: dict[str, Any], allowed: set[str], role: str) -> None:
    unknown = sorted(set(record) - allowed)
    if unknown:
        raise Book11ValidationError(f"{role}: unknown fields: {unknown}")


def _resolve(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative:
        raise Book11ValidationError("artifact path must be a nonempty string")
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError as exc:
        raise Book11ValidationError(f"path escapes Codex root: {relative}") from exc
    return candidate


def _require_file(root: Path, relative: str, role: str) -> Path:
    path = _resolve(root, relative)
    if not path.is_file():
        raise Book11ValidationError(f"missing {role} file: {relative}")
    return path


def _parse_metadata_ranges(items: Any, line_count: int) -> set[int]:
    if not isinstance(items, list):
        raise Book11ValidationError("metadata exclusions must be a list")
    owned: set[int] = set()
    last_end = 0
    for item in items:
        if not isinstance(item, dict):
            raise Book11ValidationError("metadata entry must be an object")
        unknown = sorted(set(item) - {"lines", "reason"})
        if unknown:
            raise Book11ValidationError(f"metadata entry unknown fields: {unknown}")
        _require_keys(item, {"lines", "reason"}, "metadata entry")
        if not isinstance(item["reason"], str) or not item["reason"].strip():
            raise Book11ValidationError("metadata reason must be nonempty")
        spec = item["lines"]
        if not isinstance(spec, str) or not re.fullmatch(r"\d+(?:-\d+)?", spec):
            raise Book11ValidationError(f"invalid metadata range: {spec!r}")
        if "-" in spec:
            start, end = map(int, spec.split("-", 1))
        else:
            start = end = int(spec)
        if not 1 <= start <= end <= line_count:
            raise Book11ValidationError(f"metadata range out of bounds: {spec}")
        if start <= last_end or any(number in owned for number in range(start, end + 1)):
            raise Book11ValidationError(f"metadata overlap or disorder: {spec}")
        owned.update(range(start, end + 1))
        last_end = end
    return owned


def _validate_spans(spans: Any, line_count: int, record_id: str) -> list[tuple[int, int]]:
    if not isinstance(spans, list) or not spans:
        raise Book11ValidationError(f"{record_id}: source_spans must be nonempty")
    result = []
    previous_end = 0
    for span in spans:
        if not isinstance(span, dict) or set(span) != {"start_line", "end_line"}:
            raise Book11ValidationError(f"{record_id}: malformed source span")
        start, end = span["start_line"], span["end_line"]
        if not isinstance(start, int) or isinstance(start, bool) or not isinstance(end, int) or isinstance(end, bool):
            raise Book11ValidationError(f"{record_id}: span coordinates must be integers")
        if not 1 <= start <= end <= line_count:
            raise Book11ValidationError(f"{record_id}: source span out of bounds {start}-{end}")
        if start <= previous_end:
            raise Book11ValidationError(f"{record_id}: source span order is not strictly increasing")
        result.append((start, end))
        previous_end = end
    return result


def _reconstruct(lines: list[str], spans: list[tuple[int, int]]) -> bytes:
    chunks = ["\n".join(lines[start - 1 : end]) for start, end in spans]
    return ("\n\n".join(chunks).strip() + "\n").encode("utf-8")


def _validate_materialization(
    codex_root: Path,
    lines: list[str],
    record: dict[str, Any],
    spans: list[tuple[int, int]],
    role: str,
) -> tuple[Path, bytes]:
    record_id = record.get("id", "<missing>")
    relative = record.get("file")
    if not isinstance(relative, str):
        raise Book11ValidationError(f"{record_id}: {role} file path is required")
    path = _require_file(codex_root, relative, role)
    expected = _reconstruct(lines, spans)
    actual = path.read_bytes()
    if actual != expected:
        raise Book11ValidationError(
            f"{record_id}: {role} bytes do not reconstruct under canonical seam/trailing newline policy"
        )
    digest = _digest(actual)
    if record.get("sha256") != digest:
        raise Book11ValidationError(f"{record_id}: {role} hash mismatch")
    words = len(actual.decode("utf-8").split())
    if record.get("word_count") != words:
        raise Book11ValidationError(f"{record_id}: word_count mismatch")
    return path, actual


def _validate_cycle(nodes: dict[str, dict[str, Any]]) -> None:
    for node_id in nodes:
        seen: set[str] = set()
        current: str | None = node_id
        while current is not None:
            if current in seen:
                raise Book11ValidationError(f"hierarchy cycle involving {current}")
            seen.add(current)
            current = nodes[current].get("parent_id") if current in nodes else None


def _descendant_line_union(parent_id: str, nodes: dict[str, dict[str, Any]], spans: dict[str, list[tuple[int, int]]]) -> set[int]:
    accepted = {parent_id}
    changed = True
    while changed:
        changed = False
        for node_id, node in nodes.items():
            if node.get("parent_id") in accepted and node_id not in accepted:
                accepted.add(node_id)
                changed = True
    return {
        line
        for node_id in accepted
        for start, end in spans[node_id]
        for line in range(start, end + 1)
    }


def _derive_playtime(canonical: bytes) -> bytes:
    kept = []
    for line in canonical.decode("utf-8").splitlines():
        stripped = line.strip()
        if stripped == "~~" or SUBCHAPTER.match(stripped):
            continue
        kept.append(line)
    return ("\n".join(kept).strip() + "\n").encode("utf-8")


def validate_book11(workspace: Path | str, codex_root: Path | str) -> dict[str, Any]:
    workspace = Path(workspace).resolve()
    codex_root = Path(codex_root).resolve()

    codex_manifest = _load_yaml(_require_file(codex_root, "manifests/codex.yaml", "Codex root manifest"))
    books = codex_manifest.get("books")
    if not isinstance(books, list):
        raise Book11ValidationError("Codex root books must be a list")
    matches = [item for item in books if isinstance(item, dict) and item.get("id") == "book_11"]
    if len(matches) != 1 or matches[0].get("manifest") != "manifests/book_11.yaml":
        raise Book11ValidationError("Codex root must admit exactly one canonical book_11 manifest")

    book_path = _require_file(codex_root, matches[0]["manifest"], "Book 11 manifest")
    book_bytes = book_path.read_bytes()
    book_sha256 = _digest(book_bytes)
    book = _load_json_bytes(book_bytes, str(book_path))
    schema = _load_json(
        workspace / "contracts/book-11-scene-structure-v1/book_11_scene_structure.v1.schema.json"
    )
    try:
        jsonschema.Draft202012Validator(schema).validate(book)
    except jsonschema.ValidationError as exc:
        location = ".".join(str(part) for part in exc.absolute_path) or "<root>"
        raise Book11ValidationError(
            f"Book 11 schema validation failed at {location}: {exc.message}"
        ) from exc

    chapters = book["chapters"]
    chapter_ids = [item["chapter_id"] for item in chapters]
    if chapter_ids != EXPECTED_CHAPTERS:
        raise Book11ValidationError(f"incorrect chapter order: {chapter_ids}; expected {EXPECTED_CHAPTERS}")
    if [item["order"] for item in chapters] != list(range(60, 67)):
        raise Book11ValidationError("incorrect chapter order values")

    all_nodes: dict[str, tuple[dict[str, Any], Path, bytes]] = {}
    overlay_ids: set[str] = set()
    chapter_results = []

    for entry in chapters:
        chapter_id = entry["chapter_id"]
        manifest_path = _require_file(codex_root, entry["manifest_file"], "chapter manifest")
        manifest_bytes = manifest_path.read_bytes()
        if _digest(manifest_bytes) != entry["manifest_sha256"]:
            raise Book11ValidationError(f"{chapter_id}: chapter manifest hash mismatch")
        chapter = _load_json_bytes(manifest_bytes, str(manifest_path))
        _require_keys(chapter, CHAPTER_FIELDS, f"{chapter_id} chapter manifest")
        _reject_unknown_fields(chapter, CHAPTER_FIELDS, f"{chapter_id} chapter manifest")
        if chapter.get("chapter_id") != chapter_id or chapter.get("book") != "book_11":
            raise Book11ValidationError(f"{chapter_id}: chapter identity mismatch")
        if not isinstance(chapter.get("title"), str):
            raise Book11ValidationError(f"{chapter_id}: chapter title must be a string")
        if chapter.get("contract") != "book-11-scene-structure.v1":
            raise Book11ValidationError(f"{chapter_id}: missing contract identity")
        if chapter.get("coverage") != COVERAGE_POLICY:
            raise Book11ValidationError(f"{chapter_id}: coverage declaration mismatch")
        if not isinstance(chapter.get("sequence"), str) or not chapter["sequence"].strip():
            raise Book11ValidationError(f"{chapter_id}: sequence must be a nonempty string")
        editorial_notes = chapter.get("editorial_notes")
        if not isinstance(editorial_notes, list):
            raise Book11ValidationError(f"{chapter_id}: editorial_notes must be a list")
        for note in editorial_notes:
            if not isinstance(note, dict):
                raise Book11ValidationError(f"{chapter_id}: editorial note must be an object")
            _require_keys(note, {"issue", "resolution"}, f"{chapter_id} editorial note")
            _reject_unknown_fields(
                note, {"issue", "line", "lines", "resolution"}, f"{chapter_id} editorial note"
            )
            if "line" in note and "lines" in note:
                raise Book11ValidationError(
                    f"{chapter_id}: editorial note cannot declare both line and lines"
                )
            if any(
                not isinstance(note[field], str) or not note[field].strip()
                for field in ("issue", "resolution")
            ):
                raise Book11ValidationError(
                    f"{chapter_id}: editorial note issue/resolution must be nonempty strings"
                )
            for coordinate_field in ("line", "lines"):
                if coordinate_field in note and (
                    isinstance(note[coordinate_field], bool)
                    or not isinstance(note[coordinate_field], (int, str))
                    or (isinstance(note[coordinate_field], str) and not note[coordinate_field].strip())
                ):
                    raise Book11ValidationError(
                        f"{chapter_id}: editorial note {coordinate_field} must be a line coordinate"
                    )

        source_relative = chapter.get("source_file")
        if not isinstance(source_relative, str):
            raise Book11ValidationError(f"{chapter_id}: source file path is required")
        source_path = _require_file(codex_root, source_relative, "chapter source")
        source_bytes = source_path.read_bytes()
        source_sha = _digest(source_bytes)
        if chapter.get("source_sha256") != source_sha or entry["source_sha256"] != source_sha:
            raise Book11ValidationError(f"{chapter_id}: source hash mismatch")
        if entry["source_file"] != chapter["source_file"]:
            raise Book11ValidationError(f"{chapter_id}: source path mismatch")
        try:
            source_text = source_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise Book11ValidationError(f"{chapter_id}: source is not UTF-8") from exc
        lines = source_text.splitlines()
        if chapter.get("source_total_lines") != len(lines) or entry["source_total_lines"] != len(lines):
            raise Book11ValidationError(f"{chapter_id}: source_total_lines line count mismatch")

        metadata = _parse_metadata_ranges(chapter.get("excluded_as_chapter_metadata"), len(lines))
        nodes_list = chapter.get("nodes")
        if not isinstance(nodes_list, list) or not nodes_list:
            raise Book11ValidationError(f"{chapter_id}: nodes must be nonempty")
        ids = [node.get("id") for node in nodes_list]
        if len(ids) != len(set(ids)):
            raise Book11ValidationError(f"{chapter_id}: duplicate node ID")
        if any(not isinstance(node_id, str) for node_id in ids):
            raise Book11ValidationError(f"{chapter_id}: invalid node ID")
        if set(ids) != EXPECTED_NODE_IDS[chapter_id]:
            raise Book11ValidationError(
                f"{chapter_id}: expected stable node identities "
                f"{sorted(EXPECTED_NODE_IDS[chapter_id])}"
            )
        nodes = {node["id"]: node for node in nodes_list}
        node_spans: dict[str, list[tuple[int, int]]] = {}
        ownership = {line: [] for line in range(1, len(lines) + 1)}

        for node in nodes_list:
            node_id = node["id"]
            _require_keys(node, NODE_REQUIRED_FIELDS, f"{node_id} node")
            _reject_unknown_fields(node, NODE_ALLOWED_FIELDS, f"{node_id} node")
            if not isinstance(node["title"], str):
                raise Book11ValidationError(f"{node_id}: node title must be a string")
            if "classification_rationale" in node and (
                not isinstance(node["classification_rationale"], str)
                or not node["classification_rationale"].strip()
            ):
                raise Book11ValidationError(f"{node_id}: classification_rationale must be nonempty")
            if "routing" in node and node["routing"] != {"engain": "ignore"}:
                raise Book11ValidationError(f"{node_id}: invalid routing declaration")
            if node["source_file"] != chapter["source_file"]:
                raise Book11ValidationError(f"{node_id}: node source provenance mismatch")
            node_type = node.get("type")
            if node_type not in {"sn", "ns", "nar"}:
                raise Book11ValidationError(f"{node_id}: invalid partition type")
            if not node_id.startswith(chapter_id + "-"):
                raise Book11ValidationError(f"{node_id}: chapter-qualified identity required")
            parent_id = node.get("parent_id")
            if node_type in {"sn", "nar"} and parent_id is not None:
                raise Book11ValidationError(f"{node_id}: root partition node parent must be null")
            if node_type == "ns":
                if parent_id not in nodes:
                    raise Book11ValidationError(f"{node_id}: unknown parent {parent_id}")
                if nodes[parent_id].get("type") not in {"sn", "ns"}:
                    raise Book11ValidationError(f"{node_id}: ns parent must be sn or ns")
            if not isinstance(node.get("order"), int) or isinstance(node.get("order"), bool) or node["order"] < 1:
                raise Book11ValidationError(f"{node_id}: invalid order")
            spans = _validate_spans(node.get("source_spans"), len(lines), node_id)
            node_spans[node_id] = spans
            for start, end in spans:
                for line in range(start, end + 1):
                    ownership[line].append(node_id)


        sibling_orders: set[tuple[Any, str, int]] = set()
        sibling_order_groups: dict[tuple[Any, str], list[int]] = {}
        for node in nodes_list:
            key = (node.get("parent_id"), node["type"], node["order"])
            if key in sibling_orders:
                raise Book11ValidationError(f"{chapter_id}: duplicate sibling order {key}")
            sibling_orders.add(key)
            group = (node.get("parent_id"), node["type"])
            sibling_order_groups.setdefault(group, []).append(node["order"])
        for group, orders in sibling_order_groups.items():
            if sorted(orders) != list(range(1, len(orders) + 1)):
                raise Book11ValidationError(
                    f"{chapter_id}: noncanonical sibling order for {group}: {orders}"
                )
        _validate_cycle(nodes)
        for node in nodes_list:
            parent_id = node.get("parent_id")
            if node["type"] == "ns" and isinstance(parent_id, str):
                if not node["id"].startswith(parent_id + "-ns"):
                    raise Book11ValidationError(
                        f"{node['id']}: recursive ns identity does not extend parent"
                    )

        for line_number in metadata:
            if ownership[line_number]:
                raise Book11ValidationError(f"{chapter_id}: metadata overlaps partition at line {line_number}")
        nonblank_prose = {
            number for number, line in enumerate(lines, 1) if line.strip() and number not in metadata
        }
        gaps = sorted(line for line in nonblank_prose if not ownership[line])
        overlaps = sorted(line for line, owners in ownership.items() if len(owners) > 1)
        if gaps:
            raise Book11ValidationError(f"{chapter_id}: partition gap at lines {gaps}")
        if overlaps:
            raise Book11ValidationError(f"{chapter_id}: partition overlap at lines {overlaps}")

        for node in nodes_list:
            node_path, node_bytes = _validate_materialization(
                codex_root, lines, node, node_spans[node["id"]], "node"
            )
            all_nodes[node["id"]] = (node, node_path, node_bytes)

        overlays = chapter.get("overlays")
        if not isinstance(overlays, list):
            raise Book11ValidationError(f"{chapter_id}: overlays declaration required")
        for overlay in overlays:
            overlay_id = overlay.get("id")
            _require_keys(overlay, OVERLAY_FIELDS, f"{overlay_id} overlay")
            _reject_unknown_fields(overlay, OVERLAY_FIELDS, f"{overlay_id} overlay")
            if not isinstance(overlay["title"], str):
                raise Book11ValidationError(f"{overlay_id}: overlay title must be a string")
            if (
                not isinstance(overlay.get("order"), int)
                or isinstance(overlay.get("order"), bool)
                or overlay["order"] < 1
            ):
                raise Book11ValidationError(f"{overlay_id}: invalid overlay order")
            if overlay["source_file"] != chapter["source_file"]:
                raise Book11ValidationError(f"{overlay_id}: overlay source provenance mismatch")
            if overlay_id in overlay_ids:
                raise Book11ValidationError(f"duplicate overlay ID: {overlay_id}")
            overlay_ids.add(overlay_id)
            if overlay.get("type") != "bs" or overlay_id not in EXPECTED_OVERLAYS:
                raise Book11ValidationError(f"{chapter_id}: unknown overlay {overlay_id}")
            expected_chapter, parent_id = EXPECTED_OVERLAYS[overlay_id]
            if expected_chapter != chapter_id or overlay.get("parent_sn_id") != parent_id:
                raise Book11ValidationError(f"{overlay_id}: overlay parent sn mismatch")
            if parent_id not in nodes or nodes[parent_id].get("type") != "sn":
                raise Book11ValidationError(f"{overlay_id}: overlay parent sn missing")
            if overlay_id != f"{parent_id}-bs{overlay.get('order', 0):02d}":
                raise Book11ValidationError(f"{overlay_id}: overlay identity/order mismatch")
            spans = _validate_spans(overlay.get("source_spans"), len(lines), overlay_id)
            allowed = _descendant_line_union(parent_id, nodes, node_spans)
            overlay_lines = {line for start, end in spans for line in range(start, end + 1)}
            if not overlay_lines <= allowed:
                raise Book11ValidationError(f"{overlay_id}: overlay containment outside parent sn subtree")
            if overlay_lines & metadata:
                raise Book11ValidationError(f"{overlay_id}: overlay overlaps metadata")
            _validate_materialization(codex_root, lines, overlay, spans, "overlay")

        chapter_results.append(
            {"chapter_id": chapter_id, "source_sha256": source_sha, "nodes": len(nodes), "overlays": len(overlays)}
        )

    if overlay_ids != set(EXPECTED_OVERLAYS):
        missing = sorted(set(EXPECTED_OVERLAYS) - overlay_ids)
        raise Book11ValidationError(f"missing required overlays: {missing}")

    derivatives = book["playtime_derivatives"]
    if len(derivatives) != 1:
        raise Book11ValidationError("Book 11 requires exactly one playtime_derivatives record")
    for derivative in derivatives:
        canonical_id = derivative["canonical_node_id"]
        if derivative["id"] != "ch060-sn01-playtime-v1":
            raise Book11ValidationError("playtime derivative identity mismatch")
        if derivative["file"] != "books/book_11/chapter060/playtime/ch060-sn01.playtime.v1.txt":
            raise Book11ValidationError("playtime derivative file identity mismatch")
        if canonical_id != "ch060-sn01":
            raise Book11ValidationError("playtime derivative canonical identity mismatch")
        if canonical_id not in all_nodes:
            raise Book11ValidationError(f"derivative canonical node missing: {canonical_id}")
        canonical_node, canonical_path, canonical_bytes = all_nodes[canonical_id]
        derivative_path = _require_file(codex_root, derivative["file"], "playtime derivative")
        if derivative_path == canonical_path:
            raise Book11ValidationError("playtime derivative cannot overwrite canonical node")
        if derivative["canonical_node_sha256"] != canonical_node["sha256"]:
            raise Book11ValidationError("playtime derivative canonical provenance hash mismatch")
        derivative_bytes = derivative_path.read_bytes()
        if derivative["sha256"] != _digest(derivative_bytes):
            raise Book11ValidationError("playtime derivative hash mismatch")
        expected_derivative = _derive_playtime(canonical_bytes)
        if derivative_bytes != expected_derivative:
            raise Book11ValidationError("playtime derivative bytes do not match transformation policy")
        if derivative_bytes == canonical_bytes:
            raise Book11ValidationError("playtime derivative must remain distinct from canonical content")

    return {
        "valid": True,
        "mechanical_validation": "PASS",
        "admission_eligibility": "PENDING_INDEPENDENT_SEMANTIC_REVIEW",
        "contract": "book-11-scene-structure.v1",
        "book_manifest_sha256": book_sha256,
        "counts": {
            "chapters": len(chapters),
            "partition_nodes": len(all_nodes),
            "overlays": len(overlay_ids),
            "playtime_derivatives": len(derivatives),
        },
        "chapters": chapter_results,
        "policies": book["policies"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--codex-root", type=Path, default=Path("/mnt/data-drive/codex/ob-codex"))
    args = parser.parse_args()
    try:
        result = validate_book11(args.workspace, args.codex_root)
    except Book11ValidationError as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, indent=2, sort_keys=True))
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
