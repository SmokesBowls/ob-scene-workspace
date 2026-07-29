# Godot Adapter v0.1 — Remaining TODO

> For Hermes: resume from `/mnt/data-drive/ob-scene-workspace`, preserve TDD, and do not grant acceptance until the independent review passes.

Goal: close the ten fail-closed evidence holes found by independent review without expanding adapter scope or touching the frozen donor.

Architecture: Godot constructs and observes the realized scene; the Python gate independently pins inputs and judges emitted evidence. Declaration-derived evidence may remain as a secondary check, but it cannot substitute for recursive runtime observation.

Tech stack: Python 3, pytest, Godot 4.6.1, GDScript, X11 visual gate.

## Status legend

```text
[x] complete
[>] current work
[ ] pending
```

## Resume checklist

- [ ] `cd /mnt/data-drive/ob-scene-workspace`
- [ ] Read `docs/session-handoffs/2026-07-22-godot-adapter-v0.1/START_HERE.md`.
- [ ] Run `python -m pytest -q` and verify the expected baseline is still 44 passed / 2 failed.
- [ ] If the result differs, investigate before editing; do not overwrite the baseline silently.
- [ ] Confirm `/mnt/data-drive/kenny` remains the frozen donor and do not edit it.

## Task 1 — Wire independent normalized package acceptance

Files:

- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] After `osp_gate.validate_package_files(...)`, compare `osp_result["normalized_sha256"]` with `ACCEPTED_OSP_NORMALIZED_SHA256`.
- [ ] Raise `GodotAdapterValidationError` on mismatch before `_ensure_import_cache(...)` executes.
- [ ] Add or strengthen a toxic test that supplies semantically changed package data and proves Godot is never called.
- [ ] Run the narrow normalized-pin test and verify PASS.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'normalized_package_pin or package_drift' -q
```

## Task 2 — Wire independent fixture-resource hash pins

Files:

- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Call `_validate_fixture_hash_pins(workspace, fixture_root)` after mount/path validation and before Godot import.
- [ ] Add a toxic test using a copied fixture root with one changed resource byte.
- [ ] Prove rejection occurs before `_ensure_import_cache(...)` or `_run_adapter(...)`.
- [ ] Keep all fourteen independent constants literal; do not derive expected hashes from live donor files.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'fixture_resource or wrong_fixture_root' -q
```

## Task 3 — Enforce donor immutability inside the gate

Files:

- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Capture `_donor_snapshot(...)` immediately before any Godot import/runtime invocation.
- [ ] Execute import and runtime validation under fail-closed cleanup/control flow.
- [ ] Capture the donor snapshot after Godot exits.
- [ ] Reject any mode, size, mtime, ctime, or SHA-256 difference.
- [ ] Ensure post-run mutation detection also runs when Godot returns an error.
- [ ] Preserve the original Godot error while also reporting donor mutation if both occur.
- [ ] Add a toxic unit test with a mocked runner that mutates a copied donor file.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'mutate_frozen_donor or donor' -q
```

## Task 4 — Add recursive runtime census

Files:

- Modify: `adapters/godot-4/osp_loader.gd`
- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Add one recursive traversal over `scene_root` and all descendants.
- [ ] Count observed functional classes independently of the package declaration loop.
- [ ] Distinguish the six declared asset-instance scene roots from their imported mesh children using observed node identity/path/metadata carefully; do not count every nested `Node3D` as an asset instance.
- [ ] Count `Camera3D`, `DirectionalLight3D`, `WorldEnvironment`, generated primitive realization, collision nodes, and scripts from actual objects.
- [ ] Emit a separate `recursive_runtime_counts` object.
- [ ] Compare it to exact accepted values in Python.
- [ ] Set `recursive_runtime_count_match=true` only after comparison succeeds.
- [ ] Add a toxic test that tampers the report with an extra functional node count and proves rejection.

Structural RED to close:

```text
KeyError: recursive_runtime_count_match
```

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py::test_structural_adapter_gate_reconstructs_frozen_fixture -q
```

## Task 5 — Prove observed asset scene-file bindings

Files:

- Modify: `adapters/godot-4/osp_loader.gd`
- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Report `scene_file_path` from each instantiated asset scene root.
- [ ] Build the expected `res://` resource path mechanically from each package resource URI.
- [ ] Compare every declared asset-instance ID to its observed scene path.
- [ ] Reject missing, empty, substituted, or unexpected paths.
- [ ] Emit `asset_scene_path_match=true` only after the independent comparison.
- [ ] Retain `osp_resource_id` metadata evidence as secondary evidence only.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'asset_scene_path or structural_adapter' -q
```

## Task 6 — Deny every model surface override

Files:

- Modify: `adapters/godot-4/osp_loader.gd`
- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] For every model `MeshInstance3D`, retain the existing `material_override` check.
- [ ] For every surface index, inspect `get_surface_override_material(surface_index)`.
- [ ] Emit `surface_override_count` separately from `material_override_count`.
- [ ] Require both counts to equal zero.
- [ ] Add report-tampering toxic coverage for nonzero surface override count.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'surface_override or structural_adapter' -q
```

## Task 7 — Observe trusted scripts and runtime autoload/service state

Files:

- Modify: `adapters/godot-4/main.gd`
- Modify: `adapters/godot-4/osp_loader.gd`
- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Replace literal `trusted_adapter_script_count: 2` with evidence derived from actual loaded trusted adapter script objects/instances.
- [ ] Keep trusted adapter scripts distinct from scripts attached beneath the package-created scene root.
- [ ] Inspect root/runtime autoload children or project autoload configuration explicitly.
- [ ] Emit `runtime_autoload_count=0`.
- [ ] Continue requiring package-authored script count and required package service count to equal zero.
- [ ] Reject any nonzero runtime autoload count.
- [ ] Add toxic report-tampering tests.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'autoload or trusted_adapter or structural_adapter' -q
```

## Task 8 — Prove the declared camera is the root viewport’s active camera

Files:

- Modify: `adapters/godot-4/main.gd`
- Possibly modify: `adapters/godot-4/osp_loader.gd` only to expose the declared camera reference safely
- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] After attaching `scene_root` to `get_root()`, wait until the camera can become active.
- [ ] Obtain the root viewport’s active `Camera3D`.
- [ ] Compare object identity to declared `camera.main`, not merely path text or `current=true`.
- [ ] Emit `active_camera_is_declared=true` before visual capture.
- [ ] Reject false/missing evidence structurally and visually.
- [ ] Add toxic report-tampering coverage.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py -k 'active_camera or structural_adapter' -q
```

## Task 9 — Add geometry-dependent two-frame visual proof

Files:

- Modify: `adapters/godot-4/main.gd`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Capture the normal declared frame after rendering completes.
- [ ] Temporarily hide only declared geometry: six asset-instance roots and the generated floor primitive.
- [ ] Preserve camera, light, environment, hierarchy, transforms, and package data unchanged.
- [ ] Wait for a completed geometry-hidden frame.
- [ ] Capture the second image.
- [ ] Restore original geometry visibility before emitting the report or returning an error.
- [ ] Compare identical sample coordinates with a deterministic RGB-distance tolerance.
- [ ] Emit `geometry_difference_sample_count`.
- [ ] Require at least 16 differing samples.
- [ ] Ensure cleanup/restoration occurs on all paths.

Visual RED to close:

```text
KeyError: geometry_difference_sample_count
```

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py::test_visual_adapter_gate_renders_nonuniform_frame -q
```

## Task 10 — Require exact 960 x 540 output

Files:

- Modify: `gates/validate_godot_adapter_v0_1.py`
- Test: `tests/test_godot_adapter_v0_1.py`

Steps:

- [ ] Replace the minimum-size condition with exact equality for 960 x 540.
- [ ] Keep the toxic width-961 test.
- [ ] Add height drift coverage if absent.
- [ ] Use a clear fail-closed dimensions error.

Command:

```bash
python -m pytest tests/test_godot_adapter_v0_1.py::test_visual_adapter_gate_renders_nonuniform_frame -q
```

## Task 11 — Update adapter documentation to match implemented facts

Files:

- Modify: `adapters/godot-4/README.md`

Only after Tasks 1–10 are GREEN:

- [ ] Document independent normalized and resource hash pins.
- [ ] Document donor before/after immutability enforcement.
- [ ] Document recursive runtime census.
- [ ] Document observed `scene_file_path` evidence.
- [ ] Document both material-override levels.
- [ ] Document observed trusted script and autoload counts.
- [ ] Document active-camera identity proof.
- [ ] Replace “at least 640 x 360” with exact 960 x 540.
- [ ] Document the geometry-hidden comparison and threshold.
- [ ] Preserve the “rendering is evidence, not authority” invariant.
- [ ] Continue labeling the adapter unaccepted until final review passes.

## Task 12 — Run final gates and independent review

Run in this order:

```bash
cd /mnt/data-drive/ob-scene-workspace

python -m pytest tests/test_godot_adapter_v0_1.py -q
python gates/validate_godot_adapter_v0_1.py --no-visual
python gates/validate_godot_adapter_v0_1.py
python -m pytest -q
```

Required outcomes:

- [ ] Adapter tests: all pass.
- [ ] Structural gate: machine-readable `valid: true`.
- [ ] Visual gate: exact 960 x 540 and geometry delta >= 16.
- [ ] Full suite: all pass, no skipped required X11 proof.
- [ ] Donor snapshot unchanged before/after both gate modes.
- [ ] No Godot `SCRIPT ERROR:`, `ERROR:`, or adapter error markers.
- [ ] Static scope check confirms no forbidden systems.
- [ ] Independent reviewer inspects the implementation rather than trusting the author’s summary.
- [ ] Reviewer returns explicit PASS.

## Task 13 — Record closure evidence

Files:

- Create a dated closure report under `docs/session-handoffs/` or `evidence/kenney-mini-arena/`.

Record:

- [ ] exact commands;
- [ ] exact pass/fail counts;
- [ ] normalized and raw package hashes;
- [ ] exact recursive runtime counts;
- [ ] exact visual metrics;
- [ ] exact donor before/after comparison result;
- [ ] static safety result;
- [ ] independent reviewer verdict;
- [ ] filesystem/Git status truthfully (workspace is currently not a Git repo).

Only then change status from:

```text
FUNCTIONING, NOT ACCEPTED
```

to:

```text
ACCEPTED
```

## Do-not-touch list

```text
/mnt/data-drive/kenny/**
EngAIn repositories
Trixel repositories
ZiegelWagga/ZW
ZON rendering
legacy authority/render files outside this bounded adapter work unit
```

No moves, renames, deletes, broad symlinks, runtime wiring, collision, controls, quests, semantic extraction, or canon mutation are authorized by this TODO.
