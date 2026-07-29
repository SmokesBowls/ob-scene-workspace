# Mettaext Scene Source Witness v0.1

Status: Ticket 1 evidence boundary
Contract: `mettaext.scene_source_witness.v0.1`
Authority: `structured_witness`
Promotion state: `evidence_only`

## Purpose

This contract binds deterministic lexical source occurrences to one exact UTF-8 scene-source file.

```text
one pinned scene-source file
    -> deterministic surface-occurrence witnesses
    -> evidence-only manifest fragment
    -> independent toxic gate
```

Its foundational law is:

```text
Discoverability does not imply authority.
```

A witness states only that an exact surface occurrence exists at an exact source span and that the declared extractor emitted it from the pinned source bytes.

## What is witnessed

The v0.1 extractor emits every Unicode word-like surface whose first character is uppercase. It intentionally performs no stop-word filtering, identity resolution, ontology lookup, semantic classification, or deduplication by spelling.

This deliberately broad lexical rule means words such as `The` or `He` may be witnessed alongside names such as `Kael`. All remain unclassified surface candidates. Later systems may propose meanings without rewriting this evidence.

Repeated spellings at different source spans remain separate witnesses with separate IDs.

## Span convention

Every span is zero-based and half-open:

```text
[start, end)
```

Each witness carries both UTF-8 byte offsets and decoded Unicode character offsets, plus one-based line and column diagnostics. The independent gate reconstructs the surface from both byte and character spans and requires exact equality.

Witness IDs are deterministic functions of:

- source SHA-256;
- byte start;
- byte end;
- exact surface bytes.

IDs do not assert identity across occurrences or scenes.

## Authority boundary

The fragment may assert:

- exact source hash and relative source path;
- producer and extractor identity;
- exact surface text;
- exact occurrence span;
- deterministic ordering and count.

It may not assert:

- entity identity;
- presence;
- truth;
- acceptance;
- runtime admission;
- execution;
- canon;
- rendering readiness;
- OSP emission.

The gate rejects forbidden authority-bearing keys before schema validation. Schema success does not promote the fragment.

## Filesystem boundary

The builder opens the declared source root as a directory descriptor and walks the stable root-relative source path with `dir_fd` plus `O_NOFOLLOW`. Symlink components are rejected, and containment and source-byte reads are therefore bound to the same opened object even if pathnames are concurrently replaced. Absolute source paths are operator inputs only and are not serialized; the fragment records the descriptor-walk path.

The producer itself performs no persistence operation. Its CLI/runtime emission path duplicates stdout once, checks and writes through that same descriptor, and accepts only a FIFO/pipe descriptor; regular files, character devices, sockets, block devices, directories, and every other descriptor kind are rejected. It exposes no purpose-built output-path or file-writing function and has no directory-creation operation. Direct shell redirection to a file is therefore rejected. Output must cross a pipe to a separate supervised sink; any durable capture performed by that sink is outside the producer and requires its own authority and safety contract.

This execution boundary does not claim that importing a Python module deprives arbitrary caller code of Python builtins or filesystem APIs available through imported library objects. A hostile importing caller that independently invokes those general-purpose APIs is outside the producer execution boundary. The stronger, testable claim is that this producer offers no purpose-built persistence API and its own CLI/runtime emission route is pipe-only.

This is a structural no-write boundary, not a pathname-containment or atomic-replacement claim for an external sink. The builder does not write into the source vault or anywhere else. It does not invoke EngAIn, consult runtime policy, dispatch, render, or emit `.osp`.

## Deterministic serialization

Output uses:

- UTF-8;
- sorted object keys;
- two-space indentation;
- Unicode preservation;
- forbidden non-finite numbers;
- one trailing newline;
- source-order witness arrays.

## Independent validation

The gate independently checks:

- a canonical schema path and independently pinned exact schema SHA-256;
- strict JSON with duplicate-key and non-finite rejection;
- closed JSON Schema;
- no external schema references;
- all contract, authority, source-encoding, producer, extractor, ordering, and span constants independently of schema;
- evidence-only authority state;
- absence of forbidden authority claims;
- descriptor-bound, no-follow source containment, path, hash, size, and UTF-8 binding;
- non-empty witness set;
- exact count;
- unique deterministic witness IDs;
- ascending, non-overlapping, in-range spans;
- exact byte-span and character-span reconstruction;
- proof that byte and character coordinates identify the same occurrence;
- line and column agreement;
- an independent rerun of the declared lexical extractor, requiring the complete exact witness sequence.

## Explicit exclusions

Ticket 1 does not modify or execute Mettaext Passes 2–5, `filter_entities()`, `world_rules.json`, runtime admission, `.osp`, Godot, or canon state.
