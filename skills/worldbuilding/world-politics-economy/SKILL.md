---
name: world-politics-economy
description: >
  Models governments, political factions, legal systems, courts, policing, military
  command, corporations, trade networks, wealth distribution, labor, criminal
  economies, corruption, and civic institutions in world/politics/ and
  world/organisations/ using permanent org-* records. Use when building a state,
  fictional economy, guild, agency, syndicate, or power struggle. Not for magic or
  speculative tech mechanics (use fictional-systems-rules), real-world legal or
  police research (use domain-research-protocol), historical timelines (use
  world-history-lore), or political/war genre pacing (use genre-political-war).
---

# World Politics & Economy

Designs power structures and economic plumbing — states, legal courts, law enforcement, military chains, corporations, trade routes, labor markets, corruption networks, and illicit economies — so institutional incentives generate believable plot pressure. Persists state/economic structures in `world/politics/` and faction records with stable `org-*` IDs in `world/organisations/`.

## When to use

- Designing a government, constitution, parliamentary/factional balance, municipal authority, or imperial administration (`creation`).
- Building legal codes, courts, police jurisdictions, military logistics, taxation, currency, trade monopolies, or labor systems (`creation` / `development`).
- Modeling corporations, unions, cartels, guilds, charities, press outlets, or criminal syndicates as `world/organisations/org-*.md` records (`creation` / `development`).
- Auditing whether a state, army, city, or criminal enterprise actually has plausible funding, supply chains, enforcement reach, and internal factional splits (`analysis` / `audit`).

**When not to use:** Hand off supernatural, magical, or speculative-technology rules and secret-society mechanics to `$fictional-systems-rules`, real-world statutory/police/economic verification to `$domain-research-protocol`, historical origins and past regimes to `$world-history-lore`, cultural etiquette and class taste to `$world-society-culture`, and war/political thriller narrative structure to `$genre-political-war`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STORY-BIBLE.md`, `indexes/locations.json`, `indexes/world-rules.json`, `indexes/characters.json`, and existing files in `world/geography/`, `world/history/`, `world/culture/`, `world/politics/`, and `world/organisations/`.
- **Write / update (only during execution, creation, or modification — never during pure analysis):**
  - Create or update macro governance and economic files in `world/politics/` (e.g., `world/politics/state-and-law.md`, `world/politics/trade-and-currency.md`, `world/politics/illicit-economy.md`).
  - Create or update faction and institutional files in `world/organisations/org-<slug>.md` using permanent kebab-case `org-*` IDs, `canon_status`, mandate, revenue/funding, internal wings, jurisdiction/territory, leadership (`char-*`), and key chokepoints.
  - Sync concise economic/faction anchors into affected `world/geography/loc-*.md` files and `STORY-BIBLE.md`; log canon-altering changes in `revisions/change-log.md` (and `revisions/chg-NNN.md` for retcons).

## Workflow

1. **Trace resources and geography first.** Inspect `world/geography/` and `indexes/locations.json` to see what the polity produces, what vital commodities it must import (food, fuel, timber, steel, medicine, skilled labor), and which ports, roads, or borders act as revenue chokepoints.
2. **Map formal power vs actual leverage.** Define who holds legal authority on paper (monarch, parliament, mayor, board, court) and who holds real operational leverage (tax collectors, customs clerks, garrison commanders, creditors, union stewards, fixers).
3. **Separate law on paper from law on the street.** Specify how statutes are enforced, who pays the police/magistrates, what bribes or political favors buy immunity, how appeals work, and where jurisdictional boundaries stall investigations.
4. **Architect factions as divided coalitions (`org-*`).** For every major organization, agency, corporation, or syndicate, record:
   - Official purpose vs real survival incentive
   - Funding model and supply dependencies
   - At least two internal factions (e.g., reformers vs patronage old guard, street operators vs finance launderers)
   - Recruitment, discipline, and vulnerability points
5. **Connect licit and illicit economies.** Whenever you create a tariff, prohibition, ration, licensing barrier, or steep class gap, trace the black market, smuggling corridor, protection racket, or money-laundering mechanism it spawns.
6. **Check speculative and cultural ripple effects.** If `indexes/world-rules.json` defines magic or advanced tech, verify who taxes, licenses, monopolizes, or fears it (coordinating with `$fictional-systems-rules`).
7. **Persist and synchronize.** Write `world/politics/*.md` and `world/organisations/org-*.md`, cross-link `loc-*` and `char-*` IDs, and mark unapproved designs `proposed` or `tentative_canon`.

## Craft principles and decision rules

- **Follow the money, payroll, and grain:** Every empire, rebel cell, detective squad, or crime family runs on cash flow, food, fuel, and logistics. Ask *who gets paid on Friday, who skims 10%, and who revolts if payroll is late?* before writing a single council scene.
- **No monolithic hive-mind factions:** Even authoritarian regimes, mega-corporations, and rigid militaries suffer turf wars, budget rivalry, ambitious deputies, and sloppy mid-level compliance. Internal friction turns flat "evil Empire / evil Corp" antagonists into living political ecosystems.
- **Jurisdiction and bureaucracy create earned tension:**

| Institutional lever | Generic shortcut | Realistic structural tension |
|---------------------|------------------|------------------------------|
| Law enforcement | Police appear instantly with infinite forensic resources | Overtime caps, county-vs-city turf fights, political donors leaning on the commissioner, lost evidence logs |
| Taxation & trade | "The king raised taxes so people are angry" | Port tariffs enrich coastal smugglers while bankrupting inland millers, splitting the merchant council |
| Military | Standing army marches anywhere at full strength | Conscription drains harvest labor; quartermasters hoard rations; officers owe loyalty to regional patrons |
| Crime syndicate | Shadowy boss controls every street seamlessly | Laundering cash through legitimate real estate exposes the boss to tax auditors and rival subcontractors |

- **Corruption has structure and etiquette:** Bribery is rarely cartoon villains handing over sacks of gold in plain sight. Model routine grease payments, rigged procurement bids, selective permit delays, debt traps, and "consulting retainers" that participants rationalize as normal business.
- **Scale institutional detail to story focus:** A domestic drama needs rent, wages, school funding, and local municipal neglect; a geopolitical thriller needs sovereign debt, treaty enforcement, and intelligence oversight. Build depth where characters collide with power.

## Gotchas

- **Omnipotent surveillance states with zero budget or staff** -> assuming an authoritarian regime sees everything everywhere simultaneously -> define informants, paperwork backlogs, blind spots, and bribery leaks so resistance and survival feel earned.
- **Self-funding cities with invisible food and fuel** -> designing gleaming capitals or desert fortresses with no hinterland, port supply, or sanitation economy -> tie every major `loc-*` to real supply arteries and labor forces.
- **Rubber-stamp legal systems** -> having characters arrested, tried, and imprisoned overnight without bail, counsel, jurisdiction, or patronage pressure -> document actual custody timelines, evidentiary burdens, and who can quietly kill a case file.
- **Criminal economies detached from legitimate money** -> treating gangsters as purely separate from banks, landlords, dock unions, and politicians -> trace at least one laundering channel or mutual-protection arrangement linking underworld and respectability.
- **Renaming or dissolving factions by deleting files** -> deleting `world/organisations/org-*.md` after a coup or bankruptcy -> retain the `org-*` record with updated status (e.g., `dissolved`, `absorbed`, `underground`) so historical references, debts, and former members stay traceable.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/validate-project.py <novel-dir> --strict` — confirm project layout and index integrity.
  - `python3 scripts/reference-check.py <novel-dir>` — verify all `org-*`, `loc-*`, `char-*`, and `rule-*` references resolve.
- **Manual fallback checklist:**
  - Every major institution or faction has a permanent `world/organisations/org-*.md` record with funding, incentives, internal divisions, and chokepoints.
  - Legal rules distinguish statutory text from street-level enforcement reality.
  - Economic resources and trade arteries align with terrain and travel times in `indexes/locations.json`.
  - No established political, legal, or economic canon was silently altered without user approval and a `revisions/change-log.md` note.

## Related skills

- `$world-geography-places`: defines the ports, borders, terrain chokepoints, and resource belts that drive trade and jurisdiction.
- `$world-history-lore`: provides the treaties, wars, revolutions, and institutional relics behind current regimes.
- `$world-society-culture`: supplies the class anxieties, religious legitimacy, and social norms that sustain or challenge power.
- `$fictional-systems-rules`: defines speculative magic or technology constraints that reshape law, warfare, and markets.
- `$world-consistency-integration`: brings institutional friction into scenes cleanly without civics-textbook lectures.
- `$domain-research-protocol`: verifies real-world legal codes, police procedures, military logistics, and economics.
- `$genre-political-war`: shapes political statecraft and military-conflict pacing when those are primary genre contracts.
