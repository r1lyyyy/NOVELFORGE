---
name: genre-western
description: >
  Directs westerns: frontier and neo-western fiction — land as law's absence,
  honour codes and their costs, violence with consequence, settlement pressure, and
  the revisionist interrogation of the myth. Use when plotting or drafting frontier
  stories, ranch wars, lawman and outlaw narratives, or modern/neo-western
  transpositions, or when auditing myth-versus-revision balance. Not for research on
  real frontier history (use historical-period-accuracy), war registers (use
  genre-political-war), or crime-engine plots without frontier logic (use
  genre-crime-noir).
---

# Western

Owns the frontier and its afterlives: stories where land is vast, law is thin or bought, and every choice is made in full weather. The classic western builds its myth (honour, self-reliance, the taming line); the revisionist western audits it (whose land, whose graves, what the myth buried). Craft duties: make the landscape a moral force, ground violence in consequence, and choose consciously between myth-making and myth-breaking — or stage their argument.

## When to use

- Designing classic westerns: lawman/outlaw arcs, ranch wars, wagon treks, revenge rides, town-building stories (`creation`, `development`).
- Designing neo-westerns and revisionist westerns: modern frontiers (border towns, oil fields, meth counties), myth interrogation, indigenous and settler perspectives (`creation`, `development`).
- Auditing drafts for myth without cost, revision without story, or landscape as wallpaper (`analysis`, `audit`).

**When not to use:** Hand off factual frontier history to `$historical-period-accuracy` + `$domain-research-protocol`, crime-engine mechanics to `$genre-crime-noir`, and combat craft to `$genre-political-war`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/geography/` (the land as character: distances, water, weather, seasons), `world/history/` (settlement, dispossession, the land's real past), `world/politics/` (law's reach, cattle/horse/rail economics), character records (codes, debts), `research/` (period material culture).
- **Write / update:** geography as moral force; economics of the frontier; character codes and their costs; event records for violence; prose under approved execution.

## Workflow

1. **Fix the law's geometry.** Where law exists (the marshal's town, the company's camp), where it thins (the county line, the open range), and who profits from the thinness. Western plots are journeys between law's zones; every scene knows its distance from a courtroom.
2. **Make the land a moral force.** Weather, distance, water, and season are active: they punish haste, expose weakness, isolate the wounded. The land's real mechanics (researched) should shape plot decisions — the ford that floods, the winter that strands.
3. **Define the code and price it.** Honour, hospitality, the word given, the debt unpaid: frontier codes are social technology. Render the code's rules AND its costs (the stand that kills, the debt that binds two generations). Codes without costs are costume.
4. **Ground the economics.** Cattle, water rights, rail barons, land grants, silver: frontier violence is usually property wearing a gun. Name the money behind the conflict; the genre's best plots are land disputes with shooting.
5. **Handle violence with consequence.** The genre's myth-level danger is cheap shooting. Every gunfight has: cause, physics, aftermath (bodies, law, blood feuds, the shooter's sleep). Revenge must pay across years; the dead do not vanish.
6. **Choose the myth stance.** Classic (the myth affirmed — earned, not reflexive), revisionist (the myth examined — who it served, whom it erased), or dialectic (characters arguing the myth within the story). Declare the stance; audit scenes against it.
7. **Render the erased and the overlooked.** Whose land, whose graves, whose labour built the town: indigenous nations, Mexican and Chinese labour, women's work. Revisionist weight comes from these presences being real people in the record of the story — not from guilt gestures.
8. **Land the ending's verdict.** Ride-offs, gallows, homesteads, burnt towns: the western's ending rules on its own question (can order hold? was the code worth it? what does the land remember?). The verdict must be earned by the whole ledger.

## Craft principles and decision rules

- **Distance is drama.** The frontier's spaces (a day's ride, a day too far) create the genre's tension: help is far, law is slower, weather does not negotiate. Render distance as felt time.
- **The code is contract law of the lawless.** Characters keep codes because society depends on them; break a code and the social fabric tears on the page. Track codes like debts.
- **Violence is arithmetic with weather.** Gunfights obey physics, wounds persist, and killing changes the killer; the myth may endure violence, but the story must count it.
- **Landscape is antagonist and judge.** The land's indifference is the genre's deepest mood; let geography make decisions (the river crossing, the water hole) that plot cannot.
- **The money behind the gun.** Frontier conflict is economic at root; name the property and the profit, and the plot's violence gains sense.
- **Revisionism is story, not sermon.** The myth's audit must ride as narrative (whose story gets told, who pays for the myth) — guilt gestures in place of plot are the revisionist western's failure mode.

## Gotchas

- **Costume frontier** -> hats and holsters over modern minds -> period consciousness check (`$historical-period-accuracy`); idioms and values dated to the era.
- **Cheap shooting** -> violence without cause or cost -> every gunfight needs cause, physics, aftermath; revenge pays across the ledger.
- **Wallpaper land** -> scenery without agency -> give terrain plot power (weather, distance, water) in every act.
- **Myth reflex** -> classic beats played without stance -> declare myth/revision/dialectic; audit scenes for the declared stance.
- **The erased erased** -> no indigenous/Mexican/Chinese/women's presence -> build these presences as persons with stakes; consult research and sensitivity sources; route to `$world-history-lore`.
- **Code without price** -> honour as decoration -> make the code cost (kills, binds, ruins); track its debts.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Distances/travel valid; violence aftermath synced; period research linked.
- **Manual:** law's geometry known per scene; land as active force; code priced; economics named; violence consequence-complete; myth stance declared and held; erased presences rendered as persons; ending's verdict earned.

## Related skills

- `$historical-period-accuracy` / `$domain-research-protocol`: Own frontier fact research.
- `$world-geography-places`: Owns the land canon.
- `$world-history-lore`: Owns settlement, dispossession, and the land's real past.
- `$genre-crime-noir`: Owns crime-engine crossovers.
- `$narrative-events-consequences`: Owns violence aftermath webs.
- `$human-emotional-realism`: Owns the shooter's sleep and the survivor's silence.
