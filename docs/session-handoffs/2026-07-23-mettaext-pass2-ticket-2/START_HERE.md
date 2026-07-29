# Mettaext Pass 2 Ticket 2 — Session Handoff

Recorded: 2026-07-23T07:15:09-07:00

## Begin here next session

Open the non-vault control-plane workspace:

```bash
cd /mnt/data-drive/ob-scene-workspace
```

Read this handoff and its TODO:

```bash
sed -n '1,280p' docs/session-handoffs/2026-07-23-mettaext-pass2-ticket-2/START_HERE.md
sed -n '1,260p' docs/session-handoffs/2026-07-23-mettaext-pass2-ticket-2/TODO.md
```

Current workspace commit:

```text
aa7061e1897cfa341f1339b2b3ec3eba2eb48f39
implement deterministic Pass 2 candidate fragment
```

## Why this work began

The session began after two earlier probes:

1. Ollama was tested against a scene-extraction prompt. The model could produce usable structured output, but the user's local attempts were obstructed by unwanted thinking/reasoning output.
2. A Godot adapter had been built separately. That adapter is not part of the Mettaext Pass 2 authority chain.

The next question was what the existing EngAIn/Mettaext system could actually extract from a scene. The native Mettaext experiment produced legacy Pass 1/Pass 2/Pass 3-adjacent artifacts, but those outputs could not be trusted directly as semantic truth. Work therefore moved to a contract-first evidence route.

## Trust route completed

```text
scene source
  -> Ticket 1 exact source witnesses
  -> consumer-owned trusted-upstream lock
  -> Ticket 2 deterministic exact-surface candidate builder
  -> independently implemented fail-closed validator
  -> replayable validation receipt
  -> STOP
```

The route deliberately separates:

```text
extraction evidence
classification
acceptance
consumption
runtime admission
rendering
canon
```

No later stage receives authority merely because an earlier artifact exists.

## Ticket 1 boundary

Ticket 1 established exact source witnesses and a validation receipt. Ticket 2 replays this complete chain rather than trusting upstream self-description.

Trusted Ticket 1 material includes:

```text
config/pass2/trusted_ticket1_upstream.lock.json
fixtures/mettaext-scene-source-witness-v0.1/scene_01.source-witness.json
evidence/mettaext-scene-source-witness-v0.1/ticket-1.validation-receipt.v0.1.json
```

Ticket 1 witness count:

```text
80
```

The trusted-upstream workspace baseline is:

```text
3bb9b85be7949b299ff12ab67fffe246363a1581
```

## Ticket 2 implementation

Ticket 2 is formally CLOSED at:

```text
aa7061e1897cfa341f1339b2b3ec3eba2eb48f39
implement deterministic Pass 2 candidate fragment
```

The complete committed Ticket 2 scope is exactly:

```text
tools/pass2/trusted_pass2_candidate_builder.py
tools/pass2/validate_pass2_candidate_fragment.py
tests/pass2/test_pass2_candidate_fragment.py
fixtures/pass2_candidate_fragment/scene_01.candidate-fragment.v0.1.json
candidates/pass2/scene_01.candidate-fragment.v0.1.json
evidence/mettaext-pass2-candidate-fragment-v0.1/ticket-2.validation-receipt.v0.1.json
```

No legacy Pass 2, Pass 3, runtime, rendering, or canon files were included in the commit.

## Proven candidate behavior

```text
80 validated witnesses
  -> grouped by exact surface text
  -> ordered by first source occurrence
  -> 28 distinct candidate groups
```

Every candidate remains:

```text
proposed_kind = unknown_entity_like
confidence_basis_points = 0
promotion_state = proposal_only
```

Rationale is mechanical only:

```text
single_surface
repeated_surface
```

Candidate IDs are full SHA-256 hashes over contract-defined canonical candidate bodies. Every witness is cited exactly once under its exact matching surface.

## What Ticket 2 does not prove

Ticket 2 does not establish that any surface is a person, place, organization, artifact, event, or other semantic class. Capitalization, repetition, syntax, and model output were not allowed to invent certainty.

Ticket 2 grants no authority for:

```text
semantic truth
acceptance
Pass 3 consumption
runtime admission
execution
spawning
rendering
canon promotion
```

The hard stop is sealed as:

```text
PASS3_CONSUMPTION=false
RUNTIME_ACTIVITY=false
CANON_ACTIVITY=false
```

## Sealed identities

```text
Ticket 2 receipt hash:
225bfe2bca505fdd09ce131568600e4497ced325b60f5be127cda08cd67c1ba2

Candidate fixture/operational SHA-256:
54a6857df31418a21d078e0e40e7b073a77f0d1e9ea5d3e7d592fde38953bea3

Workspace Ticket 2 commit:
aa7061e1897cfa341f1339b2b3ec3eba2eb48f39

Workspace parent/baseline:
3bb9b85be7949b299ff12ab67fffe246363a1581

Protected EngAIn commit:
a1deabf3a7a54626b2f3b237a6a0b5bef1d6a5e5
```

## Closure evidence

All closure gates succeeded:

```text
On-disk receipt replay:                  PASS
Canonical receipt hash recomputation:    PASS
Complete Ticket 2 suite:                 65 passed
Pinned toxic node list:                  63 passed
Fixture/output byte comparison:          IDENTICAL
Independent fail-closed review:          PASS
Protected EngAIn surfaces:               UNCHANGED
Protected pass3_merge.py:                 UNCHANGED
Authorized staged scope:                 EXACTLY 6 FILES
Post-commit tracked/staged state:         CLEAN
Ticket 2 paths after commit:              CLEAN
```

The validator's proof subprocesses are isolated with exact code-owned command shapes, Python `-I -B`, pytest cache disabled, plugin autoload disabled, a minimal environment allowlist, and `stdin=DEVNULL`. The exact test-node list is recorded in the receipt rather than inferred through broad discovery.

## Protected legacy surface

Ticket 2 read and hashed, but did not import, execute, or modify:

```text
tier3/mettaext/passroom/pass2_enhanced.py
tier3/mettaext/passroom/pass2_entity_filter.py
tier3/mettaext/passroom/pass2_event_builder.py
tier3/mettaext/passroom/pass3_merge.py
tier3/mettaext/pipeline_runner.py
```

Those paths remain bound to:

```text
a1deabf3a7a54626b2f3b237a6a0b5bef1d6a5e5
```

## Repository-state note

The Ticket 2 commit is exact and clean for tracked/staged files and for all six Ticket 2 paths. The workspace also contains 99 pre-existing untracked files from earlier Godot, OSP, extraction, fixture, evidence, and documentation work. They were excluded from Ticket 2 and do not weaken its closure.

Do not broadly add, delete, clean, or commit those pre-existing files as part of any future Mettaext ticket.

## Current authoritative status

```text
Ticket 1 source-witness route:       CLOSED
Ticket 2 deterministic candidates:   CLOSED
Ticket 2 commit:                     aa7061e1897cfa341f1339b2b3ec3eba2eb48f39
Semantic classification:             NOT AUTHORIZED
Pass 3 consumption:                  FORBIDDEN
Runtime activity:                    NONE
Canon activity:                      NONE
```

## Next-session rule

Do not reopen or modify Ticket 2 unless a replay check proves corruption. Any next step must begin as a separately designed and explicitly authorized ticket. Read `TODO.md` before proposing implementation.
