---
name: genre-espionage
description: >
  Directs espionage fiction: intelligence tradecraft, recruitment and handling of
  assets, moles and double agents, dead drops and surveillance, inter-agency
  friction, geopolitical stakes, and the moral arithmetic of lies told for states.
  Use when plotting or drafting spy thrillers, mole hunts, cold-war or contemporary
  intelligence stories, or defector narratives. Not for police investigation
  procedure (use genre-mystery-detective), criminal underworld economies (use
  genre-crime-noir), or battlefield combat fiction (use genre-political-war).
---

# Espionage

Owns the spy novel's double life: surface identities and true assignments, tradecraft as craft (surveillance routes, cover legends, asset handling), and institutions that spend people. Its signature tension is epistemic — who actually serves whom — and its signature cost is the soul: lies as profession. Craft duties: make tradecraft workable and fragile, keep the geopolitical stakes human-sized, and stage loyalty's arithmetic without poster-board patriotism or nihilism.

## When to use

- Designing spy thrillers: mole hunts, asset recruitment, defection, exchange stories, deep cover (`creation`, `development`).
- Engineering tradecraft sequences: surveillance, dead drops, brush passes, debriefs, polygraphs (`execution`).
- Auditing drafts where tradecraft is decorative, agencies are omniscient, or geopolitics is wallpaper (`analysis`, `audit`).

**When not to use:** Hand off police investigation to `$genre-mystery-detective`, organised crime economics to `$genre-crime-noir`, combat-front war fiction to `$genre-political-war`, and psychological manipulation within intimate relationships to `$genre-psychological-thriller`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/politics/` + `world/organisations/` (agency structures, factions, liaison), `indexes/knowledge.json` (the genre's battlefield: who knows whose allegiance), `indexes/characters.json` (legends vs true selves), `indexes/setups.json` (planted tradecraft), `research/` (verified tradecraft and period geopolitics via `$domain-research-protocol`).
- **Write / update:** knowledge-ledger entries for every allegiance fact (compartmentalisation!); character records distinguishing cover legend from true identity; event records for operations; prose under approved execution.

## Workflow

1. **Define the intelligence architecture.** Which services (and their real-world-flavoured analogues), their remits, rivalries, and oversight (or lack). Compartmentalisation is the genre's physics: most players know their piece, not the puzzle. Map who knows what at every stage.
2. **Design the operation with tradecraft reality.** Every operation needs: objective, cover for action, comms plan (dead drops, one-time pads, cut-outs), escape/burn plans, and failure modes. Make tradecraft specific and fragile — a missed signal, a tailed car, an informant's slip. Research actual mechanics; tag confidence.
3. **Engineer the mole arithmetic (if mole-hunt).** A mole hunt is a closed-set deduction: list suspects, their access, their opportunities; plant clues fairly; make suspicion corrode the service's trust fabric. The unmasking must satisfy the access/opportunity logic (`$mystery-suspense-intrigue` owns fair-play mechanics).
4. **Give every player a true self under the legend.** Cover identities are characters too: what the deep-cover officer *feels* about the family they've deceived, the defector's homesickness, the handler's affection-as-instrument. The genre's emotional core is identity under long performance.
5. **Keep geopolitics human-scale.** Wars, treaties, and faction struggles land through the people spending and spent: the asset who trusts, the officer who orders, the bureaucrat who trades a life for a liaison agreement. Name the geopolitical stake, then price it in persons.
6. **Stage the moral arithmetic.** Espionage fiction's deepest question: what may be done, to whom, for whom? Render choices with their full ledgers (the asset burned, the truth suppressed) and let outcomes stay ambivalent — victories in this genre are usually expensive and incomplete.
7. **Audit the epistemic ledger ruthlessly.** No one may know an allegiance they weren't shown; double-agent reveals must satisfy access/opportunity; readers get fair-play knowledge (dramatic irony planted deliberately). Sync `indexes/knowledge.json` at every operation beat.

## Craft principles and decision rules

- **Tradecraft is texture with rules.** Specific, researched, fragile — and never a substitute for character. A brilliant dead drop scene reveals who the person is under the tradecraft.
- **Compartmentalisation drives plot.** Information silos create the genre's collisions: services acting on partial truths, operations contradicting operations. Use the silos; don't let characters conveniently know everything.
- **The mole hunt is a locked-room puzzle with feelings.** Suspects need access and opportunity; clues need planting; the service's paranoia should cost innocents.
- **Loyalty is plural.** Officers serve services, ideas, lovers, themselves — often in that conflict. The genre's best decisions are triage between loyalties, and the text refuses to pretend the answer is easy.
- **Burn costs are real.** When an asset or identity is burned, account everything: the person's fate, the network's collapse, the officer's culpability. Burning must never be a plot convenience.
- **Era discipline.** Cold-war tradecraft differs from the surveillance present (bulk data changes everything); verify period mechanics with `$historical-period-accuracy` and let the era's tools shape the plot's shape.

## Gotchas

- **Omniscient agencies** -> services knowing everything instantly -> enforce compartmentalisation; intelligence is fragments, interpretation, and error.
- **Decorative tradecraft** -> tradecraft terms without mechanics -> spec each operation (objective, comms, escape, failure modes) before drafting; log setups.
- **Leak-proof mole logic** -> the mole's access never explained -> verify access/opportunity against the suspect map; plant the clues fairly.
- **Geopolitical wallpaper** -> nations as backdrop without stakes -> name the stake, price it in persons; tie operations to consequences in `world/politics/`.
- **Undamaged spies** -> decades of lies with no psychological bill -> show identity erosion, relationship costs, and the self under the legend; route psychology to `$human-emotional-realism`.
- **Era bleeding** -> satellite tracking in 1978 or paper-only files in 2015 -> verify period tools; adjust plot mechanics to the era's real capabilities.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Allegiance ledger consistent; cover legends tracked; no knowledge-perimeter violations.
- **Manual:** every operation specified (objective/comms/escape/failure); compartmentalisation enforced; mole logic satisfies access/opportunity; burn costs accounted; era tools verified; geopolitics priced in persons.

## Related skills

- `$knowledge-state-tracking`: Owns the allegiance ledger and compartmentalisation discipline.
- `$mystery-suspense-intrigue`: Owns fair-play mechanics for mole hunts.
- `$genre-crime-noir`: Owns criminal-economy crossover stories.
- `$genre-political-war`: Owns open-war and statecraft contexts.
- `$historical-period-accuracy`: Owns era tradecraft verification.
- `$power-imbalance-toxic-dynamics`: Owns handler-asset coercive dynamics.
