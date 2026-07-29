# Scene Extraction Experiment 0001 — Result

Status: completed, candidate contracts rejected by semantic gate
Date: 2026-07-22

## Question

Can a local Ollama model read one authored scene and produce a bounded Ob-Scene scene-fact candidate without modifying the vault, writing code into EngAIn, inventing assets, or exposing model reasoning?

## Input

Source:

`/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md`

SHA-256:

`b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529`

The test vault was read only. All experiment artifacts were written under the non-vault Ob-Scene workspace.

## Runtime

```text
Ollama: 0.32.1
Model: qwen3.5:9b
Temperature: 0
Seed: 42
Thinking requested: false
Structured output: JSON Schema
```

The model returned no `thinking` field in either completed attempt.

## Experimental boundary

The prompt prohibited:

- runtime or game-engine implementation;
- invented assets;
- transforms, cameras, effects, or mechanics;
- treating remembered/referenced things as present;
- commentary and reasoning output.

The JSON Schema required source identity, locations, entities, objects, entrances/exits, actions, dialogue, starting and ending state, state changes, explicit asset references, and uncertainties.

This schema is experimental evidence, not an accepted Ob-Scene contract.

## Attempt 1

```text
wall time: 125.896 seconds
prompt tokens: 1454
generated tokens: 1990
done reason: stop
JSON Schema: PASS
semantic gate: FAIL
semantic errors: 28
thinking leakage: none
explicit asset references: []
```

Useful extraction included Kael, Elian, the cottage, several actions, the back-window exit, and the final location change.

Major failures included:

- non-contiguous evidence strings abbreviated with `...`;
- quotation marks and speech attributions inside dialogue text;
- only four of eight quoted spans represented;
- Elder and merchant omitted;
- Elder's staff classified as a location;
- river incorrectly classified as present;
- physically present knife classified as referenced;
- back-window use omitted Kael;
- front door marked used;
- ending conditions left empty.

## Attempt 2: validator-guided repair

The full source, prior candidate, and all 28 validator failures were sent back to the same model. The model produced a complete replacement.

```text
wall time: 206.124 seconds
prompt tokens: 4047
generated tokens: 2450
done reason: stop
JSON Schema: PASS
semantic gate: FAIL
semantic errors: 16
thinking leakage: none
explicit asset references: []
```

The repair resolved the missing Elder and merchant, object/location category issue, river and knife presence errors, door/window usage, and ending-state omission.

Remaining failures were concentrated in deterministic fidelity:

- evidence still used invented abbreviation ellipses;
- some action evidence merged non-contiguous source spans;
- dialogue still included quotation marks or attribution text;
- disjoint dialogue spans were merged;
- five dialogue records were produced for eight source quotation spans.

## Verdict

```text
OLLAMA_API_EXECUTION=PASS
THINKING_DISABLED=PASS
STRUCTURED_JSON=PASS
JSON_SCHEMA=PASS
NO_INVENTED_ASSET_REFERENCES=PASS
SEMANTIC_ACCEPTANCE=FAIL
CANONICAL_CONTRACT_PROMOTION=REJECTED
```

The experiment proves that local Ollama can produce a useful scene-sized structured candidate. It does not yet prove that the candidate is safe to promote as the canonical scene contract.

This is consistent with the intended authority model:

```text
AI proposes
validator rejects or accepts
AI never self-promotes
```

## Manifest consequence

The prose contains no literal asset paths, embeds, or wiki-links. Both attempts correctly emitted:

```json
"explicit_asset_references": []
```

Therefore an authoritative `asset_manifest.md` must remain a separate declaration surface. Ordinary prose mentions such as cottage, knife, window, coat, and potato are semantic objects—not automatic runtime-asset dependencies.

## Recommended extraction split

The failure pattern suggests that one model pass is being asked to do two different kinds of work:

1. exact textual recovery;
2. semantic classification.

The safer next experiment is:

```text
scene_01.md
    -> deterministic source-span extraction
       (quoted dialogue, paragraph spans, path identity)
    -> Ollama semantic classification over pinned spans
       (presence, role, action, state)
    -> deterministic source-substring and schema gates
    -> candidate scene contract
```

Exact dialogue and evidence copying should be deterministic wherever possible. Ollama should classify bounded source spans rather than being trusted to reproduce them exactly from memory.

## Artifact map

- `prompt.md` — bounded extraction instructions
- `scene-facts.schema.json` — experimental structured-output schema
- `run_ollama.py` — attempt-1 runner
- `repair_ollama.py` — validator-guided attempt-2 runner
- `scene_01.contract.experimental.json` — rejected attempt 1
- `scene_01.contract.attempt-02.json` — rejected attempt 2
- `ollama-response.json` — raw Ollama attempt-1 response
- `ollama-response.attempt-02.json` — raw Ollama attempt-2 response
- `run-metadata.json` — attempt-1 metrics
- `run-metadata.attempt-02.json` — attempt-2 metrics
- `validate_contract.py` — schema/source/fixture validator
- `validation-report.json` — attempt-1 rejection
- `validation-report.attempt-02.json` — attempt-2 rejection
