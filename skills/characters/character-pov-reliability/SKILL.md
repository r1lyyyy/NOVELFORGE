---
name: character-pov-reliability
description: >
  Designs and audits viewpoint person, tense, psychic distance, and narrator
  reliability: choosing first vs third vs omniscient per story, calibrating narrative
  distance, engineering naive/deceptive/self-deceiving/retrospectively unreliable
  narrators with fair tells, and auditing POV-contract violations like head-hopping
  and impossible knowledge. Use when choosing or changing a novel's POV, when a
  narrator should be unreliable, when narration feels distanced or dishonest, or
  when auditing POV consistency. Not for rotating multi-POV architecture (use
  multi-pov-architecture), interiority sentence craft (use interiority-free-indirect),
  or the who-knows-what ledger itself (use knowledge-state-tracking).
---

# Character POV & Reliability

Owns the narration contract: who tells this story, from how far inside, how honestly, and under what rules the reader was hired. POV is the novel's largest single promise — change it carelessly and every chapter breaks — and reliability is a graduated instrument, not a binary: every narrator filters, some deceive, and the craft is making the filter legible as design. This skill sets, polices, and audits that contract.

## When to use

- When choosing or changing the novel's narrative person, tense, or distance (`creation`, `modification` — changing POV mid-project is a retcon-class decision requiring `$change-impact-analysis`).
- When designing an unreliable narrator: naive, deceptive, self-deceiving, or retrospective — and engineering fair tells (`creation`, `development`).
- When auditing POV consistency: head-hopping, distance drift, impossible knowledge, broken reliability contracts (`audit`).

**When not to use:** Hand off rotation across multiple POVs to `$multi-pov-architecture`, sentence-level interiority craft to `$interiority-free-indirect`, and the character-knowledge ledger to `$knowledge-state-tracking` (this skill sets the contract; that skill tracks the facts).

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`/`STYLE-GUIDE.md` (the declared narration contract), `indexes/characters.json` (POV assignments), `indexes/knowledge.json` (the narrator's knowledge perimeter), `STYLE-GUIDE.md` voice signatures, and the manuscript's opening chapters (where the contract was set).
- **Write / update:** the narration contract block in `STYLE-GUIDE.md` (person, tense, distance default, reliability class and rules); reliability tells in `indexes/setups.json`; POV-contract violations in `revisions/notes-*.md`; prose under approved `modification`.
- **Never:** change person/tense/reliability class across the project without user authorization and impact analysis — the narration contract is canon.

## Workflow

1. **Choose the person and distance as a design decision.** First person trades scope for intimacy and built-in unreliability; close third trades some intimacy for flexibility; omniscient trades intimacy for sweep and requires declared rules. Match to the story's needs: whose interiority drives, how much the narrator should be trusted, how wide the world must show. Record the choice and its reasons in the contract block.
2. **Set the distance default and its movements.** Place the novel on the psychic-distance continuum (reportorial → deep free indirect) per viewpoint; record the default and the sanctioned movements (crisis pulls deeper, aftermath recovers). Distance is audible: drift without reason reads as error (craft in `$interiority-free-indirect`; the contract lives here).
3. **Classify reliability honestly.** Place the narrator on the reliability spectrum and write the class into the contract: *reliable-but-finite* (honest, limited), *naive* (reports more than they understand), *self-deceiving* (believes their own edits), *deceptive* (lies to the reader deliberately), *retrospectively compromised* (memory, guilt, agenda across time). Each class has different duties to the reader — see the duty table below.
4. **Engineer fair tells.** Unreliability is fair when the text plants evidence a careful reader can catch: gaps in attention, loaded diction, claims other scenes contradict, elisions around the wound. Log each tell in `indexes/setups.json` with its revelation (or non-revelation) plan. A deceptive narrator's lies must be *detectable*, not just undetectable-but-true-elsewhere — the reader must be able to lose fairly.
5. **Wire the knowledge perimeter.** The narrator may narrate only what their vantage supplies — perception, inference, testimony. Check every narration fact against `indexes/knowledge.json`; inference must be marked as inference in its confidence. For retrospective narrators, distinguish what they knew then from what they know now — the gap is material.
6. **Audit the contract across the manuscript.** Sweep for: head-hops (second minds inside a limited POV scene), distance drift (sudden essayistic wide shots), impossible knowledge (narrator facts without vantage), reliability ruptures (a self-deceiving narrator suddenly neutral without design), tense slips. Verify each flagged instance in context; fix within contract or flag contract changes for the user.
7. **Maintain the contract at every addition.** New chapter, new flashback, new narrator voice — check against the contract block before drafting; deviations are decisions, recorded, never defaults.

## Craft principles and decision rules

- **The narration contract is set once and policed forever.** Readers hire a narrator in the first pages; every later surprise must be either within the contract or a deliberate, planted breach. Drift is the one unforgivable narration sin — it converts every previous chapter into a lie nobody designed.
- **Reliability is a spectrum with duties.** Reliable-but-finite owes honesty and scope-limits; naive owes the gap between report and meaning; self-deceiving owes tells that reward rereading; deceptive owes fair clues; retrospective owes the then/now distinction. Choosing a class is choosing duties — see the table below.
- **Distance is a dial, not a setting.** The strongest narration moves: wide for context, plunge for wound, recover for aftermath. What it must never do is wander without reason — movement is meaning.
- **First person does not mean confession.** The narrator's self-presentation is characterization: what they choose to tell, in what order, with what emphasis. The reader reads the telling as evidence — which is exactly why first person suits unreliable minds.
- **Omniscient is a style, not a default.** True omniscient (freely entering minds, judging, foreshadowing) needs consistent rules — when it dips into minds, how it ironizes — or it reads as head-hopping with a license. Declare the rules or choose limited.
- **The narrator is a character even when invisible.** A neutral third-person narrator still has a sensibility: what it notices, how it judges, what it withholds. Design that sensibility deliberately; it is the voice the whole novel speaks in (`$narrative-voice-style` owns its register).

### Reliability classes and reader duties

| Class | Narrator's state | Duty to the reader | Typical failure |
|---|---|---|---|
| Reliable-but-finite | Honest, limited vantage | Information honestly gained; no impossible knowledge | Accidental omniscience |
| Naive | Reports more than they understand | The gap must be catchable (adult logic reads through) | Naivety so total no story survives |
| Self-deceiving | Believes their own edits | Tells reward rereading; the edit's shape is visible | Winking authorial commentary |
| Deceptive | Lies to the reader | Fair-play clues; the lie detectable in hindsight | Cheating (undetectable lies) |
| Retrospectively compromised | Memory/guilt/agenda over time | Then/now distinction maintained; the bias dated | Time confusion mistaken for technique |

## Gotchas

- **Head-hop drift** -> second character's thoughts inside a limited-POV scene -> verify against the contract; re-anchor to the scene's owner; if multi-mind access is wanted, that is a contract change requiring declaration (`$multi-pov-architecture` governs omniscient and rotation).
- **Accidental omniscience** -> limited narrator knowing facts off-vantage -> audit narration facts against `indexes/knowledge.json`; convert to inference (marked), testimony (sourced), or cut.
- **The cheating deceptive narrator** -> lies with no planted counter-evidence, revealed as trick -> audit tells in `indexes/setups.json`; every major deception needs at least two catchable tells before its revelation.
- **Distance drift** -> deep free indirect sliding into essayistic summary without trigger -> set the default and movements in the contract; re-derive drift points from content or restore the register.
- **Tense slips in retrospective narration** -> then/now tenses blurring so the reader loses the frame -> pin the frame tense in the contract; mark each movement into past-scene memory deliberately.
- **Reliability rupture** -> a self-deceiving narrator suddenly narrates neutrally at the plot's convenience -> breaches of the reliability class must be designed (the mask slipping *is* the beat); check any unexplained neutrality and either design it or restore the class.
- **POV change without ceremony** -> person/tense changed mid-project "to see how it reads" -> retcon-class decision: route through `$change-impact-analysis`, get authorization, or prototype in a scratch file outside the manuscript.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Zero knowledge-perimeter violations for narrators; tense/POV labels consistent with the contract block.
- **Manual fallback checklist:**
  - Narration contract recorded: person, tense, distance default + movements, reliability class + duties.
  - Reliability tells logged with revelation plans; deceptive lies detectable in hindsight.
  - Narrator knowledge audited against the ledger; inference marked as inference.
  - Head-hop and distance-drift sweep complete; deviations designed or fixed.
  - Any contract change authorized, impact-analysed, and recorded.
  - New material checked against the contract before drafting.

## Resources

- Read [references/pov-contract-design.md](references/pov-contract-design.md) when choosing person/tense/distance for a new project, designing a specific unreliability class, or auditing an existing manuscript against its narration contract.

## Related skills

- `$multi-pov-architecture`: Owns rotation and omniscient-declaration across narrators.
- `$interiority-free-indirect`: Owns the distance-craft techniques this contract governs.
- `$knowledge-state-tracking`: Owns the knowledge ledger the narrator's perimeter obeys.
- `$narrative-voice-style`: Owns the narrator's register and style contract.
- `$character-secrets-knowledge`: Owns the secrets that unreliable narration often guards.
- `$change-impact-analysis`: Owns the impact trace for contract changes mid-project.
