# Kenney Mini Arena Evidence

Fixture status: frozen reference

## Preserved source

- ZIP: `/home/mytruelove/Downloads/Starter-Kit-Basic-Scene-main.zip`
- Size: 526851 bytes
- SHA-256: `90053a01db2fb45b2856598936cb2d4d8f3b4ee91cbfe2696ec60a1adc7f7357`

## Extracted Obsidian vault

- `/mnt/data-drive/kenny`

## Frozen forensic inputs

- `project.godot`: `297a1e47dee0a7e19d462a56c45865c3d69ebab86bef8576b2927ed3150de862`
- `scenes/main.tscn`: `446481faab6db8791860659433c1a642abc158e99313e4364f1f2cd6d7927aa3`
- `scenes/main-environment.tres`: `985f31bd57a06bb25be774a0992b72077467a02d4eaf4a31b1eeda324193e098`
- `tools/inspect_scene_resources.gd`: `b8031b4a763efec3e3ff4ee67413ff86cc505de80d2d58cdfc8d37fb5c74b309`

## Verification command

```bash
godot --headless \
  --path /mnt/data-drive/kenny \
  --script res://tools/inspect_scene_resources.gd
```

Verified with Godot `4.6.1.stable.official.14d19694e`:

- exit code: 0
- output lines: 63
- completion marker count: 1

Copied probe output:

- `assembled-scene-probe.godot-4.6.1.txt`
- SHA-256: `3f73cf09c76b79115e35d43c5a30c9fc9b69fa59845127342b4cc8285138d3d8`

This evidence is observational. It does not define `.osp` by itself and does not grant Godot authority over canonical scene representation.
