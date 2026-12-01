# Book 11 Scene Structure v1

Status: implementation contract
Ticket: `BOOK_11_SCENE_STRUCTURE_VALIDATED`
Scope: Book 11 Chapters 060–066 only
Authority: source-structure admission only

## Goal

Admit the complete Book 11 scene tree as a deterministic, provenance-preserving input to later scene-ingredient extraction. This contract does not perform extraction, classify scene ingredients, compile `.osp`, invoke AP, or call Godot.

## Partition and overlay model

The exclusive prose partition is `sn | ns | nar`. Declared chapter metadata is partition-external. Every nonblank source line outside validated metadata ranges belongs to exactly one partition node.

`bs` is a gameplay overlay associated with the nearest enclosing `sn`. It may overlap source lines owned by that `sn` or descendant `ns` nodes. It never participates in exclusive partition ownership.

Hierarchy:

```text
ch -> sn -> ns -> ns ...
ch -> nar
bs -> nearest enclosing sn (overlay association)
```

## Frozen byte policies

- Decode source as UTF-8.
- `source_total_lines = len(decoded_source_text.splitlines())`.
- Source spans are inclusive, one-indexed line ranges.
- Reconstruct each ordered span using `"\n".join(source.splitlines()[start-1:end])`.
- Join multiple reconstructed spans with exactly `b"\n\n"`: two newline bytes, meaning one empty line between adjacent nonempty span bodies.
- Strip leading and trailing whitespace from the assembled whole only.
- Append exactly one final `b"\n"`.
- Canonical `sn`, `ns`, `nar`, and `bs` materializations follow the same byte policy.
- Serialization for manifests and receipts is UTF-8 JSON, two-space indentation, sorted keys, and exactly one final newline.

## Metadata policy

Declared metadata is partition-external. Each metadata range must be bounded, ordered, non-overlapping with other metadata ranges, carry a nonempty reason, and remain disjoint from all partition and overlay spans. Metadata does not disappear: the chapter source hash binds its exact bytes.

## Coverage policy

Every chapter manifest declares:

```json
{
  "unit": "non_blank_source_lines_outside_declared_metadata",
  "require_exactly_once": true,
  "allow_unassigned_blank_lines": true,
  "allow_overlaps": false,
  "allow_non_blank_gaps": false,
  "bs_participates_in_partition_ownership": false
}
```

## Identity and ordering

- Chapters are exactly `ch060` through `ch066`, in numeric order.
- Partition IDs are chapter-qualified and unique.
- Root `sn` and `nar` nodes have `parent_id: null`.
- `ns` nodes name an existing `sn` or `ns` parent in the same chapter.
- Recursive `ns` identity extends the parent identity (`<parent>-nsNN`).
- A `bs` identity is `<parent-sn-id>-bsNN` and names that `sn` in `parent_sn_id`.
- Sibling order values are positive and unique within `(parent_id, type)`.
- Source spans are strictly increasing and non-overlapping within a record.

## Book admission chain

```text
manifests/codex.yaml
-> manifests/book_11.yaml
-> seven chapter manifests
-> seven pinned chapter sources
-> partition nodes
-> bs overlays
-> playtime derivative fixture
```

The book manifest pins each chapter source and chapter-manifest SHA-256. The validator rejects any unpinned, missing, reordered, or additional chapter.

## Playtime derivative

A playtime derivative has its own identity, path, SHA-256, transformation policy, and canonical parent node identity/hash. It is never a partition node and never replaces or mutates its canonical parent. V1 proves separation with `remove_reader_facing_subchapter_markers.v1` over `ch060-sn01`.

## Validator boundary

`gates/validate_book_11_scene_structure_v1.py` is read-only. It parses JSON/YAML with duplicate-key rejection, validates the mechanical admission chain and all byte/hash/coverage/hierarchy/overlay/derivative rules, and performs no repairs. Mechanical success yields only `PENDING_INDEPENDENT_SEMANTIC_REVIEW`; it cannot grant `BOOK_11_SCENE_STRUCTURE_VALIDATED`. Final admission additionally requires an independent semantic PASS. Neither result accepts extracted meaning or canon.

Replay:

```bash
PYTHONDONTWRITEBYTECODE=1 python -I -B gates/validate_book_11_scene_structure_v1.py \
  --workspace /mnt/data-drive/ob-scene-workspace \
  --codex-root /mnt/data-drive/codex/ob-codex
```

## Hard stop

After a reproducible PASS receipt and independent semantic PASS, grant only `BOOK_11_SCENE_STRUCTURE_VALIDATED`. Do not begin scene-ingredient extraction in this ticket.
