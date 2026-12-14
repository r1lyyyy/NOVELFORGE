---
name: workflow-editorial-board
description: >
  Orchestrates a multi-agent literary studio and 7-pass editorial pipeline with strict
  role authority (Chief Creative Director, Lead Novelist, Story Architect, Character
  Specialist, Literary Editor, Researcher, Continuity Editor, Genre Specialist, Critical
  Reader): independent parallel critiques, blind manuscript review, disagreement
  resolution, persistent checkpointing via scripts/workflow-state.py, and verified
  revisions. Use when running a full editorial board review, multi-pass manuscript edit,
  or delegating specialist critiques across subagents. Not for single-chapter surgical
  edits (use workflow-revise-chapter), raw continuity-only fan-out (use
  workflow-fanout-audit), or fresh chapter drafting (use workflow-write-chapter).
---

# Workflow — Multi-Agent Editorial Board & 7-Pass Pipeline

Operates NOVELFORGE like a professional publishing house: independent specialist perspectives challenge the manuscript, disagreements are resolved under a clear authority hierarchy, and every editorial pass is checkpointed and deterministically verified.

## When to use

- When the user asks for an *"editorial board review"*, *"full multi-pass edit"*, *"independent critical review"*, *"blind manuscript review"*, or *"delegate specialist reviews to subagents."*
- Before locking a finished draft for publication or export.

**When not to use:** Route single-chapter fixes to `$workflow-revise-chapter`, continuity-only parallel sweeps to `$workflow-fanout-audit`, and initial drafting to `$workflow-write-chapter`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, `manuscript/chapters/*.md`, and `outlines/workflow-state.json` (if resuming).
- **Write / update:** Track pass progress in `outlines/workflow-state.json` via `scripts/workflow-state.py`; save consolidated editorial reports in `revisions/editorial-board-report.md`; archive prior chapter drafts in `manuscript/archived/` before applying authorized edits.

## Workflow

1. **Initialize persistent task state.** Run `python3 scripts/workflow-state.py <project> init --task "Editorial Board 7-Pass Pipeline" --step ...` (or `status` if resuming an interrupted run).
2. **Convene read-only specialist reviewers (parallel when subagents are available).** Assign non-overlapping scopes with explicit authority boundaries (see `references/studio-roles-and-passes.md`):
   - *Story Architect* (structure, pacing, opening/ending, promise fulfillment)
   - *Character Specialist* (psychology, emotional continuity, voice history)
   - *Literary Editor* (prose, Style DNA, repetition detection, dialogue forensics)
   - *Continuity Editor* (canon, timelines, knowledge states, world rules)
   - *Critical Reader* (blind review — reads chapters *without* `STORY-BIBLE.md` or author explanations to test actual reader comprehension and emotional landing)
   - *Genre Specialist / Researcher* (invoked when genre contract or factual accuracy is load-bearing)
3. **Consolidate & resolve disagreements (Chief Creative Director).** Deduplicate findings, rank by severity, and arbitrate conflicts: Continuity Editor has veto over canon contradictions; Creative Director owns artistic direction; Editors recommend and never silently override locked user intent.
4. **Execute the 7-pass editing pipeline** (authorized passes only; checkpoint after each pass via `scripts/workflow-state.py checkpoint`):
   1. *Developmental edit* (`$developmental-structural-edit`)
   2. *Structural edit* (`$pacing-and-tension`, `$scene-intelligence`)
   3. *Line edit* (`$line-and-prose-edit`, `$anti-slop-craft`, `$literary-style-dna`)
   4. *Copyedit* (`$copyedit-and-proofread`)
   5. *Proofreading* (final mechanical sweep)
   6. *Independent critical review* (Critical Reader blind re-check)
   7. *Final verification* (`python3 scripts/verify-workflow.py <project> --stage publish`)
5. **Close & report.** Mark state complete (`scripts/workflow-state.py <project> complete`) and deliver a concise summary of accepted changes, deferred notes, and verification results.

## Craft principles and decision rules

- **Single-writer discipline:** Parallel subagents are strictly **read-only** over `manuscript/` and `indexes/`. Only the orchestrator writes files after consolidating findings.
- **Blind review integrity:** The Critical Reader must evaluate the prose on the page, never filling gaps from `STORY-BIBLE.md` or outlines.
- **No silent voice erasure:** Line and copyedit passes must preserve intentional Style DNA (`STYLE-GUIDE.md`, `continuity/prose-baseline.json`).

## Gotchas

- **Duplicate subagent work** -> launching overlapping prompts wastes budget and produces noisy conflicts -> give each reviewer a distinct mandate and bounded chapter range.
- **Uncheckpointed multi-pass runs** -> session interruption loses track of which chapters passed copyedit -> checkpoint after every pass with `scripts/workflow-state.py`.
- **Re-introducing continuity bugs during line edits** -> smoothing prose accidentally alters ages, timelines, or secret knowledge -> always run `scripts/verify-workflow.py <project> --stage revise` after edits.

## Verification

- Automated: `python3 scripts/verify-workflow.py <project> --stage publish --strict` and `python3 scripts/workflow-state.py <project> status`.
- Manual: Confirm archived drafts exist in `manuscript/archived/`, all high-severity board findings are resolved or explicitly deferred, and the blind Critical Reader report is recorded.

## Resources

- Read `references/studio-roles-and-passes.md` for the complete 9-role studio authority matrix, subagent prompt contracts, and disagreement-resolution rules.

## Related skills

- `$creative-director-autonomy`: Governs artistic judgment and self-criticism.
- `$workflow-fanout-audit`: Handles chunked parallel continuity/prose sweeps at scale.
- `$revision-planning`: Sequences messy notes into dependency-safe passes.
