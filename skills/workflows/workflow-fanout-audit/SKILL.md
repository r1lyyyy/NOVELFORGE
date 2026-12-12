---
name: workflow-fanout-audit
description: >
  Audits an entire manuscript at scale by splitting it into independently
  auditable chapter chunks, running continuity, timeline, knowledge-state, and
  prose checks across them in parallel waves, then consolidating and deduping
  findings — plus a mandatory whole-manuscript layer (timeline ordering and
  plotline dormancy) — into one ranked report. Use when the user asks to
  audit everything written so far, check 20+ chapters at once, or a
  single-context audit would flood the window. Not for a single chapter's
  check (use workflow-write-chapter), ad-hoc consistency queries (use
  continuity-auditing), or whole-novel literary diagnosis requiring deep reading
  (use manuscript-audit-diagnostics).
---

# Workflow: Fan-Out Audit

Owns full-manuscript verification at scale. `$continuity-auditing` in one pass is unbeatable for a short novel — but a 60-chapter manuscript plus every character/relationship/index file floods any single context window, and the audit gets shallower the more the agent holds. This workflow partitions the manuscript into independent chunks, audits the chunks in parallel (multiple agent sessions or sequential batches reading disjoint spans), then merges everything into one ranked report. The unique value of fan-out is two-fold: no single reader carries the whole book, and the **merge layer** sees cross-chunk contradictions that no individual chunk reader can.

## When to use

- "Audit everything I've written so far", "check all 40 chapters", "find inconsistencies in the whole manuscript" (`audit`).
- Manuscripts where a single-context pass would exceed the window or degrade to shallow skimming.
- Periodic deep audits after long infinite-writing loops (a `$workflow-infinite-writing` run of 20+ chapters).
- CI-style project gates where `validate-project.py` passed but a content-level sweep is wanted.

**When not to use:** A single new chapter's pre-commit gates (use `$workflow-write-chapter`'s Wave 4), quick factual lookups (use `scripts/query-memory.py`), or literary diagnosis of *why* the draft isn't working — that requires deep sequential reading (`$manuscript-audit-diagnostics`). Fan-out answers **mechanical consistency**, not literary quality.

## Inputs and project memory

- **Read (partitioner):** `PROJECT.md` + `CANON.md` (authority floor), `indexes/timeline.json` (span boundaries), `manuscript/chapters/` inventory, `indexes/*.json` counts to size chunks.
- **Read (each chunk worker):** ONLY its assigned chapters (plus their neighbor edge chapters for carryover checks) + a read-only snapshot of the shared indexes (`characters`, `knowledge`, `relationships`, `plotlines`, `setups`, `world-rules`, `timeline`). Workers never read outside their span; that is the discipline that keeps spans independent.
- **Write:** ONLY the consolidator writes — the ranked report (`continuity/audit-report-<date>.md`) and the updated `PROJECT.md` audit status. Chunk workers return findings in memory; they never mutate project files.

## Workflow

1. **Size the job.** Count chapters. Under ~5 chapters, run `$continuity-auditing` single-pass — fan-out overhead is not worth it. Otherwise compute chunk count: aim 3–6 chapters per chunk, ~half a dozen chunks maximum; scale up only for very large manuscripts.
2. **Partition at chapter boundaries.** Chunks are contiguous, non-overlapping chapter ranges. Give each reader the boundary chapter at each edge (e.g. chunk 2 owns ch-07..ch-12 but may *read* ch-06 to check carryover into its start). Carryover findings (entry-state mismatches) are in scope for the chunk that owns the boundary.
3. **Snapshot the shared state.** Each worker starts from an identical read-only copy of the index set. Lock it: if the real indexes change mid-audit, findings must be re-validated before the report is published.
4. **Dispatch audit waves in parallel.** Each worker audits its span against the SAME check battery, so findings merge cleanly:
   - **Continuity battery:** pre-introduction appearances, dead-character leaks, trait/age contradictions, forgotten injuries, possession drift (via `$continuity-auditing` skills' checklists).
   - **Knowledge battery:** epistemic leaks — characters acting on facts their `indexes/knowledge.json` state at that `timeline_order` has not learned (`$knowledge-state-tracking`).
   - **Timeline battery:** date/travel/elapsed-time arithmetic between consecutive chapters inside the span (`$timeline-chronology`).
   - **Prose battery:** `scripts/prose-audit.py` per chapter, plus `$anti-slop-craft` pattern review of the span as a block.
   Workers return: file, chapter range, and a findings list in the shared Issue shape (level, code, file, message, fix). Workers write NOTHING.
5. **Run the whole-manuscript layer (single agent, no chunking).** Fan-out misses global invariants by construction — one agent, over the full project:
   - `python3 scripts/continuity-audit.py <project>` — the full cross-chapter battery (cause-after-effect, dual locations, dormant plotlines, unpaid setups).
   - `python3 scripts/timeline-check.py <project>` and `python3 scripts/validate-project.py <project> --strict`.
   - `indexes/setups.json` ledger via `$foreshadowing-payoff-ledger` (unpaid setups, unplanted payoffs) — no chunk owns the finale.
   - If a `outlines/write-loop.json` exists: `python3 scripts/loop-report.py <project>` for run-level drift (length inflation, slop regression, cadence flattening).
   - `python3 scripts/prose-baseline.py <project> check` if a baseline exists (whole-run voice drift).
6. **Consolidate and dedupe.** Merge worker findings with the global layer's: a cross-chunk contradiction (Elena dead in ch-14 alive in ch-30) will be reported by BOTH boundary chunks — collapse duplicates by (code, primary entity, chapter pair). Then apply the merge-only checks that only cross-chunk data can answer: full-timeline dual-presence, longest dormancy, cross-strand setup/payoff chains. Rank findings ERROR > WARNING > NOTE by reader impact.
7. **Publish one ranked report** at `continuity/audit-report-<date>.md` (schema in `references/fanout-consolidation.md`), update the `PROJECT.md` "Last continuity audit" line, and report the user a compact summary: counts by severity, the top 3–5 issues, and repair routing (fixes go to `$workflow-revise-chapter` chapter by chapter, never bulk-rewritten by the audit itself).

## Craft principles and decision rules

- **Workers are read-only.** Fan-out is parallel *reading*, never parallel *writing*; concurrent edits to `indexes/*.json` would corrupt the project's single source of truth.
- **Chunks are contiguous chapter ranges, not topical slices.** A "characters-only" fan-out loses the interleaved contradictions that live between the lines of plot and prose.
- **Dedupe by entity-pair, not by message string.** Two chunks describing the same ch-14/ch-30 leak differently must collapse to one finding with both citations.
- **The global layer is mandatory.** Timeline ordering, setups, plotline dormancy, and voice drift are whole-manuscript properties; a chunk-only audit is structurally blind to them.
- **Batch size is a quality dial, not just a window dial.** Too-small chunks (1–2 chapters) misreport carryover; too-large chunks defeat parallelism. 3–6 chapters is the tested sweet spot.

## Gotchas

- **"Helpfully" fixing while auditing** -> a chunk worker quietly edits a chapter or an index -> canon silently drifts and merge counts lie -> workers return findings only; all writes happen once, at publish time, by the consolidator.
- **Duplicate inflation** -> the same cross-chunk leak appears twice, ranked twice, and looks twice as severe -> dedupe by (code, entity, chapter-pair) before ranking.
- **Span-blind findings** -> a worker flags "Elena appears before her introduction" inside a chunk whose first chapter is the introduction itself -> boundaries carry one neighbor chapter for carryover; drop start-of-span artifacts that the neighbor resolves.
- **Chunking by topic** -> auditing "all Elena chapters" together -> loses interleaving and turn-taking of plot events -> always contiguous ranges.
- **Skipping the global layer** -> fan-out reports 0 issues while the setups ledger is unpaid and the timeline has a phantom gap -> the whole-manuscript layer (step 5) is not optional.
- **Auditing prose mechanically** -> prose-audit output treated as an error list to "fix" -> surface patterns aid human literary judgment; route style problems to `$anti-slop-craft` / `$line-and-prose-edit`, not to mechanical rewrite.

## Verification

- **Consolidated report checks the whole project:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/validate-project.py <project-dir> --strict
  python3 scripts/loop-report.py <project-dir>     # if a writing loop ran
  ```
- **Manual fallback checklist:**
  - Every chapter lands in exactly one chunk; boundary edges carry one neighbor chapter.
  - Workers only read; exactly one writer (the consolidator) touched project files.
  - Findings deduped by entity-pair; counts in the report match the merged list.
  - Global layer ran (timeline, setups, plotlines, loop drift).
  - Report published at `continuity/audit-report-<date>.md`; `PROJECT.md` audit line updated; repairs routed.

## Resources

- Read `references/fanout-consolidation.md` for chunk sizing rules, the Issue shape workers return, dedupe/merge algorithms, merge-only cross-chunk checks, and the ranked report template.

## Related skills

- `$continuity-auditing` / `$timeline-chronology` / `$knowledge-state-tracking`: own the check batteries each chunk worker applies.
- `$foreshadowing-payoff-ledger`: owns the global setups ledger — the merge layer's job.
- `$anti-slop-craft` / `$anti-ai-pattern-revision`: own prose-pattern findings and any repair pass.
- `$workflow-revise-chapter`: owns implementation of fixes the audit recommends.
- `$workflow-infinite-writing`: the loop this audit typically follows.