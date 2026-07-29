# Ticket 3 Independent-Review Checklist

Parent contract: `mettaext-contextual-frame-occurrence-v0.1`
Review mode: read-only, fail closed
Architecture checkpoint SHA-256: `bde0cd03c67ec7440fa99986dba186f9b53841f8e25c3de62c462708a1642bb5`

A reviewer must return `PASS` only when every applicable item is proven. `NOT CHECKED`, uncertainty, unsupported claims, or reliance on artifact self-description means `FAIL` or `BLOCKED`.

## A. Scope and authority

- [ ] The contract names one T1 witness occurrence as the only semantic input unit.
- [ ] T2 grouping is builder-attached audit metadata only.
- [ ] T2 metadata is structurally absent from the producer request.
- [ ] T4 is the first layer allowed to compare occurrences.
- [ ] T3 cannot ground identity, accept frames, accept assertions, promote canon, project, execute, render, or mutate runtime.
- [ ] Confidence is exactly integer zero in every child proposal.
- [ ] The contract documents that `confidence_basis_points: {"const": 0}` cannot by itself distinguish integer `0` from a JSON float literal (e.g. `0.0`, `0e0`); a raw-token-level validator obligation, a named RED toxic, and this checklist item all exist for that gap.
- [ ] `authority = none` and `promotion_state = proposal_only` are independently enforced.
- [ ] No uncertainty is resolved by widening T3 authority.

## B. Context prerequisite

- [ ] The repository currently has no sealed context-window authority, and the contract says so explicitly.
- [ ] Operational input admission, producer invocation, and PASS receipt remain blocked until that authority exists.
- [ ] Missing context is procedural `input_rejected`, never semantic abstention.
- [ ] The whole source is not silently selected as a default context.
- [ ] The required future context policy, artifact, hashes, receipt, and trust lock are named.
- [ ] Anchor containment and byte/character replay are mandatory.

## C. T1/T2 preservation and bindings

- [ ] T1/T2 paths and hashes match sealed evidence.
- [ ] The contract does not modify or reinterpret T1/T2.
- [ ] `witness_hash` has one exact non-self-authorizing algorithm.
- [ ] T2’s existing `candidate_id` is reused as `t2_group_id` rather than inventing another group authority.
- [ ] `t2_surface_id` is explicitly T3-local, audit-only, domain-separated, exact-byte derived, and unnormalized.
- [ ] The builder must replay anchor membership and exact surface equality.
- [ ] T2 audit metadata cannot affect proposal identity.

## D. Producer isolation and exact capture

- [ ] One clean invocation handles exactly one witness and one sealed context.
- [ ] Batch anchors, prior transcripts, semantic caches, group summaries, and coverage indexes are rejected.
- [ ] Exact semantic-input-payload and response byte counts and hashes are captured.
- [ ] Semantic-input-payload and response bytes are losslessly preserved; the contract does not claim the complete producer request (provider envelope, system/developer prompt, invocation configuration) is losslessly captured — only the semantic input payload is.
- [ ] Invalid bytes are capturable but cannot become semantic outcomes.
- [ ] `capture_id` is documented as identifying only the exact captured semantic-input-payload/response byte pair, not the complete producer invocation; it does not bind provider, model, prompt, or profile identity.
- [ ] The contract does not claim model generation is deterministic.
- [ ] Determinism begins from sealed inputs plus captured raw bytes.
- [ ] Producer metadata is provenance only.

## E. Evaluation and proposal cardinality

- [ ] One admitted witness yields exactly one evaluation envelope.
- [ ] `proposed` requires one or more child proposals.
- [ ] `abstained` requires zero child proposals and one allowed reason.
- [ ] `input_rejected`, `proposal_rejected`, and `malformed` are absent from semantic result enums.
- [ ] One malformed child rejects the complete capture.
- [ ] Every proposal has exactly one anchor witness.
- [ ] Identical-looking proposals remain independently preserved.
- [ ] Orphans, duplicate ownership, and cross-envelope reuse reject.
- [ ] Each evaluation's `proposal_refs` key set is independently proven identical to its `proposal_hashes` key set, and each hash is proven to match its record's canonical bytes; this is a named validator obligation with a named RED toxic, not a schema-only claim.

## F. Evidence and semantic shape

- [ ] Generated frame/role symbols are visibly distinct from source-exact citations.
- [ ] Exactly one citation is the replay-valid anchor.
- [ ] Context support stays inside the same context window.
- [ ] Role bindings are occurrence-local and cannot encode grounded entity identity.
- [ ] No accepted frame version or ontology authority appears.
- [ ] Free hidden reasoning, chain-of-thought, and uncited quotations are excluded.
- [ ] Closed schemas and recursive authority checks prevent hidden authority fields.

## G. Deterministic IDs and bytes

- [ ] All IDs use full lowercase SHA-256 with contract/version domain separation.
- [ ] Every ID omits its own field from its preimage.
- [ ] No child proposal refers back to `evaluation_id`.
- [ ] Proposal IDs bind anchor, context, capture, producer item index, semantic shape, citations, and zero-authority fields.
- [ ] Proposal IDs exclude T2 metadata.
- [ ] Timestamps, duration, randomness, paths, model IDs, and T2 group identity do not affect semantic IDs.
- [ ] Unicode is not normalized.
- [ ] Ordering is T1 source order, never T2 group order.
- [ ] Producer item, citation, and role indexes are unique, contiguous, positional, and preserve raw order.
- [ ] Every role citation reference resolves exactly once inside the same proposal.
- [ ] Canonical serialization and trailing-newline rules are complete.
- [ ] Hashing and parsing use the same immutable bytes.
- [ ] Distinct canonical preimages sharing a digest fail closed.

## H. Coverage and receipt

- [ ] The current ledger has exactly 80 source-ordered entries and 80 unique T1 IDs.
- [ ] The aggregate fragment contains all full evaluations/proposals plus exact ID, hash, witness-map, and ownership indexes.
- [ ] Every aggregate child is independently validated under its standalone schema.
- [ ] Aggregate declared counts and all index key/value sets exactly match actual child records.
- [ ] Each ledger entry has exactly one procedural status.
- [ ] Rejected entries contain no semantic result or evaluation ID.
- [ ] PASS requires 80 valid evaluations and zero rejections.
- [ ] The 28-group index is derived after production and references all independent evaluations.
- [ ] Receipt claims are observed, not caller supplied.
- [ ] PASS structurally requires all toxics passed, zero return codes, empty forbidden-activity findings, and the exact two operational destinations.
- [ ] The ordered unique `validated_evaluation_ids` array matches the 80 source-ordered valid ledger rows.
- [ ] Exact test node IDs, test hash, subprocess isolation, and forbidden-activity evidence are required.
- [ ] Written artifacts and receipt are replayed before closure.

## I. Security and side effects

- [ ] Trust paths derive from trusted code location, not cwd/environment/CLI/content.
- [ ] Duplicate keys, non-finite values, bool-as-int, excessive depth/size, BOM, traversal, and symlink substitution reject.
- [ ] Builder and validator are independent implementations.
- [ ] No Pass 3–5, world-rules, legacy semantic, AP, Godot, runtime, canon, OSP, projection, or dispatch route is imported or called.
- [ ] No cross-occurrence comparison or grouping occurs.
- [ ] Writes are restricted to exact later-authorized T3 output/receipt paths.
- [ ] T1/T2 and component repositories remain unchanged.
- [ ] No broad staging, cleanup, deletion, move, or quarantine occurs.

## J. Contract-design mutation boundary

- [ ] Only the nine contract-design allowlist paths were created or changed.
- [ ] `docs/PROGRESS.md` still hashes to `bde0cd03c67ec7440fa99986dba186f9b53841f8e25c3de62c462708a1642bb5`.
- [ ] No tracked or staged repository files changed unless separately authorized.
- [ ] No implementation, test, lock, fixture, proposal, receipt, component, AP, Godot, runtime, or projection artifact was created.

## Required review report

```text
verdict: PASS | FAIL | BLOCKED
security_concerns: <integer>
logic_errors: <integer>
contract_mismatches: <integer>
files_reviewed: <exact paths>
commands_run: <exact commands>
findings: <ordered list with path:line evidence>
unverified_claims: <ordered list>
mutation_observed: false | <exact paths>
```

A PASS report requires all finding counts and `unverified_claims` to be zero/empty.
