# Ob-Scene Decision Records

Decision records capture why the architecture changed or a direction was selected. They complement discovery artifacts, which record what was observed.

## Status meanings

- `Accepted` — current governing choice.
- `Provisional` — governs the current phase but must be reconsidered at a named boundary.
- `Superseded` — retained for history; replaced by a later decision.
- `Rejected` — considered but not selected.

## Records

- `DECISION-0001-workspace-location.md` — use `/mnt/data-drive/ob-scene-workspace` as the neutral production/discovery root.
- `DECISION-0002-donor-scene-method.md` — perform donor archaeology before defining `.osp`.
- `DECISION-0003-compiler-location.md` — keep compiler specifications and isolated prototypes in the neutral workspace; defer final repository placement until assembly.
- `DECISION-0004-freeze-kenney-reference-fixture.md` — close active donor archaeology and freeze Kenney as the reference fixture.
- `DECISION-0005-workspace-vault-separation.md` — keep the development workspace separate from the authored source vault.
- `DECISION-0006-existing-engain-book-ingress.md` — reuse dynamic vault discovery and top-level `book*` story ingress.

## Required fields

Every decision record must state:

- Decision
- Date
- Status
- Context
- Alternatives considered
- Reason
- Consequences

A later reversal must create a new decision record and mark the earlier record `Superseded`; do not erase the earlier reasoning.
