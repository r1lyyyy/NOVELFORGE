---
name: genre-psychological-thriller
description: >
  Directs psychological thrillers: paranoia, gaslighting, domestic suspense,
  unreliable minds, obsession, and threat that lives inside relationships and
  perception rather than in body counts. Use when plotting or drafting stories about
  minds under siege — untrustworthy partners, unstable memories, manipulators, stalking,
  and the question of what is real. Not for external-action thrillers or criminal
  underworlds (use genre-crime-noir), fair-play puzzle mysteries (use
  genre-mystery-detective), or general unreliable-narrator craft (use
  character-pov-reliability).
---

# Psychological Thriller

Owns the thriller whose crime scene is a mind. The engine is epistemic dread: the protagonist (and reader) cannot trust their partner, their memory, or their own perception, and every domestic object becomes evidence. Craft duties: engineering the manipulation architecture with fairness to the reader, keeping threat intimate rather than procedural, and sustaining ambiguity between real danger and unravelling mind without cheating.

## When to use

- Designing psychological suspense: gaslighting plots, unreliable perception, obsessive love, domestic menace, stalker geometry (`creation`, `development`).
- Calibrating the real-vs-perceived threat dial and the revelation architecture (`development`, `modification`).
- Auditing drafts where menace has gone procedural (police take over), where gaslighting is cartoonish, or where the ambiguity was never funded (`analysis`, `audit`).

**When not to use:** Hand off underworld and action-forward crime to `$genre-crime-noir`, clue-ledger whodunits to `$genre-mystery-detective`, narrator unreliability mechanics to `$character-pov-reliability`, and manipulation relationship dynamics to `$power-imbalance-toxic-dynamics`.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md`, `indexes/knowledge.json` (the epistemic battlefield), `indexes/characters.json` + character psych records, `indexes/setups.json` (perception tells), `relationships/` records (the siege geometry).
- **Write / update:** knowledge-ledger entries for every manipulation (who was made to believe what, when); setups for planted perception anomalies; relationship deltas; prose under approved execution.

## Workflow

1. **Choose the siege engine.** External manipulator (gaslighting partner, stalker, institution), internal unravelling (memory, obsession, illness), or the engineered ambiguity between them. Declare privately which is true — the reader may stay uncertain, the author may not.
2. **Build the manipulation with logistics.** Gaslighting is work: the moved object, the edited message, the recruited witness, the seeded doubt. Track each manipulation as a knowledge event (who believes what now); manipulations without logistics read as authorial mood.
3. **Plant perception tells fairly.** If the mind is unreliable, plant two catchable anomalies per major deception — details a careful reader can flag on reread (`$irony-ambiguity-restraint` governs the funded gap). Never resolve ambiguity by cheating what the reader witnessed.
4. **Keep the threat intimate.** The genre's power is that the danger sleeps in the next bed. Escalate through domestic details (the keys, the phone, the shirt that smells wrong) before physical stakes; police and institutions arrive late or fail — that failure is part of the horror.
5. **Design the reveal as re-perception.** The climax re-colours everything the reader trusted: reread value is the genre's signature. Verify the reveal changes earlier scenes' meaning (not just adds facts) and that every reader-facing lie was a planted tell.
6. **Mind the ethical line.** Psychological abuse dynamics must be rendered as abuse — visible coercion, real cost — never as romance. Route relationship mechanics to `$power-imbalance-toxic-dynamics` and log the project's intent in `CANON.md` if deliberately ambiguous.

## Craft principles and decision rules

- **Ambiguity is funded, never free.** Both readings (real threat / unravelling mind) need on-page evidence; one funded reading is vagueness.
- **The domestic detail outranks the body.** A wrong-positioned chair outperforms a corpse for sustained dread; escalate object-level wrongness before violence.
- **Gaslighting has a mechanic, not just a mood.** Show the levers: isolation, repetition, plausible alternative explanations, recruited allies. The victim's rationality is the horror — they doubt because the evidence *was* engineered.
- **The protagonist's competence must flicker, not vanish.** Readers forgive wrong conclusions built from sound reasoning; they resent stupidity deployed for plot.
- **Revelation timing obeys the knowledge ledger.** Who could have learned what, when — no telepathic manipulators.
- **Rereadability is the KPI.** Test: does chapter one mean something different after the final page? If not, the re-perception architecture is weak.

## Gotchas

- **Mood instead of mechanism** -> ominous prose where manipulation should be -> inventory the actual levers used per act; add logistics.
- **Cartoon gaslighter** -> a villain with superhuman foresight and no errors -> give the manipulator costs, near-misses, and one miscalculation that seeds the protagonist's counterattack.
- **Procedural takeover** -> police/therapists resolve everything -> keep institutional help partial, late, or wrong; the siege is personal.
- **Unfunded ambiguity** -> "was it all in her head?" with no evidence for either reading -> fund both or choose; log deliberately_ambiguous in CANON if intended.
- **Cheated reveals** -> the truth contradicts something the reader directly witnessed -> audit reader-witnessed events against the reveal; re-plant or re-frame (dream, drug, misdirection) honestly.
- **Abuse romanticised** -> manipulation framed as devotion -> verify the text renders cost and coercion; route to `$power-imbalance-toxic-dynamics`.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Knowledge-ledger consistent through every manipulation; setups logged for all tells.
- **Manual:** every manipulation has logistics and a ledger entry; both ambiguity readings funded (or ambiguity resolved by design); reveal re-colours at least three earlier scenes; no reader-witnessed events contradicted; domestic escalation precedes physical stakes.

## Related skills

- `$character-pov-reliability`: Owns the unreliable-narration contract this genre weaponises.
- `$knowledge-state-tracking`: Owns the belief ledger every manipulation updates.
- `$power-imbalance-toxic-dynamics`: Owns coercive-relationship craft.
- `$irony-ambiguity-restraint`: Owns funded ambiguity and the reveal's restraint.
- `$mystery-suspense-intrigue`: Owns suspense mechanics shared across genres.
- `$genre-crime-noir`: Owns criminal-underworld variants.
