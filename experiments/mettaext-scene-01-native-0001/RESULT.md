# Native Mettaext scene_01 extraction experiment

Status: observational only; no promotion to EngAIn, Ob-Scene, OSP, canon, or runtime truth.

## Scope

Source:

`/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md`

Source SHA-256:

`b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529`

EngAIn implementation:

`/home/mytruelove/Desktop/burdens_of_a_forgotten_past/EngAIn/tier3/mettaext`

EngAIn HEAD before run:

`a1deabf3a7a54626b2f3b237a6a0b5bef1d6a5e5`

All generated artifacts were directed outside EngAIn and outside the source vault into this experiment directory.

No Ollama model was used. This experiment measures the existing deterministic Mettaext implementation itself.

## Native stages executed

- Chapterroom Pass A/B/C
- Disconnected Chapterroom Pass B5 environment detector
- Passroom Pass 1 explicit segmentation
- Passroom Pass 1 spatial signals
- Passroom Pass 2 enhanced inference
- Passroom Pass 3 merge

Passes 4 and 5 were not used for semantic evaluation because the active pipeline runner supplies `FirstAge` and `Beach` as operator constants; those values are not extracted from this scene.

## Observed output

### Chapterroom

- title: `Scene 01`
- line count: 28
- word count: 760
- book hint: none
- era hint: none
- scene count: 1
- boundary method: `mechanical_word_chunk`
- authored scene boundaries proven: false

The bold `**Scene 01**` line was not recognized as an authored scene boundary. The file became one scene only because its 760 words fit below the 900-word mechanical chunk target.

### Pass 1 explicit segmentation

- total merged segments: 69
- narration: 51
- dialogue: 4
- blank: 13
- internal monologue: 1

Speaker labels on the four dialogue units:

- Kael: 1
- Elian: 2
- unknown: 1

Correct behavior:

- Opening Kael attribution was recognized.
- Two Elian dialogue starts were recognized.
- The Elder's final quote was preserved as dialogue, though unresolved.

Incorrect or incomplete behavior:

- `**Scene 01**` was classified as internal monologue because the full-line asterisk rule consumed Markdown bold.
- Kael's multi-sentence quoted reply was split into narration and not retained as dialogue.
- Later quoted sentences in multi-quote paragraphs were split into narration.
- The Elder attribution was not resolved because the following attribution begins lowercase: `the Elder called`.

### Pass 2 inference

Candidate names were found, then blocked by the runtime ontology filter:

- Oakhaven: 3 mentions
- Elian: 10 mentions
- Kael: 6 mentions
- Elder: 5 mentions

Official Pass 2 output:

- accepted characters: 0
- speaker inferences: 0
- emotion inferences: 0
- action inferences: 0
- thought inferences: 0
- relationship inferences: 0

This is fail-closed with respect to `world_rules.json`, but it means the current Pass 2 output cannot serve as a source-fact extractor for a new scene whose names have not already been admitted to runtime ontology.

### Pass 1 spatial

Five signals were emitted:

1. `within` — extracted from Elian having lived within a three-mile radius; subject/object hints are poor (`years`, `threemile radius`).
2. `in_front_of` — false positive from temporal/metaphorical `the one before`.
3. `movement` — weak/incorrect spatial reading of `moved with a casual laziness`.
4. `stand` — useful event detection, but bad hints (`simply`, `up leaving`).
5. `through` — useful window traversal evidence, but subject hint is the verb `leaped` rather than Kael.

The extractor did not recover the final Elian-followed traversal as a separate movement event, nor a structured start/end state.

### Pass B5 environment

Proposed:

- terrain family: `coastal`
- region: `ethereal`
- boundary hints: `wall`, `border`, `door`
- hazard hints: `collapse`, `fire`
- atmospheric hints: `silence`, `echo`

The central present environment is actually the cottage in Oakhaven. The proposed labels demonstrate unresolved narrative modality:

- `coastal` was driven by dialogue about the absent/referenced Glass Coast.
- `ethereal` was driven by the Elder's belief that the outside world was a `void`.
- `border` was driven by `bordered on a coma`, not a physical boundary.
- `collapse` refers to a decade-old grain-silo event, not necessarily a current scene hazard.

This stage does collect several useful evidence sentences, including packed dirt, leaking roof, damp earth, river, mud, and environmental sound. It does not distinguish present, referenced, remembered, hypothetical, historical, or believed facts.

## Capability verdict

The current deterministic Mettaext can reliably provide:

- source intake metadata
- raw-text preservation
- coarse sentence segmentation
- some explicit dialogue/speaker extraction
- a proposal-level scene packet
- keyword evidence sentences
- a few spatial/movement signal candidates
- fail-closed rejection of unknown runtime entities

It does not currently produce the scene contract needed by Ob-Scene. In this test it did not reliably extract:

- primary present location
- present versus referenced locations
- present versus absent entities
- objects/props as structured facts
- complete dialogue turns
- reliable actions with actor and target
- entrances/exits as structured boundaries
- scene-start state
- scene-end state
- state changes
- asset requirements
- evidence citations tied to every promoted fact

## Bottom line

Mettaext is useful as a deterministic evidence preprocessor, but its current outputs are not sufficient as accepted scene knowledge and should not be mapped directly into `.osp`. The most important architectural gap is not raw parsing; it is modality/presence classification before ontology admission and package compilation.
