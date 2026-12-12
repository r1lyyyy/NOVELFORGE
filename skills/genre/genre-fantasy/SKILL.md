---
name: genre-fantasy
description: >
  Directs fantasy: epic and high fantasy, dark fantasy, sword-and-sorcery, grimdark,
  and portal fantasy — secondary worlds, magic with costs, myth-scale stakes grounded
  in human choice. Use when plotting or drafting fantasy novels, auditing world
  integration and magic discipline, or calibrating wonder against grimness. Not for
  designing the magic/creature systems themselves (use fictional-systems-rules),
  matter-of-fact marvels in our world (use genre-magical-realism), or SF speculation
  (use genre-science-fiction).
---

# Fantasy

Owns the literature of the impossible treated as true: worlds where magic, gods, and monsters are facts of nature, and where wonder and consequence share a ledger. Fantasy's craft contract is double: build the secondary world with deep coherence (geography, history, economy, cultures interlocking) and let the impossible obey its own laws with real costs — because wonder without price collapses into wish-fulfilment noise, and darkness without meaning collapses into grime.

## When to use

- Designing fantasy across registers: epic/high (war, destiny, politics at scale), dark/grimdark (costs, compromised heroes), sword-and-sorcery (episodic peril), portal (threshold between worlds) (`creation`, `development`).
- Auditing drafts for magic discipline, world seams, wonder/calculus balance (`analysis`, `audit`).
- Integrating the fantastic into prose with authority (`execution` — with `$world-consistency-integration`).

**When not to use:** Hand off the magic system's rules to `$fictional-systems-rules`, the world's societies/institutions to `$world-society-culture` + `$world-politics-economy`, and matter-of-fact marvels in the real world to `$genre-magical-realism`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/rules/` (magic canon — capabilities, costs, exclusions), `world/geography|history|society|politics/` (the interlocked world), `indexes/characters.json` (lineage, oaths, debts), `indexes/setups.json` (planted wonders/prophecies), `CANON.md`.
- **Write / update:** rules canon; world records' interlocks; setups for prophecies and artifacts; character debts/oaths; prose under approved execution.

## Workflow

1. **Interlock the world before the quest.** Fantasy worlds convince when their parts imply each other: mountains shape trade, trade shapes cities, cities shape gods, gods shape wars. Audit for the floating décor problem (a tavern, a prophecy, a monster — connected to nothing). Deepen interlocks into the world records.
2. **Enforce magic's costs and exclusions.** From `$fictional-systems-rules` canon: what magic cannot do, what it costs (material, bodily, moral, social). Costs generate plot — scarcity, desperation, temptation — and exclusion (who may not use magic) generates societies. Audit every magical act against the ledger.
3. **Choose the register's moral temperature.** Epic (hope at scale, darkness in service of light), dark fantasy (real cost, compromised victory), grimdark (corruption pervasive, cynicism earned), sword-and-sorcery (pulp momentum, personal stakes). Declared temperature keeps tone coherent and audits honest.
4. **Ground myth-scale stakes in persons.** The chosen one, the dark lord, the dying god — these operate through named people with ordinary-scale wants. Every world-shaking turn must pass through a character's choice at believable scale (authority, access, standing).
5. **Treat prophecy and legend as plot machinery.** Prophecies are setups: their wording, their misreadings, their fulfilment-by-interpretation are planted and paid. Log every prophecy in `indexes/setups.json` with its fulfilment plan — self-fulfilling, averted, or literalised.
6. **Let cultures be specific.** Fantasy peoples are not uniformity with adjectives: each culture has its economics, kinship, etiquette, and relationship to magic (`$world-society-culture` owns depth). Avoid the monoculture kingdom and the evil-race trap; difference should be structural, not moralised.
7. **Wonder needs silences.** Not every scene explains the marvel: mystery, awe, and the characters' own familiarity (they don't gawk at their own world's magic) generate the deep wonder. Route delivery craft to `$world-consistency-integration`.

## Craft principles and decision rules

- **Impossibility with integrity.** The world's impossible facts obey their own laws absolutely; one convenient exception breaks the spell of the whole. Exceptions are canon events, logged.
- **Costs are the story.** Magic that costs nothing is scenery; the price (blood, years, memory, gods' attention) makes every casting a decision.
- **Scale through persons.** World-shaking plots pass through named choices at human scale; the epic lens must focus down, repeatedly.
- **Wonder is rationed and specific.** Awe lives in particulars (the light through a specific tower window) and in restraint;generic grandeur ("breathtaking spires") is noise.
- **Darkness means something.** Grim registers earn their bleakness through consequence and theme, not volume of atrocity; if the grimness could be deleted without loss, it is décor.
- **Prophecy is a promise ledger.** Every foretelling is a setup the story must pay — literally, ironically, or by rejection; forgotten prophecies are broken promises.

## Gotchas

- **Floating décor** -> world elements connected to nothing -> interlock audit: each major element implies at least two others; deepen or cut.
- **Free magic** -> acts without cost when convenient -> audit against rules canon; log exceptions as canon events or remove.
- **Tone drift** -> grimdark act two in an epic act one -> declare temperature; check tone at act boundaries.
- **The gawking POV** -> natives astonished by their own world's ordinary magic -> render familiarity; wonder belongs to newcomers or to the reader, not the locals.
- **Monoculture peoples** -> one trait per kingdom/race -> differentiate by structure (economy, kinship, magic's place); route depth to `$world-society-culture`.
- **Prophecy amnesia** -> foretellings forgotten or unfulfilled silently -> track in setups ledger; pay, invert, or formally withdraw each.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Magic canon unviolated; interlocks recorded; prophecy ledger current.
- **Manual:** world elements interlock (no floating décor); magic costs honoured; register temperature consistent; epic turns pass through personal choice; prophecies all paid or withdrawn; cultures structurally specific; wonder delivered through particularity and familiarity.

## Related skills

- `$fictional-systems-rules`: Owns magic/creature system design.
- `$world-consistency-integration`: Owns weaving the fantastic into prose.
- `$world-society-culture` / `$world-politics-economy` / `$world-geography-places` / `$world-history-lore`: Own the interlocked world.
- `$genre-magical-realism`: Owns matter-of-fact marvels in our world.
- `$foreshadowing-payoff-ledger`: Owns prophecy and artifact payoffs.
