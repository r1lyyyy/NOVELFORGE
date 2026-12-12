# Revision Plan Template

## Contents

- Plan document skeleton
- Finding registry format
- Pass definition format
- Decision gate format
- Effort sizing guide
- Tracking and re-sequencing rules

## Plan document skeleton

```markdown
# Revision Plan — <manuscript> — plan-v<N> — <date>
**Status:** active | **Supersedes:** plan-v<N-1> | **Sources:** audit-full-<date>, user notes (<n>), external letter (<who>), script outputs

## Decision gates (answer before dependent passes)
| Gate | Question | Blocks | Options (with costs) | Chosen |
|---|---|---|---|---|

## Pass 1 — Canon decisions
| ID | Item | Chapters | Skill | Effort | Verification | Status |
|---|---|---|---|---|---|---|

## Pass 2 — Structure
...

## Pass 3 — Scene work
...

## Pass 4 — Prose
...

## Pass 5 — Mechanical
...

## Reread checkpoints
<after pass X: reread <span>; after pass Y: reread <span>>

## Additions log (work discovered during execution)
| Date | Item | Source | Pass assigned |
|---|---|---|---|
```

## Finding registry format

Maintain at the plan's end (or a linked file) — the audit trail of harvest:

```markdown
## Finding registry
| ID | Symptom | Location | Source | Cluster | Root cause | Disposition |
|---|---|---|---|---|---|---|
| F01 | "middle drags" | ch 9–18 | user note 1 | C2 | agency deficit | Pass 2 item S-03 |
| F02 | same, external | ch 9–18 | editor letter | C2 | (merged into F01) | — |
| F03 | "cut subplot B" | — | user margin | C4 | CONFLICT with F07 | GATE G-02 |
```

Rules: every harvested finding gets an ID; merged findings point to their cluster; conflicts become gates, never silent choices.

## Pass definition format

Each pass is tier-pure (one dependency tier):

- **Scope:** chapters/material included.
- **Items:** ordered, each with owning skill and effort.
- **Entry condition:** gates resolved, prior pass exit criteria met.
- **Exit criteria:** per-item verification + pass-level check (e.g., "continuity-audit zero new violations; user reread of restructured seams").
- **Reread checkpoint:** what the author reads before the next pass begins.

## Decision gate format

| Field | Content |
|---|---|
| Question | <the canon/story choice in one sentence> |
| Blocks | <item IDs and passes that cannot proceed> |
| Options | <2–3, each with costs and downstream effects> |
| Default if unasked | <none — gates have no default; the user chooses> |

Canon questions (kill/keep, ending choice, retcon scope) are always gates. Taste questions within an agreed contract may proceed autonomously if `PROJECT.md` grants it — mark such items `autonomous-eligible`.

## Effort sizing guide

- **S** — single scene or ≤2 chapters, no structure moves: in-scene repair, plant insertion, line polish of one chapter.
- **M** — 3–8 chapters or one subplot: re-scene arc, braid integration, slop pass over an act.
- **L** — whole-act or manuscript-wide: reorder, merge threads, full prose de-uniformisation, full copyedit.

Weight by invasiveness, not word count: a 2-chapter reorder with seams is M–L; a 10-chapter line polish is M. State the invasiveness driver in the item.

## Tracking and re-sequencing rules

- **Statuses:** `todo` / `in-progress` / `done` / `blocked (gate G-nn)` / `dropped (reason)`.
- **Update triggers:** executing skills' change reports; user rereads; new findings.
- **Additions log:** work discovered mid-execution enters with date + source, assigned to a pass — never silently appended to a completed pass.
- **Re-sequencing:** when an executed pass changes the landscape (a cut removes a planned scene fix), mark affected items `dropped (superseded by S-nn outcome)` rather than leaving zombies.
- **Versioning:** structural changes to the plan bump the version; the old file's disposition is recorded (superseded in full / partially). One live plan at a time.
