---
name: genre-dystopian-post-apocalyptic
description: >
  Directs dystopian and post-apocalyptic fiction: authoritarian and surveillance
  states, engineered societies and their propaganda, collapse and scarcity, survival
  logistics, and rebuilding — where the social system or its absence is the true
  antagonist. Use when plotting stories about oppressive orders, collapsed worlds,
  resource survival, resistance, or what people become when structures fail. Not for
  designing the societal systems themselves (use world-politics-economy), tech-heavy
  SF premises (use genre-science-fiction), or fantasy settings (use genre-fantasy).
---

# Dystopian & Post-Apocalyptic

Owns the two mirrors of social order: the dystopia (order too complete) and the apocalypse (order gone). Both are engines of scarcity and surveillance — of what systems do to persons, and what persons do when systems fall. Craft duties: build the oppressive or collapsed system with internal logic, price survival honestly, keep hope and complicity both real, and let the social condition be the antagonist rather than a single villain's moustache.

## When to use

- Designing dystopias: authoritarian states, engineered social orders, surveillance regimes, propagandas, resistance movements (`creation`, `development`).
- Designing post-apocalyptic narratives: collapse causes, scarcity economies, survival treks, enclaves and warlords, rebuilding politics (`creation`, `development`).
- Auditing drafts where the system is incoherent, survival is cost-free, or the resistance is a plot coupon (`analysis`, `audit`).

**When not to use:** Hand off the system's institutional design to `$world-politics-economy`, speculative-tech causes to `$genre-science-fiction`, and faction/organisation detail to `$world-society-culture`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/politics/` + `world/economy/` (the system's mechanics — rations, rankings, surveillance layers), `world/rules/` (what the order can and cannot do), `indexes/characters.json` (complicity records), `world/history/` (how it got this way — every dystopia has a founding logic), `CANON.md`.
- **Write / update:** system mechanics and their costs; complicity and resistance records per character; event records for enforcement, scarcities, purges; prose under approved execution.

## Workflow

1. **Build the system's founding logic.** Dystopias arise from solutions: fear, scarcity, war, plague. Name the founding trauma and the order it justified; the system's cruelty must be *legible as logic* to its believers (and partially, horribly, to the reader). Post-apocalypses need the collapse's mechanism and timeline instead.
2. **Define what the order takes and what it gives.** Every functioning dystopia trades: safety for freedom, meaning for truth, belonging for doubt. Same for enclaves in wastelands (walls for conformity). The trade's existence is why people comply; a system everyone hates for no benefit is a cardboard tyranny.
3. **Engineer the scarcity economy.** What's scarce (food, truth, sleep, status, antibiotics), how it's rationed, what people trade. Survival must be logistically real: water, calories, medicine, fuel — priced in effort and risk. Free survival is the genre's cardinal sin.
4. **Distribute complicity.** Ordinary people keep dystopias running: informers, quota-keepers, benefit-holders, the tired. Give your cast a realistic spread of complicity — including the protagonist's small accommodations — because purity is unrealistic and interest-free.
5. **Design resistance with real costs and real failures.** Resistance needs logistics (arms, comms, food, trust) and pays in reprisals. Failed cells, betrayal under torture, and pyrrhic victories belong here; the resistance-as-coupon (winning because the plot needs it) is the genre's second cardinal sin.
6. **Propaganda the reader can half-swallow.** The regime's language (newspeak, slogans, rewritten history) should have seductive coherence — the reader should feel the pull, then watch a character pay for believing it. Log official history vs true history in `world/history/`.
7. **Decide the ending's relation to hope.** Dystopian endings: escape, complicity, martyrdom, system-persistence, or ambiguous survival; post-apocalyptic: found community, new tyranny, continuation, rebuilding-with-loss. The ending's philosophy is the book's argument — choose it deliberately and earn it through the cast's fates.

## Craft principles and decision rules

- **The system is the antagonist.** Villains personify it; they must be removable without the system falling (or the fall must be shown as a beginning, not an ending).
- **Compliance has reasons.** Fear, comfort, meaning, family — people inside the order have lives that the order partly serves. Render the pull, not just the boot.
- **Survival is arithmetic.** Calories, water, medicine, ammunition: scarcity must bind plot decisions. If the protagonist never trades anything for survival, the apocalypse is a theme park.
- **Surveillance is social before technological.** Neighbours, children, and shame watch better than cameras; render the internalised watcher (self-censorship) as the regime's deepest reach.
- **Language is a weapon and a clue.** Official euphemism (pacification, processing) marks the regime's real actions; characters who use official language uncritically are complicit on the page.
- **Rebuilding is politics.** Post-collapse order re-forms fast (defence, food, legitimacy); show the new hierarchy's seeds inside the survival camp — the apocalypse does not suspend human nature, it exposes it.

## Gotchas

- **Cardboard tyranny** -> evil for evil's sake, no trade offered -> write the founding logic and the system's benefits; give believers their reasons.
- **Theme-park apocalypse** -> scarcity invoked, never paid -> track resources per act; price every survival decision.
- **Purity protagonist** -> no accommodations, no compromises -> give the protagonist their complicity; it is the genre's mirror, not its stain.
- **Coupon resistance** -> the rebellion wins by plot fiat -> give resistance logistics, failures, and costs; sync complicity reprisals.
- **Villain-removal ending** -> killing the despot dissolves the system -> either the system outlives him or the ending shows the fall's new problems.
- **History without founding** -> the dystopia with no origin -> write the founding trauma and mechanism into `world/history/`; the regime's logic must trace to it.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  System mechanics consistent; complicity records synced; history canon intact.
- **Manual:** founding logic written; the order's trade legible; scarcity priced in decisions; complicity distributed across cast; resistance has logistics and failures; propaganda half-seduces; ending philosophy chosen and earned.

## Related skills

- `$world-politics-economy`: Owns the system's institutional design.
- `$world-history-lore`: Owns the founding trauma and official vs true history.
- `$genre-science-fiction`: Owns speculative causes and tech registers.
- `$narrative-events-consequences`: Owns enforcement and purge consequence webs.
- `$power-imbalance-toxic-dynamics`: Owns the system's interpersonal coercions.
- `$human-emotional-realism`: Owns complicity, fear, and compromise psychology.
