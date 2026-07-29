# DECISION-0003: Compiler Location

Decision: During production/discovery, place Ob-Scene compiler specifications, package contracts, independent gates, and any isolated compiler prototypes under `/mnt/data-drive/ob-scene-workspace`. Do not place the Ob-Scene compiler inside EngAIn, Trixel, Compatible Companion, or the Kenney donor project. Defer its final repository and GitHub location until the assembly phase.

Date: 2026-07-21

Status: Provisional

Revisit at: first validated `.osp` boundary and assembly planning

## Context

Ob-Scene has become the umbrella architecture, while the executable capabilities it may orchestrate remain distributed:

- EngAIn contains authority, continuity, interpretation, routing, simulation, and legacy scene machinery.
- Trixel 3.2d contains geometry/topology/provenance capabilities.
- Compatible Companion contains the ZW-compatible player identity system.
- Godot is the intended first runtime adapter.
- Kenney is the current donor specification fixture.

Placing the compiler in any one existing system now would imply ownership before the package boundary and orchestration responsibilities are proven. Immediately creating an umbrella repository would also force repository-topology decisions during discovery.

## Alternatives considered

1. Put the compiler in EngAIn.
   - Not selected because EngAIn is internal machinery under Ob-Scene, and its historical centrality is no longer proof of umbrella ownership.

2. Put the compiler in Trixel.
   - Rejected because Trixel is not scene or orchestration authority.

3. Put the compiler in Compatible Companion.
   - Rejected because player identity compatibility is separate from world-scene compilation.

4. Put the compiler in the Kenney donor tree.
   - Rejected because fixture-specific code must not become the architecture by accident.

5. Create the final Ob-Scene GitHub repository now.
   - Deferred until component history, dependency strategy, filesystem placement, and assembly boundaries are decided.

6. Keep specifications and isolated prototypes in the neutral workspace.
   - Selected provisionally.

## Reason

The neutral workspace allows the compiler boundary to emerge from evidence without granting premature ownership to an existing component. It also keeps new work on the spacious designated drive and avoids moving active repositories during production/discovery.

## Consequences

- Current compiler work means contracts, manifests, independent validators, fixtures, and throwaway or isolated prototypes—not broad component wiring.
- The compiler workspace must remain outside the separate minimal source vault and must consume only declarations admitted through the existing top-level `book*` boundary.
- EngAIn and Trixel are observed in place and may later expose governed interfaces to the compiler.
- Compatible Companion and Kenney extracted copies may be altered for controlled investigation, but neither becomes the compiler home.
- No final package/module layout, language, repository strategy, or remote is settled by this decision.
- Before assembly, this decision must be revisited using the first validated `.osp`, proven component interfaces, disk-layout constraints, and repository-history requirements.
- Moving provisional artifacts later is allowed only through a documented assembly decision with provenance preserved.
