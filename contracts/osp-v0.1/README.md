# Ob-Scene Package v0.1

Status: first empirical package contract
Scope: frozen Kenney Mini Arena vertical slice only
Schema: `ob_scene_package.v0.1.schema.json`

## Purpose

`.osp v0.1` freezes the boundary between accepted upstream scene knowledge and an engine-neutral compiled scene package.

```text
accepted EngAIn scene knowledge
    -> Ob-Scene compilation boundary
    -> validated .osp v0.1 package
    -> future passive adapter
```

This version is not a universal package format. It expresses only the capabilities proven by the frozen Kenney fixture:

- exactly one scene root;
- stable hierarchy and parent identities;
- six asset instances from five model identities;
- explicit local transforms;
- one generated box floor with explicit collision denial;
- one perspective camera and camera rig;
- one directional light;
- one environment binding;
- one shared-material identity reused by all six model instances;
- explicit closed-world attached-script and runtime-service sets.

Governing workspace inputs used to bound v0.1:

- `../../manifests/kenney-mini-arena-capability-manifest.v0.1.yaml` — observational, non-canonical capability evidence;
- `../vault-story-donor-equivalence/README.md` — active, non-normative discovery constraints.

This README and its JSON Schema make the concrete v0.1 package choice. They do not promote either governing input beyond the authority status declared in that input.

The frozen Godot project and transcripts are evidence and context. They do not replace these workspace contracts, and the validation gate does not read `main.tscn`.

## Authority boundary

### EngAIn and the source vault

EngAIn discovers the Obsidian vault and admits authored material through its existing vault/book ingress. Upstream authorities decide which scene knowledge is accepted. `.osp v0.1` does not parse prose, promote AI output, decide canon, or mutate the vault.

### Ob-Scene workspace

`/mnt/data-drive/ob-scene-workspace` owns this contract, fixture package, acceptance counts, validation gate, tests, and compilation experiments. The workspace is not an Obsidian vault.

### `.osp v0.1`

A conforming package is a compiled artifact. It may carry accepted scene declarations and deterministic compiler products. Conformance proves only that the package satisfies this mechanical contract and any supplied acceptance fixture. It does not prove canon approval, runtime admission, or visual equivalence.

### Future adapters

An adapter may realize neutral package concepts in a target engine. It must not rewrite package authority. For example:

```text
OSP primitive kind: box
    -> possible Godot realization: CSGBox3D
```

`CSGBox3D` is not permitted as the canonical primitive kind.

## Field origins

Every package field must have one upstream origin class even though v0.1 does not yet serialize provenance per field:

- `vault_authored` — human-authored scene intent accepted from the source vault;
- `authority_resolved` — identities, placement, metrics, or policy resolved by governed EngAIn authorities;
- `workspace_derived` — deterministic values such as resource closure or normalized hashes;
- `osp_emitted` — the engine-neutral package representation;
- `adapter_derived` — target-specific realization, excluded from this package.

A later compiler must not silently move a field between origin classes.

## Package structure

### Coordinate system

The package declares handedness, up and forward axes, linear unit, and angle unit. Every transform contains:

```json
{
  "position": [0.0, 0.0, 0.0],
  "rotation": {
    "representation": "euler_degrees",
    "order": "YXZ",
    "degrees": [0.0, 0.0, 0.0]
  },
  "scale": [1.0, 1.0, 1.0]
}
```

Rotation order is explicit; consumers must not infer one. This narrow v0.1 permits only `YXZ`, using column vectors and intrinsic Euler rotation:

```text
M_local  = T * R_Y * R_X * R_Z * S
M_global = M_parent * M_local
```

### Resources

`resources` is a deterministic identity table. Resource references elsewhere in the package resolve by ID. Resource entries declare:

- stable ID;
- capability kind: `model`, `material`, or `environment`;
- non-empty URI;
- dependency IDs.

The Kenney fixture uses `fixture://` URIs to preserve external donor-resource bindings without promoting donor filesystem paths into package ontology. v0.1 validates internal resource identity and dependency closure. It does not fetch, copy, hash, or decode resource payloads.

For each model instance, the selected shared-material binding must also appear in that model resource's declared dependency list. All v0.1 model instances must reuse exactly one shared-material identity.

### Scene root and nodes

A package contains one explicit root and a flat, ordered node table with parent IDs. Permitted v0.1 node kinds are:

- `group`;
- `asset_instance`;
- `primitive`;
- `camera`;
- `directional_light`;
- `environment_binding`.

The ordered table preserves deterministic assembly order. Parent references define hierarchy. The gate rejects duplicate IDs, unknown parents, and cycles.

### Materials

Each asset instance explicitly declares a shared material binding and an explicit material override field. `null` means confirmed no override; omission is invalid. The Kenney fixture binds all six instances to `material.colormap` and preserves six explicit null overrides.

### Primitive and collision intent

The floor is represented neutrally:

```json
{
  "kind": "box",
  "dimensions": [100.0, 0.001, 100.0],
  "collision": {
    "enabled": false,
    "layer": 1,
    "mask": 1
  },
  "material_binding_id": null
}
```

Geometry does not imply collision. The collision object is mandatory whether collision is granted or denied.

Because this first empirical version expresses only the frozen Kenney proof, v0.1 permits the `floor` primitive role and explicit collision denial only. A later version may generalize roles or collision grants under a new contract.

### Closed-world runtime requirements

Both fields are mandatory:

```json
{
  "attached_scripts": [],
  "required_runtime_services": []
}
```

Missing is not equivalent to empty. The Kenney fixture requires both counts to remain zero.

This narrow v0.1 schema permits only the explicit empty sets. Non-empty script or runtime-service requirements require a future contract version; they are not accepted merely because fixture-count validation is omitted.

## Mechanical validation

`../../gates/validate_osp_v0_1.py` performs only:

1. strict JSON parsing, including duplicate-key and non-finite-number rejection;
2. self-contained JSON Schema validation; only fragment-local `$ref`/`$dynamicRef` values beginning with `#` are permitted, so schema validation cannot retrieve files or network resources;
3. global/resource/node identity uniqueness checks;
4. parent resolution and cycle checks;
5. internal resource and resource-kind checks;
6. complete model-to-material dependency edges and exactly one shared material binding;
7. orthogonal coordinate up/forward axes;
8. finite transform and primitive-dimension checks;
9. camera near/far checks;
10. closed-world script/service set checks;
11. deterministic normalized-package hashing;
12. optional exact acceptance-count and independently pinned normalized-hash comparison.

Run the frozen fixture gate:

```bash
python gates/validate_osp_v0_1.py
```

The normalization algorithm is intentionally named and narrow:

```text
utf8-json-sort-keys-compact-v0.1
```

It serializes parsed JSON as UTF-8 with sorted object keys, compact separators, Unicode preserved, and non-finite numbers forbidden, then computes SHA-256. It is not claimed to implement RFC 8785/JCS. Array order remains significant.

General schema/mechanical conformance and frozen-fixture acceptance are separate checks inside the same gate. `validate_package(..., expected_counts=None)` performs the unconditional v0.1 schema and semantic checks. The published CLI supplies `fixtures/kenney-mini-arena/expected_counts.json` by default; that acceptance file includes both the exact counts and the independently pinned normalized SHA-256. Consequently, any package model drift after normalization—including hierarchy, transform, critical property, or array-order drift—fails the frozen Kenney acceptance gate even when aggregate counts remain unchanged.

## Explicit exclusions

`.osp v0.1` does not define or perform:

- prose interpretation;
- dialogue or quest representation;
- AI extraction;
- generalized Markdown syntax;
- source-vault traversal;
- player controls;
- ZW capsule mounting;
- ZON timeline mutation;
- Trixel generation;
- Godot scene emission;
- runtime admission;
- visual equivalence;
- universal resource packaging;
- resource payload fetching or hashing;
- repository assembly.

## Acceptance and rejection

The Kenney fixture must pass its exact counts. Toxic tests must reject at least:

- missing resource identities;
- duplicate node IDs;
- unknown parent IDs;
- malformed transforms;
- missing collision intent;
- omitted attached scripts;
- omitted required runtime services;
- Godot-specific canonical primitive types;
- unresolved material bindings;
- acceptance-count drift.
- collision grants or non-floor primitive roles outside narrow v0.1;
- incomplete model-to-material dependencies;
- divergent shared-material bindings;
- same-axis or opposite-axis coordinate bases;
- rotation orders that contradict the fixed `YXZ` transform convention;
- camera environment references not selected by a scene environment binding;
- validly shaped hierarchy, local-transform, property, or node-order drift through pinned-hash mismatch.

## Final invariant

```text
Frozen Kenney evidence
    -> hand-produced engine-neutral mini_arena.osp.json
    -> independent strict gate
    -> deterministic PASS or fail-closed rejection
```

No validator success authorizes the package to mutate canon, start runtime, write into the source vault, or become a Godot scene.
