# Godot Adapter v0.1 — Session Handoff

Recorded: 2026-07-22T07:12:24-07:00

## Begin here next session

Open a terminal in the non-vault control-plane workspace:

```bash
cd /mnt/data-drive/ob-scene-workspace
```

Then read:

```bash
sed -n '1,260p' docs/session-handoffs/2026-07-22-godot-adapter-v0.1/START_HERE.md
sed -n '1,260p' docs/session-handoffs/2026-07-22-godot-adapter-v0.1/TODO.md
```

Primary workspace:

```text
/mnt/data-drive/ob-scene-workspace
```

Frozen donor/reference fixture — do not edit:

```text
/mnt/data-drive/kenny
```

Important repository note: `/mnt/data-drive/ob-scene-workspace` is currently not a Git repository. `git status` fails at the `/mnt` filesystem boundary. Do not claim commits, clean status, or tracked diffs unless Git is deliberately initialized or the correct repository root is identified later.

## Current truthful status

```text
Godot adapter implementation:        FUNCTIONING
Structural reconstruction:           DEMONSTRATED
Visual rendering:                    DEMONSTRATED
Frozen donor byte equivalence:       PASS (53 files checked previously)
Current full pytest run:              44 PASS, 2 FAIL
Independent final review:            FAIL / blocking findings remain
Final adapter acceptance:            NOT GRANTED
```

The two current failures are intentional RED acceptance tests for evidence that has not yet been implemented:

```text
tests/test_godot_adapter_v0_1.py::test_structural_adapter_gate_reconstructs_frozen_fixture
  KeyError: recursive_runtime_count_match

tests/test_godot_adapter_v0_1.py::test_visual_adapter_gate_renders_nonuniform_frame
  KeyError: geometry_difference_sample_count
```

Current reproduction:

```bash
cd /mnt/data-drive/ob-scene-workspace
python -m pytest -q
```

Observed on 2026-07-22:

```text
2 failed, 44 passed in 20.24s
```

Narrow reproduction:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -q
```

Observed:

```text
2 failed, 11 passed in 19.09s
```

Do not describe the earlier `44 passed` result as current acceptance. It predates the added toxic tests and is stale.

## Work-unit goal

Provide the smallest trusted Godot 4 interpreter for the accepted, frozen Kenney Mini Arena `.osp v0.1` package while preserving this authority direction:

```text
accepted package declaration
        -> trusted Godot adapter
        -> passive runtime realization and evidence
```

Godot does not own canon. Runtime observations do not promote themselves into package facts.

## Implemented files

```text
adapters/godot-4/README.md
adapters/godot-4/project.godot
adapters/godot-4/main.gd
adapters/godot-4/osp_loader.gd
gates/validate_godot_adapter_v0_1.py
tests/test_godot_adapter_v0_1.py
```

The adapter project also contains local fixture-mount directories and transient `.godot/` import/cache data.

## Implemented runtime behavior

The adapter currently:

- validates `.osp v0.1` before invoking Godot;
- pins the exact raw package bytes independently inside `osp_loader.gd`;
- rejects attempts to self-authorize changed package bytes with a caller-supplied changed hash;
- resolves seven declared resource identities;
- instantiates six model scenes from five unique model identities;
- creates the declared root, groups, and parent hierarchy;
- applies local position, YXZ rotation, scale, and visibility;
- creates the floor as a neutral `BoxMesh`;
- creates one perspective camera and makes it current;
- creates one directional light;
- binds one `WorldEnvironment` to the declared environment resource;
- verifies imported model surfaces use the shared material;
- creates no collision nodes;
- attaches no package-authored scripts;
- requires no package runtime services;
- emits machine-readable structural evidence;
- produces a 960 x 540 visual frame under X11;
- quits only in explicit adapter-gate mode.

## Proven structural result before review hardening

```text
scene roots:                 1
asset instances:             6
unique asset identities:     5
tree instances:              2
cameras:                     1
directional lights:          1
environments:                1
generated primitives:        1
package-authored scripts:    0
required runtime services:   0
collision nodes:             0
shared material identities:  1
material overrides:          0
trusted adapter scripts:     2
```

The earlier gate also reported true for hierarchy, local transforms, visibility, declared resource bindings, primitive state, camera state, light state, and environment binding. These remain useful demonstrations, but several are not yet independent enough for final acceptance.

## Package identity

```text
Accepted normalized OSP SHA-256:
102f450e52e32cae3ec320aad918c51d22254353acef03ff0265cdc3715a7589

Accepted raw package SHA-256:
1b8d3077dea1dba5d455752027d390504555c780527309974fc44d62fbbf242c
```

The normalized pin now exists in the Python adapter gate as `ACCEPTED_OSP_NORMALIZED_SHA256`. The raw pin remains independently enforced in Godot.

## Fixture-mount safety correction already made

The first mount design broadly linked donor directories into the Godot project:

```text
sample -> donor/sample
scenes -> donor/scenes
```

That was unsafe. Godot could refresh donor-side `.import` metadata through broad directory symlinks. Donor bytes remained equal, but metadata timestamps changed.

The broad symlinks were removed. The donor metadata timestamps were restored from the original ZIP. The adapter now uses local directories with only these eight file-scoped resource symlinks:

```text
banner.glb
column.glb
tree.glb
bricks.glb
statue.glb
colormap.tres
Textures/colormap.png
main-environment.tres
```

The six required `.import` sidecars are local copied files, not symlinks. Godot may refresh workspace-local metadata without writing through to the frozen donor.

Do not regress to broad donor directory symlinks.

## Independent review findings and present implementation state

### 1. Independent fixture-resource pins

Status: constants and helper exist; call is not yet wired into `validate_adapter()`.

Already present in `gates/validate_godot_adapter_v0_1.py`:

- `ACCEPTED_FIXTURE_SHA256`
- `_pinned_paths(...)`
- `_validate_fixture_hash_pins(...)`

The constant covers eight donor resource files and six local `.import` sidecars. The unit test for the independent constants currently passes.

Required next step: call `_validate_fixture_hash_pins(workspace, fixture_root)` before any Godot import/runtime action.

### 2. Donor before/after immutability enforcement

Status: snapshot helper exists; enforcement is not wired.

Already present:

- `_donor_snapshot(...)`, capturing mode, size, mtime ns, ctime ns, and SHA-256.

Required next step: take the donor snapshot before `_ensure_import_cache(...)`, run import/runtime inside fail-closed control flow, take a second snapshot afterward, and reject any difference. Ensure the post-run comparison is performed even when Godot fails, without masking the primary error.

### 3. Recursive realized-runtime counts

Status: missing.

`osp_loader.gd::_build_report()` currently derives most counts while iterating package declarations. That cannot independently detect embedded or undeclared functional nodes.

Required next step: recursively traverse the realized runtime tree and emit observed counts for scene roots/asset containers/cameras/directional lights/environment bindings/generated primitives/collision nodes/scripts and any other accepted functional classes. The Python gate must compare observed recursive counts with the accepted exact values and set:

```text
recursive_runtime_count_match=true
```

### 4. Observed asset scene paths

Status: missing.

The current `asset_resource_bindings` report reads `osp_resource_id` metadata copied from the declaration. This is partially tautological.

Required next step: for each declared asset-instance container, report its observed `scene_file_path` and compare it to the expected mechanically resolved `res://...` path. Emit and validate:

```text
asset_scene_path_match=true
```

Keep the declaration-metadata check if useful, but do not use it as the sole binding proof.

### 5. Per-surface override denial

Status: missing.

`osp_loader.gd` checks `MeshInstance3D.material_override`, but does not count `get_surface_override_material(surface_index)`.

Required next step: inspect every surface override slot on every imported model mesh. Emit:

```text
surface_override_count=0
```

Fail closed if any surface-level override exists.

### 6. Observed trusted scripts and runtime services/autoloads

Status: missing/partially hardcoded.

`trusted_adapter_script_count` is currently the literal `2`. `required_runtime_service_count` comes from the package declaration. Neither independently observes runtime service state.

Required next step:

- derive trusted adapter script count from the actual trusted script objects/instances;
- explicitly inspect runtime/root autoload state;
- emit `runtime_autoload_count=0`;
- retain exact package-authored script count zero.

Do not mistake imported resource scripts for trusted adapter machinery. Keep package-authored scripts and trusted adapter scripts as separate evidence classes.

### 7. Active root-viewport camera identity

Status: missing.

`camera.current` is reported, but final visual acceptance must prove:

```text
root viewport active camera == declared camera.main
```

Required next step: after the scene root is attached to the root viewport and before capture, query `get_root().get_camera_3d()` (or the correct Godot 4.6.1 equivalent), compare object identity with the declared runtime camera, and emit:

```text
active_camera_is_declared=true
```

This likely belongs in `main.gd`, because `_build_report()` runs before `scene_root` is attached to the root viewport.

### 8. Geometry-dependent visual proof

Status: missing and one current RED failure.

The present visual proof measures variation and non-background pixels. A sky/environment gradient could satisfy those metrics without declared geometry.

Required next step:

1. render the ordinary declared scene;
2. hide only declared geometry (asset instances and generated primitive), preserving camera/light/environment;
3. render a second frame;
4. restore visibility;
5. sample corresponding pixels and count differences above a deterministic tolerance;
6. emit `geometry_difference_sample_count`;
7. require at least 16 changed samples.

Do not mutate package data or rebuild geometry for this test. This is diagnostic visibility manipulation only.

### 9. Exact visual dimensions

Status: test exists; gate still uses minimum dimensions.

Current `project.godot` yields 960 x 540, but `_validate_runtime_report()` currently accepts any width >= 640 and height >= 360.

Required next step: require exactly:

```text
width == 960
height == 540
```

The existing toxic test mutates width to 961 and expects a dimensions failure.

### 10. Independent normalized package pin

Status: constant and test exist; comparison is not yet wired.

Already present:

```text
ACCEPTED_OSP_NORMALIZED_SHA256 = 102f450e...
```

Required next step: immediately after `osp_gate.validate_package_files(...)`, compare `osp_result["normalized_sha256"]` to this constant and fail closed before Godot starts on mismatch.

## Known stale documentation

`adapters/godot-4/README.md` currently says visual acceptance requires “at least 640 x 360 pixels.” That must be updated only after the exact 960 x 540 gate is implemented. It should also document geometry-difference proof, recursive observed counts, active-camera identity, independent fixture pins, and before/after donor immutability once those behaviors are real.

Do not document pending behavior as already accepted.

## Hard scope boundaries

Allowed remaining changes are bounded to:

```text
adapters/godot-4/main.gd
adapters/godot-4/osp_loader.gd
adapters/godot-4/README.md
gates/validate_godot_adapter_v0_1.py
tests/test_godot_adapter_v0_1.py
```

Do not introduce:

- EngAIn wiring;
- ZiegelWagga/ZW mounting;
- ZON rendering changes;
- Trixel geometry or topology work;
- player/input controllers;
- collision generation;
- quests, dialogue, or missions;
- Markdown interpretation;
- source-vault discovery;
- runtime/canon state mutation;
- package-authored scripts;
- autoload runtime services;
- generalized OSP versions;
- broad fixture symlinks;
- edits to `/mnt/data-drive/kenny`.

## Final acceptance sequence

The work unit is not complete until all of the following are true:

1. targeted RED tests are made GREEN without weakening assertions;
2. structural gate passes headlessly;
3. visual gate passes through the available X11 display;
4. full pytest passes with no failures;
5. donor before/after snapshot is unchanged during the gate itself;
6. static forbidden-scope checks pass;
7. an independent fail-closed review returns PASS;
8. exact commands and outputs are recorded;
9. `adapters/godot-4/README.md` matches real implemented behavior;
10. acceptance is explicitly stated only after all gates pass.

Until then, use this status:

```text
FUNCTIONING, NOT ACCEPTED
```
