# Canon Authority Hierarchy & Conflict Protocol

## The 7-level canon hierarchy

When two sources in a novel project disagree, higher priority governs (Level 1 overrides Level 7):

| Level | Source | Location | Rules |
|------:|--------|----------|-------|
| 1 | Explicit current user instruction | Active turn / prompt | Immediate authority; log a decision (`decisions/dec-NNN.md`) if it alters existing canon |
| 2 | Explicit user-approved canon changes | `decisions/dec-*.md`, `revisions/chg-*.md` | Supersedes older canon and older drafts |
| 3 | Established project canon | `CANON.md`, canonical entity files & `indexes/*.json` (`canon_status: canon`) | Source of truth for active continuity |
| 4 | Previously written manuscript content | `manuscript/chapters/*.md` | Binding once written unless explicitly retconned by Levels 1–2 |
| 5 | Approved project plans & outlines | `outlines/`, `STORY-BIBLE.md` | Authoritative plan until drafting or user direction supersedes it |
| 6 | Tentative proposals | Records with `canon_status: tentative_canon` or `proposed` | Provisional only; must never silently promote to `canon` |
| 7 | Agent-generated suggestions | Conversation brainstorms / unapproved notes | Zero canon authority until user approves |

## Controlled `canon_status` values

- `canon` — Established, binding truth in the fictional universe.
- `tentative_canon` — Working provisional assumption used so drafting can proceed; marked `[ASSUMPTION]` until user confirms.
- `proposed` — Suggested idea (e.g., a proposed twist or character death); NOT part of the novel yet.
- `retconned` — Previously canon, deliberately replaced by a user-approved change (`revisions/chg-*.md`); retained for historical audit.
- `superseded` — Replaced draft or earlier plan version.
- `unknown` — Fact not yet decided; do not fabricate silently if consequential.
- `deliberately_ambiguous` — Intentionally left unresolved by the user (e.g., ambiguous death, unspecified date, unreliable memory). Do NOT resolve or "fix" it.

## Non-negotiable conflict rules

1. **Same-level contradiction -> halt and escalate.** If two Level 3 files (or two chapters at Level 4) contradict each other (e.g., `char-elena.md` says green eyes while `ch-002.md` says dark brown eyes), NEVER pick one silently. Report both file paths, line/field references, and downstream impact, then ask the user which is canonical.
2. **Proposals never masquerade as canon.** Never write an unapproved `proposed` or `tentative_canon` death, twist, or retcon into `CANON.md` or mark it `canon` without user approval.
3. **Research never silently overrides canon.** If real-world research contradicts an established story fact, flag the mismatch and let the user choose historical fidelity or deliberate artistic license (`fictional_invention`).
4. **History is archived, never erased.** Retcons update active records, move old versions to archive or `historical_*` fields, and record the lineage in `revisions/change-log.md`.
