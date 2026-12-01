from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
from pathlib import Path

import pytest


WORKSPACE = Path(__file__).resolve().parents[1]
CODEX = Path("/mnt/data-drive/codex/ob-codex")
GATE = WORKSPACE / "gates" / "validate_book_11_scene_structure_v1.py"


def _load_gate():
    spec = importlib.util.spec_from_file_location("book11_gate", GATE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load gate: {GATE}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _dump(path: Path, value) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


@pytest.fixture()
def codex_copy(tmp_path: Path) -> Path:
    root = tmp_path / "ob-codex"
    shutil.copytree(CODEX / "books" / "book_11", root / "books" / "book_11")
    (root / "manifests").mkdir(parents=True)
    shutil.copy2(CODEX / "manifests" / "codex.yaml", root / "manifests" / "codex.yaml")
    shutil.copy2(CODEX / "manifests" / "book_11.yaml", root / "manifests" / "book_11.yaml")
    return root


def _validate(root: Path):
    return _load_gate().validate_book11(WORKSPACE, root)


def _book(root: Path):
    return json.loads((root / "manifests" / "book_11.yaml").read_text())


def _chapter_path(root: Path, chapter: str) -> Path:
    return root / "books" / "book_11" / f"chapter{chapter}" / f"chapter{chapter}.manifest.json"


def _chapter(root: Path, chapter: str):
    return json.loads(_chapter_path(root, chapter).read_text())


def _sync_chapter(root: Path, chapter: str, value) -> None:
    path = _chapter_path(root, chapter)
    _dump(path, value)
    book = _book(root)
    entry = next(x for x in book["chapters"] if x["chapter_id"] == f"ch{chapter}")
    entry["manifest_sha256"] = _sha(path)
    _dump(root / "manifests" / "book_11.yaml", book)


def _node(root: Path, chapter: str, node_id: str):
    data = _chapter(root, chapter)
    return data, next(x for x in data["nodes"] if x["id"] == node_id)


def _all_hashes(root: Path):
    return {str(p.relative_to(root)): _sha(p) for p in root.rglob("*") if p.is_file()}


def test_canonical_book_11_is_accepted(codex_copy: Path):
    result = _validate(codex_copy)
    assert result["valid"] is True
    assert result["mechanical_validation"] == "PASS"
    assert result["admission_eligibility"] == "PENDING_INDEPENDENT_SEMANTIC_REVIEW"
    assert "admission" not in result
    assert result["counts"] == {"chapters": 7, "partition_nodes": 23, "overlays": 3, "playtime_derivatives": 1}


def test_changed_chapter_source_with_unchanged_path_is_rejected(codex_copy: Path):
    source = codex_copy / "books/book_11/060_painted_sky.md"
    source.write_text(source.read_text() + "drift\n")
    with pytest.raises(Exception, match="source.*hash|hash.*source"):
        _validate(codex_copy)


def test_stale_source_hash_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["source_sha256"] = "0" * 64
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="source.*hash|hash.*source"):
        _validate(codex_copy)


def test_incorrect_source_line_count_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["source_total_lines"] += 1
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="line count|source_total_lines"):
        _validate(codex_copy)


def test_out_of_bounds_metadata_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["excluded_as_chapter_metadata"].append({"lines": "999", "reason": "toxic"})
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="metadata.*bounds|out of bounds"):
        _validate(codex_copy)


def test_metadata_overlap_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["excluded_as_chapter_metadata"].append({"lines": "1-2", "reason": "duplicate"})
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="metadata.*overlap"):
        _validate(codex_copy)


def test_missing_coverage_declaration_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    del data["coverage"]
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="coverage"):
        _validate(codex_copy)


def test_nonblank_partition_gap_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    node["source_spans"][0]["start_line"] += 2
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="partition gap"):
        _validate(codex_copy)


def test_partition_overlap_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn02")
    node["source_spans"][0]["start_line"] = 113
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="partition overlap"):
        _validate(codex_copy)


def test_duplicate_node_id_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["nodes"].append(dict(data["nodes"][0]))
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="duplicate.*node"):
        _validate(codex_copy)


def test_unstable_partition_identity_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    node["id"] = "ch060-sn99"
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="stable.*ident|expected.*node"):
        _validate(codex_copy)


def test_noncanonical_sibling_order_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn03")
    node["order"] = 7
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="sibling order|stable.*order"):
        _validate(codex_copy)


def test_node_source_provenance_mismatch_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    node["source_file"] = "books/book_11/061_the_heir.md"
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="node.*source|source provenance"):
        _validate(codex_copy)


def test_missing_required_node_field_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    del node["parent_id"]
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="node.*field|required.*parent_id"):
        _validate(codex_copy)


def test_unknown_parent_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "066", "ch066-sn04-ns01")
    node["parent_id"] = "ch066-missing"
    _sync_chapter(codex_copy, "066", data)
    with pytest.raises(Exception, match="parent"):
        _validate(codex_copy)


def test_hierarchy_cycle_is_rejected(codex_copy: Path):
    data, parent = _node(codex_copy, "066", "ch066-sn04-ns01")
    child = next(x for x in data["nodes"] if x["id"] == "ch066-sn04-ns01-ns01")
    parent["parent_id"] = child["id"]
    _sync_chapter(codex_copy, "066", data)
    with pytest.raises(Exception, match="cycle"):
        _validate(codex_copy)


def test_reordered_source_spans_are_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "066", "ch066-sn04")
    node["source_spans"].reverse()
    _sync_chapter(codex_copy, "066", data)
    with pytest.raises(Exception, match="span.*order|ordered span"):
        _validate(codex_copy)


def test_incorrect_multi_span_seam_is_rejected(codex_copy: Path):
    _, node = _node(codex_copy, "066", "ch066-sn04")
    path = codex_copy / node["file"]
    path.write_bytes(path.read_bytes().replace(b"\n\n", b"\n\n\n", 1))
    data, node = _node(codex_copy, "066", "ch066-sn04")
    node["sha256"] = _sha(path)
    _sync_chapter(codex_copy, "066", data)
    with pytest.raises(Exception, match="bytes|reconstruct|seam"):
        _validate(codex_copy)


def test_missing_canonical_trailing_newline_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    path = codex_copy / node["file"]
    path.write_bytes(path.read_bytes().rstrip(b"\n"))
    node["sha256"] = _sha(path)
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="trailing newline|bytes|reconstruct"):
        _validate(codex_copy)


def test_extra_trailing_newline_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    path = codex_copy / node["file"]
    path.write_bytes(path.read_bytes() + b"\n")
    node["sha256"] = _sha(path)
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="trailing newline|bytes|reconstruct"):
        _validate(codex_copy)


def test_materialized_node_byte_drift_is_rejected(codex_copy: Path):
    _, node = _node(codex_copy, "060", "ch060-sn01")
    path = codex_copy / node["file"]
    path.write_bytes(path.read_bytes().replace(b"Tran", b"TRan", 1))
    with pytest.raises(Exception, match="node.*hash|hash.*node|bytes"):
        _validate(codex_copy)


def test_node_hash_drift_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    node["sha256"] = "0" * 64
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="node.*hash|hash.*node"):
        _validate(codex_copy)


def test_word_count_drift_is_rejected(codex_copy: Path):
    data, node = _node(codex_copy, "060", "ch060-sn01")
    node["word_count"] += 1
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="word count|word_count"):
        _validate(codex_copy)


def test_missing_chapter_entry_is_rejected(codex_copy: Path):
    book = _book(codex_copy)
    book["chapters"] = [x for x in book["chapters"] if x["chapter_id"] != "ch063"]
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="seven|chapter|ch063"):
        _validate(codex_copy)


def test_incorrect_chapter_order_is_rejected(codex_copy: Path):
    book = _book(codex_copy)
    book["chapters"][0], book["chapters"][1] = book["chapters"][1], book["chapters"][0]
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="chapter order"):
        _validate(codex_copy)


def test_bs_outside_parent_sn_subtree_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["overlays"][0]["source_spans"] = [{"start_line": 13, "end_line": 20}]
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="overlay.*contain|parent.*subtree"):
        _validate(codex_copy)


def test_bs_cannot_participate_in_partition_ownership(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["coverage"]["bs_participates_in_partition_ownership"] = True
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="bs.*partition|coverage"):
        _validate(codex_copy)


def test_missing_bs_materialization_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    (codex_copy / data["overlays"][0]["file"]).unlink()
    with pytest.raises(Exception, match="overlay.*file|missing"):
        _validate(codex_copy)


def test_bs_hash_drift_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["overlays"][0]["sha256"] = "0" * 64
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="overlay.*hash|hash.*overlay"):
        _validate(codex_copy)


def test_playtime_derivative_cannot_overwrite_canonical_content(codex_copy: Path):
    book = _book(codex_copy)
    canonical = _node(codex_copy, "060", "ch060-sn01")[1]
    book["playtime_derivatives"][0]["file"] = canonical["file"]
    book["playtime_derivatives"][0]["sha256"] = canonical["sha256"]
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="playtime_derivatives.*file|derivative.*canonical|overwrite"):
        _validate(codex_copy)


def test_derivative_missing_canonical_provenance_is_rejected(codex_copy: Path):
    book = _book(codex_copy)
    del book["playtime_derivatives"][0]["canonical_node_sha256"]
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="derivative|canonical_node_sha256|schema"):
        _validate(codex_copy)


def test_duplicate_json_keys_are_rejected(codex_copy: Path):
    path = _chapter_path(codex_copy, "060")
    text = path.read_text().replace('"chapter_id": "ch060",', '"chapter_id": "ch060",\n  "chapter_id": "ch060",', 1)
    path.write_text(text)
    book = _book(codex_copy)
    next(x for x in book["chapters"] if x["chapter_id"] == "ch060")["manifest_sha256"] = _sha(path)
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="duplicate key"):
        _validate(codex_copy)


def test_nonfinite_json_constant_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["title"] = float("nan")
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="invalid JSON constant"):
        _validate(codex_copy)


def test_chapter_title_type_is_strict(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["title"] = 60
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="chapter title must be a string"):
        _validate(codex_copy)


def test_node_and_overlay_titles_are_strict(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["nodes"][0]["title"] = None
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="node title must be a string"):
        _validate(codex_copy)

    data = _chapter(codex_copy, "060")
    data["nodes"][0]["title"] = "restored valid title"
    data["overlays"][0]["title"] = []
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="overlay title must be a string"):
        _validate(codex_copy)


def test_blank_line_partition_overlap_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["nodes"][0]["source_spans"][0]["end_line"] = 114
    data["nodes"][1]["source_spans"][0]["start_line"] = 114
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="partition overlap.*114"):
        _validate(codex_copy)


def test_chapter_node_and_nested_records_are_closed_world(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["undeclared"] = True
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="unknown fields.*undeclared"):
        _validate(codex_copy)

    data = _chapter(codex_copy, "060")
    data.pop("undeclared", None)
    data["nodes"][0]["undeclared"] = True
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="unknown fields.*undeclared"):
        _validate(codex_copy)

    data = _chapter(codex_copy, "060")
    data["nodes"][0].pop("undeclared", None)
    data["excluded_as_chapter_metadata"][0]["undeclared"] = True
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="metadata.*unknown fields.*undeclared"):
        _validate(codex_copy)


def test_duplicate_or_unbound_playtime_derivative_is_rejected(codex_copy: Path):
    book = _book(codex_copy)
    book["playtime_derivatives"].append(dict(book["playtime_derivatives"][0]))
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="playtime_derivatives|duplicate|exactly one"):
        _validate(codex_copy)

    book = _book(codex_copy)
    book["playtime_derivatives"] = [book["playtime_derivatives"][0]]
    book["playtime_derivatives"][0]["id"] = "unbound-derivative"
    _dump(codex_copy / "manifests/book_11.yaml", book)
    with pytest.raises(Exception, match="playtime_derivatives.*id|derivative identity"):
        _validate(codex_copy)


def test_boolean_overlay_order_is_rejected(codex_copy: Path):
    data = _chapter(codex_copy, "060")
    data["overlays"][0]["order"] = True
    _sync_chapter(codex_copy, "060", data)
    with pytest.raises(Exception, match="overlay order"):
        _validate(codex_copy)


def test_validator_does_not_mutate_sources_or_fixtures(codex_copy: Path):
    before = _all_hashes(codex_copy)
    _validate(codex_copy)
    after = _all_hashes(codex_copy)
    assert after == before
