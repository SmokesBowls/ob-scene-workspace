# DECISION-0005: Keep the Workspace Separate from the Source Vault

Decision: `/mnt/data-drive/ob-scene-workspace` remains a non-vault development workspace. A brand-new Ob-Scene source vault is a separate authored-input boundary. As refined by DECISION-0006, its active EngAIn ingress is immediate vault-root `book*` folders. The workspace must define how those declarations produce a scene equivalent to the frozen Kenney donor fixture.

Date: 2026-07-21

Status: Accepted

## Context

The Kenney donor was intentionally extracted into an Obsidian vault and proved that Godot can load and inspect a complete scene located in a vault. After freezing that fixture, the neutral Ob-Scene workspace was created for contracts, evidence, decisions, manifests, gates, and prototypes.

It was briefly considered useful to open the workspace itself as an Obsidian vault. That would collapse two boundaries that Ob-Scene depends on keeping separate:

```text
source vault
    = authored story input

development workspace
    = machinery and evidence that interpret, validate, compile, and test the input
```

The workspace currently has no `.obsidian` directory and must remain that way under this decision.

## Alternatives considered

1. Make `/mnt/data-drive/ob-scene-workspace` an Obsidian vault.
   - Rejected because contracts, compiler prototypes, evidence, and gates would share the same vault boundary as authored scene input.
   - This would make it harder to prove that the compiler depends only on declared source content rather than nearby development artifacts.

2. Put contracts, manifests, or generated packages inside the new source vault.
   - Rejected because the source vault must remain a minimal authored-input fixture rather than carrying its own compiler implementation or acceptance evidence.

3. Copy the entire Kenney Godot project into a new source vault.
   - Rejected as the target method. Kenney is evidence of the required result, not the canonical source format for future vaults.

4. Keep the workspace separate and create a minimal authored-story source boundary.
   - Accepted.

## Reason

Separation creates a testable compiler boundary. If the new source vault exposes only its authored `book*` story folders to canonical parsing, then every hierarchy, resource requirement, transform, camera, light, environment, material, primitive, collision policy, and explicit empty runtime dependency needed to reconstruct the donor must be derived through declared contracts rather than accidental access to workspace files or Godot-authored state.

This is the central Ob-Scene proof:

```text
minimal authored top-level book* input
    -> workspace-owned interpretation and validation
    -> engine-neutral package
    -> Godot adapter
    -> donor-equivalent scene
```

## Consequences

- Do not add `.obsidian/` to `/mnt/data-drive/ob-scene-workspace`.
- The workspace remains the control plane for discovery, contracts, manifests, evidence, gates, and prototypes.
- A future source vault is created separately and exposes authored material through immediate vault-root `book*` folders.
- Compiler caches, generated `.osp` packages, runtime state, forensic evidence, and decision records remain outside that source vault.
- “Make the vault-authored story the same as Kenney” means contract-equivalent reconstruction, not byte-for-byte copying of `main.tscn` or promotion of Godot classes into canonical vocabulary.
- The first equivalence target is the frozen acceptance set in the Kenney capability manifest.
- Asset location and resolution remain unresolved: the minimal source vault may declare asset identities and references without physically owning all native assets.
- The next contract-discovery artifact must map each Kenney capability to declarations admitted from top-level `book*` folders, fields derived by workspace machinery, and fields emitted into `.osp`.
- No new source vault is created by this decision; its exact location and initial story fixture require a separate explicit action.
