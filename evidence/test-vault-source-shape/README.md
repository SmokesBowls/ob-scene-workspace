# Test Vault Nested Scene-Source Evidence

Status: observed; non-canonical until explicitly accepted
Date: 2026-07-21
Vault: `/mnt/data-drive/test vault`
Attached source: `/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md`

## Observed vault shape

The folder is an Obsidian vault because it contains `.obsidian/`.

Its authored story is hierarchically organized:

```text
test vault/
├── .obsidian/
├── Welcome.md
└── book 01/
    └── chapter 001/
        ├── scene_01/
        │   ├── scene_01.md
        │   └── scene_01_analysis.md
        ├── scene_02/scene_02.md
        ├── ...
        └── scene_14/scene_14.md
```

Observed authored-scene count by filename: 14 (`scene_01.md` through `scene_14.md`).

## Attached scene

`scene_01.md` is prose rather than a Godot declaration. It establishes a cottage in Oakhaven, the present characters Elian and Kael, an off-room Elder approaching during census, physical objects and actions, and a state transition in which Elian and Kael leave through the back window.

This demonstrates the intended upstream problem: scene/world facts must be extracted from story source before they can satisfy the donor-derived scene capability contract.

## Active EngAIn read-only probe

The active implementations were called in memory without writing an index:

```text
TEST_VAULT_DISCOVERED=True
BOOK_COUNT=1
CHAPTER_COUNT=0
BOOK_IDS=['book 01']
CHAPTER_IDS=[]
BROAD_SOURCE_INDEX_COUNT=16
```

Interpretation:

1. `vault_discovery.py` successfully finds the vault dynamically.
2. `chapter_discovery.py` admits `book 01` because its name starts with `book`.
3. `chapter_discovery.py` finds zero chapters because it only inspects immediate `.md`/`.txt` children of `book 01`; the actual source is nested under `chapter 001/scene_*/`.
4. `vault_source_index.py` recursively finds the files, but also includes `Welcome.md` and `scene_01_analysis.md`; its own contract says it is evidence-only, not parse truth.

Therefore the existing pipeline has two proven pieces and one gap:

```text
vault discovery                  PASS
book-prefix admission            PASS
nested chapter/scene traversal   NOT IMPLEMENTED by chapter_discovery.py
```

## Generated-analysis boundary

`scene_01_analysis.md` is not clean authored source. It contains:

- model thinking/reasoning text;
- terminal ANSI control sequences;
- repeated self-correction;
- a partial/truncated analysis rather than a stable contract artifact.

The recursive broad indexer currently includes it. A future canonical story parser must distinguish authored scene prose from generated analysis artifacts; it must not treat both as equal source authority.

No cleanup or mutation of the test vault was performed.

## Local model context supplied by the user

The user reported these locally available Ollama models:

```text
qwen3:8b
qwen3.5:9b
spindle/botforgodot:latest
qwen2.5-coder:7b-instruct
qwen2.5:7b-instruct
llama3.2:latest
```

This inventory may support later extraction experiments, but model choice does not settle source authority, output schema, deterministic validation, or generated-file placement. The inventory is contextual and may change.

## Contract consequence

Do not replace the existing dynamic vault discovery or `book*` admission rule. The next contract question is narrower:

> After a `book*` folder is admitted, what deterministic traversal and file-classification rule identifies authored chapter/scene source while excluding generated analyses and unrelated notes?

That question must be answered before running semantic extraction across the test vault.
