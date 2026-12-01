# Book 11 Semantic Review Disagreement Register

Date: 2026-07-29
Status: unresolved semantic blockers formally adjudicated; fixture migration not authorized by this record
Admission: BLOCKED

## Inputs

- Primary complete review: `independent-semantic-review.md`
- Secondary concise review: `independent-semantic-review-secondary.md`
- Governing record: `/mnt/data-drive/codex/ob-codex/Ob-Scene Scene Decomposition — Discovery Notes v0.6.md`
- Live sources and manifests: Chapters 060–066

This register resolves disagreements *between the reviews*. An accepted disagreement remains an operational blocker until the live manifests, materializations, identities, hashes, coverage, overlays, derivative bindings, and migration evidence are changed under a separate provenance-preserving migration and independently re-reviewed.

## Adjudications

### Chapter 060

1. **Village vignettes at lines 59–71 as three child `ns` nodes — REJECTED.**
   - They are brief, sentence/paragraph-scale omniscient montage cuts across Elyse, Rowan, and Garric rather than sustained separately blocked active spaces.
   - Under v0.6’s sustained-space threshold, they remain inline.
2. **Keen’s metaphysical passage — ACCEPTED BLOCKER.**
   - Departure begins at line 137; the passage has a distinct sensory environment, locomotion, combat action, and explicit return.
   - The child `ns` should include the explicit return beat through line 145, consistent with the treatment of explicit return beats in the recursive Chapter 066 passage.
   - `ch060-sn02-bs01` remains parented to `ch060-sn02` and may overlay descendant-`ns` prose.

Chapter verdict: DISAGREEMENT.

### Chapter 061

1. **Moon-scene to transit boundary at line 142 — ACCEPTED AS LATE; BLOCKER.**
   - Lines 138–140 already tear the cast apart, reconstitute them, and carry them through the void.
   - The live spatial/state transition begins at line 138; the line-142 separator cannot delay ownership.
   - Existing top-level IDs/order remain suitable, but `sn01`/`sn02` spans require correction.
2. `sn02` to Earth/crater scene at line 154 remains accepted.

Chapter verdict: DISAGREEMENT.

### Chapter 062

1. **Shared nexus vision as child `ns` — REJECTED.**
   - The passage provides attributed realizations but no stable environment, locomotion, blocking, or independently observable action.
   - “Stood together” functions as epiphanic framing; the vision correctly remains inline under the sustained active-space test.
2. **`bs` start at line 64 — ACCEPTED AS LATE; BLOCKER.**
   - The direct assault on consciousness materially engages the defenders at line 56. The broad governing rule includes attack and defense, not only the first protagonist counterattack.
3. **`bs` end at line 196 — ACCEPTED AS LATE; BLOCKER.**
   - Line 194 explicitly states that transformation is complete and the hostile Herald is gone.
   - Gratitude at line 196 is aftermath/confirmation, not an active hostile thread.
   - Required semantic overlay extent under the current rule is 56–194.

Chapter verdict: DISAGREEMENT, limited to the `bs` extent; the single-`sn` partition and inline visions remain accepted.

### Chapter 063

1. **`nar` begins at line 331, not 370 — ACCEPTED BLOCKER.**
   - Lines 331–377 form the multi-location, non-addressable montage and thematic coda described by the node’s own rationale.
   - `ch063-nar01` remains the correct stable type/identity; its extent is wrong.

Chapter verdict: DISAGREEMENT.

### Chapter 064

1. **Northern Eye transition should begin at line 112 rather than 135 — REJECTED.**
   - At lines 112–133 the cast approaches/views the site from the ridge; viewing a destination does not yet prove occupation.
   - Line 135 remains a defensible forward-attached start for direct occupation/interaction at the Northern Eye.
2. **Separate Central Hub scene at line 207 — ACCEPTED AS UNSUPPORTED; BLOCKER.**
   - The cast remains at the Northern Eye threshold and observes/interacts through the portal. The text does not establish occupation of the hub.
   - Current `sn02` and `sn03` require semantic merger/reclassification; asteroid arrival at line 355 remains accepted.
   - Stable IDs/order must be regenerated rather than silently retaining a scene identity with no occupied area.

Chapter verdict: DISAGREEMENT.

### Chapter 065

All reviewed boundaries, inline passages, metadata, IDs/order, and `ch065-sn04-bs01` lines 333–392 are accepted.

Chapter verdict: PASS.

### Chapter 066

The recursive model and identities are accepted, but the following live boundaries are accepted blockers:

1. `sn01` → `sn02`: transition begins at line 37, not 41.
2. `sn02` → `sn03`: library-steps/Lyra encounter begins at line 82, not 98.
3. `sn03` → `sn04`: library interior begins at line 153, not 175.
4. Parent `sn04` → basement `ns01`: departure begins at line 175, not 207.
5. Basement `ns01` → cottage-memory recursive child: departure begins at line 232, not 234.

Return adjudications:

- The explicit “memory faded” return beat at line 278 remains owned by the recursive child; resumed basement ownership begins at line 279.
- Main-level parent resumption at line 324 is accepted.

Resulting semantic shape to migrate and independently verify:

- `sn01`: 5–35
- `sn02`: 37–81
- `sn03`: 82–151
- `sn04`: 153–173 and 324–428
- `sn04-ns01`: 175–231 and 279–322
- `sn04-ns01-ns01`: 232–278

Chapter verdict: DISAGREEMENT.

## Stable conclusions

- Metadata exclusions pass for all seven chapters.
- Chapter 065 is the only chapter with no unresolved semantic blocker after cross-review adjudication.
- The Chapter 060 and Chapter 065 `bs` overlays pass.
- Chapter 062’s overlay identity/parent pass, but its extent must change to 56–194.
- Chapter 066’s recursive relationship and IDs are conceptually correct; the live coordinates are not.
- Mechanical hash agreement cannot cure any accepted semantic disagreement.

## Final blocker groups

1. Chapter 060: missing Keen metaphysical child `ns`.
2. Chapter 061: transit boundary begins at line 138, not 142.
3. Chapter 062: `bs` must span 56–194 rather than 64–196.
4. Chapter 063: `nar01` must begin at line 331.
5. Chapter 064: line-207 Central Hub scene is not an occupied area.
6. Chapter 066: five departure boundaries require re-anchoring while preserving the accepted returns and recursion.

## Final decision

`BOOK_11_SCENE_STRUCTURE_VALIDATED` is **NOT GRANTED**.

The disagreements are now formally resolved between reviewers, but six accepted blocker groups remain unresolved in the live fixtures. No scene-ingredient extraction is authorized.
