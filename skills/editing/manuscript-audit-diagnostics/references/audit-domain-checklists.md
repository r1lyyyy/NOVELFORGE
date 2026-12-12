# Audit Domain Checklists

## Contents

- Report skeleton
- Domain checklists (9 domains)
- Severity calibration
- Root-cause tracing
- Priority report format

## Report skeleton

```markdown
# Manuscript Audit — <title> — <date>

## Contract baseline
<what the book claims to be, per PROJECT.md/CREATIVE-BRIEF; grading standard>

## Structural map (summary)
<chapters, POVs, plotline activity, promise flow>

## Findings (priority order)
1. <root cause> — CRITICAL — evidence: <chapters, quotes> — effect: <reader impact> — repair: <$skill, scope>

## Honoured choices
<contract-conforming features reported as working>

## Recommended repair sequence
<dependency-ordered list>

*Read-only audit: no manuscript, record, or canon changes made.*
```

## Domain checklists

**Plot.** For each plotline: lifecycle state sane (no forgotten dormant/abandoned)? Escalation causal (each rise caused by prior events)? Coincidence audit (any load-bearing luck?). Setups ledger: unplanted payoffs, unpaid plants. Antagonist pressure present when protagonist is absent. Climax: earned via agency + plants. Ending: promises settled; open threads deliberate.

**Character.** For each principal: start→end delta stated; the scenes that earn each step present; agency test (self-initiated actions per act). Desire vs need legible. Regression/stagnation intentional if present. Voice fingerprints held across chapters. POV characters' knowledge never exceeds ledger.

**Relationships.** Every major relationship: changes event-driven (a scene causes each shift)? Deterioration/reconciliation address actual damage? Betrayals have history + discovery + fallout? Group chemistry staged (no 2-person-scene-with-furniture)?

**Pacing.** Tension curve charted; dead spans >3 chapters flagged with cause; peaks followed by consequence beats; chapter exits varied; valley chapters carry micro-tension. (Deep work routes to `$pacing-and-tension`.)

**Dialogue.** Differentiation: blind attribution plausible per major speaker. Exposition sins: "as you know" lines, phone recaps. Subtext: load-bearing conversations transact beneath surface. Group scenes: no-tags attribution survives.

**Prose.** `prose-audit.py` output folded in; slop classes (stock images, intensity inflation, filters, announced profundity) sampled and confirmed in context; uniformity tics (triads, antithesis, template paragraphs) sampled across distance; register drift against STYLE-GUIDE noted.

**Worldbuilding.** Rules ledger: every fictional system's limits honoured in scenes; no contradiction with `world/` records. Integration: infodump spans flagged; world details delivered through perception/need. New-inventions vs canon: any unrecorded world facts used in scenes.

**Continuity.** `continuity-audit.py` + `timeline-check.py` outputs folded in; each flag context-verified (deliberate exceptions noted); knowledge-state leaks enumerated; travel/age/season arithmetic confirmed.

**Ending.** Promise-ledger settlement table: every setup → paid/planted/withdrawn. Ambiguity (if any): funded two-ways? Emotional truth vs factual openness. Final-image vs opening-promise rhyme.

## Severity calibration

- **CRITICAL** — breaks the reading: broken spine (protagonist passive throughout), promise bankruptcy at the climax, dead-character-walks continuity violations, ending that betrays the contract unknowingly.
- **MAJOR** — damages passages/acts: dead middle, unearned major twist, voice bleed between narrators, unfunded ambiguity, subplot competition.
- **MINOR** — polish layer: slop density, tag habits, uniform chapter mass, minor label inconsistencies.

Calibrate against contract: for literary fiction, a minor plot hole may stay minor while a register break is major; for commercial thriller, reverse. The contract sets the weighting.

## Root-cause tracing

For each symptom finding, run the "why" chain:

- "Act 2 is slow" → why → "protagonist reactive in ch. 8–18" → why → "want is abstract; no refusal cost" → **root: agency deficit (F1)**.
- "Twist feels unearned" → why → "no plants before ch. 22" → why → "reveal invented late in drafting" → **root: plant debt (F7)**.

Rank root causes; attach symptoms beneath them. The priority list leads with causes: fixing F1 may dissolve four symptom findings.

## Priority report format

Findings appear as a dependency-ordered list:

1. Root causes first (each with its symptom cluster attached).
2. Within a cause, repairs ordered: canon decisions → structure → scene work → lines → copyedit.
3. Each finding: `<statement> — SEVERITY — evidence <chapters/quotes> — routes to <$skill> — scope <S/M/L>`.
4. Close with the repair sequence paragraph: what order to execute in and why (plants before payoffs; canon before prose; structure before lines).
