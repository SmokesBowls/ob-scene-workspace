# Ob-Scene Progress and Architecture Lock

Updated: 2026-07-24T11:20:00-07:00
Status: active production/discovery; universal knowledge architecture locked
Workspace root: `/mnt/data-drive/ob-scene-workspace`
Current branch: `main`
Current HEAD: `aa7061e1897cfa341f1339b2b3ec3eba2eb48f39`

## 1. Where we are

The universal Codex knowledge-formation ladder is now bounded end to end:

```text
T1  Exact source witnesses
T2  Recurring-surface proposals
T3  Contextual frame-occurrence proposals
T4  Grounding and relationship proposals
T5  Project-local frame-definition acceptance
T6  Scope-bound Codex assertion acceptance
```

Universal ticket numbering stops at Ticket 6. Downstream work is consumer- or operation-specific.

Current implementation position:

```text
Ticket 1: CLOSED
Ticket 2: CLOSED
Ticket 3: CONTRACT DESIGN CLOSED (DESIGN PASS, independently reviewed); CODE NOT YET CREATED; OPERATIONAL ADMISSION STILL BLOCKED ON T3-U01
Ticket 4: ARCHITECTURE BOUNDED; CONTRACT AND CODE NOT YET CREATED
Ticket 5: ARCHITECTURE BOUNDED; CONTRACT AND CODE NOT YET CREATED
Ticket 6: ARCHITECTURE BOUNDED; CONTRACT AND CODE NOT YET CREATED

Physical projection: existing narrow donor/OSP proof material; not a universal Codex compiler
Godot adapter: existing separate proof material; not part of Ticket 1–6 authority
AP effect path: architecture separated; no new wiring authorized here
Repository assembly: DEFERRED
```

## 2. Closed upstream work

### Ticket 1 — Exact source witnesses

Ticket 1 established a deterministic evidence boundary over exact source occurrences. It does not classify entities, accept claims, authorize runtime, or write canon.

Validated witness count:

```text
80
```

### Ticket 2 — Recurring-surface proposals

Ticket 2 grouped the 80 validated witnesses by exact surface text into 28 deterministic candidate groups.

Every candidate remains:

```text
proposed_kind = unknown_entity_like
confidence_basis_points = 0
promotion_state = proposal_only
```

Ticket 2 is closed at:

```text
aa7061e1897cfa341f1339b2b3ec3eba2eb48f39
implement deterministic Pass 2 candidate fragment
```

Sealed identities recorded by the Ticket 2 handoff:

```text
Ticket 2 receipt content hash:
225bfe2bca505fdd09ce131568600e4497ced325b60f5be127cda08cd67c1ba2

Candidate fixture/operational SHA-256:
54a6857df31418a21d078e0e40e7b073a77f0d1e9ea5d3e7d592fde38953bea3

Ticket 2 implementation commit:
aa7061e1897cfa341f1339b2b3ec3eba2eb48f39

Ticket 2 pre-implementation baseline:
3bb9b85be7949b299ff12ab67fffe246363a1581
```

Ticket 2 remains byte-identical and read-only unless an independently verified corruption case explicitly reopens it.

## 3. Current live verification snapshot

Verification performed from the workspace on 2026-07-24:

```text
Current HEAD:
aa7061e1897cfa341f1339b2b3ec3eba2eb48f39

Fixture SHA-256:
54a6857df31418a21d078e0e40e7b073a77f0d1e9ea5d3e7d592fde38953bea3

Operational candidate SHA-256:
54a6857df31418a21d078e0e40e7b073a77f0d1e9ea5d3e7d592fde38953bea3

On-disk Ticket 2 receipt file SHA-256:
d96d17e9c8bee5a30b5138459d72ccedbdf5595e65ba9d1f8d55616864a5ab78
```

The fixture and operational candidate remain byte-identical at the sealed hash.

Live test command:

```bash
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
python -I -B -m pytest -p no:cacheprovider \
  tests/pass2/test_pass2_candidate_fragment.py -q
```

Observed result:

```text
64 passed
1 failed
```

The single failure is the receipt-construction test. `build_validation_receipt()` invokes a closure proof that requires workspace HEAD to equal the pre-implementation baseline `3bb9b85...`; current HEAD is the sealed Ticket 2 commit `aa7061e...`. The validator therefore fails with:

```text
workspace baseline HEAD changed before Ticket 2 closure
```

This progress record does not change that code, regenerate the receipt, or claim the full post-closure suite currently replays cleanly. The on-disk closure receipt and sealed candidate bytes remain untouched. Any change to make receipt construction replayable after closure requires a separate maintenance ticket with RED tests and must not rewrite Ticket 2 evidence in place.

## 4. Ticket 3 — next bounded contract

Ticket 3 is now selected as:

```text
Contextual Frame-Occurrence Proposals
```

Its unit of work is one sealed Ticket 1 witness occurrence, not one Ticket 2 surface group:

```text
one admitted T1 witness
+ its sealed context window
→ exactly one evaluation envelope
→ zero or more individually preserved frame-occurrence proposals
  or a semantic abstention
```

With the current sealed corpus, Ticket 3 performs 80 independent witness evaluations. The 28 Ticket 2 surface groups remain useful for audit, coverage, indexing, and later comparison, but they are not Ticket 3's semantic unit.

Required back-references are attached after proposal production:

```text
t1_witness_id
t2_surface_id
t2_group_id
```

The producer must not receive Ticket 2 grouping metadata. The required separation is:

```text
orchestrator selects one admitted witness
  ↓
producer receives only:
  exact witness
  sealed context window
  ↓
producer emits captured raw proposal bytes or abstains
  ↓
deterministic builder attaches:
  T1 witness identity
  T2 surface/group back-references
  hashes
  source coordinates
  provenance
  ↓
independent deterministic validation and canonical serialization
```

This prevents all appearances of a recurring surface such as `Tran` from being forced into one interpretation. Cross-occurrence semantic comparison belongs to Ticket 4.

### Evaluation and proposal cardinality

```text
one admitted T1 witness
→ exactly one evaluation result

one evaluation result
→ zero or more individually preserved frame-occurrence proposals

one frame-occurrence proposal
→ exactly one anchor T1 witness

one T2 surface group
→ audit references to all independent evaluations for its witnesses
```

Structurally identical proposals from different witnesses remain separate occurrence records. Ticket 3 must never merge them. Ticket 4 may later propose that they participate in the same frame.

A valid evaluation envelope has exactly one semantic terminal result:

```text
result = proposed
  proposals = one or more independently evidenced child proposals

result = abstained
  proposals = []
  reason = an allowed semantic abstention reason such as insufficient_context
```

`input_rejected` and `proposal_rejected` are not semantic source outcomes:

```text
input_rejected:
  sealed input failed admission, hash replay, or structural validation

proposal_rejected:
  producer emitted bytes, but deterministic proposal validation rejected them
```

Those failures belong in build/validation receipts. They must not be encoded as though the source itself produced a meaningful `malformed` conclusion.

### Provenance binding

Normative evidence binding uses references and hashes rather than copied text alone:

```text
witness_id
witness_hash
context_window_id
context_hash
source coordinates
upstream artifact hash
```

An exact-text copy may be included for portability only when it is replay-verified against sealed Ticket 1 evidence. Copied text alone never establishes provenance.

### Determinism boundary

Ticket 3 must not assume that an AI proposal producer emits identical semantic generations on repeated calls, even when sampling is disabled.

The required deterministic boundary is:

```text
sealed input
+ captured raw proposal bytes
→ deterministic validation
→ deterministic IDs
→ canonical ordering
→ canonical artifact bytes
→ stable artifact hash
```

Producer repeatability may be measured as non-authoritative evidence. It becomes a proof obligation only if that producer is separately engineered and tested as deterministic.

### Proposal authority

Every valid child proposal remains:

```text
confidence_basis_points = 0
promotion_state = proposal_only
authority = none
```

The zero lock prohibits semantic confidence. It does not prohibit operational measurements such as proposal count, byte count, validation-error count, or producer runtime, provided those measurements cannot be interpreted as semantic certainty or promotion standing.

Ticket 3 may produce:

```text
80 per-witness evaluation envelopes
zero or more individually preserved child proposals per admitted witness
semantic abstentions
per-surface/group audit and coverage indexes derived after production
deterministic validation receipts and canonical artifact hashes
```

Ticket 3 must preserve:

```text
anchor witness != contextual support evidence
source-exact evidence != generated frame/relationship labels
structural similarity != semantic equivalence
shared surface text != accepted entity identity
T2 grouping metadata != semantic evidence
frame proposal != accepted frame definition
abstention != rejected input
abstention != rejected proposal
```

Ticket 3 must not:

```text
modify Tickets 1 or 2
expose T2 grouping metadata to the semantic proposal producer
merge proposals across witnesses
perform cross-occurrence semantic grouping
accept a frame definition
ground an entity identity
accept a Codex assertion
promote canon
emit a universal .osp
invoke AP
invoke Godot
perform runtime activity
```

The six formal Ticket 3 contract schemas listed in §4.1 are authorized design artifacts and are closed. No operational builder, validator, trust lock, fixture, candidate fragment, validation receipt, executable RED test, producer invocation, or runtime artifact is authorized by this progress document.

### 4.1 Ticket 3 contract-design closure

The Ticket 3 formal contract, RED acceptance plan, and independent-review checklist are drafted and closed at:

```text
contracts/mettaext-contextual-frame-occurrence-v0.1/README.md
contracts/mettaext-contextual-frame-occurrence-v0.1/RED-ACCEPTANCE-PLAN.md
contracts/mettaext-contextual-frame-occurrence-v0.1/INDEPENDENT-REVIEW-CHECKLIST.md
contracts/mettaext-contextual-frame-occurrence-v0.1/mettaext.t3_per_witness_input.v0.1.schema.json
contracts/mettaext-contextual-frame-occurrence-v0.1/mettaext.t3_captured_producer_output.v0.1.schema.json
contracts/mettaext-contextual-frame-occurrence-v0.1/mettaext.t3_frame_occurrence_proposal.v0.1.schema.json
contracts/mettaext-contextual-frame-occurrence-v0.1/mettaext.t3_evaluation_envelope.v0.1.schema.json
contracts/mettaext-contextual-frame-occurrence-v0.1/mettaext.t3_contextual_frame_occurrence_fragment.v0.1.schema.json
contracts/mettaext-contextual-frame-occurrence-v0.1/mettaext.t3_validation_receipt.v0.1.schema.json
```

Closure record:

```text
verdict: DESIGN PASS
self-review: 4 real gaps found and repaired (byte-capture field renamed
  request -> semantic_input_payload with an explicit semantic-payload-vs-
  complete-request distinction; capture_id's narrow identity scope made
  explicit; a JSON-Schema-inexpressible confidence_basis_points float/int
  gap documented with a validator obligation, RED toxic, and checklist
  item; a missing proposal_refs/proposal_hashes cross-check documented
  the same way)
independent review: completed by a separate fresh reviewer (no memory of
  the authoring session, read-only tools only); verdict PASS; 0 findings;
  0 unverified claims; mutation_observed: false; reviewer independently
  recomputed all nine file hashes and they matched the authoring session's
  values exactly
operational admission: still blocked; unaffected by this closure
```

This document's own SHA-256 is pinned inside five of those nine files as `architecture_checkpoint_sha256` / "Checkpoint SHA-256" (`README.md`, `RED-ACCEPTANCE-PLAN.md`, `INDEPENDENT-REVIEW-CHECKLIST.md`, the fragment schema, and the validation-receipt schema). Because of that, this entry does not list the nine files' resulting hashes: doing so would mean this document's content depends on the hash of files that themselves depend on the hash of this document, which cannot resolve to a fixed point — the same reason the contract's own ID scheme omits self-fields from ID preimages (`README.md` §11.1). Editing this document to record closure is therefore itself a mutation of those five files' bytes (a checkpoint-pointer re-pin, not a design change); their current hashes are computed by running `sha256sum` in `contracts/mettaext-contextual-frame-occurrence-v0.1/` against the checkpoint hash below.

### 4.2 Next proposed ticket: context-window authority

The sole acknowledged hard blocker to any Ticket 3 operational work is `T3-U01`, named in `README.md` §16 and staged as Gate 0 in `RED-ACCEPTANCE-PLAN.md` §6. Nothing else in Ticket 3 can move — no input admission, no producer invocation, no PASS receipt — until it is sealed. The proposed next contract:

```text
mettaext-context-window-authority-v0.1
```

Scope proposal (design-only, same discipline as Ticket 3's own closure — contract and RED plan before any code):

```text
a closed context-window contract
a deterministic, versioned context-selection policy
exact source bytes or an independently replayable exact source range
context-window ID and hash algorithms
anchor-containment and UTF-8-boundary proofs
a context fixture/artifact
an independent context validation receipt
(later, once this closes) the T3 trust lock pinning the context receipt
  file hash, receipt content hash, artifact hash, policy identity/hash,
  and source hash
```

This ticket must not select the whole source document as an implicit default context, must not touch T1/T2, and must not widen T3 authority to work around its own absence — all locks already stated in `README.md` §2 and §15 for Ticket 3 apply symmetrically here.

Closing this ticket resolves only `T3-U01` (missing sealed context-window authority). It does not resolve `T3-U02` (missing operational T3 trust lock) and is not authorized to create or seal that lock. The sequence is:

```text
Context-Window Authority Contract closes
    → T3-U01 resolved

T3 trusted-upstream lock is then created and independently sealed,
pinning the context receipt file hash, receipt content hash,
artifact hash, policy identity/hash, and source hash
    → T3-U02 resolved

Operational admission (Gate 1 onward in the RED plan) becomes reachable
only after both resolve
```

## 5. Downstream universal boundaries

### Ticket 4 — Grounding and relationship proposals

Ticket 4 may propose which occurrences refer to the same symbol or entity, which relationships their contexts support, and which occurrences may share a frame. It also reports aliases, ambiguities, collisions, and conflicts.

A proposed cluster is not mass promotion. Every later identity binding remains independently adjudicable.

### Ticket 5 — Project-local frame-definition acceptance

Ticket 5 accepts stable vocabulary, not claims.

```text
PERSON@1 means this and has this stable shape.
```

Ticket 5 may accept frame name, version, project scope, field structure, semantic contract, compatibility rules, and explicit evolution. It may not declare that a particular occurrence is true or canonical.

### Ticket 6 — Scope-bound Codex assertion acceptance

Ticket 6 accepts evidence-backed assertions only within declared scope:

```text
assertion
+ evidence
+ accepted frame version
+ independently adjudicated identity binding
+ temporal scope
+ epistemic scope
+ canonical scope
+ perspective scope
+ branch scope
-> bounded acceptance decision
```

Ticket 6 must not flatten:

```text
remembered X != historically established X
believed X != narrator-established X
true during one interval != timelessly true
accepted game adaptation != published-novel canon
editorial interpretation != world fact
```

## 6. ZW project law

ZW is schema-agnostic and frame-stable within declared project context.

```text
New structures may emerge freely.
Existing accepted structures may not silently drift.
```

A new frame may appear whenever context requires it. Once accepted, its named meaning and shape remain stable in that project context. Incompatible evolution requires an explicit new name, version, scope, or migration.

Distinct frames may refer to the same underlying entity without collapsing:

```text
PERSON -> identity and current-location context
ACTOR -> participation and scene-relative position
SPEAKER -> dialogue participation and voice state
```

ZW-H is optional contextual consumer hardening, not a global ontology for ZW.

## 7. Post-Ticket-6 stop rule

There is no universal Ticket 7.

Named downstream contracts answer bounded questions:

```text
Physical Scene Projection Contract
  accepted scoped Codex assertions -> bounded .osp

Godot Passive Realization Contract
  validated .osp -> observed render

Protected Scene Application Contract
  validated .osp + protected capability request -> AP -> mutation receipt

Dialogue Projection Contract
  accepted dialogue assertions -> dialogue package

Timeline Projection Contract
  accepted temporal assertions -> bounded timeline view

TTS Projection Contract
  accepted speech/voice assertions -> speech declarations

Companion-State Projection Contract
  accepted companion assertions -> consumer-specific state package
```

A projection is a query. It selects only accepted assertions required by the consumer. It is not a portable copy of the entire Codex.

The same `.osp` may be passively inspected without AP and may separately require AP when applied to protected live state.

## 8. Permanent authority doctrine

```text
T5 stabilizes project-local vocabulary.
T6 accepts evidence-backed meaning only within explicit scope.
Projection answers a declared consumer question.
AP governs protected effects, not knowledge.
Execution records outcomes without creating canon.
```

Additional locks:

```text
frame acceptance != assertion acceptance
accepted assertion != projection inclusion
projection validity != protected application authority
AP admission != execution success
execution receipt != canon acceptance
Godot realization != truth
```

The engine can prove realization. It cannot author truth.

## 9. Workspace mutation state

The tracked Ticket 2 tree is currently at its sealed commit. The workspace also contains substantial pre-existing untracked Godot, OSP, discovery, evidence, experiment, fixture, and documentation material.

Rules:

```text
do not broadly git add
do not git clean
do not delete duplicate-looking artifacts
do not absorb EngAIn or Trixel
do not mutate ZW, ZON, AP, or frozen donor material
do not combine consumer projections into one umbrella implementation
every future ticket names exact allowed paths
```

That documentation update was limited to:

```text
README.md
docs/PROGRESS.md
```

No code, schema, fixture, candidate, receipt, upstream repository, runtime, Godot project, ZW, ZON, AP, or canon artifact was modified by that progress update.

### 9.1 Ticket 3 closure update (this revision)

This revision records Ticket 3 contract-design closure (§4.1) and proposes the next ticket (§4.2). Its own edit touches only `docs/PROGRESS.md`. As a direct, acknowledged consequence — not scope creep — it also requires a mechanical checkpoint-pointer re-pin (this document's new SHA-256 replacing the old one) inside five of the nine already-closed Ticket 3 contract files, since those files pin this document's hash as their upstream checkpoint. That re-pin changes only the pinned hash string in those five files; it does not alter any design rule, schema field, or RED/checklist item they contain. No T1/T2 artifact, fixture, code, receipt, or other repository file is touched by this revision.
