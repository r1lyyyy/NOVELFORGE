---
name: genre-political-war
description: >
  Directs political fiction and war fiction: statecraft, diplomacy, factional power,
  propaganda, and institutional chess on the political side; combat realism, command
  friction, moral injury, and the home front on the war side. Use when plotting
  novels about power and its exercise — cabinets, campaigns, revolutions, armies —
  or auditing for procedural truth and moral seriousness. Not for espionage tradecraft
  (use genre-espionage), dystopian systems as subject (use
  genre-dystopian-post-apocalyptic), or researching military/legal facts (use
  domain-research-protocol).
---

# Political & War Fiction

Owns power as a subject: how it is seized, exercised, resisted, and spent — in ministries and legislatures on one side, in armies and their aftermaths on the other. Political fiction's engine is interest (who wants what, through whom, at whose expense); war fiction's engine is the gap between strategic abstractions and the bodies that pay. Both demand procedural truth (institutions behave like themselves) and moral seriousness (costs are counted, never decor).

## When to use

- Designing political fiction: rise-to-power arcs, coalition crises, diplomatic negotiations, revolutions, reform struggles (`creation`, `development`).
- Designing war fiction: campaigns and their soldiers, command decisions, occupation, home front, aftermath (`creation`, `development`).
- Auditing drafts where politics is scenery, war is spectacle without cost, or institutions behave unrecognisably (`analysis`, `audit`).

**When not to use:** Hand off intelligence tradecraft to `$genre-espionage`, oppressive-state design to `$genre-dystopian-post-apocalyptic`, factual verification to `$domain-research-protocol` + `$historical-period-accuracy`, and consequence webs to `$narrative-events-consequences`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/politics/` (actors, factions, rules of the game) + `world/organisations/` (institutions' interests), `world/history/` (the conflicts' origins), `research/` (verified political/military facts), `indexes/characters.json` (each actor's interest map), `indexes/knowledge.json` (who knows what — politics is epistemic).
- **Write / update:** interest maps per actor; event records for votes, battles, purges; knowledge ledger for leaks and briefings; prose under approved execution.

## Workflow

1. **Map the interest field.** Name every significant actor's interest (survival, power, ideology, constituency, legacy) and their leverage. Political scenes are transactions between interests; without the map, dialogue is noise. Update after every deal and defeat.
2. **Honour institutional behaviour.** Parliaments, parties, courts, armies, ministries have procedures, cultures, and self-interest. Verify mechanics via research; institutions in these genres fail realistically (committee, cowardice, turf) not conveniently.
3. **Politics is epistemic.** Power flows through information control: leaks, briefings, polls, selective disclosure. Run the knowledge ledger strictly — no actor acts on facts they cannot have; the reader may know more (dramatic irony is the genre's engine).
4. **Price power's transactions.** Every alliance, betrayal, and vote costs something visible: a promise, a person, a principle. Deliver coalition arithmetic honestly; the reader should be able to count the votes.
5. **Keep war's ledger human.** Strategy lands through soldiers: the corporal's map differs from the general's. Render command friction (fog, logistics, empire-building), combat with sensory specificity and confusion (`$domain-research-protocol` verifies tactics), and aftermath — injury, grief, moral injury — as continuous, not episodic.
6. **Stage moral injury honestly.** The genre's deepest subject: what doing your duty does to you. Orders followed, compromises made, the self after the act — render without verdicts (`$human-emotional-realism` owns psychology); patriotism and cynicism both earn scrutiny.
7. **Manage propaganda and narrative wars.** All factions spin: communiqués, funerals, staged footage, official histories. Show the machine (and its audience's hunger); let the reader catch the seam between event and report.
8. **End inside the argument.** Political and war novels end with outcomes that are also judgments — won, lost, ambiguous, betrayed — and the text lets the outcome's cost stand without editorial balm. The final state must answer the story's question about power: what it bought, what it cost, who signed.

## Craft principles and decision rules

- **Interest is character.** In these genres, "who benefits?" is psychology. Actors betray from interest, not from evil; render the ledger, and the drama writes itself.
- **Institutions are characters too.** They have cultures, memories, and self-preservation; verify their procedures, then let them be themselves — including their stupidities.
- **Politics is epistemic combat.** Leaks and briefings outrank speeches; the knowledge ledger is the battlefield map.
- **Count the votes / count the guns.** Coalition arithmetic and order-of-battle must be trackable; victories must be constructible from the established assets.
- **War's abstractions die in persons.** Every strategy beat must land in a body, a family, a village; the map-room scene owes a debt to the trench scene.
- **Aftermath is not an epilogue.** Moral injury, veteran bureaucracy, the returning soldier, the displaced: aftermath is continuous material, not a closing chapter's furniture.
- **No editorial balm.** The text may judge through consequence; it does not lecture. Endings count costs in the world, not in editorial commentary.

## Gotchas

- **Interest-free politics** -> actors act from plot need, not interest -> write the interest map; every major act traces to an interest.
- **Convenient institutions** -> parliaments/armies behaving unlike themselves -> verify procedure via research; route institutional failures through realism (turf, delay, cowardice).
- **Omniscient politicians** -> actors knowing rivals' private moves -> enforce the knowledge ledger; leaks must have sources.
- **Spectacle war** -> battle as fireworks -> ground each engagement in specific units, confusion, and cost; verify tactics via research.
- **Costless victory** -> power won without ledger -> price every transaction; show what was traded.
- **Editorial verdicts** -> narration pronouncing on politics/war -> judge through consequence and fates; cut editorial commentary.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Interest maps synced; knowledge ledger clean; institutional timeline valid.
- **Manual:** every act traces to interest; institutions behave verifiably; epistemics enforced; votes/orders countable; war costs land in persons; aftermath continuous; no editorial balm.

## Related skills

- `$genre-espionage`: Owns intelligence-side operations.
- `$world-politics-economy`: Owns institutional design.
- `$knowledge-state-tracking`: Owns the epistemic battlefield.
- `$narrative-events-consequences`: Owns political/military consequence webs.
- `$human-emotional-realism`: Owns moral injury psychology.
- `$genre-dystopian-post-apocalyptic`: Owns the oppressive-state register.
