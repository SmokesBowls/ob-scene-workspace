# Ob-Scene Discovery Baseline

Observed: 2026-07-21T19:32:43-07:00
Status: production and discovery
Workspace root: `/mnt/data-drive/ob-scene-workspace`

## 1. Purpose

This document records the current Ob-Scene architecture and filesystem reality before new contracts, packages, adapters, repository moves, or assembly work begin.

It is a preservation and orientation artifact. It does not authorize component wiring, repository consolidation, or movement of the working Git repositories. Extracted ZIP-backed working copies may be modified under controlled scope because their source state remains preserved in ZIP form.

## 2. The architectural shift

Ob-Scene is now the umbrella development architecture. EngAIn and Trixel 3.2d were not discarded; they remain working machinery under a different center of gravity.

The former tendency was to treat EngAIn as the central engine and arrange the other systems around it. Ob-Scene instead makes modular scene declarations in an Obsidian vault the authoritative source from which playable scenes are compiled.

```text
Obsidian vault declaration
    -> authority and validation
    -> engine-neutral scene contract/package
    -> runtime adapter
    -> playable viewport
```

The intended system relationship is:

```text
Obsidian Vault
    -> validated modular scene
    -> Ob-Scene compiler
        -> EngAIn authorities and routing
        -> Trixel and other deterministic workers
        -> asset and resource resolution
        -> scene assembly
    -> Ob-Scene Package (.osp)
    -> Godot runtime adapter
    -> playable scene
```

Godot is not the author or owner of canonical scene truth. It proves, instantiates, simulates where authorized, and renders what it is handed.

## 3. Origin and archaeology documents

The architecture shift began in:

- `/home/mytruelove/Documents/Ob-Scene.md`

The evidence-first donor-scene archaeology sequence was developed in:

- `/home/mytruelove/Documents/ob-scene2.md`

The second document establishes the safe first vertical slice:

```text
known playable donor scene
    -> dependency inventory
    -> mirrored Obsidian story/world structure
    -> minimal empirical .osp package
    -> Godot runtime adapter
    -> reconstructed playable scene
    -> portability proof outside the donor project
```

The `.osp` package, generalized Markdown schema, and runtime adapter must not be designed from assumptions. The donor scene must first reveal the minimum facts a real scene requires.

## 4. Engine laws currently carried forward

### Law 1: Runtime never authors

Runtime may execute, simulate, interpolate, or persist authorized actions. It may not invent canonical world state.

### Law 2: Cache is transient and reconstructable

Generated cache artifacts are not primary truth. Deleting the cache must not destroy the authoritative scene declaration.

### Law 3: Generators are workers, not authorities

Trixel, asset resolvers, scene builders, and future generators accept validated inputs and produce deterministic artifacts. They do not decide canon, lore, placement, or world truth.

### Law 4: Player identity remains separate from world state

The ZW/Compatible Companion capsule carries player identity and progression. It may be mounted with a world scene at runtime, but it must not overwrite canonical world history, and world state must not absorb ownership of the player profile.

## 5. Current system and repository map

### EngAIn

Path:

`/home/mytruelove/Desktop/burdens_of_a_forgotten_past/EngAIn`

Repository state observed:

- Git working tree: yes
- Branch: `main`
- Remote: `git@github.com:SmokesBowls/EngAIn.git`
- Existing changed/untracked path count: 22

Role under Ob-Scene:

Existing authority, interpretation, continuity, validation, routing, simulation, and supporting machinery. Exact subsystem ownership must be assigned by contract rather than inferred from historical placement.

Preservation rule:

Do not move, clean, consolidate, or modify EngAIn merely to establish an Ob-Scene workspace. Its existing dirty state predates this workspace and must be preserved unless a separately approved ticket names exact files.

### Trixel 3.2d

Path:

`/home/mytruelove/Desktop/burdens_of_a_forgotten_past/trixel3.2d`

Repository state observed:

- Git working tree: yes
- Branch: `main`
- Remote: `git@github.com:SmokesBowls/trixel3.2d.git`
- Existing changed/untracked path count: 10

Role under Ob-Scene:

Geometry, topology, visual-language, provenance, terrain, or other deterministic worker capabilities according to explicit contracts. Trixel must not become scene, canon, quest, or runtime authority.

Preservation rule:

Do not move or modify Trixel merely to assemble Ob-Scene. Existing working proofs and repository history remain independent until an approved assembly strategy exists.

### Compatible Companion and ZW capsule

Path:

`/mnt/data-drive/compatible_companion-main`

Repository state observed at this extracted/local root:

- Git working tree: not detected
- Contains active implementation and evidence, including source, databases, identity key, exports, logs, replay material, UI, and verification tooling
- Extracted working copy: mutable
- Preserved ZIP located: `/mnt/data-drive/compatible_companion-main.zip`
- Additional ZIP copy located: `/mnt/data-drive/New Folder/00_INBOX_DROPZONE/compatible_companion-main.zip`

Role under Ob-Scene:

Compatible Companion is its own project. Its ZW capsule may be consumed as the player-identity interface or artifact mounted by Ob-Scene.

Working-copy boundary:

```text
Ob-Scene may consume a compatible ZW capsule.
Controlled archaeology or production may alter this extracted working copy.
The preserved ZIP remains the restoration source.
```

Changes should still be purpose-bound and documented. Do not modify the preserved ZIP source in place, and do not confuse experimentation in the extracted copy with a versioned Compatible Companion release.

### Kenney donor project

Path:

`/mnt/data-drive/kenny`

Repository state observed:

- Git working tree: not detected
- Purpose: donor fixture and empirical scene archaeology
- Extracted ZIP-backed working copy: mutable
- Preserved ZIP: `/home/mytruelove/Downloads/Starter-Kit-Basic-Scene-main.zip`
- Preserved ZIP SHA-256: `90053a01db2fb45b2856598936cb2d4d8f3b4ee91cbfe2696ec60a1adc7f7357`
- Fixture phase: frozen reference; no further exploratory mutation unless evidence must be verified

This project is now a frozen reference fixture, not the future Ob-Scene source tree. Its archaeological phase is complete. Further access should copy out or verify evidence; exploratory changes stop unless a later decision explicitly reopens the fixture. The source state remains recoverable from the preserved ZIP. The frozen inspector is:

`/mnt/data-drive/kenny/tools/inspect_scene_resources.gd`

The assembled forensic target is:

`res://scenes/main.tscn`

### Ob-Scene doctrine documents

- `/home/mytruelove/Documents/Ob-Scene.md`
- `/home/mytruelove/Documents/ob-scene2.md`

These are current architecture-origin evidence. They are not yet a versioned umbrella repository.

### ZW/ZON/AP specification material

Path:

`/home/mytruelove/ZiegelWagga`

This remains separate specification and architecture material. Its relationship to executable Compatible Companion behavior must be proven before declaring an ABI.

## 6. Storage reality

Observed filesystems:

```text
/home             99G total, 93G used, 2.5G available, 98% used
/mnt/data-drive  819G total, 370G used, 408G available, 48% used
```

Because `/home` is under severe space pressure, the neutral Ob-Scene working root is placed at:

`/mnt/data-drive/ob-scene-workspace`

This location choice is operational, not an assembly decision. It does not relocate or absorb EngAIn and Trixel.

## 7. Current production/discovery phase

Current phase:

```text
production of evidence and narrow specification artifacts
+
discovery of actual component capabilities and boundaries
```

Deferred phase:

```text
assembly, repository consolidation, component movement,
umbrella GitHub creation, and broad integration wiring
```

During production/discovery, allowed work in this neutral workspace includes:

- observational manifests;
- donor-scene forensic reports;
- narrow `.osp` capability contracts grounded in evidence;
- authority and ownership matrices with unresolved fields preserved;
- read-only component archaeology;
- independent fixtures and validation gates;
- proposed adapters that do not mutate upstream systems.

Not currently authorized:

- moving EngAIn or Trixel;
- initializing a parent Git repository around existing trees;
- copying whole systems into this workspace;
- creating Git submodules or subtree imports;
- changing EngAIn or Trixel code for convenience;
- broad runtime wiring;
- deleting caches, logs, databases, duplicate-looking files, or archives without classifying the target and preserving the restoration source;
- treating prospective ownership as settled doctrine.

## 8. Kenney donor-scene result

The Godot 4.6.1 headless probe successfully loads and inspects the assembled scene. Kenney has completed its active archaeology role and is frozen as the empirical reference fixture for the first capability manifest.

Deterministic observed counts:

```text
root Node3D:                  1
asset instances:             6
unique asset sources:        5
tree instances:              2
mesh instances:              6
cameras:                     1
directional lights:          1
world environments:          1
attached scripts:            0
project autoloads:           0
```

Observed assembly facts:

- root type: `Node3D`;
- imported assets: banner, column, tree, bricks, statue;
- tree source instantiated twice;
- every imported asset exposes a `Node3D -> MeshInstance3D` hierarchy;
- local transforms and derived global positions are inspectable;
- all six meshes use the shared `colormap.tres` material;
- environment resource: `res://scenes/main-environment.tres`;
- camera: perspective, FOV 40, near 0.05, far 4000;
- one `DirectionalLight3D`, rotation approximately `(-50, 140, 0)`, shadows enabled;
- generated floor: `CSGBox3D`, size `(100, 0.001, 100)`, collision disabled;
- no attached scripts;
- no project autoloads.

These are empirical acceptance facts for the first Ob-Scene vertical slice. They are not yet an `.osp` schema.

## 9. Contract domains exposed by the donor

### Scene assembly

Must be capable of expressing:

- root node or engine-neutral root role;
- child hierarchy;
- instanced resource identity;
- multiplicity;
- local transform;
- derived global-transform verification;
- visibility and parent relationships.

### Rendering

Must be capable of expressing:

- mesh or renderable resource identity;
- surface-material identity;
- material override policy;
- shared-resource reuse;
- camera projection and clipping;
- light type and configuration;
- environment and sky bindings.

### Physical world

Must be capable of expressing:

- generated primitive kind;
- dimensions;
- static geometry intent;
- explicit collision grant or denial;
- collision layers and masks where required.

### Runtime behavior

Must explicitly express:

- attached script requirements, including an explicit empty set;
- autoload/runtime-service requirements, including an explicit empty set;
- input requirements when a future donor requires them.

## 10. Unresolved ownership questions

The probe proves facts, not architecture ownership. The following remain intentionally unresolved:

- Who owns the engine-neutral primitive declaration represented by Godot as `CSGBox3D`?
- Which authority supplies floor dimensions and placement?
- How are external environment resources declared, validated, packaged, and resolved?
- How are shared materials identified, deduplicated, and reused?
- Which existing EngAIn authority supplies each `.osp` field?
- Which responsibilities belong to the Ob-Scene compiler versus workers?
- Which facts are vault-authored, authority-derived, compiler-derived, or adapter-derived?
- What exact Compatible Companion export constitutes the stable ZW capsule boundary?

Until contracts settle these questions, ownership labels must remain `prospective` or `unresolved`.

## 11. Required manifest shape

The next specification artifact should preserve three separate layers:

```yaml
observed_fact:
  # Empirical donor-scene evidence.

required_contract_expression:
  # Engine-neutral capability needed to reproduce or validate the fact.

prospective_owner:
  # Candidate declarer, validator, compiler, worker, router, and consumer.
  # Unproven assignments remain unresolved.
```

Do not collapse those layers. In particular:

```text
Godot representation != canonical Ob-Scene representation
observed behavior != ownership proof
resource reuse != deduplication policy
zero scripts != accidentally omitted scripts field
zero autoloads != unknown autoload state
```

## 12. Future repository assembly decision

No Ob-Scene umbrella GitHub repository exists at this time.

A future assembly phase may choose a monorepo, manifest-based workspace, Git submodules, package dependencies, or another preservation-safe topology. That decision must account for:

- independent repository histories and remotes;
- existing dirty working trees;
- disk-space pressure;
- databases, identity keys, logs, caches, and generated artifacts;
- content ownership versus open framework code;
- exact component mutation boundaries;
- reproducible builds and dependency pins.

No existing directory should be moved into a new root until that assembly contract is approved.

## 13. Workspace and source-vault separation

The neutral workspace is deliberately not an Obsidian vault. It is the development control plane. A separate future source vault will expose authored story through immediate vault-root folders whose names begin with `book`, matching the existing EngAIn chapter-discovery boundary.

```text
/mnt/data-drive/ob-scene-workspace
    contracts, manifests, evidence, decisions, gates, prototypes
    not a vault

separate source vault
    immediate book* folders
    authored .md/.txt story input only
```

The workspace must prove how declarations admitted through top-level `book*` folders reconstruct the frozen Kenney capability set without depending on neighboring development artifacts. Generated packages, caches, runtime state, and evidence remain outside the source vault.

## 14. Test-vault source-shape discovery

`/mnt/data-drive/test vault` is a valid Obsidian vault with a top-level `book 01` folder. Its prose is nested as `book 01/chapter 001/scene_*/scene_*.md`. Existing EngAIn vault discovery finds the vault and book admission finds `book 01`, but current chapter discovery reports zero chapters because it only reads immediate files beneath the book directory.

The recursive evidence-only source index finds all scene files but also admits `Welcome.md` and generated `scene_01_analysis.md`. Therefore post-book recursive traversal and authored-versus-generated file classification are active contract gaps; neither may be solved by treating every recursive Markdown file as canonical story input.

## 15. Current invariant

```text
Work from /mnt/data-drive/ob-scene-workspace.
Keep that workspace outside Obsidian vault boundaries.
Treat a separate source vault’s immediate `book*` folders as the minimal authored ingress.
Observe existing systems in place.
Write new Ob-Scene discovery and contract artifacts only in the neutral workspace.
Do not move, absorb, or clean the EngAIn and Trixel repositories during discovery.
Use ZIP-backed extracted directories as controlled mutable working copies.
Let empirical fixtures define the narrow first package.
Defer repository assembly until the assembly phase.
```
