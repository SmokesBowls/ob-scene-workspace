# Mettaext Ticket 3 Contextual Frame-Occurrence Contract v0.1

Status: formal contract draft; operational acceptance blocked on a separately sealed context-window authority
Ticket: `mettaext-contextual-frame-occurrence-v0.1`
Repository owner: `/mnt/data-drive/ob-scene-workspace`
Authority: proposal transport only
Promotion state: `proposal_only`
Normative architecture checkpoint: `docs/PROGRESS.md`
Checkpoint SHA-256: `bde0cd03c67ec7440fa99986dba186f9b53841f8e25c3de62c462708a1642bb5`

## 1. Governing law

```text
T1 witness occurrence = semantic input unit
T2 grouping            = builder-attached audit metadata only
T3                     = isolated occurrence interpretation
T4                     = first cross-occurrence comparison layer
```

One admitted T1 witness plus its independently sealed context window produces exactly one evaluation envelope. That envelope contains references to zero or more independently preserved frame-occurrence proposal records or records one semantic abstention.

```text
one admitted witness
→ one evaluation envelope
→ one or more child proposals
   or one semantic abstention

input/proposal validation failure
→ validation receipt
→ never a semantic source outcome
```

T3 does not compare witnesses. Repeated surface text, T2 group membership, structurally identical proposals, and proximity in the source do not establish shared meaning, identity, or frame participation. T4 is the first layer allowed to propose those relationships.

## 2. Status and blocking prerequisite

This contract freezes field shapes and deterministic rules. It does not authorize implementation or producer invocation.

No context-window contract, deterministic selection policy, fixture, independent validator, or validation receipt currently exists in this repository. Therefore:

```text
T3 contract design: allowed
T3 RED-plan design: allowed
T3 operational input admission: blocked
T3 producer invocation: blocked
T3 PASS receipt: blocked
```

Operational admission remains blocked until a separate ticket seals:

1. a closed context-window contract;
2. a deterministic, versioned context-selection policy;
3. exact context bytes or an independently replayable exact source range;
4. context-window ID and hash algorithms;
5. anchor-containment and UTF-8-boundary proofs;
6. a context fixture/artifact;
7. an independent context validation receipt; and
8. a T3 trust lock pinning the context receipt file hash, receipt content hash, artifact hash, policy identity/hash, and source hash.

Missing or unsealed context is `input_rejected` in a validation receipt. It is not semantic `abstained`. The whole source document is not an authorized default context window.

## 3. Normative sealed upstream

T1 and T2 are closed and outside this ticket’s mutation surface.

Current evidence identities:

| Role | Fixed path | Exact SHA-256 or identity |
|---|---|---|
| architecture checkpoint | `docs/PROGRESS.md` | `bde0cd03c67ec7440fa99986dba186f9b53841f8e25c3de62c462708a1642bb5` |
| T1 witness fixture | `fixtures/mettaext-scene-source-witness-v0.1/scene_01.source-witness.json` | `a75d8ff68a8491566412355668e29e84d2bc5a5f146d6a8104e9e9dcfe6a6aee` |
| T1 source | pinned through T1 receipt | `b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529` |
| T1 receipt contract | fixed receipt content | `mettaext.ticket_validation_receipt.v0.1` |
| T1 receipt content hash | fixed receipt content | `901bea232c182d78f79e4af80e3f56f0077808c2d7ecdd58c76ce70928960893` |
| T1 receipt file SHA-256 used by sealed T2 | `evidence/mettaext-scene-source-witness-v0.1/ticket-1.validation-receipt.v0.1.json` | `46e477869e3849591c5bbf04bae41400c3dcab5974c142e444626c9960e16763` |
| T2 candidate fixture | `fixtures/pass2_candidate_fragment/scene_01.candidate-fragment.v0.1.json` | `54a6857df31418a21d078e0e40e7b073a77f0d1e9ea5d3e7d592fde38953bea3` |
| T2 receipt | `evidence/mettaext-pass2-candidate-fragment-v0.1/ticket-2.validation-receipt.v0.1.json` | file SHA-256 `d96d17e9c8bee5a30b5138459d72ccedbdf5595e65ba9d1f8d55616864a5ab78` |
| T2 receipt content hash | fixed receipt content | `225bfe2bca505fdd09ce131568600e4497ced325b60f5be127cda08cd67c1ba2` |
| current T1 witness count | T1 fixture | `80` |
| current T2 exact-surface group count | T2 fixture | `28` |

A future T3 trust lock must independently pin these materials and the eventual context-window authority. Artifact-declared hashes cannot authorize themselves. Trusted paths must be resolved from trusted validator code location, never cwd, environment, CLI arguments, producer bytes, or receipt content.

The known post-closure T2 receipt reconstruction limitation does not authorize modifying T2. T3 must validate the sealed on-disk T2 receipt and pinned artifacts under an explicitly reviewed trust-lock procedure; it must not regenerate T2 merely to change its proof baseline.

## 4. Exact contract-design mutation allowlist

This authorization permits creation or modification of exactly these paths:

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

Everything else is protected. In particular, this ticket may not modify `docs/PROGRESS.md`, T1/T2 contracts, locks, fixtures, tools, tests, receipts, source-vault content, component repositories, AP, Godot, runtime, canon, or projection artifacts.

The only future operational durable-write destinations defined by this contract are:

```text
candidates/t3/scene_01.contextual-frame-occurrence.v0.1.json
evidence/mettaext-contextual-frame-occurrence-v0.1/ticket-3.validation-receipt.v0.1.json
```

The first is the complete fragment and embeds the admitted inputs, exact captures, evaluations, proposals, and aggregate indexes. The second is the receipt. These names are contract identities only; this draft does not authorize writing them. A later implementation ticket must authorize them explicitly and define atomic sibling-temporary-file behavior. No per-witness durable output path, model-authored pathname, or caller-selected destination is allowed.

Reserved names mentioned below are future implementation targets, not authorized paths in this draft.

## 5. Artifact identities

| Artifact | Contract identity | Role |
|---|---|---|
| per-witness producer input | `mettaext.t3_per_witness_input.v0.1` | exact witness plus one sealed context only |
| exact producer capture | `mettaext.t3_captured_producer_output.v0.1` | lossless semantic-input-payload/response byte evidence; not a complete producer request capture |
| frame-occurrence proposal | `mettaext.t3_frame_occurrence_proposal.v0.1` | one proposal anchored to exactly one T1 witness |
| evaluation envelope | `mettaext.t3_evaluation_envelope.v0.1` | one admitted witness’s semantic terminal result and child references |
| complete T3 fragment | `mettaext.t3_contextual_frame_occurrence_fragment.v0.1` | closed aggregate binding all 80 evaluations and all child records |
| validation receipt | `mettaext.t3_validation_receipt.v0.1` | validation/build evidence, including rejected inputs or proposal bytes |

Reserved future trust identity:

```text
mettaext.t3_trusted_upstream.v0.1
```

Those identities do not exist operationally and are not authorized for creation by this draft.

## 6. Per-witness input envelope

The semantic producer receives exactly one `mettaext.t3_per_witness_input.v0.1` object per clean invocation. It contains:

```text
contract
input_id
witness
  witness_id
  witness_hash
  kind
  exact surface
  exact T1 source coordinates
context
  context_window_id
  context_hash
  context artifact and policy bindings
  exact source bounds
  exact UTF-8 text
  anchor-relative coordinates
```

It must not contain:

```text
t2_surface_id
t2_group_id
T2 candidate_id
T2 group count
other evaluations
other proposal outputs
cross-occurrence summaries
coverage indexes
accepted frame definitions
grounded identities
```

The per-witness input schema’s closed-world shape makes T2 metadata structurally invalid. Operational isolation must also use one clean invocation per witness with no prior-evaluation transcript, batch, semantic cache, or shared producer state. The receipt may prove the bounded input and invocation configuration; it must not overclaim that an external model has never encountered similar text elsewhere.

### 6.1 Witness hash

T1 does not serialize a per-witness hash. T3 defines it without changing T1:

```text
witness_hash = SHA-256(
  UTF-8 compact canonical JSON of the complete parsed T1 witness object
)
```

The body is exactly the T1 fixture’s witness object with keys sorted by Unicode code point, compact separators, unescaped Unicode, integers only, no BOM, and no trailing newline. No normalization, aliasing, or field insertion is allowed.

### 6.2 Context requirements

`context_hash` is SHA-256 over the exact UTF-8 context bytes replayed from the sealed source range. The copied `text` must decode from those same bytes and must not be independently re-encoded as the authority.

The anchor’s absolute byte and character span must be fully contained in the context. Its relative offsets must map back to the exact T1 span. Context bounds must be non-empty, on UTF-8 code-point boundaries, and selected by the pinned policy. A context may contain ordinary surrounding prose, but neither the builder nor producer may intentionally gather or compare other occurrences.

## 7. Captured producer-output envelope

The capture envelope preserves exact semantic-input-payload and response bytes. It does not capture the complete producer request, and it does not claim semantic validity.

```text
A. semantic input payload bytes
   the exact bytes sent as the semantic payload (witness + sealed context)
   captured losslessly by this contract

B. complete producer request bytes
   provider envelope, system/developer prompt, invocation configuration
   NOT captured by this contract; bound only by the non-authoritative
   prompt_sha256/profile_sha256 provenance fields, which are hashes of
   fixed configuration, not a byte-for-byte capture of what was sent
```

Required evidence includes:

```text
capture_id
input_id
producer invocation metadata
semantic_input_payload byte count, SHA-256, and lossless base64 bytes
response byte count, SHA-256, and lossless base64 bytes
```

The `semantic_input_payload` base64 payload must decode to the canonical per-witness input artifact bytes: strict compact UTF-8 JSON plus exactly one trailing LF. It must equal the admitted input’s byte count and SHA-256. No provider envelope, prompt, transcript, T2 metadata, cache content, or second witness may be inserted into those data bytes. Fixed producer instructions, system/developer prompts, and provider configuration are not captured as bytes by this contract at all; they are separately digest-bound only by the producer profile and prompt hashes, which are non-authoritative provenance, not a byte-for-byte capture. This contract makes no claim that the complete producer request is losslessly preserved — only the semantic input payload is.

The response base64 payload must decode to exactly `response_byte_count` bytes and hash to `response_sha256`. Invalid UTF-8, malformed JSON, duplicate keys, non-finite values, excessive nesting, or schema-invalid proposal bytes remain capturable evidence and produce `proposal_rejected` in the receipt. They do not become semantic outcomes.

`capture_id` is bound to the input and raw bytes by compact canonical JSON framing:

```text
capture_id = capture.t3.<SHA-256({
  "domain": "mettaext.t3.capture_id.v0.1",
  "input_id": <input_id>,
  "semantic_input_payload_sha256": <semantic_input_payload_sha256>,
  "response_byte_count": <response_byte_count>,
  "response_sha256": <response_sha256>
})>
```

`capture_id` identifies only the exact captured semantic-input-payload/response byte pair for one admitted input. It is the identity of that captured byte pair, not the identity of the complete producer invocation: it does not bind provider, model, prompt, or profile identity. Provider, model, prompt, invocation, runtime, and timing fields are separate non-authoritative provenance carried in `producer` metadata; they do not enter `capture_id`, do not enter semantic confidence, and cannot promote a proposal. Two captures with identical payload/response bytes but different producer profiles therefore share one `capture_id`; which profile produced them is recoverable only from that capture’s own `producer` metadata, never implied by the identity itself.

### 7.1 Valid producer-response grammar

After exact capture, strict parsing may admit one of two closed JSON forms. The complete proposed form is:

```json
{
  "result": "proposed",
  "proposals": [
    {
      "frame_symbol": "OCCURRENCE_LOCAL_SYMBOL",
      "citations": [
        {
          "citation_role": "anchor",
          "context_span": {
            "byte_start": 0,
            "byte_end": 1,
            "char_start": 0,
            "char_end": 1
          },
          "exact_text": "K"
        }
      ],
      "roles": [
        {
          "role_symbol": "LOCAL_ROLE",
          "binding_kind": "anchor_witness",
          "citation_indexes": [0]
        }
      ]
    }
  ]
}
```

The abstained form is:

```json
{"result":"abstained","abstention_reason":"insufficient_context"}
```

Allowed abstention reasons are:

```text
insufficient_context
no_contextual_frame_supported
ambiguous_without_grounding
unsupported_semantic_shape
```

`proposed` requires one or more draft proposals and forbids an abstention reason. `abstained` requires zero proposals and exactly one allowed reason. If any child is malformed, the entire captured response is `proposal_rejected`; a builder must not silently drop a malformed child.

Every producer-response object and nested object is closed. A raw proposal has exactly `frame_symbol`, `citations`, and `roles`. It has at least one citation and exactly one `anchor` citation. Each citation contains exactly `citation_role`, `context_span`, and `exact_text`. Each role contains exactly `role_symbol`, `binding_kind`, and `citation_indexes`. Citation indexes are unique zero-based indexes into that proposal’s citation array. `unbound` requires an empty index array; other binding kinds require one or more indexes. Symbols use the same bounded lexical form as the proposal schema. The producer supplies no IDs, hashes, confidence, authority, promotion state, T1/T2 metadata, source-absolute coordinates, or evaluation identity.

The deterministic builder preserves proposal, citation, and role array order; assigns their zero-based indexes; derives citation IDs; attaches anchor/context/capture bindings and permanent zero-authority fields; and validates exact spans. These additions are provenance and transport structure, not semantic rewriting. Any mismatch rejects the entire capture.

## 8. Frame-occurrence proposal record

Each valid child becomes one `mettaext.t3_frame_occurrence_proposal.v0.1` record. Every record carries:

```text
proposal_id
producer_item_index
exactly one anchor T1 witness ID and witness hash
one context-window ID and context hash
one capture ID and raw response hash
generated frame symbol
zero or more generated role bindings
source-replayable citations
confidence_basis_points = 0
promotion_state = proposal_only
authority = none
```

A role binding may bind only to:

```text
anchor_witness
context_span
unbound
```

These are occurrence-local evidence bindings, not grounded entity IDs. Generated frame and role symbols are proposals, not accepted T5 frame names or versions.

Citations are context-relative byte/character spans with replay-verifiable exact text. Exactly one citation must have `citation_role = anchor`; the schema enforces the count and the independent validator proves that it reconstructs the T1 witness span. Other citations may have `citation_role = context_support` and must remain inside the same sealed context. Anchor evidence and contextual support remain distinct.

`producer_citation_index` and `producer_role_index` must be unique, contiguous zero-based indexes equal to their canonical array positions. Every role `citation_id` must resolve to exactly one citation in that same proposal; dangling, cross-proposal, repeated, or out-of-range references reject the complete capture. These cross-field rules are enforced independently in validator code and explicit toxics because JSON Schema cannot express positional/reference equality.

`confidence_basis_points` is schema-pinned to `const: 0`, but JSON Schema numeric equality cannot by itself distinguish the integer literal `0` from a JSON float literal such as `0.0` or `0e0` — both parse to the identical numeric value, so `const: 0` alone admits a float-typed zero. A captured response emitting `confidence_basis_points` as any float-literal token, zero-valued or not, is a fail-closed rejection that the independent validator must enforce by inspecting the raw JSON token (rejecting any digit sequence containing `.`, `e`, or `E` in that field), not merely the parsed numeric value, matching the strict-integer canonicalization rule in §11.1. This is a named JSON-Schema-inexpressible rule with its own validator obligation, RED toxic, and independent-review checklist item.

Free chain-of-thought, hidden prompts, acceptance statements, and uncited quotations are forbidden. A generated description may not be mislabeled as source-exact text. The canonical proposal contains structured symbols, role bindings, and exact citations only.

Structurally identical proposals remain separate when their anchor witness, context, capture, or producer item index differs. Duplicate-looking children from one capture are preserved; they are not deduplicated.

## 9. Builder-attached T2 audit binding

T2 metadata is attached only after producer output capture and validation. It is a sibling of semantic fields in the evaluation envelope and never appears in the producer request or proposal body.

The current T2 artifact has no fields named `surface_id` or `group_id`. This contract therefore defines:

```text
t2_group_id = exact existing T2 candidate_id that cites the anchor witness

t2_surface_id = t2.surface.<SHA-256(
  UTF-8 bytes of domain tag "mettaext.t2.exact_surface.v0.1\u0000"
  + exact, unnormalized T2 surface UTF-8 bytes
)>
```

`t2_surface_id` is T3-local audit identity only. It does not amend T2, classify the surface, or become semantic producer input.

The builder must prove:

1. the referenced `t2_group_id` exists in the pinned T2 fixture;
2. it cites the anchor witness exactly once;
3. the T1 and T2 surface strings are byte-exact equal;
4. `t2_surface_id` recomputes from that exact surface;
5. the group belongs to the pinned T2 fixture; and
6. the attachment occurred after capture.

The semantic proposal ID excludes all T2 audit metadata. The final evaluation artifact hash includes the audit binding so tampering remains detectable. A separate `audit_binding_hash` binds its canonical body.

## 10. Evaluation envelope

One admitted input yields exactly one `mettaext.t3_evaluation_envelope.v0.1` object.

A `proposed` envelope contains one or more ordered proposal references and no abstention reason. An `abstained` envelope contains no proposal references and exactly one allowed abstention reason.

`input_rejected` and `proposal_rejected` are forbidden as semantic result values. They exist only in the validation receipt’s coverage ledger.

Proposal records are independently validated under their standalone schema. The envelope carries an ordered, unique `proposal_refs` array of proposal IDs plus a `proposal_hashes` object keyed by those exact IDs. The independent validator requires the two key sets to be identical and each hash to match canonical record bytes. Logical containment is through this exact closed child-reference set; no proposal may be orphaned or referenced by more than one evaluation.

### 10.1 Complete fragment

`mettaext.t3_contextual_frame_occurrence_fragment.v0.1` is the aggregate validation surface. It contains all 80 admitted input objects, all 80 exact capture objects, all 80 full evaluation objects, all full proposal objects, unique ordered ID arrays, fixed witness-to-input/evaluation maps, an input-to-capture map, proposal hashes, and a proposal-to-evaluation ownership map.

The aggregate schema pins the exact current 80-witness key set. The independent validator must additionally apply the standalone input, capture, evaluation, and proposal schemas to every child; require declared counts and ID arrays to equal the actual child sets; require all map key/value sets to match those children; verify exact T1 source order; prove one capture per input and one evaluation per witness; and prove each proposal is owned by exactly one evaluation. Schema validity without these cross-record checks is insufficient and cannot issue PASS.

## 11. Deterministic identities

All digest-bearing identities use lowercase full 64-hex SHA-256 and a domain-separated contract/version tag.

### 11.1 Identity canonicalization

For any parsed JSON body used to calculate an ID:

```text
object keys: Unicode code-point ascending
separators: ',' and ':' with no spaces
Unicode: preserve code points; ensure_ascii = false
numbers: integers only; reject bool-as-int, floats, NaN, infinities
encoding: UTF-8
BOM: forbidden
trailing newline in ID preimage: none
self ID field: omitted
```

No Unicode normalization is permitted. Typographic and ASCII apostrophes remain different source evidence.

### 11.2 IDs

Every ID preimage is one compact canonical JSON object. The literal `domain` value and named fields provide unambiguous framing:

```text
input_id = input.t3.<sha256({
  "body": <complete input object without input_id>,
  "domain": "mettaext.t3.input_id.v0.1"
})>

context_window_id = context.window.<sha256({
  "context_hash": <context_hash>,
  "domain": "mettaext.t3.context_window_id.v0.1",
  "selection_policy_id": <selection_policy_id>,
  "selection_policy_sha256": <selection_policy_sha256>,
  "source_absolute_span": <complete absolute span object>,
  "source_sha256": <source_sha256>
})>

capture_id = capture.t3.<sha256({
  "domain": "mettaext.t3.capture_id.v0.1",
  "input_id": <input_id>,
  "semantic_input_payload_sha256": <semantic_input_payload_sha256>,
  "response_byte_count": <response_byte_count>,
  "response_sha256": <response_sha256>
})>

citation_id = citation.context.<sha256({
  "body": <complete citation object without citation_id>,
  "context_window_id": <containing context_window_id>,
  "domain": "mettaext.t3.context_citation_id.v0.1",
  "producer_citation_index": <zero-based raw citation index>
})>

proposal_id = proposal.frame_occurrence.<sha256({
  "body": <complete proposal object without proposal_id>,
  "domain": "mettaext.t3.frame_occurrence_proposal_id.v0.1"
})>

audit_binding_hash = sha256({
  "body": <complete t2_audit_binding without audit_binding_hash>,
  "domain": "mettaext.t3.t2_audit_binding_hash.v0.1"
})

evaluation_id = evaluation.t3.<sha256({
  "body": <complete evaluation object without evaluation_id>,
  "domain": "mettaext.t3.evaluation_id.v0.1"
})>
```

`producer_citation_index` must be serialized in each canonical citation record so its ID preimage can be independently reconstructed. Proposal bodies include anchor witness identity/hash, context identity/hash, capture identity/response hash, `producer_item_index`, semantic frame shape, citations, and permanent zero-authority fields. They exclude T2 audit metadata.

No child proposal refers back to `evaluation_id`; this prevents circular ID construction. No ID may depend on timestamp, duration, random invocation ID, filesystem path, T2 group identity, unordered-map iteration, or model-generated identifier.

A digest collision between different canonical preimages rejects the complete artifact. Truncated IDs are forbidden.

## 12. Canonical ordering and serialization

Ordering rules:

```text
evaluations:
  ascending T1 byte_start, then witness_id

proposal records within one evaluation:
  ascending producer_item_index, then proposal_id

proposal references:
  same order as proposal records

citations:
  producer citation order preserved by producer_citation_index;
  indexes must be unique, contiguous, and equal array positions

role bindings:
  producer role order preserved by producer_role_index;
  indexes must be unique, contiguous, and equal array positions

coverage ledger:
  exact T1 source order

T2 audit indexes:
  derived after semantic production;
  ascending t2_surface_id, then t2_group_id, then T1 source order
```

T2 group order must never control evaluation or proposal order.

Canonical artifact bytes use strict UTF-8 JSON, sorted keys, compact separators, unescaped Unicode, integers only, no BOM, and exactly one trailing LF. ID preimages use the same encoding without the trailing LF. Hash and parse must use the same immutable byte buffer.

Repeated building from the same sealed inputs and the same captured raw proposal bytes must yield byte-identical canonical artifacts and stable hashes. Repeating the semantic producer call is outside this determinism proof unless that producer is separately engineered and proven deterministic.

## 13. Complete 80-witness coverage ledger

For the currently pinned T1 fixture, the receipt ledger has exactly 80 entries in T1 source order and exactly one entry per T1 witness ID.

Each ledger entry has one procedural status:

```text
validated_evaluation
input_rejected
proposal_rejected
```

For `validated_evaluation`, the row records the semantic result `proposed` or `abstained`; its evaluation ID is the unique value at the same source-order position in the receipt’s `validated_evaluation_ids` array. For either rejection status, the row records no semantic result, plus one or more closed validation error codes. A FAIL receipt may contain fewer ordered evaluation IDs, and the independent validator must match them exactly to the validated rows.

A PASS receipt requires:

```text
expected_witness_count = 80
ledger_entry_count = 80
unique_witness_count = 80
validated_evaluation_count = 80
input_rejected_count = 0
proposal_rejected_count = 0
all T1 witness IDs represented exactly once
all evaluation IDs unique and replay-valid
all child proposal IDs unique and replay-valid
no orphan proposal records
```

A FAIL receipt may preserve rejected entries for audit. It may not claim complete accepted coverage.

The current 28 T2 groups may produce a derived audit index referencing all 80 independent evaluations, but that index is computed after semantic production and is not part of any producer request.

## 14. Validation receipt

The receipt is validation evidence, not semantic authority. Its issuer must independently:

1. load fixed trust material from code-owned paths;
2. hash and strict-parse each artifact from the same immutable bytes;
3. replay T1 witnesses and the T2 exact partition;
4. validate the context-window authority before admitting any input;
5. validate every per-witness input and its captured `semantic_input_payload` bytes contain no T2/group/cross-occurrence metadata;
6. validate every capture’s exact bytes;
7. independently validate proposal and evaluation IDs;
8. replay all citations against sealed source/context bytes;
9. reconstruct the complete 80-witness ledger;
10. run the exact pinned RED/GREEN toxic node-ID set in an isolated subprocess;
11. inspect forbidden imports, calls, subprocesses, writes, and protected paths; and
12. derive receipt claims from observed proof rather than caller-supplied booleans or expected constants.

PASS requires zero security concerns, zero logic errors, all required toxic tests passing, exact authorized write targets, and no T1/T2/component-repository mutation.

## 15. Forbidden authority and operations

At any nesting depth, T3 artifacts must reject authority-bearing fields or structured values that claim:

```text
accepted frame name or frame version
grounded or merged entity identity
cross-occurrence equivalence, alias, cluster, or relationship
truth, canon, canonical scope, or assertion acceptance
presence or absence
promotion above proposal_only
semantic confidence other than exactly zero
runtime admission, mutation, spawning, or dispatch
renderability, projection readiness, OSP emission
AP approval or capability
Godot execution or realization
T4/T5/T6 readiness or acceptance
```

Generated frame and role symbols are opaque occurrence-local proposal labels, not prose and not accepted vocabulary. Their presence never grants authority. The validator rejects reserved authority field names and structured authority values recursively; it does not pretend to infer hidden intent from an otherwise valid opaque symbol. Human or independent semantic review remains proposal review, not T3 acceptance or promotion.

T3 must not:

- alter T1 or T2;
- expose T2 metadata to the semantic producer;
- batch multiple anchors in one semantic request;
- reuse prior evaluation transcripts or semantic caches;
- inspect or compare occurrences as a set;
- merge or deduplicate proposal records;
- silently drop invalid child proposals;
- resolve the missing context policy by selecting the whole source;
- call EngAIn legacy semantic passes, `world_rules.json`, Passes 3–5, AP, Godot, runtime, network services outside a separately declared producer boundary, canon, or projection tooling;
- create `.osp`, runtime, render, or downstream consumer artifacts; or
- write outside future exact T3 artifact/receipt destinations explicitly authorized by a later implementation ticket.

## 16. Fail-closed uncertainties

The following are explicit blockers, not invitations to broaden T3:

| ID | Uncertainty | Required resolution outside this draft |
|---|---|---|
| `T3-U01` | no sealed context-window authority exists | separate context contract/policy/fixture/validator/receipt/trust-lock ticket |
| `T3-U02` | no operational T3 trust lock exists | later contract-only trust-lock authorization after context closure |
| `T3-U03` | aggregate fragment schema and destination identity are drafted but no operational write is authorized | later implementation ticket must explicitly authorize the fixed destination after RED approval |
| `T3-U04` | producer/provider/model/prompt choice is unset | separate producer profile; provenance only, no authority change |
| `T3-U05` | operational paths are contract-defined but write authority and atomic-write mechanics are unset | later ticket must explicitly authorize only the two named destinations and sibling temporaries |
| `T3-U06` | allowable generated-symbol lexical limits may need tightening | resolve by schema version, not silent validator behavior |

No uncertainty may be resolved by cross-occurrence inspection, T2 semantic influence, T1/T2 mutation, implicit defaults, authority promotion, or downstream wiring.

## 17. RED plan and independent review

Normative companion documents:

- `RED-ACCEPTANCE-PLAN.md`
- `INDEPENDENT-REVIEW-CHECKLIST.md`

The RED plan defines the failing acceptance suite required before implementation. It does not authorize creating tests or implementation files now.

## 18. Final invariant

```text
One independently admitted T1 witness and one independently sealed context window
enter one isolated semantic invocation.

Captured response bytes become deterministic input to validation.

Valid bytes yield one semantic evaluation envelope containing independently
preserved occurrence-local proposal references or one semantic abstention.

T2 metadata is attached afterward for audit only.

Validation rejection is procedural evidence, never source meaning.

T4 is the first layer allowed to compare occurrences.
```
