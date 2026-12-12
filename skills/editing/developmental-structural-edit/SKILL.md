---
name: developmental-structural-edit
description: >
  Performs big-picture developmental and structural editing of a full manuscript:
  diagnosing broken character motivation, unearned arcs, subplot imbalance, act
  architecture, promise failures, and ending problems, then proposing and executing
  reorganisation — restructuring a third act, reordering chapters, merging or cutting
  threads — through change-impact analysis rather than blind rewriting. Use when a
  user asks to restructure the third act, fix a novel that isn't working
  holistically, or act on notes that concern story architecture. Never rewrites for
  line-level taste. Not for prose-level polish (use line-and-prose-edit), single
  surgical chapter edits (use targeted-scene-chapter-revision), or pacing curves
  alone (use pacing-and-tension).
---

# Developmental & Structural Edit

Owns the edit that operates on the skeleton of a finished or near-finished manuscript: whether the story works as architecture. Developmental editing asks if the characters' wants drive real consequences, if promises are kept, if subplots serve the spine; structural editing acts on the answers — reordering, cutting, merging, rebuilding acts. Its discipline is diagnosis before surgery, impact analysis before any reorganisation, and the author's intent preserved at every step.

## When to use

- When a user asks to restructure an act, fix "something's wrong but I don't know what", reorganise chapters, merge or cut a subplot, or rebuild the ending (`analysis` → approved `modification`).
- When acting on external editorial notes or the user's own notes that concern whole-story architecture (`modification`).
- When a full-manuscript audit (`$manuscript-audit-diagnostics`) returns structural findings that the user chooses to act on (`modification`).

**When not to use:** Hand off sentence and paragraph craft to `$line-and-prose-edit`, single-chapter surgical work to `$targeted-scene-chapter-revision`, mechanics and consistency passes to `$copyedit-and-proofread`, and pacing curves to `$pacing-and-tension` (this skill may act on its findings, but it does not replace its diagnosis).

## Inputs and project memory

- **Read first:** the complete manuscript or its full chapter records, `outlines/`, `indexes/plotlines.json`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/setups.json` (the promise ledger), `CANON.md`, and any user notes/external notes provided.
- **Write / update:** a structural edit plan in `revisions/` (diagnosis → proposed surgery → approved changes); every executed reorganisation via `$change-impact-analysis` with `revisions/change-log.md` entries; affected chapter records and indexes re-synchronised after surgery.
- **Never:** execute structural surgery without the user's explicit approval of the diagnosis and plan — analysis is read-only; a restructure without sign-off is a canon violation even when correct.

## Workflow

1. **Read the whole manuscript as a reader first, then as an architect.** First pass: no notes — experience the story's shape, where attention rises and dies. Second pass: map the actual structure — chapter list, POV per chapter, plotlines active per chapter, promises made, promises paid. The gap between experienced shape and mapped shape is the diagnosis space.
2. **Run the architecture interrogation.** For each load-bearing element, ask: Does the protagonist drive or drift? (List their active attempts per act.) Do arcs complete under cost? (Check each major character's start→end delta against the scenes that earn it.) Does each subplot feed the spine? (A subplot that only decorates is cut or integrated.) Are promises paid? (Cross the setups ledger against payoffs.) Does the ending answer the opening's question? (`$reader-experience-diagnostics` supplies the reader-side evidence.)
3. **Diagnose into named findings.** Write each finding as: symptom (with chapter evidence) → root cause → repair options ranked by invasiveness. Common findings: passive protagonist (fix by agency, not by event-shuffling), midpoint-less middle (fix by reframe, not padding), unearned climax (fix by planting, not by new coincidence), subplot competition (merge, demote to texture, or cut), theme-telling (cut announcements, build earning scenes).
4. **Rank repairs by invasiveness and present the plan.** Order options from least to most invasive (re-scene a chapter < reorder chapters < cut/merge a subplot < rebuild an act < change the ending). Present the diagnosis and ranked plan in `revisions/` — in `analysis` mode nothing is touched; the user selects what to execute.
5. **Trace impact before executing anything.** Every approved change routes through `$change-impact-analysis`: which chapters, records, setups, and downstream material the surgery touches. No reordering without the dependency map; no cut without the orphan audit (what the cut strand was feeding elsewhere).
6. **Execute in dependency-safe order.** Plan-first (outlines), then records (indexes, canon), then prose (chapter rewrites/insertions), then verification. Cut material is archived (`manuscript/archived/`), never deleted — it may be needed and it is the author's work.
7. **Re-verify the whole after surgery.** Rerun continuity, timeline, and reference checks; reread the restructured joints (the seams where material was moved or removed — seams fail before centres); confirm the diagnosis is actually resolved, not just rearranged. Deliver a change report: what moved, what was cut, what now needs a connecting scene, what the user should reread first.

## Craft principles and decision rules

- **Diagnosis precedes surgery; surgery follows consent.** The most common structural-editing failure is fixing the visible symptom (a slow chapter) instead of the cause (a passive protagonist three acts upstream) — and the second-most-common is rebuilding without the author's buy-in. Both are prevented by: named findings, ranked repairs, explicit approval.
- **Agency is the master variable.** Most "structural" problems are agency problems: the protagonist reacts instead of acts, wants nothing concretely, or is rescued from choices. Before reshuffling chapters, test whether giving the protagonist harder choices inside existing scenes fixes the shape.
- **Cut to the spine; archive, never destroy.** Structural editing is mostly subtraction. Cut material goes to `manuscript/archived/` with a note on what it fed; a cut subplot's load-bearing contributions (a clue, a relationship) must be rehomed before the cut executes.
- **Every reorganisation re-opens seams.** Moved chapters lose their connective tissue: entrances, callbacks, knowledge states. Budget for seam-writing after every reorder; a restructure that reads as blocks bolted together is a failed restructure.
- **The ending outranks the middle.** When middle problems conflict with ending requirements, the ending wins — restructure the middle to serve the destination the user chose (`$climaxes-and-resolutions` owns that destination; this skill builds the road to it).
- **Respect the intentional.** The odd-shaped choice that is working (the slow novel, the unresolved ending, the unlikable protagonist) is not a finding. Check `PROJECT.md`/`CREATIVE-BRIEF.md` for the declared contract; diagnose within it, never against it.

## Gotchas

- **Symptom repair** -> "the middle is slow" fixed by cutting two chapters when the cause is a protagonist without active want -> re-run the agency test before any reorder; find the earliest point the story goes wrong, not the point the reader notices.
- **Unconsented surgery** -> restructuring while "just analysing" -> analysis mode writes zero files outside the report; present the plan and wait; unapproved restructures are canon violations even when the diagnosis was right.
- **Orphaned load** -> cutting a subplot that was carrying a clue, a relationship beat, or a payoff elsewhere -> run the orphan audit in `$change-impact-analysis` first; rehome every contribution before the cut executes.
- **Seam rot** -> reordered chapters read as bolted blocks: entrances missing, callbacks pointing at removed material, characters un-knowing what they knew -> budget seam-writing per moved joint; reread every seam before declaring done.
- **Archive bypass** -> deleting cut material outright -> always archive to `manuscript/archived/` with a note; the author's work and the story's history are not the editor's to destroy.
- **Ending drift** -> middle repairs that quietly change what the ending requires -> lock the ending's requirements first; verify after surgery that the destination still lands (rerun the promise ledger).

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/validate-project.py <project-dir>
  ```
  Zero violations post-surgery; indexes synchronised with the new order; change-log complete.
- **Manual fallback checklist:**
  - Full architecture map made before diagnosis; findings named with chapter evidence and root causes.
  - Repair plan ranked by invasiveness; user approval recorded before any execution.
  - Impact analysis run per change; dependency map consulted; orphans rehomed.
  - Execution order: outlines → records → prose → verification; cut material archived with notes.
  - Every seam reread; connective tissue present at each moved joint.
  - Change report delivered: what moved, what was cut, what needs rereading.
  - Re-diagnosis: the original findings are actually resolved (not just relocated).

## Resources

- Read [references/structural-diagnosis-manual.md](references/structural-diagnosis-manual.md) when diagnosing a specific structural complaint (passive protagonist, dead middle, competing subplots, broken third act), or when choosing among repair options for an approved finding.

## Related skills

- `$manuscript-audit-diagnostics`: Owns the holistic audit whose findings often route here.
- `$change-impact-analysis`: Owns the dependency tracing every structural surgery requires.
- `$targeted-scene-chapter-revision`: Owns the surgical per-chapter edits that implement local parts of the plan.
- `$line-and-prose-edit`: Owns the polish pass that follows structural work.
- `$pacing-and-tension` / `$plot-architecture`: Own the curve and escalation diagnoses this skill may act on.
- `$climaxes-and-resolutions`: Owns the ending requirements that constrain the restructure.
