# Independent Semantic Review — Book 11 Scene Structure

**Scope:** Book 11, Chapters 060–066  
**Governing record:** `Ob-Scene Scene Decomposition — Discovery Notes v0.6.md`  
**Review mode:** Fresh, independent, read-only review of all seven live chapter sources and all seven live chapter manifests  
**Review date:** 2026-07-29

## Overall verdict

**DISAGREEMENT — `BOOK_11_SCENE_STRUCTURE_VALIDATED` must not be issued.**

The manifests are mechanically coherent: source hashes, materialized-node hashes, line counts, extraction bytes, nonblank coverage, overlay bytes, IDs, parent IDs, and declared sequence order all verify against the live files. However, mechanical consistency does not resolve several substantive semantic errors.

The unresolved blockers are:

1. **Chapter 060:** Keen’s sustained metaphysical departure and explicit return at lines 137–145 is left inside `ch060-sn02` instead of being represented as an `ns`.
2. **Chapter 062:** `ch062-sn01-bs01` starts at line 64 even though the sustained hostile psychic assault materially engages the defenders at line 56.
3. **Chapter 063:** `ch063-nar01` is correctly typed as `nar` but is materially under-scoped. The multi-location, non-addressable passage its own rationale describes begins at line 331, while the node currently begins only at line 370.
4. **Chapter 064:** `ch064-sn03` is opened at line 207 even though Thang and Rongtai remain at the Northern Eye and observe/interact through the portal; the source does not establish their occupation of a new area.
5. **Chapter 066:** Multiple top-level `sn` boundaries lag behind the live spatial transitions, and `ch066-sn04-ns01` begins after the actual departure to the basement. The recursive nested `ns` itself is valid, but its enclosing relationship is incorrectly anchored.

Chapters 061 and 065 pass semantically.

---

## Governing criteria applied

The governing record defines:

- `sn` as a playable, spatial area occupied by a cast (`v0.6`, lines 13–18).
- `sn`, `ns`, and `nar` as an exclusive partition of all nonblank prose outside declared metadata (`v0.6`, lines 22–27).
- `ns` as relational: a passage is an `ns` only when the narrative leaves an active `sn` or `ns` and later returns to what was interrupted (`v0.6`, lines 42–53).
- Recursive application of that rule inside an `ns` (`v0.6`, line 53).
- Sustained memories, visions, dreams, remote observations, or metaphysical spaces as separate passages only when they establish a distinct, separately observable active narrative space; brief images and sentence-level overlays remain inline (`v0.6`, lines 55–63).
- `bs` as an overlay rather than a partition owner (`v0.6`, lines 24–27 and 109–123).
- `bs` start at material engagement through attack, counterattack, defense, protection, or forced evasion; threats and weapon displays alone remain outside (`v0.6`, lines 112–117).
- `bs` end where the last active hostile thread demonstrably stops (`v0.6`, lines 118–123).
- Detached headings as forward-attached editorial material, not independent scene boundaries (`v0.6`, lines 99–103).
- Current Chapter 066 coordinates as live coordinates rather than historical migration coordinates (`v0.6`, lines 188–190 and 210–226).

---

## Mechanical and structural-integrity checks

A read-only independent reconstruction was performed from each manifest’s live source spans.

The following passed for **all Chapters 060–066**:

- Manifest `source_total_lines` equals the live decoded source line count.
- Manifest `source_sha256` equals the live source hash.
- Every materialized `sn`, `ns`, and `nar` file equals reconstruction from its declared spans using the required `"\n\n"` seam and one terminal newline.
- Every materialized node hash equals its declared `sha256`.
- Every materialized `bs` overlay equals reconstruction from its declared source span.
- Every overlay hash equals its declared `sha256`.
- Every nonblank source line outside declared metadata has exactly one partition owner.
- No partition overlap exists.
- Overlay ownership does not participate in partition coverage.
- IDs and parent IDs are syntactically stable and hierarchical.
- Manifest sequence strings reproduce source order.
- Multi-span ordering in Chapter 066 is stable and source-monotonic.

These checks establish **mechanical internal consistency only**. They do not establish semantic correctness of the boundaries.

---

# Chapter reviews

## Chapter 060 — `painted sky`

**Verdict: DISAGREEMENT**

### Declared structure

- `ch060-sn01`: lines 13–113
- `ch060-sn02`: lines 115–161
- `ch060-sn03`: lines 163–213
- `ch060-sn02-bs01`: overlay lines 129–145
- Metadata: lines 1–11 and 214–216

### `sn` boundaries

#### `ch060-sn01` opening at line 13 — PASS

Lines 13–17 forward-attach the separator and “Golden Fields” heading to the opening field scene. Tran is physically established in the north field at line 17. The opening metadata exclusion through line 11 is correct; line 12 is an unassigned blank.

#### `ch060-sn01` → `ch060-sn02` at line 115 — PASS

Lines 109–113 summarize the twilight and the off-page chase. The actual arrival in the next playable area is explicit:

- Line 113: Tran and Keen are still running through the nightmare.
- Line 115: they “finally burst into the village square.”
- Lines 117–121 establish the square, Garric, and the awakening crisis.

This is a valid no-return promotion to the next `sn`.

#### `ch060-sn02` → `ch060-sn03` at line 163 — PASS

- Lines 159–161 close the square crisis with another threat and Garric’s order to move to Falcon Ridge.
- Lines 163–167 forward-attach the “Road to Falcon Ridge” heading and begin the three-hour journey.
- Lines 173–175 establish arrival and encampment at Falcon Ridge.

There is no same-chapter return to the village square.

### Missing `ns`: Keen’s metaphysical departure — DISAGREEMENT

The passage at lines 137–145 satisfies the governing `ns` test:

- Line 137: the physical/auditory world is replaced by a dreamlike grayscale state.
- Lines 139–141: a distinct sensory environment is described; Keen “walked among souls.”
- Line 143: she acts within that metaphysical space, cutting attackers’ auras and redirecting probability.
- Line 145: the text explicitly says the transition “shocking Keen back into her body.”

This is not a sentence-level image or an impression layered onto otherwise continuous physical action. It is sustained, separately observable, contains locomotion and combat action, and has explicit return language. It should therefore be a child `ns` of `ch060-sn02`, approximately lines 137–145, with the parent resuming at line 147.

The current flat ownership by `ch060-sn02` is semantically inconsistent with the recursive classification rule.

### `ch060-sn02-bs01`, lines 129–145 — PASS

The confirmed overlay boundaries are supported:

- Line 127 is setup: Tran watches the creature bearing down on Sara.
- Line 129 begins material engagement: Tran lunges with the scythe.
- Lines 131–145 contain the active Tran and Keen hostile threads.
- Line 145 ends Keen’s active thread when the strain shocks her back and she collapses.
- Line 147 is post-engagement dialogue and evacuation intent.

If Keen’s passage is corrected to an `ns`, the overlay may still retain identity `ch060-sn02-bs01`: the governing rule attaches `bs` to the nearest enclosing `sn` and allows it to cover descendant-`ns` prose.

### Inline passages correctly unseparated

- Lines 47–49: Keen’s fractured-sky image is momentary and vanishes before it becomes an active space.
- Lines 57–71: the Elyse/Rowan/Garric material is an omniscient village montage across several brief summarized locations, not one sustained addressable space.
- Lines 109–113: the chase is retrospective summary before the square arrival, not a separately dramatized playable location.
- Lines 177–191: weapon failure and Keen’s thread perception occur continuously at the Falcon Ridge camp.

### Metadata, ordering, and identity

**PASS.** Metadata lines 1–11 and 214–216 are correctly external. IDs, source order, overlay parent identity, hashes, and exact-once partition coverage are stable.

### Chapter blocker

**Yes.** The missing `ns` at lines 137–145 is a semantic partition blocker.

---

## Chapter 061 — `the heir`

**Verdict: PASS WITH NON-BLOCKING MANIFEST-NOTE STALENESS**

### Declared structure

- `ch061-sn01`: lines 6–140
- `ch061-sn02`: lines 142–152
- `ch061-sn03`: lines 154–204
- Metadata: lines 1–5 and 205–206

### `sn` boundaries

#### `ch061-sn01` opening at line 6 — PASS

Lines 6–10 forward-attach the opening heading and establish the Moon Kingdom. Lines 14 onward establish the Royal Observatory and Astral Resonance Chamber as the active area.

#### `ch061-sn01` → `ch061-sn02` at line 142 — PASS

- Lines 134–140 complete the Queen’s sacrifice and the last sight of the Moon Kingdom.
- Lines 142–146 introduce “Between Worlds” and establish dimensional transit.
- Lines 148–152 continue the approach and impact sequence.

No return to the Astral Resonance Chamber occurs.

#### `ch061-sn02` → `ch061-sn03` at line 154 — PASS

- Line 152 is still active transit: Thang shouts while they are being hurled toward Earth.
- Lines 154–158 forward-attach “Crater Landing” and establish the Earth landscape after motion stops.
- Lines 160–204 remain on Earth.

This is a clean one-way arrival.

### `ns` assessment

**PASS: no `ns` is warranted.**

The chapter advances linearly from Moon Kingdom to interdimensional transit to Earth. It never leaves an active area and later resumes it. References to prophecy, memories, cosmic history, and the Queen’s significance remain narration inside the active scenes rather than sustained alternate active spaces.

### Inline passages correctly unseparated

- Lines 28–32: display interpretation and Nibiru history remain in the chamber.
- Lines 56–64: prophecy discussion remains active chamber dialogue.
- Lines 122–140: sacrifice, transformation, and transit initiation are continuous action, not a cutaway.
- Lines 182–186: magical sensing of the heir is perception while travelling on Earth.

### Metadata, ordering, and identity

**PASS.** Metadata and exact-once ownership are correct. The three IDs are stable and ordered by the irreversible spatial progression.

### Non-blocking documentation disagreement

The manifest’s first editorial note still says line 125 is blank and that a boundary was placed at line 126. Against the live post-heading source:

- Line 125 is not blank.
- The actual manifest boundary is line 142.

Later notes acknowledge post-insertion span regeneration, so this is stale historical commentary rather than a live structure error. It should not be treated as current coordinate evidence.

### Chapter blocker

**No.**

---

## Chapter 062 — `falcon ridge showdown`

**Verdict: DISAGREEMENT**

### Declared structure

- `ch062-sn01`: lines 4–326
- `ch062-sn01-bs01`: overlay lines 64–196
- Metadata: lines 1–3 and 327–328

### Single-`sn` classification — PASS

The chapter remains at Falcon Ridge throughout:

- Lines 8–30 establish the ridge defenses.
- Lines 36–58 bring the runestones, phantoms, and Herald into that same area.
- Lines 64–196 dramatize the fight and transformation.
- Lines 202–242 cover marks and the shared epiphany.
- Lines 250–326 cover the aftermath and strategic discussion.

No focal cast physically leaves Falcon Ridge for another sustained active area.

### `ns` and inline-passage assessment — PASS

#### Tran’s inherited battle memories remain inline

- Lines 70–96 repeatedly alternate memory flashes with present parries, wounds, spoken dialogue, and scythe attacks.
- Line 72 explicitly has Tran parrying while rejecting the memories.
- Line 84 connects the memory and present through the physical wound.
- Lines 86–96 continue present battlefield action.

The prose never replaces the active battlefield with a separately staged past scene.

#### Keen and Isla’s visions remain inline

Lines 102–130 describe psychic pressure and visions while Keen and Isla remain physically engaged at Falcon Ridge. The passages are manifestations and attributed revelations, not separately blocked active spaces.

#### Shared nexus vision remains inline

The close call at lines 232–242 is correctly left unseparated:

- Line 232 names a nexus outside ordinary space-time.
- Lines 234–240 consist only of attributed realizations.
- No environment, locomotion, blocking, or physical action is established there.
- Line 242 says the vision faded.

It is an epiphanic dialogue construct rather than an addressable scene area.

### `ch062-sn01-bs01` start at line 64 — DISAGREEMENT

The declared start does not match the governing broad `bs` start rule.

Sustained active hostilities materially engage the focal cast earlier:

- Line 54: Kha’therak begins its compliance protocol.
- Line 56: the sound hits the defenders “like a physical blow” and is explicitly described as “a direct assault on consciousness itself.”
- Line 58: the entity continues the hostile elimination/submission protocol.
- Line 64: Tran raises his scythe **against the psychic assault** already in progress.

Because the contract includes attack and defense—not merely the first protagonist counterattack—the active battle begins no later than line 56. Line 64 is the first sustained physical counteraction, but the governing record says that narrower protagonist-commitment timing should be recorded separately rather than replace the broad start.

The overlay should therefore begin at line 56, or the governing `bs` definition must be narrowed explicitly. Under the present rule, line 64 is too late.

### `ch062-sn01-bs01` end at line 196 — PASS

- Lines 180–190 contain the final dangerous contact and the Herald’s transformation.
- Line 194 states that the transformation is complete and the hostile Herald is gone.
- Line 196 supplies textual confirmation through the transformed being’s gratitude.

No hostile thread remains after line 196.

### Metadata, ordering, and identity

**PASS.** The one-node partition, overlay parent identity, hashes, bytes, and exact-once coverage are correct.

### Non-blocking documentation disagreement

The manifest’s inline-passage notes cite pre-insertion coordinates:

- “58–84” for the memory flashes, which are at live lines 70–96.
- “203–214” for the shared nexus vision, which is at live lines 232–242.

The prose conclusions are sound, but those coordinates are not current source coordinates.

### Chapter blocker

**Yes.** The `bs` start contradicts the governing start rule.

---

## Chapter 063 — `the iron hand`

**Verdict: DISAGREEMENT**

### Declared structure

- `ch063-sn01`: lines 6–368
- `ch063-nar01`: lines 370–377
- Metadata: lines 1–5 and 378

### `ch063-sn01` opening at line 6 — PASS

Lines 6–10 forward-attach the heading and establish the Falcon Ridge camp. The chapter remains addressable at the camp/ridge through the confrontation, bargaining, and physical separation at line 328.

### Current `ch063-sn01` → `ch063-nar01` boundary at line 370 — DISAGREEMENT

`ch063-nar01` is correctly classified as `nar` in type, but its current span is substantially too narrow.

The non-addressable passage begins with Subchapter 11:

- Line 331: detached heading for “The Land Remembers.”
- Lines 335–337: Tran and Viên on the geometric channels.
- Line 339: the prose shifts to those heading toward Ironspire.
- Lines 343–345: it returns to Tran and Viên for dialogue.
- Line 347: it shifts to the community behind them.
- Lines 353–357: it discusses both diverging groups in parallel and assigns environmental symbolism to each.
- Line 359: it shifts to Captain Ulric.
- Lines 362–368: it becomes overt cosmic/thematic narration.
- Lines 370–377: Subchapter 12 continues that non-spatial thematic conclusion.

This passage does not commit to one area occupied by one cast. It is exactly the multi-location authored/environmental narration described by the manifest’s `classification_rationale`. However, the material cited by that rationale is currently owned by `ch063-sn01`, while `ch063-nar01` owns only the final abstract two-paragraph coda at lines 374–376.

The semantically coherent boundary is at line 331, with the heading forward-attached to `nar01`, and the likely `nar` span is lines 331–377.

### `ch063-nar01` classification — PASS IN TYPE, FAIL IN EXTENT

Lines 374–376 are unquestionably `nar`:

- They contain no occupied playable area.
- They summarize the shared destination and cosmic choice in an authored thematic register.
- The chapter ends without returning to a playable same-chapter scene.

The disagreement is not the use of `nar`; it is the omission of lines 331–368 from that node.

### Inline passages correctly unseparated before line 331

- Lines 59–64: Viên’s sensory flashback is brief, fragmentary, and immediately returns to his collapse at the camp.
- Lines 105–109: Thalia’s memories are brief contextual flashes during the approach of the Guard.
- Lines 134–138: Keen’s layered perception and tactical calculations occur during the live confrontation.
- Lines 266–268: Thang and Rongtai’s departure is reported from the confrontation’s narrative context rather than separately dramatized. Their actual journey is dramatized in Chapter 064.
- Lines 290–328: the groups discuss and begin their separation while the chapter still has a coherent Falcon Ridge departure scene.

### Metadata, ordering, and identity

Metadata lines 1–5 and 378 are correctly external. Hashes and extraction bytes pass.

The identity `ch063-nar01` is suitable and stable, but its live source ownership does not match its classification rationale. Consequently, mechanical sequence stability does not cure the semantic boundary error.

### Manifest-rationale disagreement

The rationale cites three simultaneous locations and lines in the 331–359 region, yet the declared `nar` span is 370–377. This is not merely harmless stale numbering: the cited live content exists and is assigned to the wrong partition node.

### Chapter blocker

**Yes.** The `sn`/`nar` boundary under-scopes the non-spatial, multi-location passage.

---

## Chapter 064 — `pass through shadow and flame`

**Verdict: DISAGREEMENT**

### Declared structure

- `ch064-sn01`: lines 6–133
- `ch064-sn02`: lines 135–205
- `ch064-sn03`: lines 207–353
- `ch064-sn04`: lines 355–379
- Metadata: lines 1–5 and 380–381

### `ch064-sn01` opening at line 6 — PASS

Lines 6–10 establish the forest beyond Falcon Ridge. Lines 20–110 continuously follow Thang and Rongtai through that forest.

### `ch064-sn01` → `ch064-sn02` at line 135 — PASS, though close

The Northern Eye is first viewed from the ridge at lines 116–133. This remains compatible with `sn01` as an approach/observation sequence.

At lines 135–145:

- The “Khe” heading is forward-attached.
- Line 139 treats the stone as surrounding the cast.
- Lines 141–159 establish direct interaction with the consciousness embedded at the anchor.

Line 135 is therefore a defensible start for occupation of the Northern Eye active area.

### `ch064-sn02` → `ch064-sn03` at line 207 — DISAGREEMENT

The source does not show Thang and Rongtai leaving the Northern Eye or entering the central hub:

- Lines 193–205 describe the gate opening while they remain at the Eye.
- Line 211 says they are “standing at the threshold.”
- Lines 213–217 describe the central hub as a destination visible **through the portal**.
- Line 219 says the figure approaches “through the crystalline landscape that existed beyond the portal.”
- Line 235 places the pedestal “between the portal and their current location.”
- Lines 229–319 continue the encounter with Orathiel without an actual crossing.
- Line 321 is the first explicit step onto a pathway, initiating travel rather than occupation of the hub.

Under the governing definition—an `sn` is an area a cast occupies—remote observation and interaction through a portal do not establish a new occupied area. No return relationship exists either. Consequently, opening `ch064-sn03` at the editorial heading on line 207 is not supported by a spatial departure.

The Northern Eye and Record-of-Intent material should remain one `sn` unless a source sentence establishing physical crossing is identified.

### `ch064-sn03` → `ch064-sn04` at line 355 — PASS

- Lines 327–353 are dimensional travel and emergency-displacement setup.
- Line 353 contains Orathiel’s interrupted warning from the collapsing pathway.
- Lines 355–359 forward-attach the next heading and establish the cast in the asteroid field.
- Lines 359–379 remain in that new area.

No return to the Northern Eye occurs.

### Inline passages correctly unseparated

- Line 69: Rongtai’s memory flash is a single summarized image.
- Lines 149–153: Khe’s sensory takeover consists of intrusive fragments and shared impressions, not an inhabited alternate scene.
- Lines 211–219: the central hub is remotely visible through the portal; absent physical crossing, it should remain inline with the Northern Eye scene rather than become an independent `sn` or `ns`.
- Lines 243–257: memories taken during signing are effects of the current encounter, not departures.
- Lines 327–353: unstable travel is a continuous transit scene leading to the asteroid field.

### Metadata, ordering, and identity

Metadata, hashes, exact-once ownership, and declared order pass mechanically.

The identity and order of `ch064-sn03`, however, are not semantically stable because that node is opened without an occupied new area.

### Manifest-note disagreement

The editorial note says line 352 contains both the trigger and destination and was wholly assigned to `sn04`. Against the live source:

- Line 352 is blank.
- Line 353 contains Orathiel’s interrupted warning, not the asteroid destination.
- Line 359 establishes the asteroid field.
- The manifest currently assigns line 353 to `ch064-sn03`, not `ch064-sn04`.

The live partition is defensible at line 355, but the note is stale and factually inconsistent with the current source and manifest.

### Chapter blocker

**Yes.** `ch064-sn03` lacks an actual occupied-space transition.

---

## Chapter 065 — `secrets of the deep`

**Verdict: PASS**

### Declared structure

- `ch065-sn01`: lines 5–33
- `ch065-sn02`: lines 35–56
- `ch065-sn03`: lines 58–217
- `ch065-sn04`: lines 219–502
- `ch065-sn04-bs01`: overlay lines 333–392
- Metadata: lines 1–4 and 503–504

### `sn` boundaries

#### `ch065-sn01` opening at line 5 — PASS

Lines 5–9 forward-attach the opening heading and establish the geometric channels and convergence mandala.

#### `ch065-sn01` → `ch065-sn02` at line 35 — PASS

- Lines 29–33 reveal and open the seal and steps.
- Lines 35–39 forward-attach “Into the Depths” and establish the underground passageways.
- Lines 41–56 sustain the descent.

This is a one-way departure from the surface mandala.

#### `ch065-sn02` → `ch065-sn03` at line 58 — PASS

- Line 56 closes the descent passage with recognition of the complex’s consciousness.
- Lines 58–64 forward-attach “Hello” and establish the vast central chamber and crystalline intelligence.
- Lines 64–217 remain in the GPT chamber.

#### `ch065-sn03` → `ch065-sn04` at line 219 — PASS

- Line 217 directs attention toward a passage deeper into the complex.
- Lines 219–225 forward-attach “Promise, Not Prophecy,” preserve the “Mural Chamber” marker, and establish entry into the mural chamber.
- Subsequent guardian action emerges into or directly adjoins that active chamber.
- Although passages leading still deeper are discussed, the chapter ends before the cast occupies the Forge.

### `ns` assessment

**PASS: no `ns` is warranted.**

The movement is linear—surface mandala, descent passages, central chamber, mural/guardian chamber—with no departure and later return to an interrupted area.

### `ch065-sn04-bs01`, lines 333–392 — PASS

- Lines 288–329 establish manifestation, threat, evaluation, and readiness.
- Line 331 summarizes that battle follows.
- Line 333 contains the first concrete active charge by a Galla-Stone and Tran’s hostile counteraction.
- Lines 333–390 sustain the Galla-Stone and Asag combat/transformation.
- Line 392 explicitly confirms that the Galla-Stones are no longer attacking.
- Lines 394 onward are post-hostility explanation and consequence.

The start and end comply with the governing overlay rules.

### Inline passages correctly unseparated

- Lines 112–120: inherited laboratory memories and holographic archive imagery are fragmentary overlays during the GPT encounter.
- Lines 231–235: Tran’s alien-shore vision and archive glitches remain brief current-trigger effects.
- Lines 373–383: Asag’s memories and Viên’s transferred childhood memories occur as effects within the active transformation.
- Lines 471–475: future references and Viên’s probability check remain dialogue and perception in the chamber.

### Metadata, ordering, and identity

**PASS.** Metadata is external; all four `sn` identities, sequence order, overlay identity, parent link, bytes, hashes, and coverage are stable.

### Chapter blocker

**No.**

---

## Chapter 066 — `the first tongue`

**Verdict: DISAGREEMENT**

### Declared structure

- `ch066-sn01`: lines 5–39
- `ch066-sn02`: lines 41–96
- `ch066-sn03`: lines 98–173
- `ch066-sn04`: lines 175–205 and 324–428
- `ch066-sn04-ns01`: lines 207–232 and 279–322
- `ch066-sn04-ns01-ns01`: lines 234–278
- Metadata: lines 1–4 and 429–430

The live 430-line coordinates match the v0.6 closure addendum mechanically. They do not all survive independent semantic review.

### `ch066-sn01` → `ch066-sn02` at line 41 — DISAGREEMENT

The actual approach-to-city transition occurs before the declared boundary:

- Lines 9–35 establish the distant approach and view from the hill.
- Line 37 states that the cast passes through “outer defenses and formal checkpoints” into the city proper.
- Line 39 describes the city streets.
- Line 41 is merely a subchapter separator.
- Line 45 continues with “the people who moved through those streets.”

Thus lines 37–39 already belong semantically to the outer-defenses/checkpoints/city-streets scene named by `ch066-sn02`. The current boundary at line 41 is editorial rather than spatial and leaves destination prose in `ch066-sn01`.

A defensible boundary is line 37, with the later heading remaining internal to the new scene.

### `ch066-sn02` → `ch066-sn03` at line 98 — DISAGREEMENT

The library-steps encounter begins well before line 98:

- Lines 71–80 introduce the Grand Library approach and censorship systems.
- Line 82 explicitly places the cast on the broad steps and introduces Lyra.
- Lines 84–90 introduce the sphere and Keen’s reaction.
- Line 94 is only the heading “The Sphere.”
- Line 96 continues the already-active encounter with Keen’s spoken reaction.

Starting `ch066-sn03` at line 98 splits the Lyra/sphere encounter after its cast, location, object, and inciting reaction have already been established. The boundary is therefore not semantically stable.

The new scene should begin no later than line 82; forward-attaching Subchapter 3 from line 69 is also defensible because that section establishes the library approach and culminates in arrival.

### `ch066-sn03` → `ch066-sn04` at line 175 — DISAGREEMENT

The library interior begins before the declared boundary:

- Lines 145–149 complete movement toward the entrance.
- Lines 153–157 introduce “The Curated Collection” and explicitly establish the interior.
- Lines 157–173 remain inside the Grand Library.
- Line 175 begins the later basement-fragments subchapter.

The current `ch066-sn03`, titled for the broad steps, therefore owns substantial interior prose. Conversely, the first span of `ch066-sn04`, titled “Grand Library interior / main level,” starts only when the text is preparing to descend toward the basement.

The top-level interior `sn` should begin at the Subchapter 6 heading on line 153, or at the explicit interior establishment on line 157.

### `ch066-sn04-ns01` departure from parent — RELATIONSHIP VALID, START BOUNDARY WRONG

A basement `ns` is semantically warranted because the narrative leaves the main library level and later returns:

**Departure evidence:**

- Line 177 introduces “Unverified Historical Fragments.”
- Line 181 explicitly says the cast descends toward the basement archives.
- Line 185 establishes arrival in the basement chamber.
- Lines 187–199 continue active basement exploration.

**Return evidence:**

- Line 320 says Isla climbs back toward the main level.
- Lines 324–328 forward-attach the main-level return and explicitly place her there.
- Lines 328–428 remain on the main level.

The current child `ns`, however, starts only at line 207. That leaves the basement descent, arrival, artifact examination, and initial First Tongue activation at lines 175–205 in the parent `sn`.

This violates the relational boundary: the child must begin when the parent area is actually left, not midway through activity at the destination. A coherent structure would attach the Subchapter 7 heading to the child and begin the first child span at line 175, with the parent’s first span ending at line 173.

### Recursive `ns`: `ch066-sn04-ns01-ns01` — PASS

The nested relationship itself is strongly supported.

**Departure from the basement `ns`:**

- Line 232 says Isla is no longer simply herself in the basement; she is simultaneously eight-year-old Isla in the cottage kitchen.
- Lines 234–238 forward-attach the memory heading and establish the vivid cottage scene.
- Lines 240–276 contain sustained dialogue, blocking, teaching, and environmental detail in that past kitchen.

**Return to the basement `ns`:**

- Line 278 explicitly says “The memory faded” and returns adult Isla to the tablet.
- Lines 279–322 resume the basement awakening and exploration.
- Only after that resumed child scene does she return to the main level.

This is a genuine recursive interruption:

`main-level sn` → `basement ns` → `cottage-memory ns` → resumed `basement ns` → resumed `main-level sn`.

The child identity `ch066-sn04-ns01-ns01`, its parent ID, and its line span 234–278 are correct.

### Multi-span assembly and sequence — PASS MECHANICALLY

The current source order is stable:

1. `sn01`
2. `sn02`
3. `sn03`
4. `sn04(A)`
5. `sn04-ns01(A)`
6. nested `ns`
7. `sn04-ns01(B)`
8. `sn04(B)`

Both multi-span node files reconstruct byte-exactly using the declared order and `"\n\n"` seam.

The semantic problem is not recursion or assembly. It is that the first parent/child boundary is anchored after the actual basement departure.

### Inline passages correctly unseparated

- Lines 88–90: the sphere’s projected historical fragments are brief images, not sustained alternate scenes.
- Lines 100–102: loss of Keen’s birthday memory and GPT’s distant voice are brief effects during the steps encounter.
- Lines 117–121: excavation visions are intrusive fragments, not a separately staged archaeological scene.
- Lines 221–223: Keen and Lyra’s astronomy-section departure is reported from Isla’s basement focal thread and is not separately dramatized.
- Lines 362–388: Isla recounts the basement event on the main level; this is dialogue and summary, not a second departure.

### Metadata, ordering, and identity

Metadata lines 1–4 and 429–430 are correctly external. Hashes, exact-once ownership, materialized bytes, hierarchical IDs, and sequence order all pass.

Identity is only partially semantically stable:

- The recursive IDs and parent links are correct.
- The top-level identities no longer consistently correspond to the live areas named in their titles because several boundary transitions occur earlier than their spans.
- `ch066-sn04-ns01` is a valid relational identity but has an invalid first boundary.

### Chapter blocker

**Yes.** Multiple top-level `sn` boundaries and the enclosing basement-`ns` start require semantic correction before Chapter 066 can validate.

---

# Cross-chapter conclusions

## `sn` boundaries

### Semantically accepted

- Chapter 060: starts 13, 115, 163.
- Chapter 061: starts 6, 142, 154.
- Chapter 062: single `sn`, start 4.
- Chapter 063: opening start 6.
- Chapter 064: starts 6, 135, and 355.
- Chapter 065: starts 5, 35, 58, and 219.
- Chapter 066: opening start 5.

### Semantically disputed

- Chapter 063: `nar` should begin with the multi-location passage at line 331, not line 370.
- Chapter 064: line 207 does not establish a new occupied area.
- Chapter 066: boundaries at lines 41, 98, and 175 lag behind the live transitions.

## `ns` relationships

- **Missing:** Chapter 060, Keen’s metaphysical departure/return at lines 137–145.
- **Valid but mis-anchored:** Chapter 066 basement `ns`; departure begins by lines 175–185, not line 207.
- **Valid recursive child:** Chapter 066 cottage-memory `ns`, lines 234–278.
- **No other `ns` required:** Chapters 061–065 after accounting for the Chapter 060 exception and Chapter 066 corrections.

## `nar`

- `ch063-nar01` is the correct node type.
- Its current lines 370–377 are valid `nar`.
- Its scope should include the multi-location/non-addressable passage beginning at line 331.

## Confirmed `bs` overlays

| Overlay | Declared range | Verdict |
|---|---:|---|
| `ch060-sn02-bs01` | 129–145 | **PASS** |
| `ch062-sn01-bs01` | 64–196 | **DISAGREEMENT** — start should be no later than line 56 under the current broad start rule |
| `ch065-sn04-bs01` | 333–392 | **PASS** |

All three are correctly modeled as overlays outside partition ownership and retain the nearest enclosing `sn` identity.

## Metadata exclusions

**PASS for all chapters.** The declared title/banner and terminal marker ranges are partition-external, while detached subchapter headings inside prose are preserved and forward-attached. Unassigned lines between spans are blank.

## Stable ordering and identity

**Mechanically PASS; semantically conditional.**

- IDs are deterministic and hierarchical.
- Parent IDs are valid.
- Manifest order and sequence are source-monotonic.
- Overlay identities use the nearest enclosing `sn`.
- Chapter 066 recursive identities and multi-span order are stable.
- Semantic identity is not fully validated where source boundaries do not match occupied areas or interruption points.

---

# Final validation decision

## `BOOK_11_SCENE_STRUCTURE_VALIDATED`

**NOT GRANTED.**

The following unresolved semantic blockers prevent validation:

1. Add or otherwise resolve the Chapter 060 metaphysical `ns` at lines 137–145.
2. Reconcile the Chapter 062 `bs` start with the direct psychic assault at line 56.
3. Move the Chapter 063 `sn`/`nar` boundary to include the live multi-location passage beginning at line 331.
4. Resolve Chapter 064’s line-207 `sn` split, which lacks physical occupation of a new area.
5. Re-anchor Chapter 066’s top-level scene transitions and begin the basement `ns` at the actual departure rather than line 207.

No files were created or modified during this review.