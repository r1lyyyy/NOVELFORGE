---
name: betrayal-and-loyalty
description: >
  Constructs earned betrayals, double agents, shifting allegiances, concealed
  histories, fair-play foreshadowing, discovery sequences, and multi-layered
  emotional and plot fallout. Use when plotting a secret traitor or mole, making
  a defection psychologically coherent, calibrating clues before a reveal, or
  mapping how broken loyalty reshapes the cast. Not for general plot reversals
  without allegiance stakes (use twists-reversals-reveals), secret ledgers alone
  (use knowledge-state-tracking), or gradual non-deceptive drift (use
  relationship-evolution).
---

# Betrayal & Loyalty

Designs psychologically coherent betrayals, hidden allegiances, and loyalty crises from inception through foreshadowing, discovery, and second-order aftermath — ensuring the turn feels devastatingly inevitable in hindsight rather than an arbitrary late-book shock.

## When to use

- Designing a secret traitor, mole, double agent, informer, or ally who breaks faith near the climax (`creation` / `development`).
- Retrofitting plausible motives, concealed history, and subtle behavioral tells into early chapters before a planned betrayal (`modification`).
- Choreographing the discovery sequence (suspicion, rationalization, proof, confrontation or covert counter-play) and mapping immediate and long-term fallout across cast and plotlines.
- Auditing whether a planned betrayal plays fair with POV rules, `indexes/knowledge.json`, and `indexes/setups.json` (`audit`).

**When not to use:** For non-relational plot twists or structural surprises, use `$twists-reversals-reveals`. For managing epistemic state ledgers and omniscience audits across all secrets, pair with `$knowledge-state-tracking`. For slow relational cooling without deception or broken allegiance, use `$relationship-evolution`.

## Inputs and project memory

- **Read first (when a project exists):** `CANON.md`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/knowledge.json`, `indexes/setups.json`, `indexes/timeline.json`, and the relevant `characters/*/char-*.md` and `relationships/rel-*.md` files.
- **Write / update (only for approved `creation`, `development`, `modification`, or post-draft sync; keep unapproved betrayal pitches `proposed`!):**
  - `relationships/rel-*.md` & `indexes/relationships.json` — update `secrets_between`, turning points, and post-discovery trust/affection/resentment collapses without erasing pre-betrayal closeness.
  - `indexes/knowledge.json` — register betrayal fact(s) (`sec-*`) with exact `character_states` (`knows`, `suspects`, `mistaken`, `unaware`, `concealing`) and `timeline_order` transitions.
  - `indexes/setups.json` — plant and track fair-play behavioral tells, logistical clues, and ironic lines (`planted` -> `reinforced` -> `paid_off`).
  - `events/evt-*.md` & `indexes/events.json` — log both the covert act of betrayal (at its actual `timeline_order`) and the later discovery/confrontation event separately!

## Workflow

1. **Ground the betrayer's loyalty architecture first.** Never start with "who would shock the reader most?" Ask: what competing loyalty, fear, debt, ideological conviction, or survival calculus makes this betrayal *internally defensible* to the betrayer right now?
2. **Classify the betrayal mechanism and timeline.** Establish whether the betrayer was a pre-existing infiltrator, turned mid-story under leverage, shifted ideologically after a specific event, broke under panic/self-preservation, or committed one small compromise that snowballed into full treason through cover-up. Record the exact `timeline_order` when the decision actually turned.
3. **Engineer dual-track continuity (first-read vs reread honesty).** Audit every scene featuring the betrayer before the reveal:
   - On first read, their actions, warmth, hesitation, and excuses make natural sense.
   - On reread, those exact moments reveal quiet strain, selective questions, logistical absences, or genuine guilt.
   - If the betrayer is a **POV character**, never cheat the reader with outright fabricated internal thoughts unless explicit unreliable narration (`$character-pov-reliability`) is established; use omission, compartmentalization, and true-but-incomplete rationalizations instead.
4. **Calibrate fair-play foreshadowing (`indexes/setups.json`).** Plant 3–5 concrete setups of varying visibility (a physical/logistical inconsistency, a conversational deflection, an unexplained favor or resource, an over-eagerness to protect the target from one specific truth).
5. **Choreograph the discovery sequence.** Decide *how* the truth surfaces — accidental slip, third-party exposure, forensic contradiction, deliberate confession, or the betrayer's own crisis of conscience — and whether the betrayed party confronts immediately or conceals their new knowledge to set a trap.
6. **Map multi-layered fallout.** Track (a) plot/material damage, (b) retroactive re-interpretation of shared memories (the betrayed re-examining earlier acts of kindness and wondering what was real), (c) collateral distrust spilling onto innocent allies, and (d) the betrayer's own psychological state after the mask drops.

## Craft principles and decision rules

### Five psychologically coherent betrayal archetypes

| Archetype | Core engine | Characteristic micro-tell | Emotional complexity |
|-----------|-------------|---------------------------|----------------------|
| **Pre-existing mole** | Prior allegiance precedes the friendship | Odd competence gaps, careful avoidance of unscripted personal history | Genuine attachment slowly complicating professional detachment |
| **Turned under leverage** | Coercion, blackmail, hostage, or crushing debt | Sudden financial/schedule stress, desperate insistence on keeping the victim safe from escalation | Self-loathing paired with fierce protective instincts toward the person they're selling out |
| **Ideological defector** | Concludes the protagonist's faction/method is doomed or monstrous | Sharpening moral questions before silence falls; stopped arguing once the decision hardened | Calm certainty that reads as eerie peace rather than nervousness |
| **Pragmatic survivor** | Cuts a deal when the ship starts sinking | Quietly hedging options, retrieving personal items, asking practical contingency questions | Refusal to accept the "villain" label ("you would have done the same") |
| **Snowballing cover-up** | One panicked lie or petty self-interest spirals out of control | Escalating evasions and frantic over-compensation to fix earlier damage | Tragic horror as each step narrows the exit until full betrayal feels forced |

### Decision rules

- **Genuine affection makes betrayal ten times sharper than fake friendship.** A traitor who truly loves, respects, or owes the protagonist — and betrays them *anyway* — generates real tragedy and layered scenes (and explains why they sometimes hesitate, sabotage their own handlers, or try to spare the victim).
- **Separate the *act* event from the *discovery* event in `indexes/events.json`.** The secret sale of the ledger happens at `timeline_order: 12` (`evt-ledger-leaked`); the protagonist discovers it at `timeline_order: 31` (`evt-ledger-betrayal-uncovered`). Separating them keeps `indexes/knowledge.json` airtight.
- **Avoid "villain mode" personality swaps after the reveal.** When caught, real people rarely morph into sneering caricatures who declare they hated the victim all along. They justify, deflect, plead, stay chillingly matter-of-fact, or reveal grief that complicates the victim's rage.
- **Respect collateral damage on third parties.** Betrayal does not stay neatly quarantined inside one `rel-*` pair. Update adjacent relationships (`$group-dynamics-triangles`) when allies have to pick sides, feel foolish for vouching for the traitor, or suspect who else might be compromised.

## Gotchas

- **Cheating a betrayer's close POV** -> writing internal thoughts like "Elena wondered who could possibly have leaked the map" when Elena *is* the leaker -> never lie inside transparent third-person limited POV; steer thoughts around compartmentalized worries ("Elena needed to know how much Marcus had pieced together") or keep that scene outside the betrayer's POV.
- **Zero planted clues ("twist out of nowhere")** -> deciding late in the draft to make the quiet friend the traitor without revisiting earlier chapters -> run `$change-impact-analysis` and seed fair-play clues and logistical openings into earlier chapters, logging each in `indexes/setups.json`.
- **Over-telegraphing the mole through cartoon shadiness** -> giving the traitor sinister glances, ominous phone calls, and defensive snapping in every scene -> make the traitor's pre-reveal warmth, utility, and excuses genuinely convincing so readers *want* to trust them.
- **Post-betrayal amnesia** -> having the betrayed protagonist recover full trust in other characters two chapters later just because the plot needs teamwork -> track lingering hypervigilance and second-guessing across subsequent scenes.
- **Logging a proposed betrayal directly into `CANON.md`** -> corrupting canon during brainstorming -> keep unapproved betrayal plans marked `proposed` until the author locks them in.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/continuity-audit.py <project-dir>` and `python3 scripts/timeline-check.py <project-dir>` to verify zero character omniscience before discovery, valid setup-to-payoff chains in `indexes/setups.json`, and consistent `timeline_order` between covert act and discovery.
- **Manual fallback checklist:**
  1. The betrayer's motive is internally coherent from their own worldview, history, and pressures.
  2. At least 3 fair-play clues or behavioral tells are planted in `indexes/setups.json` before discovery and hold up cleanly on reread.
  3. No character acts on knowledge of the betrayal before their `timeline_order` transition in `indexes/knowledge.json`.
  4. POV integrity is preserved in all pre-reveal chapters (zero dishonest internal thoughts).
  5. Fallout updates `relationships/rel-*.md` (without deleting prior closeness) and ripples realistically into adjacent cast relationships and plotlines.

## Related skills

- `$character-secrets-knowledge`: manages the psychological weight of secrecy and scene mechanics of reveals.
- `$knowledge-state-tracking`: audits epistemic states (`knows`/`suspects`/`concealing`/`unaware`) across the cast.
- `$foreshadowing-payoff-ledger`: tracks clues, red herrings, and subtlety calibration in `indexes/setups.json`.
- `$twists-reversals-reveals`: handles broader structural surprise mechanics beyond relational loyalty.
- `$relationship-evolution`: governs post-betrayal estrangement, permanent rupture, or rare, costly partial repair.
- `$character-pov-reliability`: governs deceptive or self-deceiving narrator POVs when the betrayer narrates.
