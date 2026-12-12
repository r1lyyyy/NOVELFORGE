---
name: workflow-revise-chapter
description: >
  Executes end-to-end surgical revision of an existing manuscript chapter: reads
  the target chapter plus immediate neighbors, clarifies exact edit scope, traces
  canon dependencies when facts change, archives the prior draft in
  manuscript/archived/, revises only what is needed while preserving voice and
  untouched canon, runs targeted prose and continuity audits, and logs changes.
  Not for drafting a brand-new chapter (use workflow-write-chapter) or full-book
  structural overhauls (use developmental-structural-edit).
---

# Workflow: Revise Chapter

Performs localized, surgical chapter revisions without breaking neighboring chapters, flattening the author's voice, or silently losing previous drafts. Whether the user wants to sharpen dialogue, de-slop a flat section, repair a continuity contradiction, shift an emotional turn, or implement an authorized retcon inside one chapter, this workflow guarantees neighbor awareness, archival rollback safety, dependency tracing, and post-revision memory sync.

## When to use

- When editing, rewriting, tightening, or repairing a specific already-written chapter (`manuscript/chapters/ch-NNN.md`).
- When executing chapter-by-chapter repairs mapped by `$change-impact-analysis` or `$revision-planning`.
- When the user asks to "rewrite Chapter 6 so the argument feels sharper," "fix the timeline slip in Chapter 3," or "rework the ending of Chapter 9 without changing Chapter 10's setup."

**When not to use:** Hand off drafting a brand-new unwritten chapter to `$workflow-write-chapter`, diagnosing macro multi-act problems across the entire book to `$developmental-structural-edit` or `$manuscript-audit-diagnostics`, sequencing a 15-chapter overhaul plan to `$revision-planning`, and final book-wide polish to `$workflow-complete-novel`.

## Inputs and project memory

- **Read first:**
  1. `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`.
  2. Target chapter `manuscript/chapters/ch-NNN.md` in full.
  3. Immediate neighbors: `manuscript/chapters/ch-(N-1).md` (at minimum final scenes + YAML header) and `manuscript/chapters/ch-(N+1).md` (at minimum opening scenes + YAML header, if drafted).
  4. Filtered `indexes/*.json` records referenced by `ch-NNN` (`timeline.json`, `events.json`, `characters.json`, `relationships.json`, `knowledge.json`, `setups.json`).
  5. Active `revisions/chg-NNN.md` or `decisions/dec-NNN.md` if this revision implements a logged canon change.
- **Write / update:**
  - Archive prior draft verbatim to `manuscript/archived/ch-NNN-<YYYY-MM-DD>-<tag>.md` **before** overwriting `manuscript/chapters/ch-NNN.md`.
  - Updated `manuscript/chapters/ch-NNN.md`.
  - Any touched entity Markdown files and `indexes/*.json` (only if canonical facts, events, knowledge, injuries, or setups changed).
  - `revisions/change-log.md` (and `revisions/chg-NNN.md` if canon shifted).

## Workflow

1. **Inspect target chapter and seams.** Read `ch-NNN.md` alongside the outgoing seam of `ch-(N-1).md` (opening carryover: location, time, injuries, emotional weather) and the incoming seam of `ch-(N+1).md` (exit obligations: what the next chapter assumes already happened, was said, or was learned).
2. **Classify revision scope.** Determine which tier of revision the user requested:
   - **Tier 1 — Prose / voice / anti-slop polish:** Zero canon facts, events, or knowledge transfers change; only sentence craft, dialogue naturalism, or sensory sharpness improves (`$line-and-prose-edit`, `$anti-slop-craft`, `$anti-ai-pattern-revision`, `$natural-dialogue-craft`).
   - **Tier 2 — Beat / emotional / pacing rework (canon-preserving):** Re-stages a scene, changes dialogue subtext, or shifts pacing while keeping the chapter's canonical outputs intact (`$targeted-scene-chapter-revision`, `$scene-intelligence`, `$dialogue-subtext-conflict`).
   - **Tier 3 — Canonical change / retcon inside the chapter:** Alters an event outcome, injury, secret reveal, relationship turning point, location, or timeline slot. **Mandatory gate:** run `$canon-management` (verify authorization) + `$change-impact-analysis` (`revisions/chg-NNN.md`) BEFORE rewriting prose so downstream breakage in `ch-(N+1)+` is visible upfront.
3. **Archive the existing draft first.** Copy the untouched current `manuscript/chapters/ch-NNN.md` into `manuscript/archived/ch-NNN-<YYYY-MM-DD>-pre-<reason>.md` (setting `canon_status: superseded` in the archived copy's header). Never overwrite a drafted chapter without preserving the previous version.
4. **Execute surgical revision.**
   - Touch *only* the paragraphs, beats, or dialogue needed to fulfill the user's request — preserve strong original sentences, authorial cadence (`STYLE-GUIDE.md`), and untouched setups.
   - Verify the opening bridge from `ch-(N-1)` and exit bridge into `ch-(N+1)` still lock smoothly (or explicitly list any follow-up tweak needed in `ch-(N+1)` if this was a Tier 3 canon shift).
   - Never silently touch unrelated chapters.
5. **Run targeted verification passes.**
   - Run `$anti-slop-craft` review + `scripts/prose-audit.py` on the revised chapter to ensure the rewrite didn't introduce synthetic smoothness or stock phrasing.
   - Run incremental `$continuity-auditing` + `scripts/validate-project.py` + `scripts/continuity-audit.py` + `scripts/timeline-check.py` (checking both `ch-NNN` and its immediate seams).
6. **Sync memory and report exact delta.** Update any affected `indexes/*.json` and entity records (Tier 3 edits), log the revision in `revisions/change-log.md`, and give the user a tight summary: archive path, exact changes made, untouched seams verified, verification results, and any downstream chapters flagged for follow-up.

## Revision scope guardrails

| Dimension | Must preserve unless explicitly changed | When to escalate before editing |
|-----------|-----------------------------------------|---------------------------------|
| **Authorial voice** | `STYLE-GUIDE.md` POV, tense, register, signature rhythms | User's requested fix conflicts with established voice (e.g., turning spare noir lyrical) |
| **Neighbor seams** | Exit state of `ch-(N-1)` and entry assumptions of `ch-(N+1)` | Revision invalidates an already-drafted beat in `ch-(N+1)` or later |
| **Planted setups** | Every `setup-*` in `indexes/setups.json` planted in `ch-NNN` | Cutting a scene would accidentally delete a clue paid off in Chapter 14 |
| **Epistemic transfers** | Every `sec-*` learned or concealed in `ch-NNN` | Rewriting dialogue accidentally removes the only scene where a character learned a vital fact |
| **Character status & injuries** | Active wounds, possessions, and location handoffs | Changing an action beat alters when a character was hurt or where they ended up |

## Gotchas

- **Overwriting `ch-NNN.md` without archiving the prior draft** -> destroys the author's original phrasing and makes rollback impossible if the new angle feels wrong -> ALWAYS save a timestamped copy in `manuscript/archived/` before editing.
- **Accidentally deleting a planted clue during a prose-tightening pass** -> cutting a "slow" two-paragraph exchange erases `setup-cracked-locket` needed six chapters later -> check `indexes/setups.json` and `indexes/events.json` for `ch-NNN` before cutting any scene or beat.
- **Rewriting the entire chapter when the user only asked to fix one scene** -> erases authentic author sentences and triggers unnecessary drift -> keep revisions surgical; preserve everything that already works.
- **Breaking `ch-(N+1)` silently** -> revising Chapter 4's ending so Elena walks out angry when Chapter 5 opens with them calmly eating breakfast together -> always read the opening of `ch-(N+1).md` before finalizing `ch-NNN.md`, and flag any seam mismatch immediately.
- **Leaving `indexes/*.json` pointing at the old version of the chapter** -> after a Tier 3 revision removes an injury or shifts a reveal, stale JSON indexes poison future chapters -> sync all touched indexes and log `revisions/change-log.md` in the same turn.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/prose-audit.py <project-dir>/manuscript/chapters/ch-NNN.md
  python3 scripts/validate-project.py <project-dir> --strict
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
- **Manual fallback checklist:**
  - Prior draft archived intact in `manuscript/archived/`.
  - Opening seam matches `ch-(N-1).md` ending; closing seam honors `ch-(N+1).md` entry (or downstream follow-up is explicitly logged in `revisions/chg-NNN.md`).
  - Every `setup-*` and `sec-*` tied to `ch-NNN` in `indexes/` is still intact or deliberately updated.
  - Revised passages match `STYLE-GUIDE.md` and pass anti-slop inspection without homogenizing surrounding prose.
  - `revisions/change-log.md` records the revision.

## Related skills

- `$targeted-scene-chapter-revision`: specialist craft guidance for surgical local scene rewrites.
- `$change-impact-analysis`: traces full downstream blast radius before Tier 3 canon revisions.
- `$line-and-prose-edit`: sharpens sentence rhythm, diction, and economy while guarding authorial voice.
- `$anti-slop-craft`: catches synthetic phrasing and emotional clichés introduced during rewrites.
- `$continuity-auditing`: verifies zero new contradictions across the target chapter and its seams.
- `$revision-planning`: sequences multi-chapter revisions when a change spans beyond a single chapter.
