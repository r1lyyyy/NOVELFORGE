---
name: canon-management
description: >
  Enforces the 7-level NOVELFORGE Canon Authority Hierarchy, maintains CANON.md
  and user decision logs (decisions/dec-*.md), and polices controlled canon_status
  states (canon, tentative_canon, proposed, retconned, superseded, unknown,
  deliberately_ambiguous). Use when logging canon decisions, authorizing retcons,
  separating brainstorming proposals from established facts, or resolving conflicting
  story records. Not for full manuscript continuity scanning (use continuity-auditing)
  or tracing downstream ripple effects of edits (use change-impact-analysis).
---

# Canon Management

Governs what counts as binding fictional truth inside a novel project. This skill enforces the 7-level Canon Authority Hierarchy, maintains `CANON.md` and `decisions/dec-NNN.md`, separates working assumptions and brainstormed proposals from established canon, protects intentionally ambiguous facts from accidental "completion," and guarantees that no same-level contradiction or irreversible canon mutation is ever resolved silently.

## When to use

- When the user explicitly establishes, changes, or retcons a canonical story fact, world rule, character fate, or timeline anchor.
- When two project records, chapters, or plans disagree and authority precedence must be adjudicated.
- When moving a detail between `proposed`, `tentative_canon`, `canon`, `retconned`, `superseded`, `unknown`, and `deliberately_ambiguous`.
- When brainstorming risks leaking unapproved ideas into `CANON.md` or `indexes/*.json`.
- When real-world research contradicts established fictional canon and the user must choose historical fidelity versus deliberate artistic license.

**When not to use:** Hand off manuscript-wide contradiction detection to `$continuity-auditing`, downstream edit impact tracing to `$change-impact-analysis`, epistemic tracking of who knows a secret to `$knowledge-state-tracking`, and initial unstructured brief parsing to `$creative-brief-intake`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CANON.md`, relevant `decisions/dec-*.md`, `revisions/change-log.md`, and the conflicting or targeted entity files and `indexes/*.json`.
- **Write / update (only on authorized canon creation, confirmation, or retcon — never during `analysis` mode):**
  - `CANON.md` (immutable anchors, deliberate ambiguities, major approved retcon pointers).
  - `decisions/dec-NNN.md` (every user-approved canon decision, conflict ruling, or authorized retcon).
  - Target entity Markdown file + synchronized `indexes/*.json` (`canon_status` field).
  - `PROJECT.md` (remove resolved items from "Open provisional assumptions" once confirmed).

## Workflow

1. **Classify the operation and authority level.** Determine whether the input is a Level 1 current user instruction, a Level 6 tentative proposal, a Level 7 brainstorm, or a conflict between existing records.
2. **Apply the 7-level hierarchy.** Compare conflicting sources using the table below. Higher authority wins automatically *only* when the levels differ; same-level conflicts always halt for user arbitration.
3. **Check ambiguity and irreversibility gates.** Verify whether the target field is marked `deliberately_ambiguous` (never auto-fill) or involves an irreversible mutation (character death, resurrection, major retcon, world-rule reversal — require explicit Level 1/2 authorization).
4. **Route consequential mutations before mutating.** If an authorized change alters existing Level 3 canon or Level 4 drafted prose, invoke `$change-impact-analysis` to map downstream breakage before editing records.
5. **Log the decision and update status.** Create `decisions/dec-NNN.md` for every non-trivial user ruling, update `CANON.md` if the fact is a project-wide anchor, update `canon_status` in entity files and `indexes/*.json`, and preserve replaced truth under archived/historical fields rather than deleting it.
6. **Report state transitions clearly.** State what is now `canon`, what remains `[ASSUMPTION]` (`tentative_canon`), what stays `proposed`, and what was preserved as `deliberately_ambiguous`.

## Canon authority hierarchy and status rules

| Level | Authority source | Project location | Governance rule |
|------:|------------------|------------------|-----------------|
| 1 | Explicit current user instruction | Active turn / prompt | Immediate authority; log `decisions/dec-NNN.md` if altering existing canon |
| 2 | User-approved canon changes | `decisions/dec-*.md`, `revisions/chg-*.md` | Supersedes older Level 3–5 records |
| 3 | Established project canon | `CANON.md`, canonical entity files & `indexes/*.json` (`canon_status: canon`) | Binding continuity truth |
| 4 | Previously written manuscript prose | `manuscript/chapters/ch-*.md` | Binding once drafted unless explicitly retconned by Levels 1–2 |
| 5 | Approved plans and outlines | `outlines/`, `STORY-BIBLE.md` | Working guide; superseded when drafted prose or user rulings diverge |
| 6 | Tentative proposals | Records marked `tentative_canon` or `proposed` | Provisional only; must never silently promote to `canon` |
| 7 | Agent-generated suggestions | Conversation brainstorms / unapproved notes | Zero authority until explicitly approved by the user |

### Controlled `canon_status` transitions

- **`canon`:** Binding fictional truth. Only enter via explicit user specification, user-approved draft prose, or approved `decisions/dec-NNN.md`.
- **`tentative_canon`:** Working assumption created in `autonomous` or drafting mode so momentum does not stall. Always flag `[ASSUMPTION]` in output and list under `PROJECT.md` open assumptions until confirmed.
- **`proposed`:** Brainstormed option (e.g., a candidate betrayal or character death). Must NEVER be copied into `CANON.md`, `characters/deceased/`, or treated as true by downstream chapters.
- **`retconned`:** Former canon replaced by an explicit user-authorized change (`decisions/dec-NNN.md` + `revisions/chg-NNN.md`). Keep historical record intact; never scrub evidence of what changed.
- **`superseded`:** Older outline, plan, or archived chapter draft replaced by newer approved work (`manuscript/archived/`).
- **`unknown`:** Undecided detail. Leave unset or explicitly `unknown` rather than inventing consequential lore silently.
- **`deliberately_ambiguous`:** Protected authorial mystery (unspecified calendar year, ambiguous survival, unreliable confession). Register in `CANON.md` so future sessions and audits never "fix" it.

### Decision rules

- **Same-level conflicts halt immediately.** If `characters/active/char-elena.md` (Level 3) says Elena has green eyes while `indexes/characters.json` (Level 3) says hazel — or `ch-002.md` (Level 4) contradicts `ch-005.md` (Level 4) — present both paths, exact excerpts, and downstream consequences, then ask the user which is canon.
- **Research never silently overrides canon.** When `$domain-research-protocol` uncovers a historical or scientific mismatch against Level 3–4 canon, present two explicit options: (A) authorize a retcon via `decisions/dec-NNN.md` + `$change-impact-analysis`, or (B) keep the fictional version and tag it `fictional_invention` in `research/`.
- **Archive, never erase.** Replacing a canon detail updates active fields while preserving old names in `former_names`, old drafts in `manuscript/archived/`, and replaced truths in `revisions/chg-NNN.md`.

## Gotchas

- **Promoting brainstorms to canon** -> agent writes a "what if Marcus is the mole?" discussion into `CANON.md` or `indexes/knowledge.json` as `canon` -> keep every unapproved idea tagged `proposed` until the user explicitly confirms it.
- **Silently picking a winner in a same-level contradiction** -> agent assumes the newer chapter or richer profile is "obviously right" and overwrites the other -> stop, surface both conflicting files with line/field citations, and log the user's ruling in `decisions/dec-NNN.md`.
- **Filling in `deliberately_ambiguous` facts** -> agent invents a concrete year, parentage, or cause of death to satisfy a template field -> check `CANON.md` deliberate ambiguities first and preserve `null` / `deliberately_ambiguous`.
- **Bypassing impact analysis on a "quick tweak"** -> user changes a character's birth year or location name and agent edits only one file -> trigger `$change-impact-analysis` for any Level 1–2 edit touching established Level 3–4 canon.
- **Forgetting to clear `[ASSUMPTION]` tags after user approval** -> confirmed choices linger as `tentative_canon`, triggering false warnings in audits -> promote confirmed items to `canon` and clear them from `PROJECT.md` open assumptions.

## Verification

- **Automated (when Python is available):** Run `python3 scripts/validate-project.py <project-dir> --strict` to verify all `canon_status` enum values and index sync, plus `python3 scripts/continuity-audit.py <project-dir>` to catch any `proposed` item masquerading as active canon.
- **Manual fallback checklist:**
  - Every `canon_status` value belongs to the 7 controlled terms.
  - Every Level 1–2 override of prior canon has a numbered `decisions/dec-NNN.md` record.
  - No same-level contradiction was resolved without explicit user selection.
  - No `deliberately_ambiguous` anchor in `CANON.md` was concretized.
  - No historical record was deleted instead of marked `retconned` / `superseded` or archived.

## Resources

- Read `references/conflict-adjudication-matrix.md` when adjudicating tricky multi-source contradictions (draft vs outline, two chapters disagreeing, research vs canon, or partial retcons).

## Related skills

- `$change-impact-analysis`: traces full downstream dependency ripples before executing an authorized canon change or retcon.
- `$continuity-auditing`: scans the manuscript and indexes to discover contradictions for canon adjudication.
- `$research-to-canon-integration`: handles factual research colliding with established fictional canon.
- `$creative-brief-intake`: establishes initial canon versus provisional assumptions from raw user notes.
