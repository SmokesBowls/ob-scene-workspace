# Vault/Story to Donor Equivalence — Contract Discovery Brief

Status: active discovery, non-normative

Upstream evidence:

- `../../manifests/kenney-mini-arena-capability-manifest.v0.1.yaml`
- `../../evidence/kenney-mini-arena/`
- `../../evidence/engain-vault-ingress/README.md`
- `../../docs/decisions/DECISION-0005-workspace-vault-separation.md`
- `../../docs/decisions/DECISION-0006-existing-engain-book-ingress.md`

## Problem

Define the smallest authored declaration boundary admitted from a brand-new source vault’s immediate `book*` folders that allows workspace-owned machinery to produce an engine-neutral package whose Godot realization matches the frozen Kenney acceptance facts.

```text
separate source vault
├── .obsidian/
├── book_.../
│   └── authored .md/.txt story declarations
└── book_.../
    └── authored .md/.txt story declarations

/mnt/data-drive/ob-scene-workspace
├── contracts/
├── manifests/
├── evidence/
├── gates/
└── prototypes/
```

The source vault must not depend on contracts, evidence, caches, compiler code, runtime state, or generated packages being placed beside its authored story input.

## Meaning of equivalence

“Make the vault-authored story the same as Kenney” means contract-equivalent reconstruction:

- same required scene root role;
- same six asset instances from five identities;
- same parent relationships and local transforms;
- same camera declaration;
- same directional-light declaration;
- same environment binding capability;
- same shared-material behavior;
- same generated floor dimensions and explicit collision denial;
- same explicit empty attached-script set;
- same explicit empty runtime-service/autoload set.

It does not mean:

- copying `main.tscn` into the source vault;
- requiring Godot node-class names as canonical story vocabulary;
- storing compiler output in authored `book*` folders;
- allowing the runtime to infer missing declarations;
- embedding the Ob-Scene workspace inside the vault.

## Required field-origin classification

Every future field must be classified into exactly one origin lane:

1. `vault_authored`
   - Human-authored scene intent in immediate vault-root `book*` folders.

2. `authority_resolved`
   - Identity, continuity, placement, metric, or policy data supplied by a governed authority from an authored reference.

3. `workspace_derived`
   - Deterministic values computed by validators or compiler machinery, such as dependency closure or global transforms.

4. `osp_emitted`
   - Engine-neutral package representation assembled from accepted upstream fields.

5. `adapter_derived`
   - Target-specific realization created by Godot without becoming source truth.

No field may silently move between lanes.

## Existing EngAIn ingress dependency

The first vertical slice must reuse the proven boundary in:

- `tier1/engainos/tools/vault_discovery.py`
- `tier1/engainos/tools/chapter_discovery.py`

The source vault is dynamically located by `.obsidian/`. Canonical chapter ingress then inspects only immediate vault-root directories whose names begin with `book`, case-insensitively, and admits immediate `.md`/`.txt` files. A literal nested `story/book*` tree is not compatible with the current implementation.

The real test vault refines this boundary: `book 01` is admitted, but its prose lives under `chapter 001/scene_*/scene_*.md`. Current `chapter_discovery.py` reports one book and zero chapters. Reusing vault discovery and book admission therefore does not settle post-book traversal. See `../../evidence/test-vault-source-shape/README.md`.

The separate recursive Mettaext source index is evidence-only and does not broaden canonical story authority.

## Initial capability mapping questions

| Capability | Required from top-level `book*` ingress | May be workspace-derived | Must reach `.osp` | Ownership status |
|---|---|---|---|---|
| Scene identity/root | Scene identity and root semantic role | Target node mapping | Root identity, role, transform, visibility | Unresolved |
| Hierarchy | Semantic parent relationships or an authority-resolvable equivalent | Deterministic child order and path expansion | Stable identities and parent links | Unresolved |
| Asset identity | Meaningful asset references for banner, column, tree, bricks, statue | Package resource paths and dependency closure | Resource table plus six instance references | Prospective |
| Multiplicity | Six declared instances, including two tree identities | Count assertions | Six stable instance records | Prospective |
| Placement | Local placement intent or authority references | Global transforms | Parent, local transform, coordinate/units policy | Prospective |
| Mesh/material | Asset/render identity and any intentional overrides | Surface bindings and shared-resource deduplication | Resolvable render resources and explicit null overrides | Unresolved |
| Camera | Camera intent, rig/parent, projection, FOV, clipping | Derived global transform | Complete camera record and activation intent | Unresolved |
| Directional light | Light intent, direction/rotation, energy, shadow policy | Target mapping | Complete directional-light record | Unresolved |
| Environment | Environment identity or declaration reference | Dependency closure and packaging choice | External/packaged resource identity or declarative fields | Unresolved |
| Floor primitive | Floor role, dimensions, placement, explicit collision denial | Godot primitive mapping | Engine-neutral primitive and collision policy | Unresolved |
| Scripts | Explicit empty requirement set | Nothing | `attached_scripts: []` | Unresolved |
| Runtime services | Explicit empty requirement set | Nothing | `required_runtime_services: []` | Unresolved |

This table records questions and required lanes; it is not the final source syntax.

## Fail-closed requirements

The first source contract must reject rather than guess when any required declaration cannot be resolved. At minimum:

- unknown asset identity;
- missing parent;
- duplicate instance identity;
- absent coordinate or units policy;
- malformed transform;
- missing camera clipping values;
- missing collision intent;
- unknown environment binding;
- omitted scripts field;
- omitted runtime-services field;
- incomplete dependency closure.

Explicit empty lists are valid. Missing fields are not equivalent to empty lists.

## Next proof sequence

1. Decide whether `/mnt/data-drive/test vault` is the first source fixture; do not create or restructure a vault implicitly.
2. Create only the minimal top-level `book*` authored-story structure accepted by existing EngAIn chapter discovery.
3. Freeze the post-book traversal and authored-file classification contract for the observed `book/chapter/scene` hierarchy.
4. Define one scene declaration corresponding to Mini Arena without copying `main.tscn`.
5. Map every declaration field to one frozen capability record.
6. Resolve which fields are authored, authority-resolved, or workspace-derived.
7. Define the narrow `.osp` emission boundary.
8. Add an independent gate for the deterministic acceptance counts and exact critical values.
9. Build the Godot adapter only after the package boundary passes.
10. Reconstruct outside `/mnt/data-drive/kenny`.
11. Compare the reconstruction with the frozen evidence.

## Stop conditions

Do not proceed to generalized Markdown syntax or broad adapter implementation while any of these remain unresolved:

- coordinate and units authority;
- asset identity-to-resource resolution;
- primitive ownership;
- environment packaging policy;
- material reuse policy;
- explicit source of scripts and runtime-service requirements.
