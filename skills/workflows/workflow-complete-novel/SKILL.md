---
name: workflow-complete-novel
description: >
  End-to-end completion workflow: auditing every major system of a near-finished
  novel (plotlines, arcs, relationships, world, timeline, setups/payoffs, promises,
  ending), sequencing and executing the necessary revisions pass by pass, running
  continuity and proofreading sweeps, and producing a final manuscript report. Use
  when a user says the novel is "almost done" and wants it finished properly — the
  final structural, prose, and consistency push. Not for importing unindexed drafts
  (use workflow-import-manuscript), or pitch/submission documents (use the
  publishing skills).
---

# Workflow: Complete Novel

Owns the last mile: the ordered sequence of audits, repairs, and passes that takes a near-finished manuscript to genuinely finished. The workflow's spine is dependency order — audit first, canon decisions before craft, structure before prose, prose before proofing — executed through the specialist skills, tracked as a plan, and closed with a final report that states exactly what was fixed, what was deliberately left, and what the manuscript still is.

## When to use

- When a draft is complete or near-complete and the user wants it finished: "help me finish my novel", "get this ready" (`audit` → planned `modification` through completion).
- When resuming an abandoned near-final draft and needing the path to done (`analysis` → execution).
- When the user wants a final report: what state is the book in, what was fixed, what remains.

**When not to use:** Hand off importing unindexed material to `$workflow-import-manuscript`, individual passes to their owning skills (this workflow sequences them), and pitch/submission preparation to the publishing skills.

## Inputs and project memory

- **Read first:** the full manuscript, all `indexes/*.json`, `CANON.md`, `PROJECT.md` (the contract), `continuity/` prior audits, `revisions/` prior plans (supersede, never fork), `outlines/`.
- **Write / update:** the completion plan in `revisions/plan-completion-vN.md` (tracked statuses); audit reports under `continuity/`; executed changes per owning skills' protocols; `revisions/change-log.md`; the final report under `revisions/`.

## Workflow

1. **Define "done" with the user.** Completion means different things: submission-ready, self-publish-ready, or personally-finished. Confirm the target (and any deadline); record it as the plan's exit condition. Without a definition, "done" expands forever.
2. **Run the full-system audit.** Execute `$manuscript-audit-diagnostics` (all domains) plus targeted sweeps: continuity (`scripts/continuity-audit.py`), timeline (`scripts/timeline-check.py`), setups/payoffs ledger review, and reader-experience check (`$reader-experience-diagnostics`) on the opening, midpoint, and ending. Consolidate all findings into one registry.
3. **Surface the canon decision gates.** From the audit: every finding requiring a user choice (which ending, whether the subplot dies, whether the ambiguity stays) becomes a decision gate at the plan's top. No execution proceeds past a blocking gate — the user's creative authority owns these.
4. **Build the dependency-ordered completion plan.** Sequence: canon decisions → structural surgery (`$developmental-structural-edit`) → scene work (plants, missing scenes — `$workflow-write-chapter`/`$targeted-scene-chapter-revision`) → prose passes (`$anti-slop-craft`/`$anti-ai-pattern-revision`/`$line-and-prose-edit`) → continuity re-verification → copyedit/proofread (`$copyedit-and-proofread`) → formatting (`$manuscript-formatting-prep` if target requires). Each pass has scope, effort, and verification; use `$revision-planning` discipline.
5. **Execute pass by pass with verification gates.** After each pass: run its verification (scripts + manual checks), update the plan's statuses, and hold the reread checkpoints (the user rereads the changed spans). New findings enter the plan's additions log — the plan is living, never a fiction of foresight.
6. **Run the continuity final sweep.** After all content passes: full `continuity-audit.py` + `timeline-check.py` + `reference-check.py`; manually verify the ending's promise ledger (every setup paid, planted, or formally withdrawn); confirm knowledge-state integrity through the climax; confirm deceased characters never walk post-death-order.
7. **Proofread and polish the whole.** `$copyedit-and-proofread` on the complete manuscript: mechanical consistency, names, timeline labels, typography — then fresh-eyes proofread on the delivery copy.
8. **Produce the final manuscript report.** A dated summary: what the completion did (passes executed, changes made, counts), what was deliberately left (user-kept choices, funded ambiguities, open threads intended for sequels), the manuscript's final stats (word count, chapters, POV map), residual known limitations, and the state of the promise ledger. This is the hand-off document for submission or publication.

## Craft principles and decision rules

- **Audit before touch; decide before execute.** The workflow's first acts are read-only — repairs without diagnosis waste effort, and execution without user decisions violates creative authority.
- **Dependency order is the whole method.** Canon before structure, structure before prose, prose before proofing: every out-of-order pass must be redone. The plan enforces the order so enthusiasm doesn't.
- **Gates protect the author's novel.** Ending choice, character fates, ambiguity policy: user decisions, made explicit, blocking their dependents. The agent proposes; the author disposes.
- **Small verification loops.** Reread checkpoints after each pass catch drift early; the completion of a novel is a sequence of confirmations, not one heroic rewrite.
- **The plan is honest about scope.** Completion regularly discovers more work (a structural fix reveals a missing plant); the additions log captures it — a plan pretending the work was known at the start is fiction.
- **"Deliberately left" is a deliverable.** Funded ambiguities, open threads, kept roughness: the final report names them as choices, so future sessions and collaborators don't mistake them for oversights.

## Gotchas

- **Done without definition** -> polishing forever with no exit -> fix the exit condition first (submission-ready? indie-ready? personally-finished?); the plan ends when the definition is met.
- **Execution before gates** -> revising around an undecided ending -> gates block dependents; list them first, wait for answers.
- **Order violations** -> copyediting before structure is settled -> enforce the tier sequence; redone work is wasted work.
- **Audit roulette** -> fixing scattered findings without root causes -> consolidate the registry; trace causes; sequence by dependency (`$revision-planning`).
- **Promise-ledger silence** -> declaring done with unpaid setups -> the final sweep checks the ledger; unpaid items are paid, planted, or formally withdrawn with user sign-off.
- **Report amnesia** -> finishing without the final report -> the report is the workflow's deliverable; without it, future sessions re-litigate settled decisions.

## Verification

- **Automated (full battery at completion):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/prose-audit.py <manuscript-dir> --strict
  ```
  All clean; plan file statuses complete; change-log reconciles with executed passes.
- **Manual fallback checklist:**
  - "Done" defined with the user; recorded as exit condition.
  - Full-system audit run; findings consolidated; root causes traced.
  - Canon decision gates surfaced and answered; dependents blocked until then.
  - Completion plan dependency-ordered; passes executed with verification gates.
  - Reread checkpoints held after each pass.
  - Final sweep: continuity, timeline, references, promise ledger, knowledge state, post-death-order integrity — all clean.
  - Copyedit and proofread completed on the delivery copy.
  - Final manuscript report delivered: changes, deliberate leftovers, stats, limitations.

## Resources

- Read [references/completion-checklist.md](references/completion-checklist.md) when structuring the completion plan, running the final sweep's manual checks, or writing the final manuscript report.

## Related skills

- `$manuscript-audit-diagnostics` / `$revision-planning`: Own the audit and sequencing disciplines this workflow orchestrates.
- `$developmental-structural-edit` / `$line-and-prose-edit` / `$copyedit-and-proofread`: Own the execution tiers.
- `$canon-management` / `$change-impact-analysis`: Own the decision gates and ripple safety.
- `$foreshadowing-payoff-ledger`: Owns the promise ledger the final sweep settles.
- `$manuscript-formatting-prep`: Owns the delivery formatting if the target requires it.
- `$workflow-continue-writing`: Owns resuming when completion must pause mid-plan.
