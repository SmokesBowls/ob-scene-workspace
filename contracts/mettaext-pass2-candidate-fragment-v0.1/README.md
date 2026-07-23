# Mettaext Pass 2 candidate fragment v0.1

Status: contract design; implementation and wiring not authorized by this document
Repository owner: `/mnt/data-drive/ob-scene-workspace`
Candidate contract: `mettaext.pass2_candidate_fragment.v0.1`
Trust-lock contract: `mettaext.pass2_trusted_upstream.v0.1`
Authority: `semantic_candidate`
Promotion state: `proposal_only`

## Purpose

Pass 2 begins a new semantic-proposal authority layer above sealed Ticket 1 evidence.

```text
trusted Pass 2 lock
    -> validated Ticket 1 receipt
    -> exact Ticket 1 fixture and witness IDs
    -> evidence-backed semantic candidates
    -> independent candidate gate
```

The governing invariant is:

```text
Pass 2 may propose what witnessed occurrences could mean.
It may not decide that those proposals are true, present,
runtime-admitted, executable, renderable, or canon.
```

## Sealed upstream

Ticket 1 is closed and is not part of the Pass 2 mutation surface. Pass 2 must not alter Ticket 1 doctrine, schema, producer, validator, toxic tests, source bytes, fixture bytes, witness IDs, spans, ordering, or receipt.

The trusted anchor is:

`config/pass2/trusted_ticket1_upstream.lock.json`

The only permitted upstream receipt location is:

`evidence/mettaext-scene-source-witness-v0.1/ticket-1.validation-receipt.v0.1.json`

That path is resolved from the Pass 2 repository root established from trusted code location. It must never be supplied through the current working directory, an environment variable, a command-line option, receipt content, or candidate content.

The lock is version-controlled configuration. Any byte change is a trust-anchor rotation requiring code review, a new upstream validation proof, new toxic proofs, and a new Pass 2 receipt. The evidence receipt cannot authorize itself.

The adjacent JSON Schema is a review aid, not a second trust anchor. Future trusted validator code must independently enforce the exact lock key set, the fixed contract/version/ticket values, lowercase 64-hex digest forms, and the prohibition of extra keys. It must recursively reject every `$ref` and `$dynamicRef` before invoking a schema library. A schema edit cannot weaken those code-owned checks or authorize a lock rotation.

## Lock acceptance order

A future validator must fail closed in this exact order:

```text
resolve repository root from validator code location
-> read the fixed lock path once
-> strict UTF-8 JSON parse
-> reject duplicate keys and non-finite values
-> enforce the code-owned exact lock key set, fixed identities, and digest forms
-> optionally validate the advisory closed schema without weakening code-owned checks
-> load evidence/mettaext-scene-source-witness-v0.1/ticket-1.validation-receipt.v0.1.json
-> hash the exact receipt bytes before parsing
-> compare receipt-file SHA-256 with the lock
-> strict-parse those same receipt bytes
-> compute receipt content hash with receipt_hash omitted
-> compare computed and embedded hashes with the lock
-> require PASS, zero security concerns, zero logic errors, and 64 toxic tests
-> verify every artifact digest pinned by the receipt
-> load and hash the exact witness fixture
-> cache the immutable witness-ID index
-> only then validate candidate citations
```

No partial ready state is permitted. A missing lock, receipt, artifact, fixture, or witness ID leaves Pass 2 unavailable. Every repository-relative artifact path pinned by the receipt is resolved only against the same trusted repository root derived from validator code location; absolute paths, traversal outside that root, symlink escape, cwd resolution, and runtime path substitution are rejected.

## Dual-output preservation

The existing EngAIn legacy lane remains byte- and behavior-preserved while the candidate lane is developed independently:

```text
Pass 2 input
├── existing legacy .metta output — unchanged
└── new JSON candidate fragment — additive and non-authoritative
```

The current legacy route calls `filter_entities()` and consults `world_rules.json`. That behavior remains untouched. The new candidate route must not use `world_rules.json` to determine whether evidence exists and must preserve unknown candidates.

No Pass 2 candidate output may be consumed by Pass 3 until a separately authorized integration ticket passes. Contract design does not authorize editing `pass2_enhanced.py`, `pass2_entity_filter.py`, `pass2_event_builder.py`, `pipeline_runner.py`, or Passes 3–5.

## v0.1 candidate scope

The first candidate contract is intentionally narrow: entity-reference proposals over exact Ticket 1 surface witnesses. It does not attempt the legacy lane's speaker, emotion, action, thought, relationship, event, or runtime-ready output classes.

Each candidate groups one or more fixture witnesses with the same exact `surface`. Every cited witness ID must exist in the pinned fixture, occur only once in the candidate fragment, and reconstruct that exact surface. `occurrence_count` must equal the number of cited IDs.

Every candidate fragment `upstream` value must equal trusted material already validated in this startup: `receipt_contract`, `receipt_hash`, and `receipt_file_sha256` must equal the lock and receipt; `witness_contract`, `witness_fixture_sha256`, and `source_sha256` must equal the pinned receipt artifacts and parsed fixture. Schema hash patterns are not sufficient. A mismatch is a hard rejection.

Allowed proposed kinds are:

- `person`;
- `place`;
- `organization`;
- `collective`;
- `title_or_role`;
- `object_or_artifact`;
- `unknown_entity_like`.

`unknown_entity_like` is the fail-closed holding classification. Unknown does not mean rejected, accepted, present, spawnable, or canon.

## Confidence

Confidence is an integer from 0 through 10000 basis points. Floating-point confidence is forbidden.

Confidence means only:

```text
producer confidence in this semantic proposal
```

It does not mean probability of truth, acceptance score, ontology membership, presence, runtime admission, renderability, or canon likelihood. No confidence threshold may promote, delete, or runtime-admit a candidate.

## Candidate identity and ordering

A candidate ID is:

```text
candidate.entity_reference.<all 64 hex characters of SHA-256>
```

The digest input is the complete candidate object with `candidate_id` omitted, encoded by this exact algorithm:

```text
JSON object keys: Unicode code-point ascending order (`sort_keys=True`)
JSON separators: comma and colon with no added spaces (`separators=(",", ":")`)
Unicode: preserve parsed code points; do not ASCII-escape (`ensure_ascii=False`)
numbers: integers only; reject NaN and infinities (`allow_nan=False`)
bytes: UTF-8, with no BOM and no trailing newline
```

Before hashing, `rationale_codes` must be unique and lexicographically ascending, and `witness_ids` must be unique and in fixture source order. The validator recomputes the full digest from parsed fields and requires exact ID equality. Candidate IDs must be unique across the fragment. If two non-identical candidate bodies ever produce the same digest, the entire fragment is rejected as a collision. Therefore changing kind, confidence, rationale, surface, occurrence count, or witness citations creates a different candidate identity or a fail-closed collision.

Within each candidate, witness IDs remain in fixture source order. Candidate arrays are ordered by the first cited witness's byte start, with candidate ID as the tie-breaker.

## Rationale boundary

v0.1 uses closed rationale codes rather than free prose. A rationale code explains the deterministic proposal route; it is not additional source evidence. Candidate builders must not insert quotations, paraphrases, uncited context, chain-of-thought, model reasoning, or hidden prompts into the fragment.

If a future model participates, provider/model/prompt provenance belongs in a separately versioned producer-evidence extension. It does not belong in v0.1 candidates and cannot promote them.

## Forbidden authority

Candidate fragments must reject, at any nesting depth, keys or meanings that claim:

- acceptance or rejection;
- entity identity resolution;
- presence or absence;
- truth or canon;
- runtime admission or spawning;
- execution or dispatch;
- renderability or rendering readiness;
- OSP or package emission;
- world-rules membership;
- mutation instructions;
- Pass 3–5 readiness.

Schema success is structural conformance only. It is not candidate acceptance and cannot promote a proposal.

## Named mutation scope

Authorized contract-design files:

- `config/pass2/trusted_ticket1_upstream.lock.json`;
- `contracts/mettaext-pass2-candidate-fragment-v0.1/README.md`;
- `contracts/mettaext-pass2-candidate-fragment-v0.1/mettaext.pass2_trusted_upstream.v0.1.schema.json`;
- `contracts/mettaext-pass2-candidate-fragment-v0.1/mettaext.pass2_candidate_fragment.v0.1.schema.json`.

Everything else is protected during contract design, including all Ticket 1 files and all EngAIn files.

## Implementation gates required later

A separately authorized implementation ticket must begin with RED toxic tests for:

- missing, malformed, substituted, or runtime-overridden lock;
- cwd, environment, CLI, and receipt attempts to redirect the lock;
- receipt raw-file mismatch and coordinated receipt-hash substitution;
- duplicate JSON keys, non-finite values, pathological depth, and bool-as-int;
- altered upstream artifact or fixture bytes;
- unknown, duplicated, cross-surface, reordered, or fabricated witness IDs;
- occurrence-count and candidate-count mismatch;
- invalid candidate ID or reordered candidates;
- duplicate candidate IDs or any full-digest collision;
- non-canonical rationale-code order or candidate canonicalization;
- candidate upstream values that differ from the trusted lock, receipt, fixture, or source;
- confidence outside integer basis-point bounds;
- forbidden authority claims at every nesting depth;
- candidate deletion because `world_rules.json` lacks the surface;
- any mutation of the legacy `.metta` output;
- any Pass 3–5, runtime, Godot, render, canon, or OSP activity.

The candidate builder and validator must be independent implementations. The validator must hash and parse each artifact from the same immutable byte buffer.

## Explicit exclusions

This design does not implement a builder, validator, model call, legacy adapter, Pass 3 consumer, runtime bridge, renderer, or package writer. It does not modify EngAIn or reopen Ticket 1.
