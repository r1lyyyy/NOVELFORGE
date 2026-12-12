---
name: manuscript-audit-diagnostics
description: >
  Produces a holistic health report on an existing manuscript across plot, character
  arc, relationship, pacing, dialogue, prose, worldbuilding, continuity, and ending —
  a prioritised diagnosis with evidence, severity, and repair routing, without
  modifying anything. Use when a user asks "what's wrong with my draft?", wants a
  full assessment before revising, or needs to know where to start on a finished
  first draft. Read-only by design; repairs route to owning skills. Not for
  executing the repairs (use the routed skills), mechanical error listing (use
  copyedit-and-proofread), or reader-experience simulation alone (use
  reader-experience-diagnostics).
---

# Manuscript Audit & Diagnostics

Owns the full-manuscript health check: one structured examination that reads the entire draft and returns a prioritised, evidenced diagnosis — what works, what's broken, what order to fix things in — while changing nothing. It is the intake gate for revision: every finding names its owning repair skill, so the audit converts directly into a work plan without the auditor silently becoming the rewriter.

## When to use

- When a user asks for a full assessment: "what's wrong with my draft?", "is this ready?", "where do I start?" (`audit`, `analysis`).
- After completing a first draft, before planning revisions (`audit`).
- When a user supplies a completed manuscript from outside the project for evaluation (`audit`, plus `$workflow-import-manuscript` if persistent records are wanted).

**When not to use:** Hand off repair execution to the owning skills the findings route to, mechanical error enumeration to `$copyedit-and-proofread`, and the pure reader-experience simulation to `$reader-experience-diagnostics` (this audit consumes its findings). The audit itself writes reports only — never manuscript, never canon.

## Inputs and project memory

- **Read first:** the complete manuscript (or full chapter records), `indexes/*.json` (characters, relationships, plotlines, events, timeline, knowledge, setups), `CANON.md`, `PROJECT.md`/`CREATIVE-BRIEF.md` (the declared contract), `STYLE-GUIDE.md`, and `continuity/` audit reports if any exist.
- **Write:** one report, `continuity/audit-full-<date>.md` (or `revisions/` per project schema) — findings, evidence, severity, repair routing, priority order. Nothing else.
- **Never:** modify manuscript, records, or canon. Findings that require canon decisions are flagged for the user, not adjudicated.

## Workflow

1. **Establish the contract baseline.** Read `PROJECT.md`/`CREATIVE-BRIEF.md`: what kind of book does this claim to be, for whom, with what ambitions? Every later judgment is graded against this contract — an unresolved ending is a defect in a mystery and a possible feature in literary fiction. State the baseline in the report.
2. **Assemble the structural map.** Chapter list with POV, plotlines active, promises made/paid, word counts, time spans (the `$developmental-structural-edit` map). This is the evidence spine for findings.
3. **Audit by domain, in evidence order:** *Plot* — plotline completeness (lifecycle states), escalation logic, coincidence audit, setups/payoffs (`$foreshadowing-payoff-ledger`). *Character* — arcs' start→end deltas and whether scenes earn them, agency distribution, voice consistency. *Relationships* — evolution through events vs authorial decree, betrayal/reconciliation integrity. *Pacing* — the tension curve, dead spans, peak stacking (`$pacing-and-tension`). *Dialogue* — differentiation, exposition sins, subtext presence (`$natural-dialogue-craft`). *Prose* — slop patterns, uniformity tics, register drift (`$anti-slop-craft`/`$anti-ai-pattern-revision`; plus `scripts/prose-audit.py`). *Worldbuilding* — rules consistency, integration without infodumps. *Continuity* — run `scripts/continuity-audit.py` and `scripts/timeline-check.py`; fold results in. *Ending* — promise-ledger settlement, ambiguity vs unresolved.
4. **Grade against the contract, not against a universal template.** Mark each finding: *defect* (contradicts the manuscript's own goals), *risk* (may not work but is defensible), or *choice* (intentional per contract — report as honoured, not to fix). The most common audit failure is reporting choices as defects.
5. **Severity-rank with evidence.** Each finding: severity (critical = breaks the read; major = damages it; minor = polish), chapter cites, one-line evidence, and named repair route (owning skill + scope estimate). Order findings by reader impact, not by domain.
6. **Write the report and the repair sequence.** The report ends with a recommended repair order — dependencies first (plants before payoffs, canon before prose, structure before lines) — and an explicit read-only statement. Deliver; the user chooses what to execute and through which skills (`$revision-planning` turns the findings into a sequenced plan).

## Craft principles and decision rules

- **Diagnose, don't prescribe-by-stealth.** The audit's authority comes from evidence and routing, not from quietly rewriting. Every finding is a door the user may open or pass.
- **Severity is reader impact, not craft purity.** A "rule violation" nobody feels is a note; a broken promise every reader feels is critical. Rank by what the reading experience does, using the contract as the measuring stick.
- **Evidence or it didn't happen.** Every finding cites chapters/scenes and the specific textual evidence; findings without citations are opinions, and opinions are not audit output. Quote, point, name.
- **The contract defends the draft.** Unlikable protagonists, slow openings, ambiguous endings, unlikable *everything* — all legitimate under the right contract. The audit's first loyalty is to what the book is trying to be (`PROJECT.md`), and its job is to make that happen better.
- **Findings compound; order matters.** A broken midpoint causes the "slow second act"; a missing plant causes the "unearned twist". Trace to root causes before ranking — the top of the priority list should be causes, not symptoms.
- **Automated tools are witnesses, not judges.** Script output (continuity, timeline, prose-audit) is evidence to verify in context; no finding rests on a script flag alone.

## Gotchas

- **Contract blindness** -> grading a deliberately ambiguous ending as "unresolved defect" -> check the contract baseline first; ambiguous-by-design findings report as choices honoured (verify the ambiguity is funded via `$irony-ambiguity-restraint`).
- **Symptom ranking** -> the priority list is all symptoms (slow act 2, flat twist) with root causes (passive protagonist, unplanted reveal) buried -> trace each finding to its cause; rank causes; list symptoms under them.
- **The silent rewrite** -> "auditing" with edits -> this skill writes one report file; any other write is a violation; deliver, route, and stop.
- **Tool verdicts** -> treating a continuity-audit or prose-audit flag as a confirmed defect -> verify each flag in context (deliberate exceptions exist); findings carry human-verified evidence.
- **Unbounded scope** -> auditing "just the ending" as a whole-book audit -> this skill is the full-manuscript pass; targeted checks route to the owning skills (`$targeted-scene-chapter-revision`, `$continuity-auditing`).
- **Feasibility-blind sequencing** -> recommending prose polish before structural surgery -> the repair order follows dependencies: canon decisions → structure → scene work → lines → copyedit; state the order and why.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/prose-audit.py <manuscript-dir>
  ```
  Fold all outputs into the report as evidence; confirm the audit wrote only its report file (no manuscript/record mutations).
- **Manual fallback checklist:**
  - Contract baseline stated; all findings graded against it (defect/risk/choice).
  - Structural map assembled; every finding cites chapter evidence.
  - All nine domains covered; script outputs folded in and context-verified.
  - Severity ranked by reader impact; root causes traced and prioritised over symptoms.
  - Every finding names its repair route (owning skill + scope).
  - Recommended repair sequence follows dependency order; read-only stated.

## Resources

- Read [references/audit-domain-checklists.md](references/audit-domain-checklists.md) when running the domain passes, converting findings into the priority report, or calibrating severity for a specific contract type.

## Related skills

- `$revision-planning`: Owns converting this audit's findings into a sequenced revision plan.
- `$developmental-structural-edit`: Owns executing structural findings.
- `$reader-experience-diagnostics`: Owns the reader-side simulation this audit consumes.
- `$continuity-auditing` / `$timeline-chronology`: Own the deep continuity passes folded in here.
- `$anti-slop-craft` / `$anti-ai-pattern-revision` / `$line-and-prose-edit`: Own prose-level findings' repairs.
- `$workflow-import-manuscript`: Owns ingesting outside manuscripts before auditing them.
