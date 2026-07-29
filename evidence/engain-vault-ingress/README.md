# Existing EngAIn Vault Ingress Evidence

Status: verified against active EngAIn source
Date: 2026-07-21
EngAIn root: `/home/mytruelove/Desktop/burdens_of_a_forgotten_past/EngAIn`

## Vault discovery

Active implementation:

`tier1/engainos/tools/vault_discovery.py`

Verified behavior:

- Default scan roots include the user home, Downloads, Documents, Desktop, `/mnt`, and mounted-media locations (lines 31-44).
- A vault is a directory containing `.obsidian/` (lines 49-57 and 95-101).
- Discovery stops recursing after identifying a vault (line 101).
- The selected vault is written as `active_vault` in `engain_manifest.json` (lines 163-189).
- Existing behavior sets the output path to `<vault>/.engain` (lines 168-179 and 196-198).

## Story/chapter discovery

Active implementation:

`tier1/engainos/tools/chapter_discovery.py`

Verified behavior:

- It reads `active_vault` from the EngAIn manifest or accepts `--vault` (lines 160-165 and 223-232).
- It examines only immediate child directories of the vault root (lines 69-72).
- A directory is selected when `d.name.lower().startswith("book")` (line 71).
- It reads only immediate `.md` and `.txt` files in each selected book directory (lines 81-84).
- It writes `engain.chapter_index.v1` to `<vault>/.engain/chapter_index.json` (lines 31-34 and 168-177).
- It fails when no top-level book-prefixed folders exist (lines 241-244).

## Read-only behavior probe

A temporary vault was created under `/tmp` with:

```text
TestVault/
├── .obsidian/
├── Book_01/
│   └── 001_scene.md
├── notes.md
└── story/
    └── book_02/
        └── 002_nested.md
```

Observed output:

```text
VAULT_DISCOVERY_COUNT=1
VAULT_DISCOVERED=True
CHAPTER_BOOK_IDS=['Book_01']
CHAPTER_COUNT=1
BROAD_SOURCE_INDEX_COUNT=3
```

This proves that the canonical chapter-discovery lane accepts the top-level `Book_01` folder and ignores both the root note and nested `story/book_02` chapter.

## Separate broad indexer

`tier3/mettaext/vaultroom/vault_source_index.py` is a broader evidence-only indexer. It recursively indexes eligible `.md` and `.txt` files across the vault. It explicitly declares `authority: source_discovery` and says it is not parse truth, canon, or runtime.

Therefore:

```text
chapter_discovery.py
    = book-prefixed authored-story ingress

vault_source_index.py
    = broad source-discovery evidence
```

The broad indexer must not be mistaken for permission to parse every vault file as authored scene truth.

## Ob-Scene consequence

The existing compatible source shape is:

```text
<new-source-vault>/
├── .obsidian/
├── book_.../
│   └── *.md or *.txt
└── book_.../
    └── *.md or *.txt
```

A literal nested `<vault>/vault/story/book_...` or `<vault>/story/book_...` shape will not be found by the current chapter-discovery implementation. Supporting such nesting would require an explicit adapter or a deliberate EngAIn contract change; neither is currently approved.
