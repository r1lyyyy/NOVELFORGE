---
name: pacing-and-tension
description: >
  Diagnoses and tunes pacing and tension: chapter and scene sequencing, narrative
  momentum, tension curves, scene-to-scene propulsion, breathing room, sagging
  middles, rushed climaxes, and chapter-length rhythm. Use when the story drags,
  feels rushed, loses momentum, has no forward pull, or when a user asks to tighten,
  slow down, or re-sequence scenes and chapters. Not for choosing an overall story
  framework (use narrative-frameworks), designing individual scene objectives (use
  scene-intelligence), or plotline escalation logic (use plot-architecture).
---

# Pacing & Tension

Owns the reader's experience of time: when pages turn themselves, when tension ratchets, when a novel breathes, and why a draft full of dramatic events can still feel inert. Pacing is engineered at three scales — scene-internal rhythm, scene sequencing, and chapter mass — and this skill diagnoses and tunes all three while treating quiet as a legitimate structural material, not a defect.

## When to use

- When a user reports dragging, boredom, skimming, a sagging middle, a rushed ending, or "the pages just aren't turning" (`analysis`, `audit`).
- When re-sequencing scenes or chapters, adjusting chapter lengths, or planning where tension peaks and where the story exhales (`development`, `modification`).
- When auditing a draft's tension curve before submission or after structural surgery (`audit`).

**When not to use:** Hand off what an individual scene is *for* to `$scene-intelligence`, which plotline escalates when and why to `$plot-architecture`, structural model choice to `$narrative-frameworks`, and line-level rhythm inside single sentences to `$line-and-prose-edit`.

## Inputs and project memory

- **Read first (when a project exists):** `manuscript/chapters/` (real word counts), chapter records, `outlines/`, `indexes/plotlines.json` (open loops per chapter), `indexes/setups.json` (planted-but-unpaid tension), `STYLE-GUIDE.md`.
- **Write / update:** pacing diagnoses in `continuity/audit-pacing-*.md` (or `revisions/notes-*.md`); sequencing changes via `$change-impact-analysis` + `revisions/change-log.md`; chapter records' word counts and open-loop notes.
- **Read-only during `analysis`:** never reorder scenes without user sign-off on the diagnosis first.

## Workflow

1. **Measure before opining.** Assemble per-chapter word counts, scene counts, time spanned, and open loops. Chart the raw shape: where are the long flat spans, the stacked climaxes, the chapters that end without questions?
2. **Map the tension curve.** For each chapter, score underlying pressure (0–10) from actual content — unresolved danger, ticking clocks, relational threat, dramatic irony. Plot it. A healthy novel is not a monotonic ramp; it is a sawtooth with rising peaks and deliberate valleys.
3. **Diagnose drag with the three-cause test.** Flatness comes from (a) no unresolved question (nothing pulls), (b) no cost (nothing threatens), or (c) repetition (the same tension already spent). Identify which cause dominates each flat span; each has a different fix.
4. **Diagnose rush symmetrically.** Breakneck pacing with no landing after major beats reads as noise. Check that every peak (revelation, death, confrontation) is followed by a beat of consequence before the next escalation — otherwise events happen *to* the reader instead of involving them.
5. **Tune the sequencing.** Reorder or split scenes so chapter endings open loops and chapter openings change pressure; interleave a slow thread against a fast one; cut or compress chapters whose only job was to deliver information (move the information onto a scene that already has tension).
6. **Tune the mass.** Vary chapter lengths on purpose: short chapters accelerate, long chapters immerse. A uniform 14-pages-every-time rhythm lulls; so does uniform one-scene-per-chapter.
7. **Protect the valleys.** Schedule quiet chapters deliberately — after peaks, before reversals — and give them their own micro-tension (unease, small wrongness, relationship drift) so calm is textured, not empty.
8. **Record and verify.** Log sequencing changes through `$change-impact-analysis`; rerun the curve after revision and compare shapes, then update chapter records.

## Craft principles and decision rules

- **Tension lives in the next sentence's promise.** Every scene should make the reader hold a question; a chapter that answers everything it asks is a closed door. End chapters on open loops — but loops the reader *feels*, not artificial chapter-end stingers pasted onto every exit.
- **Drag is usually repetition, not slowness.** Three confrontations with the same power balance are one confrontation twice too many; compress to the one where something changes.
- **Speed comes from what you leave out.** Acceleration is cutting transitions, summary, and arrival logistics ("they drove to the house") — not writing faster events. Slowness is dwelling on consequence and sensation, not adding events.
- **Every valley needs a micro-engine.** Quiet chapters run on small unease: an unreturned call, a wrong-smelling kitchen, a person watching from across the street. Calm with a splinter in it keeps pages moving.
- **Time-span ratio matters.** A chapter covering fifteen minutes should not read slower than one covering fifteen years; when deep scenes and summary scenes alternate, alternate their mass too.
- **The middle is a promise-escalation machine.** Sagging middles are the story forgetting its own promises; re-read the first act's implicit contracts (mysteries posed, debts incurred) and make the middle escalate them (`$foreshadowing-payoff-ledger` finds the forgotten ones).
- **Rushed endings are unpaid endings.** Climax and resolution need pages for cost to register; if the ending feels fast, the fix is usually consequence beats after the peak, not before it.

## Gotchas

- **Stinger addiction** -> every chapter ends on an artificial shock (a scream, a knock, a gun) regardless of content -> readers habituate within five chapters and the device dies; vary exit types: question, dread, promise, decision, quiet wrongness.
- **Peak-stacking** -> three major revelations land in consecutive chapters with no aftermath beats -> emotional numbness; the reader's nerves need reset time between shocks.
- **The informational flat span** -> 40 pages of characters learning and explaining things with no one wanting anything -> convert exposition into contested transactions; give someone a goal the information blocks.
- **Uniform chapter mass** -> 30 chapters within 10% of the same length -> lulling rhythm; vary deliberately where acceleration or immersion is wanted.
- **False tension** -> manufactured threats (storm imagery, ominous music-notes in prose) with no concrete stake behind them -> readers detect the lacquer quickly; tie every ominous note to a real, nameable risk.
- **Reordering side-effects** -> moving a scene changes what characters know downstream -> run `$change-impact-analysis` and `scripts/continuity-audit.py` before finalising any sequence change; pacing edits are canon edits in disguise.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Zero new continuity violations after re-sequencing; chapter records updated with current word counts and open-loop state.
- **Manual fallback checklist:**
  - Tension curve charted per chapter with valleys placed after peaks, not between peaks.
  - Each diagnosed flat span has a named cause (no question / no cost / repetition) and a chosen fix.
  - Every peak is followed by a consequence beat before the next escalation.
  - Chapter exit types varied; no stinger habit.
  - Chapter masses varied where rhythm wants it; valleys carry micro-tension.
  - All re-sequencing traced for knowledge/continuity impact.

## Resources

- Read [references/tension-curve-method.md](references/tension-curve-method.md) when charting a full-novel tension curve, calibrating scene-vs-sequel rhythm, or repairing a specific pacing pathology (sagging middle, rushed climax, plateau ending).

## Related skills

- `$scene-intelligence`: Owns individual scene design — objective, stakes, turn — that pacing sequences.
- `$plot-architecture`: Owns escalation logic and plotline pressure pacing draws on.
- `$narrative-frameworks`: Owns the optional macro-models within which pacing operates.
- `$foreshadowing-payoff-ledger`: Owns the open-loop ledger that mid-novel momentum depends on.
- `$line-and-prose-edit`: Owns sentence-level rhythm and compression once structure is right.
- `$change-impact-analysis`: Guards canon when pacing fixes reorder or rewrite scenes.
