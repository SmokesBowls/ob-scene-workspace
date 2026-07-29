# Godot 4 Adapter v0.1

Status: first trusted execution adapter for `.osp v0.1`
Scope: frozen Kenney Mini Arena reconstruction only
Project root: `/mnt/data-drive/ob-scene-workspace/adapters/godot-4`

## Boundary

```text
Package carries world declaration
        ↓
Adapter contains trusted execution machinery
        ↓
Runtime scene contains no package-authored scripts
```

The adapter is an interpreter of an already accepted package. Its loader code is trusted adapter machinery; it is not part of `attached_scripts` and is not declared by the package.

The empty package field:

```json
"attached_scripts": []
```

means that the compiled world requires no authored scene scripts. It does not prohibit `main.gd` or `osp_loader.gd` from implementing the trusted adapter boundary.

Trusted adapter machinery does not grant the adapter canon authority. Godot may embody the accepted declaration and report what it built. It may not rewrite package facts, promote runtime observations, or author world state.

## Inputs

The adapter consumes only:

- the hash-pinned `fixtures/kenney-mini-arena/mini_arena.osp.json` package;
- its independently pinned acceptance data;
- the frozen Kenney fixture resources mounted read-only into the Godot project.

The Python gate validates `.osp v0.1` before Godot starts. It then hashes the exact package bytes and passes that raw SHA-256 to Godot. `osp_loader.gd` first requires that supplied value to equal its independent frozen-fixture pin, then reads the package once, hashes those same bytes, rejects any mismatch, and parses only the already-hashed buffer. A caller cannot self-authorize changed package bytes by supplying their new hash.

The normalized OSP hash proves accepted package semantics. The raw package hash binds the Python validator invocation to the exact bytes consumed by Godot.

## Fixture resource mounts

Godot imports resources only inside a project resource root. Broad directory symlinks are prohibited because Godot can rewrite source-adjacent `.import` metadata through them. The adapter instead uses local mount directories containing file-scoped symlinks for only the declared resources and their one texture dependency:

```text
sample/Mini Arena/Models/GLB format/
    banner.glb     -> frozen donor file
    column.glb     -> frozen donor file
    tree.glb       -> frozen donor file
    bricks.glb     -> frozen donor file
    statue.glb     -> frozen donor file
    colormap.tres  -> frozen donor file
    Textures/colormap.png -> frozen donor file

scenes/main-environment.tres -> frozen donor file
```

The six required `.import` sidecars are exact local copies of the donor import settings. They preserve the established shared-material import mapping while ensuring any Godot metadata refresh occurs only in the external workspace. The gate verifies their bytes against the frozen donor before import.

These are resource mounts, not authority transfers. The gate resolves every individual link and requires its target to be under the supplied frozen fixture root before starting Godot. Neither mount root is allowed to be a symlink.

Godot's generated `.godot/` directory is a transient import cache. It is deterministically reconstructable and is not source, canon, package content, or fixture evidence.

`fixture://kenney-mini-arena/...` locators resolve mechanically as follows:

```text
models/*       -> res://sample/Mini Arena/Models/GLB format/*
materials/*    -> res://sample/Mini Arena/Models/GLB format/*
environments/* -> res://scenes/*
```

The adapter does not search the filesystem or invent fallback assets.

## Responsibilities

The adapter performs only:

1. read exact package bytes;
2. verify the gate-supplied raw SHA-256;
3. parse the accepted JSON;
4. resolve all seven fixture resource identities;
5. create one declared scene root;
6. create groups and the declared parent hierarchy;
7. apply package-local YXZ transforms;
8. instantiate six `PackedScene` model resources;
9. verify all model surfaces use the one declared shared material;
10. create the neutral `box` floor as a `BoxMesh` realization;
11. create the perspective camera;
12. create the directional light;
13. bind the environment;
14. render through the declared primary camera;
15. emit deterministic structural and visual proof data in explicit gate mode.

The adapter does not apply a Godot material override to the imported model instances. Their imported surfaces resolve to the shared `material.colormap` resource, preserving the package distinction between a shared material binding and an explicit override.

The neutral primitive:

```text
kind: box
```

is realized as a Godot `BoxMesh`. No `CSGBox3D` is admitted to package vocabulary.

Collision remains denied. The adapter creates no collision node or collision shape.

## Exact acceptance

The gate requires:

```text
scene roots:              1
asset instances:          6
unique asset identities:  5
tree instances:           2
cameras:                   1
directional lights:        1
environments:              1
generated primitives:      1
package-authored scripts:  0
required runtime services: 0
collision nodes:           0
shared material identities: 1
material overrides:        0
trusted adapter scripts:   2
```

It also compares the realized parent map and every local position, YXZ rotation, and scale against the accepted package.

## Structural gate

Run without a display:

```bash
cd /mnt/data-drive/ob-scene-workspace
python gates/validate_godot_adapter_v0_1.py --no-visual
```

This validates OSP acceptance, resource mounts, imports, construction, hierarchy, transforms, resources, class realizations, script/service closure, material sharing, and collision denial.

## Visual gate

On the available X11 session:

```bash
cd /mnt/data-drive/ob-scene-workspace
python gates/validate_godot_adapter_v0_1.py
```

The visual gate waits for completed frames, reads the root viewport image without saving it, and requires:

- at least 640×360 pixels;
- at least eight sampled colors;
- a non-background scene footprint.

The image is diagnostic evidence only. Rendering does not become canon acceptance.

## Interactive launch

First obtain the accepted raw package hash from the gate output. Then launch:

```bash
cd /mnt/data-drive/ob-scene-workspace/adapters/godot-4
godot \
  --path . \
  --rendering-method gl_compatibility \
  --script res://main.gd \
  -- \
  --osp-path=/mnt/data-drive/ob-scene-workspace/fixtures/kenney-mini-arena/mini_arena.osp.json \
  --expected-raw-sha256=<RAW_SHA256_FROM_GATE>
```

Without `--adapter-gate`, the runtime remains open. Process termination is allowed only in explicit gate mode.

## Explicit exclusions

This adapter does not contain or invoke:

- authored-content interpretation;
- source-vault discovery;
- semantic extraction;
- EngAIn routing;
- ZW mounting;
- input or character controllers;
- collision construction;
- mission or dialogue systems;
- runtime or timeline state writes;
- terrain generators;
- generalized package versions;
- Godot scene-file emission.

## Failure policy

Any missing file, wrong mount, package hash drift, unsupported URI, unresolved resource, wrong resource kind, unsupported node kind, hierarchy failure, transform-policy mismatch, material mismatch, non-empty package script/service set, runtime error, structural-count mismatch, or visual-proof failure blocks acceptance.

No partial runtime scene is retained after rejection.

## Final invariant

```text
The package declares the world.
The trusted adapter embodies the accepted declaration.
The runtime scene carries no package-authored scripts.
Godot rendering supplies evidence, not authority.
```
