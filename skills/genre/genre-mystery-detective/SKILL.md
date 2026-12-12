---
name: genre-mystery-detective
description: >
  Crafts mystery and detective fiction across whodunits, classic fair-play puzzles,
  cozy mysteries, police procedurals, amateur-sleuth investigations, and locked-room
  crimes. Use when calibrating the sleuth's investigative method, suspect ecosystem,
  fair-play clueing contract, cozy versus procedural tone, and deductive payoff scenes.
  Not for morally compromised underworld or hardboiled fatalism (use genre-crime-noir),
  gaslighting or unreliable-mind suspense (use genre-psychological-thriller), general
  clue-ledger and conspiracy mechanics (use mystery-suspense-intrigue), or line-by-line
  epistemic auditing (use knowledge-state-tracking).
---

# Mystery & Detective Fiction

Owns the reader contract, investigative persona, suspect community, tonal register, and solvable deductive satisfaction of detective fiction—from country-house locked rooms and warm village cozies to gritty squad-room procedurals and eccentric private investigators.

## When to use

- Positioning and crafting a whodunit, cozy mystery, Golden Age puzzle, locked-room/impossible crime, amateur-sleuth series, or police procedural (`creation`, `development`).
- Designing a sleuth whose distinct observation method, institutional (or outsider) access, and personal blind spots drive how clues come to light (`creation`, `development`).
- Staging suspect interviews, crime-scene examinations, investigative breakthroughs, and the final revelation/confrontation scene (`drafting`, `modification`).
- Auditing a detective draft where the sleuth has no plausible reason to investigate, suspects feel interchangeable, or the reveal cheats the reader (`analysis`, `audit`).

**When not to use:** Hand off criminal-protagonist moral collapse and corrupt noir fatalism to `$genre-crime-noir`, unreliable psychological paranoia to `$genre-psychological-thriller`, general clue/red-herring/faction plotting tools to `$mystery-suspense-intrigue`, and scene-level epistemic verification to `$knowledge-state-tracking`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STYLE-GUIDE.md`, `CANON.md`, `indexes/knowledge.json`, `indexes/setups.json`, `indexes/events.json`, `indexes/timeline.json`, `indexes/characters.json`, and `research/`.
- **Write / update (only during `creation` / approved `development` / `modification`, never during read-only `analysis`):**
  - `characters/active/*.md` — record the sleuth's investigative lens/limitations and each suspect's motive, alibi, means, and *unrelated private secret*.
  - `indexes/knowledge.json` & `indexes/setups.json` — keep every on-page clue, alibi claim, and red herring synchronized with `reader_knows_at_order`.
  - `events/*.md` & `indexes/events.json` — maintain both the Hidden Crime Timeline and the Investigative Discovery Sequence.
  - `revisions/change-log.md` — record any adjustment to clues, alibis, or culprit identity so ripple effects are traced immediately.

## Workflow

1. **Lock the detective subgenre contract.** Verify in `CREATIVE-BRIEF.md` which tradition leads (cozy, Golden Age/fair-play puzzle, amateur sleuth, private investigator, police procedural, locked-room, or inverted "howcatchem") and confirm violence ceiling, humor level, and solvability strictness.
2. **Give the sleuth a credible engine of access and a distinctive method.** Answer two questions early: *Why is this person investigating instead of leaving it to someone else?* (official jurisdiction, personal endangerment, wrongful accusation of a loved one, professional obsession, institutional duty) and *How does their specific background shape what they notice—and miss?*
3. **Construct a closed or bounded suspect ecosystem.** Every viable suspect needs: (a) a real grievance or gain tied to the victim, (b) an alibi that is either subtly flawed or verified late, and (c) an independent secret unrelated to the murder so their evasion reads honestly.
4. **Enforce fair-play visibility.** Pair with `$mystery-suspense-intrigue` to verify that every physical clue, timeline discrepancy, and behavioral tell needed for the solution appears cleanly on page before the sleuth explains it—masked by distraction, wrong framing, or social noise rather than authorial hiding.
5. **Escalate the investigation dynamically.** Ensure investigating shakes the board: a witness changes their story, a second crime covers a crack in the first, a red-herring secret blows open, or institutional superiors threaten to pull the sleuth off the case.
6. **Craft an earned reveal appropriate to the subgenre.** Match the denouement form to the book's register—classic parlor gathering (Golden Age), quiet confrontation with leverage (PI/amateur), interrogation-room trap or warrant raid (procedural), or dangerous entrapment when the sleuth corners the killer alone.
7. **Sync project memory.** Reconcile clues, alibis, timelines, and character fates across `indexes/knowledge.json`, `indexes/setups.json`, `indexes/timeline.json`, and `characters/`.

## Craft principles and decision rules

### Detective subgenre calibration matrix

| Subgenre | Violence & tonal ceiling | Sleuth leverage & friction | What satisfies the reader |
|----------|--------------------------|----------------------------|---------------------------|
| **Cozy mystery** | Off-page murder, low gore, warm community texture, wit | Insider social trust; lack of badge forces ingenuity and local gossip networks | Restoration of community safety + clever puzzle + charming recurring cast |
| **Classic / Fair-play / Locked-room** | Stylized stakes; cerebral precision over graphic trauma | Analytical rigor, physical/temporal geometry, sharp observation of manners | Astonishing yet airtight logic ("I had every piece and missed it!") |
| **Police procedural** | Grounded institutional grit, authentic forensic & legal friction | Warrants, labs, canvas teams, budgets, politics, and chain-of-custody limits | Earned methodical grind, teamwork/friction, and case-building craft |
| **Amateur sleuth / PI** | Flexible (witty to tense); personal vulnerability | Unofficial flexibility; constant risk of trespassing, stonewalling, or retaliation | Personal grit, clever social engineering, and moral closure |
| **Inverted ("Howcatchem")** | Reader sees the crime upfront; tension shifts to cat-and-mouse | Sleuth dismantling an apparently flawless alibi piece by piece | Watching hubris crack under relentless, polite, or ingenious scrutiny |

### Sleuth craft and clue discipline

- **The victim must matter as a person, not just a corpse.** A murder mystery rises or falls on the complexity of the victim's life—their debts, cruelties, favors, secrets, and the ripples their death sends through the living.
- **Avoid the passive Q&A treadmill.** Turn interviews into scenes with conflicting agendas: the suspect is busy doing something physical, protecting someone else, testing how much the sleuth knows, or steering suspicion toward a rival.
- **Make the sleuth fallible.** A sleuth who holds one strong, reasonable *wrong* theory through the middle acts creates dramatic turn and lets readers race ahead—or get fooled alongside them.
- **Preserve justice clarity (unless intentionally subverted).** Traditional detective fiction promises epistemic closure: the reader discovers what truly happened and why, even if legal punishment is bittersweet or incomplete.

### Honoring intentional user subversion

- **Respect anti-detective, unsolved, or morally ambiguous mysteries.** If `CREATIVE-BRIEF.md` specifies a metaphysical mystery, an unpunished culprit, an unreliable sleuth, or an intentionally open guilt question, signal that darker or literary contract early—never force a tidy parlor confession onto a book designed to withhold one.
- **Never sanitize a cozy's emotional truth or grim-up a cozy into a thriller.** Warmth does not mean shallow characters, and dark subject matter does not require graphic gore; follow the exact tonal ceiling in `STYLE-GUIDE.md`.
- **Honor non-police justice frameworks.** When a story deliberately critiques policing or centers community accountability over arrest, do not automatically steer the climax toward handing the culprit to heroic detectives.

## Gotchas

- **The meddling amateur with no stake** -> A baker or librarian interrogates hostile suspects who inexplicably confess personal secrets to a stranger -> Establish organic leverage (the victim was a close friend, the sleuth is framed, the police are negligent/corrupt, or the sleuth holds something suspects need).
- **The out-of-nowhere villain ("twin brother" / late-arriving stranger)** -> The culprit barely appeared before Chapter 18 or relied on an off-stage specialized skill never mentioned -> Introduce the real culprit early in a natural role and plant their relevant capability on page via `indexes/setups.json`.
- **Procedural fantasy** -> DNA returns in twenty minutes, cops break into houses without warrants with zero suppression fallout, and one detective does forensic pathology, cybercrime, and SWAT entry -> Pair with `$domain-research-protocol` and let real bureaucratic delays generate authentic suspense.
- **Interchangeable suspect cardboard** -> Six suspects who all sound polite, suspicious, and vaguely greedy -> Differentiate suspects by social status, speech cadence (`$voice-differentiation`), relationship to the victim, and distinct non-murder secrets.
- **Information-dump denouement** -> The sleuth lectures for fifteen static pages while the killer stands quietly listening -> Break the reveal into a dynamic confrontation with denials, counter-moves, physical proof, and emotional rupture.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/continuity-audit.py <project-dir>` — catches missing clue plants, knowledge leaks, and contradictory suspect details.
  - `python3 scripts/timeline-check.py <project-dir>` — verifies alibi windows, time of death, and travel math.
- **Manual fallback checklist:**
  1. Every fact required for the sleuth's final deduction appeared visibly on page before the reveal (unless `CREATIVE-BRIEF.md` explicitly authorizes an anti-fair-play subversion).
  2. The sleuth has a credible motive and access mechanism for investigating.
  3. Every major suspect possesses an independent private secret explaining suspicious behavior without authorial cheating.
  4. Violence level, investigative procedure, and ending form match the chosen subgenre contract in `CREATIVE-BRIEF.md`.
  5. The victim's pre-death relationships actively shape the living cast's reactions throughout the novel.

## Related skills

- `$mystery-suspense-intrigue`: Core clue-ledger construction, Hidden Truth Timeline, and red-herring mechanics.
- `$knowledge-state-tracking`: Auditing per-character epistemic states and preventing accidental sleuth omniscience.
- `$twists-reversals-reveals`: Executing the deductive reframe and final reveal beat.
- `$genre-crime-noir`: Underworld perspectives, moral compromise, and hardboiled cynicism.
- `$genre-psychological-thriller`: Domestic paranoia, gaslighting, and unreliable perception.
- `$domain-research-protocol`: Verifying forensic timelines, policing procedure, poisons, or legal rules.
- `$voice-differentiation`: Keeping large suspect casts distinct across interviews and ensemble reveals.
