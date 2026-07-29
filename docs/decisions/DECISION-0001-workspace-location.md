# DECISION-0001: Workspace Location

Decision: Use `/mnt/data-drive/ob-scene-workspace` as the neutral Ob-Scene production/discovery working root.

Date: 2026-07-21

Status: Accepted

## Context

Ob-Scene is now the umbrella architecture, but its working systems remain distributed. EngAIn and Trixel 3.2d are active Git repositories under `/home/mytruelove/Desktop/burdens_of_a_forgotten_past/`. Compatible Companion and the Kenney donor project are extracted ZIP-backed working copies under `/mnt/data-drive`.

The `/home` filesystem is at 98% utilization with approximately 2.5 GB available. `/mnt/data-drive` is at 48% utilization with approximately 408 GB available.

Current work is production and discovery, not repository assembly. A neutral location is needed for contracts, manifests, decisions, archaeology, and independent proofs without making any existing component appear to own Ob-Scene.

## Alternatives considered

1. Work inside the EngAIn repository.
   - Rejected because it would continue the superseded assumption that EngAIn is the umbrella.
   - It would also add work to a space-constrained filesystem and an already-dirty repository.

2. Work inside the Trixel repository.
   - Rejected because Trixel is a worker/authority within defined domains, not the Ob-Scene umbrella.

3. Work inside Compatible Companion.
   - Rejected because Compatible Companion owns the companion system; capsule compatibility does not make it the scene compiler.

4. Work inside the Kenney donor project.
   - Rejected because the donor is a mutable forensic fixture, not the product architecture.

5. Immediately create a parent monorepo or GitHub umbrella repository.
   - Deferred because repository assembly, history preservation, dependency form, and component placement have not been designed.

## Reason

The designated data drive has sufficient capacity and already holds mutable extracted working copies. A neutral root preserves architectural independence, prevents accidental ownership claims, and allows evidence and contracts to mature before assembly.

## Consequences

- New Ob-Scene discovery documents, decision records, manifests, contracts, and isolated proofs default to `/mnt/data-drive/ob-scene-workspace`.
- EngAIn and Trixel remain in place with their existing Git histories and remotes.
- Compatible Companion and Kenney may be modified as controlled extracted working copies while their ZIP sources remain the restoration boundary.
- No Git repository is initialized at the neutral root by this decision.
- The neutral root remains a non-vault workspace; authored top-level `book*` input lives behind a separate source-vault boundary.
- Final repository topology remains an assembly-phase decision.
