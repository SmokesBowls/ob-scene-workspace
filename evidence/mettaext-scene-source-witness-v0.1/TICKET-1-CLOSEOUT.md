# Ticket 1 closeout — Mettaext scene source witness v0.1

Status: CLOSED
Contract: `mettaext.scene_source_witness.v0.1`
Authority: `structured_witness`
Promotion state: `evidence_only`

## Closed boundary

Ticket 1 emits deterministic lexical occurrence evidence for one exact UTF-8 scene source. A witness states only that one exact uppercase-starting Unicode word-like surface occurs at one exact source span.

It does not own or assert entity identity, presence, truth, acceptance, runtime admission, execution, canon, rendering readiness, or OSP emission.

The producer has no purpose-built persistence or output-path API. It reads the source through a descriptor-bound `O_NOFOLLOW` walk beneath an opened source root and emits only through a duplicated descriptor proven to be a FIFO/pipe. Regular files, character devices, sockets, block devices, directories, and other descriptor kinds are rejected. Durable capture belongs to a separate supervised sink.

## Closed files

- `contracts/mettaext-scene-source-witness-v0.1/README.md`
- `contracts/mettaext-scene-source-witness-v0.1/mettaext.scene_source_witness.v0.1.schema.json`
- `gates/build_mettaext_scene_source_witness_v0_1.py`
- `gates/validate_mettaext_scene_source_witness_v0_1.py`
- `tests/test_mettaext_scene_source_witness_v0_1.py`
- `fixtures/mettaext-scene-source-witness-v0.1/scene_01.source-witness.json`

## Exact artifact hashes

```text
b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529  /mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md
08b2ce1cf2ca2e444516564f50b43f489135011484aeb225eb3dbb11f80df142  contracts/mettaext-scene-source-witness-v0.1/README.md
0b18b8c5dccff4a4daf77459ef3a2c70d8032285dd1b763702603c505acd52d9  contracts/mettaext-scene-source-witness-v0.1/mettaext.scene_source_witness.v0.1.schema.json
f80f88e669c7c8bd70fc85f47ea7f23c029eacfb0fe82381d8ca136d23505150  gates/build_mettaext_scene_source_witness_v0_1.py
ebfb0870b096e0e82f1376669917afc0125fc791f52ce37f4d4667b1cbd6a783  gates/validate_mettaext_scene_source_witness_v0_1.py
d8f49f6d8301ce7565f858e2b0256c0492c2933190bf255c9045ae314aa8ad15  tests/test_mettaext_scene_source_witness_v0_1.py
a75d8ff68a8491566412355668e29e84d2bc5a5f146d6a8104e9e9dcfe6a6aee  fixtures/mettaext-scene-source-witness-v0.1/scene_01.source-witness.json
```

## Pinned extraction result

```text
contract=mettaext.scene_source_witness.v0.1
authority=structured_witness
promotion_state=evidence_only
witness_count=80
declared_witness_count=80
unique_witness_ids=80
source_sha256=b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529
```

The pinned fixture is tested as exact producer serialization for the pinned source. Repeated spellings remain distinct occurrences because their spans and deterministic witness IDs differ.

## Focused verification

Command:

```text
python -m pytest -q tests/test_mettaext_scene_source_witness_v0_1.py
```

Final result:

```text
64 passed in 0.69s
```

Compilation command:

```text
python -m py_compile gates/build_mettaext_scene_source_witness_v0_1.py gates/validate_mettaext_scene_source_witness_v0_1.py tests/test_mettaext_scene_source_witness_v0_1.py
```

Result: PASS.

The toxic suite covers strict JSON, duplicate keys, non-finite numbers, pathological depth, wrong root and scalar types, bool-as-int spans, forbidden authority claims, schema substitution, each independently enforced contract constant, source-path and source-hash drift, symlink components, pathname swaps after descriptor opening, source read and descriptor-close failures, non-FIFO stdout, stdout descriptor failures, partial writes, incomplete/fabricated/reordered/overlapping spans, wrong IDs, exact byte/character reconstruction, complete extractor replay, and single-read parse/hash binding.

## Independent fail-closed review

Final independent verdict:

```json
{"passed":true,"security_concerns":[],"logic_errors":[],"suggestions":["Non-blocking portability recommendation: pin the Python/Unicode database version because regex word classification and str.isupper() can evolve across runtimes.","Non-blocking portability recommendation: document Linux/POSIX dependencies for O_NOFOLLOW, dir_fd, O_DIRECTORY, O_CLOEXEC, and FIFO descriptor semantics."],"summary":"All named artifacts were inspected, the pinned fixture and source bindings validated exactly, and all 64 focused boundary tests passed with no current-contract bypass found."}
```

The recommendations are portability/versioning follow-ups, not current-contract bypasses.

## Full workspace regression

Command:

```text
python -m pytest -q
```

Result:

```text
98 passed, 2 failed
```

Both failures are pre-existing/out-of-scope Godot adapter result-key mismatches:

- missing `runtime.recursive_runtime_count_match`;
- missing `runtime.render.geometry_difference_sample_count`.

Ticket 1 did not modify the Godot adapter lane.

## Protected EngAIn proof

Repository:

`/home/mytruelove/Desktop/burdens_of_a_forgotten_past/EngAIn`

```text
HEAD=a1deabf3a7a54626b2f3b237a6a0b5bef1d6a5e5
protected_status_lines=0
protected_diff_name_count=0
protected_hash_mismatch_count=0
```

Exact protected files:

```text
bac13295948a40119ac7a54651801bcc585d75c26bdae1a6c9200ce8b55e6899  tier3/mettaext/passroom/pass2_enhanced.py
b38cf2c1d35f0f72f9a01890642dc75d7c2782ece50c5f22aa3f6319f8a711e2  tier3/mettaext/passroom/pass2_entity_filter.py
afc665d5b27f0cb4e19e025f366a01ecc27aa6cd8dd34789b071369032d2bb0f  tier3/mettaext/passroom/pass2_event_builder.py
9e8d44003ca6014322e0389f2d1da84d3080a8dad35e8fd571e9647a19a9bbbd  tier3/mettaext/passroom/pass3_merge.py
b9e12cacd209b39e8701af1766209551b2f03ae7ffa7d3de8c462108c779002c  tier3/mettaext/passroom/pass4_zon_bridge.py
397e65fc59569829cc40376181c2d99d7a0d2d365764bbd43281fdc3fa0abff5  tier3/mettaext/passroom/pass5_game_bridge.py
16ccdf134fa95a4f70946ba2208214123d695fa567ba2d2491558e6306796054  tier3/mettaext/pipeline_runner.py
```

Every listed working-tree hash matches the same file at EngAIn `HEAD`. Passes 2–5, the entity filter, and the active pipeline runner remain unchanged.

## Negative-output proof

No `.osp` file exists in the Ticket 1 contract, fixture, or gate surfaces. Ticket 1 did not invoke EngAIn, runtime admission, Godot, rendering, canon promotion, or OSP emission.

## Final invariant

```text
Mettaext Ticket 1 may witness exact source occurrences.
It may not decide what those occurrences mean or promote them.
```

Ticket 1 is closed. Pass 2 dual-output work remains a separate ticket and must preserve raw candidates without granting unknown candidates acceptance or runtime authority.
