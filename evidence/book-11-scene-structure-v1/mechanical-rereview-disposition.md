# Adversarial Mechanical Rereview Disposition

Review workstream: `deleg_65d00924`
Review completed against the earlier 29-test implementation. The findings below were replayed against the current implementation rather than accepted as timeless state.

## Disposition

### TOCTOU byte-binding gap — RESOLVED

The validator captures each Book manifest, chapter manifest, source, node, overlay, and derivative as one byte snapshot. Parsing, hashing, reconstruction comparison, and derivative validation use that captured byte value. Toxic coverage verifies snapshot behavior and read-only replay.

### No reproducible validation receipt — RESOLVED FOR A BLOCKED RECEIPT

A normalized, schema-conforming receipt exists at `book_11.scene-structure.validation-receipt.v1.json`. It pins the validator, schemas, policies, Book manifest, seven sources, seven chapter manifests, canonical nodes, overlays, derivative, migration evidence, and independent review records. Its normalized hash is independently replayed. The receipt deliberately records `admission: BLOCKED`; the validator itself reports only `PENDING_INDEPENDENT_SEMANTIC_REVIEW` and cannot grant the ticket.

### Blank-line partition ownership overlap accepted — RESOLVED

Partition overlaps are now rejected on every source line, including blank lines. Unassigned blank lines remain permitted. Toxic proof: `test_blank_line_partition_overlap_is_rejected`.

### Chapter manifests not closed-world; non-finite JSON accepted — RESOLVED

Strict JSON rejects duplicate keys and `NaN`/infinity constants. Chapter roots, node records, overlay records, source spans, metadata records, editorial-note records, routing records, and coverage declarations are closed to unknown fields or exact accepted shapes. Required values receive explicit type checks. Toxic proofs include `test_nonfinite_json_constant_is_rejected`, `test_chapter_node_and_nested_records_are_closed_world`, and title/type mutation tests.

### Derivative identity and uniqueness not enforced — RESOLVED

The Book schema and validator require exactly one derivative with the frozen ID, canonical-node ID, file path, transformation policy, canonical hash, artifact hash, and byte transformation. Duplicate and unbound records fail closed. Toxic proof: `test_duplicate_or_unbound_playtime_derivative_is_rejected`.

### Boolean overlay order accepted as integer — RESOLVED

Overlay order explicitly requires a positive integer and excludes Boolean values before stable-ID formatting. Toxic proof: `test_boolean_overlay_order_is_rejected`.

### Migration evidence not consumed by the mechanical scene-tree validator — ACCEPTED SEPARATION, RECEIPT-PINNED

The scene-tree validator remains read-only and validates live operational inputs. It does not treat migration history as scene-tree authority. The final validation receipt pins both `pre-migration-hashes.json` and `migration-receipt.json`; receipt replay fails if either drifts. This preserves historical proof without allowing the validator to repair or reinterpret its own inputs.

## Current mechanical result

- Dedicated toxic suite: 40 passed.
- Direct validator replay: PASS.
- Counts: seven chapters, 23 partition nodes, three overlays, one derivative.
- Validator admission eligibility: `PENDING_INDEPENDENT_SEMANTIC_REVIEW`.
- Operational admission remains blocked by six adjudicated chapter-level semantic blocker groups and the non-green full workspace suite. The controlling adjudication is recorded in `semantic-review-disagreement-register.md`; it incorporates both independent reviews without altering live semantic fixtures.
