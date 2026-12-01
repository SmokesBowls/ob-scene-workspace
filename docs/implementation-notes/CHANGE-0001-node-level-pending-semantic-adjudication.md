# Change 1 — Node-Level Pending Semantic Adjudication

Status: Proposed implementation note  
Date: 2026-07-29  
Scope: Semantic admission and derivative gating after strict mechanical validation  
Implementation status: Not implemented

## Purpose

Prevent a semantic disagreement affecting one narrative node from automatically blocking admission of every otherwise mechanically valid and semantically undisputed node in the same chapter or book fixture.

Mechanical validation remains strict and unchanged. Semantic disagreement is represented explicitly at the affected node instead of being collapsed into an undifferentiated chapter-wide `BLOCKED` result.

## Authority boundary

This change does not give the mechanical validator authority to invent semantic rulings.

The validator may:

- complete strict mechanical validation;
- validate a supplied semantic-admission record;
- verify that semantic states refer to mechanically valid nodes and complete adjudication records;
- derive chapter status and admitted projections deterministically;
- gate derivatives by explicit node dependencies.

The validator must not:

- infer a node's semantic state from prose;
- resolve a pending adjudication;
- silently reinterpret, delete, rewrite, or normalize a pending node;
- weaken structural validation because a node is semantically pending;
- treat a partial projection as a complete chapter partition.

Semantic state must come from an independently governed semantic review or adjudication record.

## Current problem

The current admission process effectively behaves as:

```text
mechanical validation passes
        ↓
semantic review finds one disputed boundary
        ↓
entire chapter admission is blocked
```

A local disagreement—for example, whether a Chapter 064 transition is a new scene or a nested spatial transition—can prevent downstream use of all undisputed nodes in that chapter.

## Required change

Add node-level semantic admission states to the validation receipt.

Each mechanically valid node must receive exactly one state:

```text
admitted
pending_adjudication
rejected
```

Definitions:

- `admitted`: the node has an accepted semantic interpretation for the receipt version.
- `pending_adjudication`: the node is mechanically valid, but a named semantic question affecting its interpretation remains unresolved.
- `rejected`: a completed semantic ruling rejects the node as currently defined. Rejection does not authorize deletion or mutation of historical bytes.

A mechanically invalid node cannot receive any of these usable semantic states. Structural invalidity fails before semantic admission is evaluated.

## Derived chapter states

The chapter state must be derived from the validated node states:

```text
admitted
partial
blocked
```

- `admitted`: every required node is admitted.
- `partial`: at least one node is admitted, at least one node is pending adjudication, and an independently usable admitted projection can be emitted without relying on unresolved root structure.
- `blocked`: no usable admitted projection can be emitted, a required root structural decision remains unresolved, or every otherwise usable node is pending/rejected.

A chapter containing a rejected node is not automatically `partial`; the validator must prove that the admitted subset remains independently usable for the declared consumer. No default is permitted.

## Receipt contract

Illustrative receipt shape:

```json
{
  "contract": "book-11-scene-structure-receipt.v2",
  "chapter_id": "ch064",
  "source": {
    "path": "book-11/ch064.md",
    "sha256": "sha256:SOURCE_HASH"
  },
  "mechanical_validation": {
    "status": "pass",
    "schema_valid": true,
    "byte_reconstruction": "exact",
    "partition_coverage": "complete",
    "partition_overlap": false,
    "terminal_newline_valid": true
  },
  "semantic_admission": {
    "status": "partial",
    "nodes": [
      {
        "node_id": "ch064-sn01",
        "node_type": "sn",
        "state": "admitted"
      },
      {
        "node_id": "ch064-sn02",
        "node_type": "sn",
        "state": "admitted"
      },
      {
        "node_id": "ch064-snr03",
        "node_type": "snr",
        "state": "pending_adjudication",
        "adjudication_id": "ch064-adj-001"
      },
      {
        "node_id": "ch064-sn04",
        "node_type": "sn",
        "state": "admitted"
      }
    ],
    "admitted_node_ids": [
      "ch064-sn01",
      "ch064-sn02",
      "ch064-sn04"
    ],
    "pending_node_ids": [
      "ch064-snr03"
    ],
    "rejected_node_ids": []
  },
  "adjudications": [
    {
      "adjudication_id": "ch064-adj-001",
      "state": "pending",
      "subject": "scene_boundary",
      "affected_node_ids": [
        "ch064-snr03"
      ],
      "source_zone": {
        "start_line": 207,
        "end_line": 214,
        "start_byte": 18420,
        "end_byte": 19031
      },
      "question": "Does the Northern Eye Gateway passage begin a new scene or remain a nested spatial transition?",
      "candidate_rulings": [
        {
          "value": "new_scene"
        },
        {
          "value": "nested_spatial_transition"
        }
      ],
      "blocks_derivatives": [
        "complete_scene_order",
        "runtime_scene_package",
        "spatial_transition_graph"
      ],
      "does_not_block_derivatives": [
        "source_reconstruction",
        "dialogue_index",
        "character_mention_index",
        "admitted_node_export"
      ]
    }
  ]
}
```

### Provisional vocabulary warning

The example preserves the proposed `snr` spelling so the source proposal remains traceable. Change 1 does **not** authorize `snr` as a canonical node type or alter the existing `sn`/`ns`/`nar` partition. The meaning and admissibility of `snr` belong to the separately deferred change and must be examined before formalization.

Until then, an implementation of Change 1 must apply node-level state to existing admitted node types without adding `snr` to a schema or validator.

## Adjudication record requirements

A `pending_adjudication` node must reference exactly one or more declared adjudication records that explain the pending state.

Each pending adjudication must preserve:

- a stable adjudication ID;
- state (`pending` or `resolved`);
- subject;
- affected node IDs;
- exact source zone with line and byte coordinates;
- the semantic question;
- closed candidate rulings;
- derivatives explicitly blocked;
- derivatives explicitly not blocked.

The source zone is evidence scope, not a replacement partition node. It must not take source ownership.

## Admitted projection

When chapter status is `partial`, the validator may emit an admitted projection containing only nodes whose semantic state is `admitted`.

```json
{
  "contract": "book-11-admitted-projection.v1",
  "chapter_id": "ch064",
  "source_receipt": "sha256:RECEIPT_HASH",
  "projection_status": "partial",
  "included_node_ids": [
    "ch064-sn01",
    "ch064-sn02",
    "ch064-sn04"
  ],
  "excluded_node_ids": [
    {
      "node_id": "ch064-snr03",
      "reason": "pending_adjudication",
      "adjudication_id": "ch064-adj-001"
    }
  ]
}
```

Excluding a pending node from a projection:

- does not delete the node;
- does not modify its source spans or materialized bytes;
- does not resolve or imply resolution of its interpretation;
- does not make the projection a complete source partition;
- must be recorded explicitly in the projection.

## Downstream consumption rule

A downstream system may consume admitted nodes without waiting for unrelated pending adjudications.

A downstream system must not consume a pending or rejected node as though it were admitted.

Before consuming a partial projection, the consumer must declare:

- consumer identity;
- exact required node IDs;
- exact required derivative IDs or derivative classes;
- whether its dependency set intersects pending or rejected nodes;
- resulting admission decision.

Allowed request:

```json
{
  "consumer": "character-index",
  "required_node_ids": [
    "ch064-sn01",
    "ch064-sn02"
  ],
  "pending_dependency_check": {
    "status": "clear",
    "intersects_pending_nodes": false
  },
  "admission": "allowed"
}
```

Blocked request:

```json
{
  "consumer": "runtime-scene-compiler",
  "required_node_ids": [
    "ch064-sn01",
    "ch064-sn02",
    "ch064-snr03",
    "ch064-sn04"
  ],
  "pending_dependency_check": {
    "status": "blocked",
    "intersects_pending_nodes": true,
    "blocking_adjudication_ids": [
      "ch064-adj-001"
    ]
  },
  "admission": "blocked"
}
```

## Derivative dependency rule

A derivative is admissible only when every node required to produce that derivative is admitted.

Rules:

1. Dependency sets must be explicit and closed; absence of a dependency declaration fails closed.
2. A derivative whose dependency set intersects a pending node is blocked.
3. A derivative whose dependency set intersects a rejected node is blocked unless a new derivative contract explicitly defines a valid replacement dependency set.
4. A derivative listed under `does_not_block_derivatives` is not automatically allowed; its declared node dependencies must still replay clear.
5. Source-wide and order-sensitive derivatives remain blocked when an unresolved root structural decision could change their meaning, even if their immediate node list appears disjoint.

## Determinism and provenance

Partial admission must not conceal unresolved material.

Every admitted projection must identify:

- the exact source receipt;
- included node IDs;
- excluded node IDs;
- the reason for every exclusion;
- unresolved adjudication IDs governing excluded nodes;
- the projection contract/version;
- a deterministic normalized projection hash.

The source receipt must pin:

- source path and SHA-256;
- chapter manifest path and SHA-256;
- node materialization paths and SHA-256 values;
- semantic admission record and adjudication records;
- validator and schema identities.

## Adjudication resolution

When a semantic dispute is resolved, its adjudication record must carry the accepted ruling and an immutable resolution receipt:

```json
{
  "adjudication_id": "ch064-adj-001",
  "state": "resolved",
  "accepted_ruling": "nested_spatial_transition",
  "resolution_receipt": "sha256:ADJUDICATION_RECEIPT_HASH"
}
```

The affected node may transition from:

```text
pending_adjudication
```

to:

```text
admitted
```

only when the accepted ruling is consistent with the node’s current identity, type, source spans, and parent relationship. If the ruling changes any of those properties, the existing node remains historical evidence and a new mechanically validated node/manifest version must be issued.

After resolution:

- generate a new immutable chapter receipt;
- generate a new admitted projection;
- preserve prior receipts and projections as historical evidence;
- never rewrite a prior `pending_adjudication` receipt in place.

## Required validator behavior

The validator must:

1. Complete all mechanical checks before evaluating semantic admission.
2. Reject structurally invalid manifests regardless of semantic state.
3. Permit `pending_adjudication` only for mechanically valid nodes.
4. Validate semantic-state and adjudication-record consistency without inventing semantic rulings.
5. Calculate chapter state deterministically from node states and root-dependency rules.
6. Emit an admitted projection only when at least one independently usable node is admitted.
7. Block every derivative whose declared dependency set intersects a pending or rejected node.
8. Preserve each pending node, its source span, and its candidate rulings in the receipt.
9. Require a new receipt and projection after adjudication resolution.
10. Preserve historical receipts as immutable evidence.

## Failure conditions

Validation must fail closed when:

- mechanical validation does not pass;
- a semantic-state node ID is absent from the mechanically validated node set;
- a mechanically validated node has no semantic state;
- summary ID lists disagree with per-node states;
- a pending node lacks a valid adjudication reference;
- an adjudication references an unknown node or invalid source zone;
- candidate rulings are empty, duplicated, or open-ended;
- a derivative omits its dependency set;
- a projection includes a pending or rejected node;
- a projection omits an exclusion reason or adjudication ID;
- chapter status does not match the derived node/root state;
- a prior receipt is mutated instead of superseded.

## Non-goals

This change does not:

- change mechanical scene-boundary validation;
- resolve any current Book 11 semantic disagreement;
- introduce `snr` or another node type;
- define the separate `bs` anchor change;
- begin scene-ingredient extraction;
- authorize runtime scene packages from partial chapters;
- permit downstream consumers to infer undeclared dependencies;
- make a partial projection canonical complete-scene order.

## Result

A local semantic disagreement no longer produces an undifferentiated chapter-wide failure.

Instead, the receipt states precisely:

- what is mechanically valid;
- what is semantically admitted;
- what remains pending;
- which nodes are excluded from a projection and why;
- which downstream products may proceed;
- which downstream products remain blocked.

The core invariant is:

```text
mechanically valid does not imply semantically admitted
pending does not imply rejected
partial does not imply complete
admitted-node consumption is allowed only through explicit dependency-clear projection
```
