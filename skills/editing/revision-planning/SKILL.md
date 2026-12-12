---
name: revision-planning
description: >
  Converts messy editorial input — audit findings, external notes, the author's own
  scattered complaints — into a sequenced, dependency-safe, multi-pass revision plan:
  findings deduplicated and root-caused, ordered into passes (canon, structure,
  scene, prose, proof), each with scope, effort, and verification, ready to execute
  through the revision skills. Use when a user is overwhelmed by notes, asks "what
  order should I revise in?", or wants a revision roadmap for a full draft. Plans
  only; execution routes to the pass skills. Not for performing the edits (use the
  pass skills), producing the audit itself (use manuscript-audit-diagnostics), or
  single targeted fixes (use targeted-scene-chapter-revision).
---

# Revision Planning

Owns the bridge between knowing what's wrong and doing the work in the right order. Authors rarely lack findings — they have thirty of them, from four sources, half contradicting each other. This skill turns that pile into a plan: deduplicated, root-caused, dependency-ordered, sized, and verified, so revision becomes a sequence of executable passes instead of a fog. It writes plans; the passes (`$developmental-structural-edit`, `$line-and-prose-edit`, etc.) do the work.

## When to use

- When a user brings a pile of mixed notes (their own, an agent's, an external editor's) and asks for order (`analysis`, collaborative planning).
- After a full-manuscript audit (`$manuscript-audit-diagnostics`) whose findings need sequencing (`analysis`).
- When a user asks "where do I start?" or "what order should I fix things?" on a draft with known problems (`analysis`).

**When not to use:** Hand off the audit itself to `$manuscript-audit-diagnostics` (this skill consumes its report), edit execution to the pass skills, and single fixes to `$targeted-scene-chapter-revision`. This skill produces plans and tracks execution status — it never edits manuscript or canon.

## Inputs and project memory

- **Read first:** all available findings — `continuity/audit-full-*.md` (full audit report), `continuity/audit-*.md` (targeted audits), the user's notes (any format), external editorial letters, `indexes/*.json`, `CANON.md`, `PROJECT.md` (contract), and `revisions/` for any prior plans (supersede, never duplicate).
- **Write / update:** the plan at `revisions/plan-<vN>.md` with per-item status tracking; prior plans marked superseded. Update item statuses as the user reports passes complete (or as executing skills report back).
- **Never:** execute edits from this skill; a plan item's "done" is always verified by the pass skill's own verification, then recorded here.

## Workflow

1. **Harvest and normalise all findings.** Collect from every source (audit reports, user notes, external letters, script outputs). Normalise each to one line: *symptom — location (chapters) — source*. Nothing is discarded yet; duplicates merge later. Translate editorial vague-speak into concrete symptoms ("the middle drags" → "chapters 9–18: no pressure growth, protagonist reactive").
2. **Deduplicate and cluster.** Merge findings that describe the same phenomenon from different sources; cluster related ones (three notes about a character's motivation are one finding with three witnesses). Where sources *contradict* (one note says cut the subplot, another says expand it), flag for user adjudication — the planner surfaces conflicts, never resolves them silently.
3. **Root-cause each cluster.** For every cluster, trace symptom → cause (the why-chain). A note saying "chapter 12 is confusing" may root in a missing plant in chapter 4. Attach symptoms to causes; the plan addresses causes, with symptoms as verification markers (the symptom should disappear when the cause is fixed).
4. **Sequence by dependency, then by cost.** Order: (1) canon decisions — anything requiring the user to choose what's true (deaths, retcons, ending); (2) structural surgery — reordering, cutting, merging (`$developmental-structural-edit`); (3) scene work — plants, new scenes, targeted revisions (`$targeted-scene-chapter-revision`, `$workflow-write-chapter`); (4) prose passes — slop, patterns, lines (`$anti-slop-craft`, `$anti-ai-pattern-revision`, `$line-and-prose-edit`); (5) mechanical — copyedit, proofread (`$copyedit-and-proofread`). Within a tier: cheap-before-expensive unless dependency forces otherwise.
5. **Build the passes.** Group ordered items into executable passes, each with: scope (chapters/material), items, owning skill(s), effort estimate (S/M/L by chapter count and invasiveness), verification method (which script + which manual check), and exit criteria. Mark which items are user-decision gates (canon choices) vs autonomous-eligible (agreed repairs).
6. **Deliver the plan with decision gates up front.** Present: the plan file, the decision list (canon questions the user must answer before relevant passes), the recommended start point, and the reread checkpoints (after which passes the user should read the manuscript again). Log the plan's creation; the user can start at any gate.
7. **Track execution.** As passes complete (user reports or skills' change reports), update item statuses in the plan; re-sequence remaining work if earlier passes changed the landscape (a structural pass may create new scene-work items — additions are logged, dated, and sourced).

## Craft principles and decision rules

- **Cause before symptom; canon before craft.** The two ordering laws. Fixing symptoms first wastes the effort (the cause re-breaks them); polishing prose that structural surgery will move wastes it differently. Every sequence decision must cite which law applies.
- **Decisions gate their dependents.** Any item requiring a user choice (kill or not kill, which ending) blocks its downstream items — surface these as explicit gates at the top of the plan rather than letting them surface as mid-pass stalls.
- **Small verification loops beat grand plans.** Prefer more passes with reread checkpoints than one heroic mega-pass; the author's rereads catch plan drift early, and every checkpoint is a chance to re-sequence remaining work against reality.
- **Conflicts are surfaced, not resolved.** Where sources disagree (external editor says expand, the author's margin says cut), the plan lists both options with costs and waits. The author's intent is the source of truth; the planner's job is making the conflict visible, not choosing sides.
- **Plans are living documents.** Revision discovers new work — a structural pass reveals a missing plant, a line edit reveals a voice problem. New items enter the plan with source and date; the sequence re-sorts. A plan that pretends the work was fully known at planning time is fiction.
- **Effort honesty.** Estimates use invasiveness (reorder > rewrite > line polish) and chapter count; a plan whose items are all "S" flatters and misleads. Give the user the real shape of the work, including what is genuinely heavy.

## Gotchas

- **Symptom whack-a-mole** -> a plan of thirty symptom fixes with no root causes -> trace every cluster to a cause before sequencing; if a cluster has no traceable cause, it needs diagnosis first (route to `$manuscript-audit-diagnostics`) rather than a speculative fix.
- **The ignored gate** -> executing canon-dependent items before the user decides the canon question -> decision gates block their dependents explicitly in the plan file; mark blocked items, never proceed around them.
- **Contradiction laundering** -> silently picking a side between conflicting sources -> conflicting items appear as flagged options with costs; the user chooses; the plan records the choice.
- **Mega-pass fog** -> one pass containing structural + scene + prose items for the whole book -> passes are tier-pure; a pass that mixes tiers hides its verification method; split it.
- **Stale plan** -> executing from an old plan file after the landscape changed -> check plan version and item statuses before any execution session; supersede, don't fork; new findings enter the live plan.
- **Verification-free items** -> plan items with no exit criteria -> every item names its verification (script + manual check) at planning time; unverifiable items are re-scoped until they can be verified.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  ```
  Plan file links resolve; statuses current. Per-pass verification lives in the executing skills' workflows — the plan references their verification steps per item.
- **Manual fallback checklist:**
  - All findings harvested from every source and normalised; nothing lost.
  - Deduplication and clustering done; source conflicts flagged as options, not resolved.
  - Every cluster root-caused; symptoms attached as verification markers.
  - Sequence obeys the two laws (cause before symptom; canon before craft).
  - Passes tier-pure with scope, owning skill, effort, verification, and exit criteria.
  - Decision gates listed up front; blocked dependents marked.
  - Plan file versioned; prior plans superseded; execution tracking current.

## Resources

- Read [references/revision-plan-template.md](references/revision-plan-template.md) when building the plan document, sizing passes, or structuring decision gates and tracking tables.

## Related skills

- `$manuscript-audit-diagnostics`: Owns the full audit whose findings feed this planner.
- `$developmental-structural-edit`: Owns the structural tier's execution.
- `$targeted-scene-chapter-revision` / `$workflow-write-chapter`: Own the scene tier's execution.
- `$anti-slop-craft` / `$anti-ai-pattern-revision` / `$line-and-prose-edit`: Own the prose tier.
- `$copyedit-and-proofread`: Owns the mechanical tier.
- `$canon-management` / `$change-impact-analysis`: Own the canon tier's decision and ripple procedures.
