---
name: mystery-suspense-intrigue
description: >
  Constructs mystery plots, suspense engines, investigative progressions, and
  political or criminal intrigue with fair-play clue ledgers, honest red herrings,
  faction incentive grids, and calibrated solvability. Use when plotting a whodunit,
  crime investigation, conspiracy, spycraft web, ticking-clock thriller, or scenes
  that need sustained dread and deduction without cheating the reader. Not for
  standalone plot twists outside investigative arcs (use twists-reversals-reveals),
  general setup tracking (use foreshadowing-payoff-ledger), epistemic omniscience
  auditing (use knowledge-state-tracking), or detective genre conventions (use
  genre-mystery-detective).
---

# Mystery, Suspense & Intrigue

Owns the structural mechanics of hidden truth, escalating threat, and competing agendas: how a crime or conspiracy actually unfolded beneath the surface, how observable clues and fair red herrings guide and misdirect deduction, how suspense extracts maximum tension from time and vulnerability, and how political or criminal intrigue stays legible rather than turning into opaque chess moves.

## When to use

- Reverse-engineering a mystery from the true hidden timeline to the investigative sequence (`creation`, `development`).
- Building a fair-play clue ledger, suspect matrix, or red-herring architecture (`creation`, `development`, `audit`).
- Designing political, corporate, institutional, or espionage intrigue where multiple factions hold conflicting secrets (`creation`, `development`).
- Diagnosing why a mystery feels unsolvable, overly obvious, or saggy in the middle investigation chapters (`analysis`, `audit`).

**When not to use:** Hand off isolated structural twists/reversals to `$twists-reversals-reveals`, book-wide non-mystery foreshadowing bookkeeping to `$foreshadowing-payoff-ledger`, line-by-line secret-leak verification to `$knowledge-state-tracking`, and subgenre reader contracts (cozy, noir, procedural, spy) to `$genre-mystery-detective`, `$genre-crime-noir`, `$genre-espionage`, or `$genre-psychological-thriller`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `indexes/knowledge.json`, `indexes/setups.json`, `indexes/events.json`, `indexes/timeline.json`, `indexes/plotlines.json`, and relevant `characters/` or `world/organisations/` files.
- **Write / update (only for creation/development/modification, never during pure analysis):**
  - Record hidden ground-truth events (`evt-*`) in `events/` and `indexes/events.json` (tagging concealed vs revealed info).
  - Register secrets and clues (`sec-*`) with per-character epistemic states (`knows`, `suspects`, `mistaken`, `unaware`, `concealing`) and `reader_knows_at_order` in `indexes/knowledge.json`.
  - Register clue plants and red herrings (`setup-*`) in `indexes/setups.json` with `subtlety_note`, `reader_awareness`, and `character_awareness`.
  - Log canon-changing mystery re-engineering in `revisions/change-log.md`.

## Workflow

1. **Establish the solvability contract.** Confirm with `PROJECT.md` / `CREATIVE-BRIEF.md` whether the story promises strict fair-play deduction (reader can solve it before the reveal), procedural realism (institutional friction + partial truth), noir/literary ambiguity (truth stays murky or costly), or thriller suspense (reader knows the threat early; question is survival or exposure).
2. **Write the Hidden Truth Timeline first.** Before plotting Chapter 1, map the exact chronological chain of what *actually* happened: culprit's motive, opportunity, method, errors made under pressure, cover-up steps, and unintended witnesses/traces. Every real mystery is two stories—the hidden crime/conspiracy moving forward, and the investigation reconstructing it backward while the culprit adapts.
3. **Map suspects and factions by active incentives.** Give every major suspect or political faction an independent secret *unrelated* to the central crime so their evasions, lies, and suspicious moves hold honest human explanations.
4. **Design the clue and red-herring ledger.** Pair every critical deduction with visible, verifiable clues planted before the solution scene (see `references/clue-and-red-herring-design.md`). Track clue placement, what the POV notices, and why the POV initially misinterprets it.
5. **Install active suspense engines.** Ensure the investigation does not merely interview passive witnesses in sequence:
   - **Adaptive opposition:** Each investigative step threatens someone's cover and provokes a counter-move, cover-up, bribe, leak, or frame-up.
   - **Time / exposure pressure:** Attach concrete deadlines, decaying evidence, shifting political windows, or escalating collateral danger.
   - **Information asymmetry:** Decide scene-by-scene whether tension comes from *mystery* (reader lacks a fact), *suspense* (reader knows a threat the character misses), or *intrigue* (multiple agendas collide over incomplete knowledge).
6. **Audit the deduction chain.** Walk the solution strictly using facts present in `indexes/knowledge.json` with `reader_knows_at_order` earlier than the reveal. Eliminate any logical leap relying on withheld POV knowledge or unestablished specialized facts.
7. **Sync project memory.** Update `indexes/knowledge.json`, `indexes/setups.json`, `indexes/events.json`, and `indexes/plotlines.json`.

## Craft principles and decision rules

### Mystery vs. Suspense vs. Intrigue — distinct engines

| Engine | What the reader holds | Primary question | Failure mode when confused |
|--------|----------------------|------------------|----------------------------|
| **Mystery** | Fragmented evidence, hidden past | *What actually happened, and who is responsible?* | Withholding basic clarity and calling confusion "mystery" |
| **Suspense** | Knowledge of danger, clock, or trap | *Will they realize or survive before it springs?* | Hiding the bomb under the table so the reader feels nothing until it explodes |
| **Intrigue** | Partial visibility into competing motives | *Who is manipulating whom, and what alliance breaks next?* | So many ungrounded factions that the reader loses track of who wants what |

Great thrillers and detective novels braid all three—shifting from mystery (curiosity) to intrigue (paranoia) to suspense (dread) as layers peel away.

### Fair-play rules (when solvability is promised)

- **No hidden detective epiphanies:** If the POV investigator examines a receipt, photograph, or body and notices something decisive, the reader must see the exact detail—even if the POV does not yet grasp its significance or interprets it wrongly.
- **No off-stage technical deus ex machina:** Specialized forensic, legal, magical, or technological rules required for the solution must be established naturally earlier (`indexes/world-rules.json` or `research/`).
- **No unmotivated suspect confessions:** Culprits break only when trapped by concrete leverage, contradictory testimony, self-preservation, or a psychological blind spot demonstrated earlier.
- **Honest red herrings only:** A red herring must be a genuinely plausible misinterpretation of real facts (another character's separate secret, an innocent coincidence with a verifiable explanation, or deliberate framing by a culprit with means and motive)—never the author lying inside a reliable narrator's direct sensory perception.

### Making political and institutional intrigue readable

- **Anchor factions in human desires and scarce resources.** Never treat "The Senate" or "The Syndicate" as a monolith; give each faction a recognizable voice with a clear vulnerability.
- **Show stakes in concrete artifacts.** A disputed ledger, a missing signature, a contested promotion, or a single compromised witness makes abstract power struggles visceral.
- **Limit simultaneous hidden layers.** Readers track two to three interlocking agendas effortlessly; five unanchored conspiracies blur into noise unless revealed in disciplined tiers.

## Gotchas

- **Static interview parade** -> Chapters 4–12 consist of the investigator questioning Witness A, then B, then C while the culprit waits politely -> Give the culprit or rival factions active counter-objectives after every milestone so investigating alters the board.
- **Solution by magical intuition** -> The detective announces a brilliant deduction built on clues never shown or leaps the evidence cannot support -> Audit every step of the reveal against `indexes/knowledge.json` (`reader_knows_at_order`) before drafting the climax.
- **Dishonest POV withholding** -> A close-third or first-person investigator sees a crucial clue and silently hides it from the reader until chapter 20 -> Either show the detail neutrally amid distraction (buried in a routine moment or wrong hypothesis) or move the discovery to a non-POV beat.
- **Single-clue fragility** -> The whole case hinges on one convenient item that feels arbitrary -> Redundantly support major deductions using the Rule of Three in `references/clue-and-red-herring-design.md`.
- **Plastic red herrings** -> Suspects behave sinfully for no reason just to fool the reader, then turn out spotless -> Give every red-herring suspect a real private secret (affair, embezzlement, shame, loyalty) that explains their behavior completely.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/continuity-audit.py <project-dir>` — flags knowledge omniscience, unplanted setups, and timeline gaps.
  - `python3 scripts/timeline-check.py <project-dir>` — verifies alibis, travel-time feasibility, and exact ordering of crime vs. discovery events.
- **Manual fallback checklist:**
  - Hidden Truth Timeline accounts for every clue, alibi, and cover-up step without contradiction.
  - Every clue needed for a fair-play solution appears on page before the reveal and is logged in `indexes/setups.json` and `indexes/knowledge.json`.
  - Every red herring has an honest, resolved in-world explanation.
  - The opposing force actively responds to the protagonist's progress at least twice before the endgame.

## Resources

- Read `references/clue-and-red-herring-design.md` when designing a clue ledger, calibrating fair-play clue concealment, building red herrings, structuring suspect incentive grids, or troubleshooting suspense escalation.

## Related skills

- `$twists-reversals-reveals`: Engineering the reframing and reveal beat itself.
- `$foreshadowing-payoff-ledger`: Auditing book-wide `indexes/setups.json` subtlety and completion.
- `$knowledge-state-tracking`: Auditing per-character epistemic states and preventing accidental omniscience.
- `$domain-research-protocol`: Verifying real-world forensics, policing, legal, or intelligence tradecraft.
- `$genre-mystery-detective` / `$genre-espionage` / `$genre-psychological-thriller`: Subgenre reader expectations and atmosphere.
