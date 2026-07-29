# DECISION-0004: Freeze Kenney as the Reference Fixture

Decision: Close active Kenney donor archaeology and freeze `/mnt/data-drive/kenny` as the empirical reference fixture for the first Ob-Scene capability manifest.

Date: 2026-07-21

Status: Accepted

## Context

The Kenney Starter Kit Basic Scene was extracted into an Obsidian vault named `kenny` because the Ob-Scene premise is that a vault can contain a complete modular scene and invoke Godot against it.

Preserved source:

- ZIP: `/home/mytruelove/Downloads/Starter-Kit-Basic-Scene-main.zip`
- ZIP size: 526851 bytes
- ZIP SHA-256: `90053a01db2fb45b2856598936cb2d4d8f3b4ee91cbfe2696ec60a1adc7f7357`

Extracted vault:

- `/mnt/data-drive/kenny`

The archaeology has proven that the project loads headlessly, exposed the assembled hierarchy, identified referenced assets, captured transforms and scene-level rendering/physical configuration, established deterministic counts, and revealed the minimum capability domains the first Ob-Scene contract must express.

## Alternatives considered

1. Continue inspecting additional donor assets.
   - Rejected because the five source assets and six instances are already proven, and additional asset-by-asset inspection does not advance the package boundary.

2. Continue expanding the inspector speculatively.
   - Rejected because the current evidence answers the first vertical-slice questions. Additional fields should be driven by a later contract gap, not open-ended archaeology.

3. Delete or restore the extracted vault immediately.
   - Rejected because the working fixture remains useful for evidence verification and later reconstruction comparison.

4. Freeze the extracted vault and copy evidence into the neutral workspace.
   - Accepted.

## Reason

The donor has completed its role as a specification instrument. Continuing to mutate it would blur the phase transition from archaeology into contract discovery. Freezing it provides a stable comparison target while new work moves to the neutral Ob-Scene workspace.

## Consequences

- `/mnt/data-drive/kenny` is no longer an active development location.
- Do not add new Ob-Scene contracts, compiler code, gates, or prototypes inside Kenney.
- Access Kenney only to copy evidence, rerun the frozen probe, or verify a specific fact.
- A future change requires a named reason and should create a new evidence hash or superseding decision.
- The preserved ZIP remains the clean restoration source.
- Probe evidence is copied to `/mnt/data-drive/ob-scene-workspace/evidence/kenney-mini-arena/`.
- The next active artifact is the three-layer capability manifest in `/mnt/data-drive/ob-scene-workspace/manifests/`.
