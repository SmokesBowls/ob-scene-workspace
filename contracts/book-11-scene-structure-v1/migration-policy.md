# Book 11 Scene Structure v1 Migration Policy

Decision: controlled regeneration into one canonical Book 11 byte profile.

## Chosen policies

1. Canonical nodes and overlays end in exactly one newline byte (`0a`).
2. Multi-span joins use exactly two newline bytes (`0a 0a`), semantically one blank line between adjacent span bodies.
3. Declared chapter metadata is partition-external and independently validated.
4. Every nonblank prose line outside metadata belongs to exactly one `sn`, `ns`, or `nar` node.
5. `bs` is an overlap-permitted overlay and contributes no partition ownership.

## Why no legacy profiles

The pre-migration tree mixed one trailing-newline fixture (Chapter 060), no-trailing-newline fixtures (Chapters 061–066), and three-newline Chapter 066 multi-span seams. Grandfathering would make Book 11 input identity depend on chapter-specific hidden profiles. The historical bytes are fully preserved by `evidence/book-11-scene-structure-v1/pre-migration-hashes.json`; therefore one explicit migration is safer and replayable.

## Migration procedure

For every existing partition node:

1. Read its pinned chapter source.
2. Select its unchanged ordered source spans.
3. Reconstruct under `book-11-scene-structure.v1`.
4. Write canonical bytes without changing source spans, identity, type, parent, or order.
5. Record old and new hashes in `migration-receipt.json`.
6. Recompute word count and SHA-256.

For each `bs` overlay, materialize the confirmed live source span under the same byte policy and bind it to its nearest enclosing `sn`.

For the playtime derivative, preserve the canonical node byte-for-byte and write a separate derivative file produced by `remove_reader_facing_subchapter_markers.v1`.

## Protected evidence

No chapter source is rewritten by this migration. No pre-migration node is deleted without its original path, size, and SHA-256 already recorded. Kenney, OSP, Godot, EngAIn, Trixel, unrelated books, and repository roots are outside the mutation boundary.

## Non-claims

This migration does not improve prose, change semantic boundaries, extract ingredients, accept canon, compile `.osp`, or authorize runtime activity.
