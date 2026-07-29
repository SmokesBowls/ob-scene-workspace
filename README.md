# Ob-Scene Working Root

Status: production/discovery control plane
Architecture status: universal knowledge ladder locked through Ticket 6
Implementation status: Tickets 1 and 2 closed; Ticket 3 contract design is next
Workspace: `/mnt/data-drive/ob-scene-workspace`

Ob-Scene is the umbrella architecture for turning authored narrative evidence into a grounded, scope-aware Codex and then answering bounded consumer questions from that accepted knowledge.

This directory is not an Obsidian vault. It is the neutral control-plane workspace for contracts, manifests, decision records, fixtures, gates, evidence, adapters, and progress records. Existing EngAIn, Trixel, ZiegelWagga, Compatible Companion, and donor trees remain separate systems with their own mutation and restoration boundaries.

## Current progress

Read `docs/PROGRESS.md` first. It records:

- the permanent Ticket 1–6 ladder;
- what is closed, designed, pending, and forbidden;
- the Ticket 2 commit and sealed identities;
- the current proof-replay result;
- the next bounded work;
- post-Ticket-6 consumer and operation contracts.

Historical handoff material remains under `docs/session-handoffs/`. It records the state at the time it was written and must not override the newer architecture lock in `docs/PROGRESS.md`.

## Permanent knowledge ladder

```text
T1  Exact source witnesses
T2  Recurring-surface proposals
T3  Contextual frame-occurrence proposals
T4  Grounding and relationship proposals
T5  Project-local frame-definition acceptance
T6  Scope-bound Codex assertion acceptance
```

Universal ticket numbering stops at Ticket 6. Everything afterward is a named answer to a specific consumer question or protected operation.

Examples:

```text
Physical Scene Projection Contract
Dialogue Projection Contract
Timeline Projection Contract
TTS Projection Contract
Companion-State Projection Contract
Godot Passive Realization Contract
Protected Scene Application Contract
```

There is no universal "Ticket 7: compile the Codex."

## ZW consistency law

ZW is schema-agnostic but project-context frame-stable.

```text
New symbolic frames may emerge freely.
An established named frame may not silently drift.
Incompatible evolution requires an explicit new name, version, scope, or migration.
Different frames may refer to the same entity without becoming the same frame.
```

ZW-H is optional consumer-specific hardening. It is not a global schema defining all valid ZW.

## Authority separation

```text
T5:
  What does this project-local frame mean, and what stable shape does it have?

T6:
  Is this evidence-backed assertion accepted within explicit epistemic,
  temporal, canonical, perspective, branch, identity, and frame-version scope?

Projection:
  Which accepted assertions answer this declared consumer question?

AP:
  May this requested protected effect or capability use occur?

Execution receipt:
  What operation was attempted, and what result was observed?
```

Core non-equivalences:

```text
proposal != acceptance
frame acceptance != claim acceptance
accepted knowledge != projection package
projection != the whole Codex
package validity != protected application authority
AP admission != successful execution
execution result != canon
rendered output != truth
```

AP governs effects, not knowledge. A passive descriptive projection does not require AP merely to exist or be inspected. Applying a package to protected live state does require the appropriate admission and mutation receipt.

Godot is a passive realization boundary. It may instantiate, display, or simulate admitted declarations. It does not author Codex truth or canon.

## Current workspace rule

Do not move, vendor, clean, restructure, or modify existing component repositories merely to make the architecture look unified.

```text
Ob-Scene workspace artifact
    != EngAIn source mutation
    != Trixel source mutation
    != ZW/AP modification
    != Codex acceptance
    != runtime authority
```

Repository assembly, component movement, umbrella GitHub topology, and broad integration wiring remain deferred.

The workspace now has a narrow Git history for sealed contract work. It also contains substantial pre-existing untracked discovery, Godot, OSP, evidence, fixture, experiment, and documentation material. Do not use broad `git add`, `git clean`, deletion, or commit commands. Every future ticket must name its exact paths.

## Start here

- `docs/PROGRESS.md` — current architecture lock and implementation position.
- `docs/OB_SCENE_DISCOVERY_BASELINE.md` — original distributed-workspace and donor-scene baseline; some historical framing predates the Codex/T1–T6 lock.
- `docs/decisions/` — architectural decision records.
- `docs/session-handoffs/2026-07-23-mettaext-pass2-ticket-2/START_HERE.md` — Ticket 2 closure evidence.
- `contracts/mettaext-pass2-candidate-fragment-v0.1/README.md` — sealed Ticket 2 contract boundary.
- `evidence/mettaext-pass2-candidate-fragment-v0.1/ticket-2.validation-receipt.v0.1.json` — Ticket 2 validation receipt.

## Current invariant

> ZW permits controlled frame emergence. Ticket 5 stabilizes project-local vocabulary. Ticket 6 accepts evidence-backed meaning only within explicit scope. Projections answer bounded consumer questions. AP governs protected effects. Execution reports outcomes without creating canon.
