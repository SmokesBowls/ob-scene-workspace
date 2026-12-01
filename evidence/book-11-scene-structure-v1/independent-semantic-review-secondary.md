# Independent Semantic Review — Book 11, Chapters 060–066

**Basis.** Applied the live v0.6 semantic rules: `sn` is a playable area occupied by a cast; departure followed by return creates `ns`, recursively; distinct sustained memories/visions qualify, while brief overlays remain inline; `nar` is preserved non-playable narration; `bs` begins with sustained material engagement and ends when the final concurrent hostile thread demonstrably stops (`Ob-Scene Scene Decomposition — Discovery Notes v0.6.md:14-20,42-63,109-123`). Citations below are to the live chapter sources. Mechanical hash agreement cannot cure a semantic boundary error and was not otherwise reviewed.

## Chapter 060 — **DISAGREEMENT**

- **`sn` boundaries:** `sn01→sn02` at **115** is correct: Tran and Keen “burst into the village square” (`060_painted_sky.md:113-119`). `sn02→sn03` at **163** is correct by forward attachment of the road subchapter; travel begins at 167 (`060_painted_sky.md:163-173`).
- **Missing village cutaway `ns` nodes:** the narrative leaves the field for separately observable action involving Elyse in the village (**59–61**), Rowan at the forge (**63–65**), and Garric at his desk (**67–71**), then returns to Tran/Keen’s thread at 77 (`060_painted_sky.md:57-77`). Treating all three as inline merely because Tran/Keen do not travel is inconsistent with the narrative-departure rule.
- **Missing `ch060-sn02-ns01`:** Keen enters a sustained, separately observable spirit realm at **137–143** (“auditory world vanished,” walks among souls, attacks auras), then is explicitly “shocking…back into her body” at **145** (`060_painted_sky.md:135-147`). Correct ownership is parent `sn02` through 135, child `ns` 137–143, parent resumed at 145.
- **`bs`:** `ch060-sn02-bs01` **129–145** is semantically correct: Tran materially engages at 129, Keen’s concurrent hostile thread continues through 143 and demonstrably terminates at 145 (`060_painted_sky.md:127-145`). It remains parented to the nearest `sn` even though part lies in the omitted child `ns`.
- **Inline passages:** the instant fractured-sky image at 47 is correctly inline (`060_painted_sky.md:43-49`); the three village vignettes and spirit passage are not.
- **Metadata:** 1–11 and 214–216 are properly external (`060_painted_sky.md:1-15,213-216`).
- **IDs/order:** existing top-level `ch060-sn01..03` order is sound, but the omitted children require `ch060-sn01-ns01..03` and `ch060-sn02-ns01` in encounter order; the manifest’s “no ns nesting” sequence is therefore semantically false (`chapter060.manifest.json:39-111`).

## Chapter 061 — **DISAGREEMENT**

- **`sn01→sn02` is late:** interdimensional transit begins when Thang and Rongtai are “torn apart and reconstituted” at **138**, and by 140 they are being carried through the void (`061_the_heir.md:134-146`). Correct split is `sn01` ending 136 and transit `sn02` beginning 138, not 142.
- **`sn02→sn03` at 154 is correct:** the forward-attached “Crater Landing” heading precedes the completed arrival at 158 (`061_the_heir.md:150-160`).
- **Inline/ns/nar/bs:** no sustained departure-and-return inside a scene, no `nar`, and no sustained combat; none should be added.
- **Metadata:** 1–5 and 205–206 are correct (`061_the_heir.md:1-8,204-206`).
- **IDs/order:** `ch061-sn01→sn02→sn03` remains correct; only the first span boundary is wrong (`chapter061.manifest.json:38-92`).

## Chapter 062 — **DISAGREEMENT**

- **Top-level `sn`:** one Falcon Ridge `sn` is correct; no physical area departure occurs.
- **Inline memory flashes:** Tran continues parrying, speaking, and fighting during the inherited flashes, so **70–96** correctly remains inline (`062_falcon_ridge_showdown.md:64-96`).
- **Missing `ns`:** the shared vision is an explicit sustained nexus where the four characters “stood together,” each contributes an attributed thought, and “the vision faded” at 242 (`062_falcon_ridge_showdown.md:228-242`). Correct child extent is **232–240**, with parent return at 242.
- **`bs` range disagrees:** hostilities materially engage the focal defenders through Kha’therak’s direct consciousness assault at **56**, not 64 (`062_falcon_ridge_showdown.md:52-64`). The last hostile thread demonstrably stops when “the transformation was complete” at **194**; gratitude at 196 is aftermath (`062_falcon_ridge_showdown.md:180-196`). Correct semantic range: **56–194**, not 64–196.
- **Metadata:** 1–3 and 327–328 are correct (`062_falcon_ridge_showdown.md:1-6,324-328`).
- **IDs/order:** retain `ch062-sn01`; add `ch062-sn01-ns01`. Existing `bs` ID/parent remains correct, but its span does not (`chapter062.manifest.json:43-81`).

## Chapter 063 — **DISAGREEMENT**

- **`nar` begins too late:** the forward-attached “The Land Remembers” section at **331** starts a parallel montage: Tran/Viên’s path, Ironspire’s group, the community, and Ulric are intercut across distinct locations (`063_the_iron_hand.md:331-359`). Lines 362–368 continue non-spatial cosmic commentary, and 370–376 are only its concluding subchapter (`063_the_iron_hand.md:361-376`). Correct `ch063-nar01` extent is **331–377**, not 370–377.
- **Pre-`nar` extent:** line 328 remains the farewell scene’s final actual-separation beat, so `sn01` may end at **328** (`063_the_iron_hand.md:318-328`).
- **Inline passage:** Thang/Rongtai’s escape is only an off-page summary at 266, with no separately dramatized location, so it correctly stays inline (`063_the_iron_hand.md:256-268`).
- **No `bs` or `ns`.**
- **Metadata:** 1–5 and 378 are correct (`063_the_iron_hand.md:1-5,374-378`).
- **IDs/order:** `ch063-sn01→ch063-nar01` is correct, as are type/routing semantics; only their live extents are wrong (`chapter063.manifest.json:43-84`).

## Chapter 064 — **DISAGREEMENT**

- **`sn01→sn02` is late:** the “Northern Eye” heading begins at **112**, and the cast crests the ridge and sees the new site at 116 (`064_pass_through_shadow_and_flame.md:110-120`). There is no semantic transition at 135; Khe is encountered at the same Northern Eye (`064_pass_through_shadow_and_flame.md:133-149`).
- **The split at 207 is unsupported:** at 211 they remain “at the threshold”; the central hub is merely visible **through the portal** (211–219). Orathiel and the pedestal appear between “the portal and their current location” (`064_pass_through_shadow_and_flame.md:207-221,229-247`). Thus “Central Hub” is not a new occupied area: current `sn02` and `sn03` must be one Northern Eye/gateway scene.
- **Asteroid boundary at 355 is correct:** the heading is forward-attached and the emergency system deposits them in the asteroid field at 359 (`064_pass_through_shadow_and_flame.md:347-365`).
- **Inline passages:** Rongtai’s one-sentence Scholar flash at 69 and Khe’s sensory fragments at 149–153 are overlays without a sustained departure and correctly remain inline (`064_pass_through_shadow_and_flame.md:63-73,145-157`).
- **No `ns`, `nar`, or `bs`:** pursuit lacks contact; portal imagery is not occupation.
- **Metadata:** 1–5 and 380–381 are correct (`064_pass_through_shadow_and_flame.md:1-8,377-381`).
- **IDs/order:** the semantic order is three scenes: forest, Northern Eye/gateway, asteroid field. Existing `ch064-sn03` should not exist as a separate node; existing asteroid `sn04` consequently becomes the third scene. Current IDs/order and sequence are semantically wrong (`chapter064.manifest.json:34-105`).

## Chapter 065 — **PASS**

- **All `sn` boundaries are supported:** descent begins with the forward-attached heading at **35** (`065_secrets_of_the_deep.md:29-39`); the vast chamber begins at **58** (`065_secrets_of_the_deep.md:50-64`); the Mural Chamber begins with its heading/legacy marker at **219** and physical entry at 225 (`065_secrets_of_the_deep.md:213-227`).
- **`bs` 333–392 is exact:** the first sustained charge occurs at 333, while line 392 confirms the Galla-Stones “are not attacking anymore” (`065_secrets_of_the_deep.md:325-345,359-392`).
- **Inline passages:** mural images/brief visions at 229–235 and the future glimpse at 471–475 do not establish sustained active spaces and correctly remain inline (`065_secrets_of_the_deep.md:225-238,469-477`).
- **No `ns` or `nar`.**
- **Metadata:** 1–4 and 503–504 are correct (`065_secrets_of_the_deep.md:1-7,498-504`).
- **IDs/order:** `ch065-sn01→sn02→sn03→sn04`, with `ch065-sn04-bs01`, is semantically correct (`chapter065.manifest.json:33-122`).

## Chapter 066 — **DISAGREEMENT**

The recursive structure is conceptually correct, but most live transitions precede the declared coordinates:

1. `sn01→sn02`: **37**, when they pass through outer defenses/checkpoints, not 41 (`066_the_first_tongue.md:33-45`).
2. `sn02→sn03`: **82**, where Lyra is encountered on the Grand Library’s broad steps, not 98 (`066_the_first_tongue.md:71-96`).
3. `sn03→sn04`: **153**, forward-attached to the library-interior section entered at 157, not 175 (`066_the_first_tongue.md:145-163`).
4. `sn04→ns01`: **175**, forward-attached to the basement-archive descent and arrival, not 207 (`066_the_first_tongue.md:165-185`).
5. Recursive `ns01→ns01-ns01`: **232**, where Isla is explicitly no longer only in the basement but simultaneously in the childhood cottage, not 234 (`066_the_first_tongue.md:223-238`).
6. Recursive return to parent `ns01`: **278**, where “The memory faded” and adult Isla returns, not 279 (`066_the_first_tongue.md:272-284`).
7. Return to `sn04`: **324** is correct by forward attachment to her main-level reappearance at 328 (`066_the_first_tongue.md:318-332`).

Accordingly, the semantic spans are: `sn01` **5–35**; `sn02` **37–81**; `sn03` **82–151**; `sn04` **153–173 + 324–428**; `sn04-ns01` **175–231 + 278–322**; recursive child **232–276**.

- **Inline passages:** artifact projections at 88–90 and remote GPT voice at 102 are brief overlays (`066_the_first_tongue.md:84-104`). Keen/Lyra’s astronomy trip is mentioned but never followed; the narrative remains with Isla (`066_the_first_tongue.md:213-225`). All correctly remain inline/non-node.
- **No `nar` or `bs`.**
- **Metadata:** 1–4 and 429–430 are correct (`066_the_first_tongue.md:1-7,426-430`).
- **IDs/order:** `ch066-sn01..04`, child `ch066-sn04-ns01`, and recursive `…-ns01-ns01` are correctly formed and ordered; their declared spans/sequence coordinates are semantically wrong (`chapter066.manifest.json:29-142`).

## Unresolved Semantic Blockers

1. Chapter 060 lacks three village cutaway children and Keen’s spirit-realm `ns`.
2. Chapter 061 assigns the opening interdimensional transit to the Moon scene.
3. Chapter 062 omits the shared-nexus `ns` and over-contracts/extends its `bs`.
4. Chapter 063 delays `nar01` from 331 to 370.
5. Chapter 064 delays the Northern Eye transition and invents an unsupported Central Hub scene, invalidating IDs/order.
6. Chapter 066’s recursive model is right, but six departure/return boundaries lag the live transitions.

# Final verdict: **BLOCKED**

Only Chapter 065 passes semantically. No files were created or modified; review was read-only.