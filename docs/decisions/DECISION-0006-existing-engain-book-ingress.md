# DECISION-0006: Reuse the Existing EngAIn Vault and Book Ingress

Decision: Ob-Scene source-vault discovery starts from the existing EngAIn ingress boundary. EngAIn dynamically discovers an Obsidian vault by its `.obsidian/` directory, and authored story ingress is limited to immediate vault-root folders whose names begin with `book`, case-insensitively.

Scope clarification: this decision accepts vault discovery and `book*` folder admission. It does not accept the current non-recursive chapter-file traversal as sufficient for every source-vault layout.

Date: 2026-07-21

Status: Accepted

## Context

DECISION-0005 separated the non-vault Ob-Scene workspace from a new authored-source vault. Its first wording used `vault/story` as though it were necessarily a literal nested filesystem path.

Inspection of the active EngAIn code proved that an ingress contract already exists:

- `tier1/engainos/tools/vault_discovery.py` discovers vault roots dynamically by locating `.obsidian/`.
- `tier1/engainos/tools/chapter_discovery.py` examines immediate children of the vault root.
- It accepts only directories satisfying `name.lower().startswith("book")`.
- It reads immediate `.md` and `.txt` chapter files in those directories.
- It writes the chapter index beneath `<vault>/.engain/`.

A read-only temporary-vault probe confirmed that a top-level `Book_01` folder is accepted while a nested `story/book_02` folder is ignored.

## Alternatives considered

### Invent a new literal `vault/story` nesting contract

Rejected for the first vertical slice. Existing EngAIn chapter discovery would not see nested book directories without modification.

### Parse all Markdown anywhere in the vault

Rejected. That would erase the existing boundary between authored book content and unrelated vault notes. A separate broad source indexer exists, but it declares itself evidence-only rather than parse truth.

### Replace EngAIn discovery with a new Ob-Scene scanner

Rejected during contract discovery. It duplicates working machinery and hides whether the existing architecture can support the vertical slice.

### Reuse dynamic vault discovery and top-level `book*` ingress

Accepted. This preserves proven behavior and gives the new source vault a narrow authored surface.

## Reason

The current pipeline already expresses the separation needed by Ob-Scene:

```text
filesystem
    -> discover vault by .obsidian
    -> select active vault
    -> admit only immediate book* folders
    -> index only chapter .md/.txt files
    -> continue into scene extraction
```

Ob-Scene should first consume and test this existing boundary before proposing a replacement.

## Consequences

- `/mnt/data-drive/ob-scene-workspace` remains outside every vault.
- The new source vault's authored story surface consists of top-level `book*` folders.
- The observed `/mnt/data-drive/test vault` keeps scene prose below `book 01/chapter 001/scene_*/scene_*.md`; the current `chapter_discovery.py` admits the book but reports zero chapters.
- Nested chapter/scene traversal and authored-versus-generated file classification are now explicit unresolved ingress concerns.
- `vault/story` is treated as a logical role—vault-authored story—not an approved literal nested path.
- Root notes and non-book folders are outside canonical chapter ingress.
- Nested `story/book*` folders are outside the current contract.
- The first donor-equivalence source fixture must use the existing book-folder convention unless a later decision deliberately changes EngAIn.
- Existing `<vault>/.engain` output behavior is observed legacy behavior, not automatically accepted as final Ob-Scene cache placement. The source/cache boundary remains subject to contract review.
- The broad Mettaext source indexer remains evidence-only and must not be confused with canonical story parsing.
- EngAIn source files remain untouched during this discovery.

## Evidence

`evidence/engain-vault-ingress/README.md`

## Supersession relationship

This decision refines DECISION-0005's source-vault content wording. It does not supersede DECISION-0005's primary decision that the Ob-Scene workspace and source vault remain separate.
