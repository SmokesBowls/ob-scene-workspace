# Mettaext After Ticket 2 — TODO

> Ticket 2 is closed. This file lists decision points for a future ticket; it does not authorize implementation, Pass 3 consumption, runtime wiring, rendering, or canon promotion.

## Status legend

```text
[x] complete
[?] decision required
[ ] pending after explicit authorization
[!] forbidden under current authority
```

## Closed work

- [x] Validate the Ticket 1 trusted-upstream chain.
- [x] Replay all 80 exact source witnesses.
- [x] Group witnesses into 28 exact-surface candidates.
- [x] Preserve every candidate as `unknown_entity_like` at zero confidence.
- [x] Generate byte-identical fixture and operational candidate artifacts.
- [x] Independently validate the candidate partition and candidate IDs.
- [x] Pin and run the exact toxic-test node list.
- [x] Prove protected EngAIn and `pass3_merge.py` files unchanged.
- [x] Issue and independently replay the Ticket 2 receipt.
- [x] Commit exactly the six authorized Ticket 2 files.
- [x] Close Ticket 2 at `aa7061e1897cfa341f1339b2b3ec3eba2eb48f39`.

No Ticket 2 implementation tasks remain.

## Resume checklist

- [ ] `cd /mnt/data-drive/ob-scene-workspace`.
- [ ] Read `START_HERE.md` in this directory.
- [ ] Verify `git rev-parse HEAD` is still `aa7061e1897cfa341f1339b2b3ec3eba2eb48f39` before relying on this handoff.
- [ ] Confirm the Ticket 2 receipt hash is still `225bfe2bca505fdd09ce131568600e4497ced325b60f5be127cda08cd67c1ba2`.
- [ ] Confirm the candidate fixture and operational artifact still hash to `54a6857df31418a21d078e0e40e7b073a77f0d1e9ea5d3e7d592fde38953bea3`.
- [ ] Treat the existing untracked workspace material as pre-existing and out of scope; do not run broad `git add`, clean, or deletion commands.

## Decision 1 — What question should the next ticket answer?

Choose exactly one bounded question before designing files or code:

- [?] **Extraction evaluation:** What did native Mettaext extract, omit, duplicate, or distort relative to the exact source witnesses?
- [?] **Semantic adjudication:** Under what explicit evidence may an `unknown_entity_like` proposal be classified, and who owns that authority?
- [?] **Model comparison:** How do Ollama scene-extraction results compare with native Mettaext evidence without allowing either model to promote truth?
- [?] **Legacy compatibility reconnaissance:** What exact input/output contract does the existing legacy Pass 3 route consume, without invoking it or feeding Ticket 2 artifacts into it?
- [?] **Return to the Godot adapter:** Resume its separate handoff and closure backlog without combining it with Mettaext authority work.

Do not combine these into one ticket. Each has a different authority and risk boundary.

## Possible future Ticket 3 — Design only, not authorized

If semantic adjudication is selected, design a contract before code. The design must answer:

- [ ] What evidence classes are admissible for classification?
- [ ] Which component or human role owns classification authority?
- [ ] Can a candidate remain unresolved indefinitely?
- [ ] How are ambiguity, aliases, homonyms, and conflicting evidence represented?
- [ ] What confidence scale is permitted, and what does each value mean?
- [ ] Are model suggestions evidence, proposals, or forbidden inputs?
- [ ] How is source text cited without altering Ticket 1 witnesses?
- [ ] What new receipt proves classification without claiming runtime or canon authority?
- [ ] What toxic cases must fail closed?
- [ ] Which exact files may the ticket create or modify?

Required default posture:

```text
unknown remains unknown
zero confidence remains zero
absence of evidence is not evidence
capitalization is not identity
repetition is not semantic certainty
model output is not authority
```

## Possible extraction-evaluation ticket — Design only, not authorized

If the next goal is to learn what Mettaext actually extracts, keep evaluation separate from classification and consumption:

- [ ] Inventory the existing native Mettaext experiment artifacts.
- [ ] Pin their exact bytes and provenance before analysis.
- [ ] Define source-grounded comparison metrics against Ticket 1 witnesses.
- [ ] Record exact matches, omissions, fabricated surfaces, span drift, duplicate extraction, and normalization changes.
- [ ] Keep legacy labels as observed output, not accepted truth.
- [ ] Do not execute `pass2_enhanced.py` or `pass3_merge.py` without separate authorization.
- [ ] Produce an evaluation report that cannot be consumed as runtime or canon input.

Candidate existing experiment directory:

```text
experiments/mettaext-scene-01-native-0001/
```

Its presence does not authenticate its outputs.

## Possible Ollama-versus-Mettaext comparison — Design only, not authorized

If model comparison is selected:

- [ ] Pin the exact prompt, model identity, parameters, source bytes, raw response, and repair steps.
- [ ] Keep chain-of-thought/reasoning suppression as an interface concern; do not treat hidden or exposed reasoning as extraction evidence.
- [ ] Compare only externally observable structured outputs.
- [ ] Score both systems against source-grounded witnesses and explicit schemas.
- [ ] Separate syntactic validity from factual/source validity.
- [ ] Reject invented entities and unsupported semantic labels.
- [ ] Do not let a better score authorize Pass 3 or canon use.

Existing Ollama experiment material is under:

```text
experiments/scene-extraction-0001/
```

## Forbidden until a separate ticket explicitly authorizes otherwise

- [!] Feeding Ticket 2 candidates to `pass3_merge.py`.
- [!] Modifying or invoking the legacy Pass 2/Pass 3 route.
- [!] Changing `.metta` outputs or legacy world-rule files.
- [!] Treating `unknown_entity_like` as a person/place/organization/artifact classification.
- [!] Raising confidence above zero without a new evidence and authority contract.
- [!] Runtime admission, execution, spawning, or simulation wiring.
- [!] Godot consumption or rendering of candidate semantics.
- [!] Canon promotion.
- [!] EngAIn, Trixel, ZONJ, ZiegelWagga, or frozen Kenney donor changes.
- [!] Broadly staging the workspace's pre-existing untracked files.

## Required opening for any next implementation ticket

Before implementation authorization, produce:

1. a one-sentence bounded goal;
2. explicit authority owner;
3. trusted inputs and consumer-owned trust anchors;
4. exact allowed output and modification paths;
5. closed-world schema or code-owned validation rules;
6. toxic failure cases written before implementation;
7. independent validator or reviewer boundary;
8. receipt semantics and non-claims;
9. protected-file list;
10. an explicit hard stop.

Until that design is reviewed and authorized:

```text
NEXT_TICKET=UNSELECTED
PASS3_CONSUMPTION=false
RUNTIME_ACTIVITY=false
CANON_ACTIVITY=false
```
