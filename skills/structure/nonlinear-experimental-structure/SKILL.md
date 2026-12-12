---
name: nonlinear-experimental-structure
description: >
  Designs and audits nonlinear timelines, frame narratives, nested stories,
  fragmented, epistolary, collage, reverse-chronological, and stream-of-consciousness
  structures while keeping the underlying story chronology, revelation order, and
  reader orientation deliberately controlled rather than accidentally confusing.
  Use when a user wants events out of order, a story inside a story, documents
  assembled into narrative, or form itself carrying meaning. Not for conventional
  linear frameworks (use narrative-frameworks), POV rotation across otherwise
  linear chapters (use multi-pov-architecture), or epistemic who-knows-what ledgers
  (use knowledge-state-tracking).
---

# Nonlinear & Experimental Structure

Owns stories that refuse the straight line: timelines told out of order, narratives inside narratives, books assembled from documents, fragments, lists, and white space. The core discipline is double bookkeeping — the story has a true chronology and a telling order, and both must be tracked so disorientation is a designed effect the reader can recover from, never an accident.

## When to use

- When a user wants flashback-heavy, reverse-chronological, braided-timeline, or otherwise out-of-order telling (`creation`, `development`, `execution`).
- When designing frame narratives, nested stories, epistolary novels, documentary collage, or formal experiments where structure carries theme (`creation`, `development`).
- When a nonlinear draft is confusing readers in unintended ways, or continuity risks (ages, injuries, knowledge) hide inside time-jumps (`audit`, `analysis`).

**When not to use:** Hand off conventional linear frameworks to `$narrative-frameworks`, multi-POV rotation of linear chapters to `$multi-pov-architecture`, who-knows-what ledger discipline to `$knowledge-state-tracking`, and chronology arithmetic itself to `$timeline-chronology`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `timelines/`, `indexes/timeline.json`, `indexes/events.json`, `indexes/characters.json`, `indexes/knowledge.json`, existing `manuscript/chapters/`, and `outlines/`.
- **Write / update:** structure decisions in `outlines/structure-notes.md` (declaring the form and its rules); chapter headers with explicit `story_time` + `telling_order` fields; `indexes/timeline.json` entries for every scene regardless of telling position; setup/payoff entries in `indexes/setups.json` for planted-anachronism devices.
- **Never:** let telling order rewrite true chronology — the timeline index records when events *happened*, not when they are *read*.

## Workflow

1. **Declare the form and its contract.** Choose and record the structure (out-of-order chronology, frame, epistolary, fragmented, reverse, cyclical) and its rules: what orders the telling (theme, document, narrator memory, object ownership) and what the reader is expected to hold, doubt, and discover.
2. **Build the true chronology first.** Lay out events in story-time in `timelines/` + `indexes/timeline.json` with `sequence_index` before scrambling the telling; nonlinear structure without a clean underneath collapses into incoherence.
3. **Design the telling order against a principle.** Order scenes by tension need, thematic echo, revelation cascade, or narrator psychology — never arbitrarily. Write the ordering principle into structure notes so every future chapter can be slotted by rule.
4. **Engineer orientation anchors.** Give readers a mooring in every section: a dateline or season marker, a callback image, an age or injury state, a distinct register. Anchors may be sparse (artsy) or dense (commercial) per reader contract, but each time-jump must carry at least one.
5. **Track knowledge vs telling.** A reader who has seen chapter 9's murder must reread chapter 2's dinner party differently — map dramatic irony deliberately with `$knowledge-state-tracking`; ensure characters never know what their story-time self could not.
6. **Audit the physical continuity across jumps.** Injuries, pregnancies, seasons, ages, and objects must advance with story-time, not telling-time; run `scripts/timeline-check.py` and `scripts/continuity-audit.py` after each drafting session.
7. **Stress-test exit ramps.** Experimental form still needs forward pull — a question the reader must turn pages to close. Verify each fragment ends with an open loop the next section pays off or deepens (`$foreshadowing-payoff-ledger`).

## Craft principles and decision rules

- **Nonlinearity must cost something to be worth it.** If the story reads identically in linear order, the form is decoration. Test: does telling event 7 before event 3 change what event 3 *means*? If yes, keep; if no, linearise or restructure.
- **Confusion is a budget.** Every structural risk spends reader trust; each must buy a return (irony, dread, revelation, grief recontextualised). Spend nothing you cannot repay by the ending.
- **The frame earns its story.** A frame narrator must have a reason to tell, a stake in telling, and a vantage that colours the inner tale; a frame that is a transparent window adds only pages.
- **Documents must be load-bearing.** Every letter, transcript, or case file should do work prose could not: prove a voice, date an event, contradict a narrator, or physically exist in the story world.
- **Fragmentation needs grammar.** Fragments still need internal shape — a title system, a typographic or temporal rule — or the reader experiences noise, not modernism. Constraint is what makes fragmentation legible.
- **Stream of consciousness stays characterised.** Interior flood must belong to one specific mind (syntax, associations, evasions — `$interiority-free-indirect` owns the craft); generic lyricism inside a stream is slop, not style.
- **Reverse chronology inverts cause and effect on purpose.** Show effects before causes so every scene re-dates the ones before it; plant consequences first and let motivations detonate backwards.

## Gotchas

- **Telling-time character bleed** -> a character in a chapter set three years earlier already knows, grieves, or scars from something that has not happened in story-time -> always check `indexes/timeline.json` `story_time` against `indexes/knowledge.json` `learned_at_order`; knowledge attaches to story-time, never reading order.
- **Anchor-free jumps** -> three sections in a row with no dateline, season, age, or object cue -> readers quietly lose the map and blame themselves; re-inject at least one anchor per jump.
- **Irony leak** -> the reader was supposed to doubt the frame narrator but the prose withholds all counter-evidence (or floods it) -> calibrate cracks deliberately and log them in `indexes/setups.json`.
- **Chronology drift during revision** -> moving a scene in the telling order without updating `sequence_index` -> chapter numbers and story-time desynchronise; rerun `scripts/timeline-check.py` after every reorder.
- **Form as costume** -> adopting fragments/epistles because they feel literary, with no narrative function -> test each formal device: what story work does it do that plain scenes could not? Cut or justify.
- **Unpaid disorientation** -> deep structural risk in the opening third with no orientation payoff until the final chapter -> front-load a partial map; total withholding until page 380 loses most readers before the design lands.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Zero chronology violations; every scene carries `story_time` and telling order; no knowledge-state leaks across story-time.
- **Manual fallback checklist:**
  - Form and ordering principle declared in structure notes; every section slotted by that rule.
  - True chronology exists independently of telling order and is internally consistent.
  - Every time-jump carries at least one orientation anchor.
  - Each formal device justified by narrative work it alone performs.
  - Rereading path checked: does the material planted early re-mean under later knowledge?

## Resources

- Read [references/experimental-form-menu.md](references/experimental-form-menu.md) when choosing among nonlinear and experimental forms, drafting document-based sections, or calibrating how much disorientation a reader contract can carry.

## Related skills

- `$narrative-frameworks`: Owns conventional linear frameworks this form deliberately departs from.
- `$timeline-chronology`: Owns the true-chronology arithmetic, elapsed time, and age tracking underneath the scramble.
- `$knowledge-state-tracking`: Owns who-knows-what ledgers that nonlinear telling must never violate.
- `$multi-pov-architecture`: Owns POV rotation when structure varies by narrator rather than by time.
- `$interiority-free-indirect`: Owns stream-of-consciousness and deep-interiority sentence craft.
- `$foreshadowing-payoff-ledger`: Owns the planted-device ledger nonlinear forms depend on.
