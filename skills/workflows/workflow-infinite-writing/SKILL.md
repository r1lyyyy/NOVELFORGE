---
name: workflow-infinite-writing
description: >
  Runs a novel as an unbounded agentic writing loop: locks a loop contract
  (stop target, guardrails, pre-authorizations), then iterates the full
  write-chapter pipeline — selective context, draft, anti-slop, continuity
  audit, memory sync — chapter after chapter with persistent loop state in
  outlines/write-loop.json, drift sentinels, per-chapter quality gates, and
  explicit stop conditions (story complete, chapter or word target, safety
  cap, repeated audit failure, unauthorized irreversible action). Use when the
  user says keep writing until the novel is done, write the whole book, or run
  chapter after chapter autonomously. Not for a single next chapter (use
  workflow-write-chapter), single-session resumption (use
  workflow-continue-writing), or revising already-written prose (use
  workflow-revise-chapter).
---

# Workflow: Infinite Writing Loop

Owns unbounded, self-sustaining novel production. Where `$workflow-write-chapter` produces one chapter per request, this workflow wraps that same pipeline in a controlled agentic loop: plan the remaining arc once, then repeatedly execute chapter iterations — draft, audit, sync, evaluate — until the novel reaches its ending or a stop condition fires. The loop's two enemies are **drift** (voice, continuity, and pacing degradation across many unattended iterations) and **runaway** (a loop that never ends or quietly erodes canon). Both are countered with persistent loop state (`outlines/write-loop.json`), per-iteration quality gates, periodic deep audits, and explicit stop conditions. Quality never trades against autonomy: any iteration that cannot pass its gates halts the loop rather than degrading the manuscript.

## When to use

- When the user asks for unattended, multi-chapter production: "keep writing until the novel is finished", "write the whole book", "chapter after chapter until it's done", "run an infinite writing session" (`execution`).
- When a long-horizon run has a target: "write the next 10 chapters", "take it from 20k to 80k words", "finish the draft tonight".
- When resuming a previously paused loop (`outlines/write-loop.json` exists with `status: paused` or `halted`).

**When not to use:** Hand off a single next chapter to `$workflow-write-chapter`, one session's interrupted drafting to `$workflow-continue-writing`, revisions of existing prose to `$workflow-revise-chapter`, and whole-manuscript diagnosis to `$manuscript-audit-diagnostics`. If the user wants to co-draft each chapter interactively, stay in `$workflow-write-chapter` — this loop is for autonomous stretch runs.

## Inputs and project memory

- **Read (loop initialization):** `PROJECT.md` + `CANON.md` (authority mode, gates, `[ASSUMPTION]` policy), `STYLE-GUIDE.md` (voice contract), `indexes/plotlines.json` + `setups.json` (what remains open), `indexes/characters.json` (cast on stage), any `outlines/` arc plan, the tail of `revisions/change-log.md`, and existing `outlines/write-loop.json` (if present, resume — never re-initialize over it).
- **Read (every iteration):** the full `$workflow-write-chapter` selective context manifest — anchors, `ch-(N-1).md` prose, filtered index slices. NEVER carry narrative state in context between iterations; reread it from records every time.
- **Write / update:** everything `$workflow-write-chapter` writes (chapter prose, entity Markdown, touched `indexes/*.json`, `timelines/`, `PROJECT.md`) plus the loop's own state file `outlines/write-loop.json` and a per-run exit report in `revisions/` when the loop ends.

## Workflow

1. **Step 0 — Lock the loop contract.** Before the first iteration, fix the run's shape (in `collaborative` mode confirm with the user; in `autonomous`/`ghostwriter` mode state it and proceed):
   - **Stop target:** `story_complete` (default), a chapter count, or a word count.
   - **Guardrails:** `max_iterations` (default 50 per run), `max_revision_rounds` (default 3 per chapter), `deep_audit_interval` (default every 5 chapters), `pulse_interval` (default every 10 chapters).
   - **Pre-authorizations:** irreversible actions approved in advance (e.g., "you may kill off X near the end"); anything else pauses the loop via `$canon-management` when it becomes necessary.
   - Persist all of it as `outlines/write-loop.json` (`status: running`) — the loop must be resumable from this file by a cold session.
2. **Step 1 — Plan the remaining arc.** Using `$plot-architecture`, `$pacing-and-tension`, and `$climaxes-and-resolutions`, derive a beat-level arc plan from the current chapter to the stop target: which plotlines resolve when, where midpoint, climax, and denouement fall, which setups must pay off. Store it in the loop state (or as `outlines/arc-*.md` for long runs). The plan is a compass, not a cage — it is re-derived every 5 iterations from what the manuscript actually became.
3. **Step 2 — Iterate.** For each loop pass, execute the complete `$workflow-write-chapter` pipeline (all five waves: selective context, drafting, anti-slop, continuity verification, memory sync) for the next chapter. One chapter per iteration — never batch two chapters between syncs. At the END of each iteration, update `write-loop.json` (iteration count, chapters completed, gate outcomes, next-beat note) BEFORE drafting the next chapter, so an interrupted session resumes with zero completed chapters lost.
4. **Step 3 — Gate every chapter.** An iteration may proceed to the next chapter only when all of the following pass:
   - `prose-audit.py` on the new chapter shows no new slop regressions, and the closing beat is not a tidy wrap-up.
   - `continuity-audit.py` and `timeline-check.py` report zero new violations.
   - `validate-project.py` confirms all touched indexes are synchronized.
   - Voice check: the chapter's opening paragraphs read continuously against `ch-(N-1)`'s closing register.
   - On failure: revise within `max_revision_rounds`. Still failing → set `status: halted` with the diagnosis and stop the loop.
5. **Step 4 — Periodic deep checks.** Every `deep_audit_interval` chapters: full `$continuity-auditing` + `$timeline-chronology` sweep, `$foreshadowing-payoff-ledger` review (nothing orphaned), pacing-curve check against the arc plan (`$pacing-and-tension`), and a voice-convergence check across the run's chapters — distinct characters must still sound distinct (`$voice-differentiation`). Every `pulse_interval` chapters: read the last three chapters as a reader (`$reader-experience-diagnostics`) and re-derive the arc plan.
6. **Step 5 — Evaluate stop conditions after every iteration.** Stop cleanly (write the exit report; set `status: complete`, `paused`, or `halted`) when any fires:
   - `story_complete` — the target ending exists: all plotlines resolved or consciously resting, the setup ledger paid, climax and denouement written (`$climaxes-and-resolutions`).
   - `target_reached` — the chapter or word count was hit.
   - `safety_cap` — `max_iterations` reached without completion; report exactly what remains, never stop silently.
   - `gate_failure` — a chapter failed its gates after `max_revision_rounds`.
   - `authorization_pause` — the story now requires an irreversible canon action that was not pre-authorized.
   - `user_interrupt` — the user pauses the run; persist state and a stop-time note for `$workflow-continue-writing`.
7. **Step 6 — Exit report.** When the loop ends for any reason, append a run report to `revisions/` (chapters produced, gate history, assumptions logged, open threads, recommended next actions) and give the user a compact summary.

## Craft principles and decision rules

- **Records are the only memory.** Long loops exceed any context window. Every iteration reconstructs state from project memory — never from what "you remember" writing two chapters ago.
- **One chapter, fully finished, per iteration.** Draft + audit + sync complete before the next begins; a loop that batches prose defers continuity errors until they are expensive to fix.
- **The arc plan is re-derived, not obeyed.** Chapters bend the plan; at every interval the plan is rebuilt from the manuscript as it now exists.
- **Degradation is expected, so it is instrumented.** Watch the run's own telemetry: chapter-length inflation, adjective and adverb drift, tidy closings, POV cadence convergence, repeated scene shapes. First sign → `$anti-slop-craft` / `$anti-ai-pattern-revision` on the offending chapter; recurring sign → halt for structural repair rather than polishing forward.
- **Autonomy never overrides canon.** The loop may invent freely inside the project's `[ASSUMPTION]` policy, but deaths, retcons, and core-setting destruction pause the loop and ask.
- **Halt loudly, never limp forward.** A loop that cannot pass its gates stops with a diagnosis. A degraded chapter 30 is cheaper than a degraded chapter 40.

## Gotchas

- **Context rot across iterations** -> the agent leans on in-context memory of earlier chapters instead of rereading records -> forgotten injuries and leaked secrets by chapter 12 -> enforce the full selective-read manifest every single iteration; never skip Wave 1 because "you already know the cast".
- **Runaway loop** -> no stop condition fires and the novel grows past its ending -> always lock the loop contract first; the `safety_cap` is mandatory, and `story_complete` is evaluated against `indexes/plotlines.json` + `setups.json`, not vibes.
- **Voice drift over a long run** -> chapter 20 sounds like generic LLM cadence -> per-iteration cadence check against `ch-(N-1)` plus the every-5-chapters voice-convergence check; catch it early and revise the offending chapter immediately.
- **Pacing flatline** -> unattended chapters become same-shaped "conflict, complication, mild resolution" units -> arc-plan checkpoints every 5 chapters and a reader pulse every 10; vary chapter shapes via `$scene-intelligence` and `$pacing-and-tension`.
- **Interrupted mid-run with lost progress** -> the session dies between iterations -> `write-loop.json` is updated at the end of every iteration before drafting the next chapter, so the worst case loses zero completed chapters.
- **Silent irreversible actions** -> the loop kills a character mid-run without authorization -> `authorization_pause` fires; the loop pauses, proposes via `$canon-management`, and resumes only after approval (or if approval was pre-recorded in the loop contract).

## Verification

- **Automated (when Python is available; run per iteration):**
  ```bash
  python3 scripts/prose-audit.py <project-dir>/manuscript/chapters/ch-NNN.md
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/validate-project.py <project-dir> --strict
  ```
- **Automated (run-level telemetry, once the loop ends or at any checkpoint):**
  ```bash
  python3 scripts/loop-report.py <project-dir>
  ```
  Surfaces lost chapters, length inflation, slop regression, and cadence flattening across the whole run — the drift sentinels of Steps 4–5, in one screen.
- **Manual fallback checklist:**
  - `outlines/write-loop.json` exists, is current, and matches `PROJECT.md`'s `current_chapter`.
  - Every completed chapter passed all four gates — or the loop is halted with a written diagnosis.
  - The arc plan was re-derived on schedule; deep checks ran on schedule.
  - No chapter shipped with an unresolved continuity violation or a tidy-wrap-up ending.
  - On stop: exit report written, open threads listed, next actions recommended.

## Resources

- Read `references/loop-state-schema.md` for the exact `outlines/write-loop.json` field schema, stop-condition semantics, and the per-iteration update order.

## Related skills

- `$workflow-write-chapter`: owns the per-iteration chapter pipeline this loop wraps.
- `$workflow-continue-writing`: owns cold-session resumption; a paused loop resumes through its reconstruction set.
- `$plot-architecture`, `$pacing-and-tension`, `$climaxes-and-resolutions`: own the arc plan and its re-derivation.
- `$anti-slop-craft`, `$anti-ai-pattern-revision`, `$voice-differentiation`: own the drift sentinels.
- `$canon-management`: owns the authorization pause for irreversible actions.
- `$foreshadowing-payoff-ledger`: owns the paid-off requirement inside the `story_complete` stop condition.
