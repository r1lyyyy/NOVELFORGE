# Reader Audit Protocol

## Contents

- The naive-reader table
- Five-channel scoring rubric
- Opening hook audit
- Reveal spacing calibration
- Audience-contract grading
- Report format template

## The naive-reader table

Maintain one row per chapter, filled in strict reading order, from scratch knowledge only:

| Chapter | Reader now knows (facts) | Reader now believes (right/wrong) | Live questions | Attached to (and why) | Exit pull type |
|---------|--------------------------|-----------------------------------|----------------|------------------------|----------------|

Rules:

- Write the "knows" column in the reader's vocabulary, not the manuscript's ("the woman from the market", not the character's name until the text names them).
- The "believes" column tracks misreadings separately — these are assets (for irony) or bugs (for confusion); mark which.
- "Attached to" requires a reason witnessed on the page ("kept the stranger's glove", "lied to protect her brother") — never "is the protagonist".
- After finishing, reread the table: any row where you cannot fill a column reveals where the manuscript under-delivers.

## Five-channel scoring rubric

Score 0–3 per act (or per quarter for long books):

**Curiosity** — 0: no felt questions; 1: questions exist but are abstract; 2: one question the reader would turn pages for; 3: interlocking questions with personal stakes.
**Suspense** — 0: no anticipated collision; 1: collision anticipated but stakes vague; 2: named characters heading toward a concrete clash; 3: dread with a ticking element and no safe outcome.
**Comprehension** — 0: reader cannot say who is doing what; 1: follows events, lost on why; 2: follows both, with minor name/pronoun friction; 3: fully oriented including subtext.
**Attachment** — 0: no character with on-page earned bonds; 1: one; 2: two or three across different bonds (want, humour, care); 3: attachment to someone the story could hurt in a way the reader dreads.
**Momentum** — 0: chapters end with no pull; 1: intermittent; 2: most exits carry pull of varied types; 3: pull compounds (answers breed new questions).

Diagnosis mapping: low curiosity + high comprehension → stakes problem. High curiosity + low comprehension → murk overshoot. High attachment + low suspense → threat problem. All high → check whether it peaks too early.

## Opening hook audit

Test the first five pages against, in order:

1. **Sentence-level pull:** does the prose itself ask to be continued (specificity, voice, motion) — independent of plot?
2. **Question planted:** by page 3, can the naive reader state something they wonder about?
3. **Grounding:** place, weather or light, and at least one anchored body in motion — abstraction defers attachment.
4. **Contract signalling:** does the opening tell the reader what kind of book this is (register, pace, violence level, comedy) so later choices are read as designed?
5. **First promise:** the opening makes an implicit promise (someone will change; something will be uncovered); the ending must honour or consciously break it.

Common failures: atmosphere before orientation (gorgeous fog, no person), backstory before pressure, a prologue that withholds more than it invests, and a first chapter that ends where it started.

## Reveal spacing calibration

- List every planned reveal with landing chapter; build a spacing map. Ideal rhythm: one medium reveal per act movement, majors separated by at least the length of one breathing movement.
- **Preparation check:** each reveal needs 2+ planted crumbs (physical, verbal, behavioural) logged in `indexes/setups.json`; count them — zero crumbs = coincidence, one crumb = thin, two well-hidden = fair.
- **Recontextualisation check:** for each reveal, name one earlier scene it changes. If none, either plant the earlier scene or demote the reveal to a fact.
- **Clump-breaking:** when three reveals share a chapter, respace: keep the one the chapter's tension needs; give the others their own scenes with preparation beats.
- **Post-reveal processing:** every major reveal needs a consequence beat (reaction, re-decision, ripple) before the next escalation; unprocessed reveals stack into numbness.

## Audience-contract grading

Read `PROJECT.md` / `CREATIVE-BRIEF.md` for the declared audience and ambition, then grade against the contract:

- **Commercial contract:** orientation always; confusion never; withholding bounded; empathy lanes clear; endings resolve promises (subversion flagged and prepared).
- **Upmarket:** orientation with texture; one sustained ambiguity maximum; interiority expected; ending may re-negotiate one major promise if the re-negotiation is felt.
- **Literary:** comprehension of *situation* still required; ambiguity permitted where evidence supports multiple readings; momentum may be replaced by resonance — but resonance still needs units of attachment.
- **Experimental:** reader contract must be set explicitly by the form itself (see `$nonlinear-experimental-structure`); audit for consent and recoverability, not convention.

Never "fix" contract-conforming choices as defects; report them as features honoured.

## Report format template

```markdown
# Reader Experience Audit — <manuscript> — <date>

## Scope & contract
Chapters read; declared audience/ambition; contract level assumed.

## Naive-reader table
(per-chapter table as above)

## Channel scores
| Channel | Act 1 | Act 2 | Act 3 | Notes |

## Findings (ordered by reader impact)
1. <finding> — pages <x–y> — evidence <cite> — cause <named> — repair route <$skill> — severity <high/med/low>

## Reveal schedule
| Reveal | Landing ch. | Crumbs planted | Recontextualises | Spacing note |

## Ending assessment
Promises made → promises honoured/subverted/broken; ambiguity vs unresolved call.

## Repairs recommended (read-only)
Ranked list; each routed to owning skill; no changes made.
```
