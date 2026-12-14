---
name: genre-urban-contemporary-fantasy
description: >
  Directs urban fantasy, hidden-world contemporary fantasy, paranormal noir, and modern
  mythic/folkloric fantasy: masquerade and secrecy logistics, magic colliding with modern
  bureaucracy and surveillance, real-city geography, faction turf politics, and grounded
  protagonists navigating mundane bills alongside supernatural danger. Use when magic or
  mythic beings operate inside a contemporary or modern urban world. Not for secondary-
  world epic fantasy (use genre-fantasy), unexplained domestic marvels (use
  genre-magical-realism), or dread-driven haunted horror (use genre-horror-gothic).
---

# Genre — Urban & Contemporary Fantasy

Governs stories where structured magic, supernatural factions, or ancient myths intersect with modern cities, smartphones, municipal infrastructure, and everyday contemporary life.

## When to use

- When writing urban fantasy, hidden-world contemporary fantasy, paranormal detective/noir, or modern mythic/folkloric fiction.
- When calibrating how magic interacts with CCTV, banking, policing, transit, and modern skepticism.

**When not to use:** Route secondary-world fantasy to `$genre-fantasy`, matter-of-fact unexplained marvels to `$genre-magical-realism`, and fear-driven supernatural dread to `$genre-horror-gothic`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `indexes/world-rules.json`, `indexes/locations.json`, and `world/organisations/`.
- **Write / update:** Log secrecy/masquerade rules in `indexes/world-rules.json` and city factions/territories in `world/organisations/` and `world/geography/`.

## Workflow

1. **Solve the modernity collision.** Decide explicitly how magic interacts with smartphones, forensics, traffic cameras, and social media — and enforce that rule consistently.
2. **Anchor in a real, lived city.** Use specific neighborhoods, transit lines, rent pressures, and local weather so the city feels inhabited rather than a generic skyline backdrop.
3. **Map faction turf & treaties.** Supernatural courts, covens, syndicates, or agencies need competing economic/territorial incentives and enforceable truces.
4. **Balance mundane and arcane pressure.** Let everyday obligations (jobs, leases, family, police curiosity) collide with supernatural crises to raise comedic or dramatic stakes.

## Craft principles and decision rules

- **Rules before spectacle:** Urban fantasy feels believable when magic has clear costs, blind spots, and bureaucratic workarounds.
- **Fresh folklore over stock checklists:** Reimagine mythic traditions through local history and modern adaptation rather than copying generic vampire-werewolf-fae hierarchies.
- **Voice carries the subgenre:** Sharp, grounded, observational POV voice bridges the gap between mundane streets and mythic weirdness.

## Gotchas

- **Hand-waving modern surveillance** -> readers notice when a public magical firefight leaves zero viral videos -> establish a concrete masquerade mechanism or write an open-magic world.
- **Ignoring mundane consequences** -> a protagonist who wrecks three cars and skips work for two weeks with no fallout breaks realism -> let mundane bills and police reports bite back.
- **Overpowered protagonist creep** -> escalating power every chapter erodes suspense -> preserve strict costs in `indexes/world-rules.json`.

## Verification

- Automated: `python3 scripts/continuity-audit.py <project-dir>` (checks world rules and locations).
- Manual: Confirm modern technology/surveillance interactions follow established canon and city geography stays consistent.

## Related skills

- `$genre-fantasy`: Secondary-world and epic fantasy craft.
- `$genre-crime-noir`: Hardboiled investigative pacing for paranormal noir.
- `$fictional-systems-rules`: Formalizing magic costs and masquerade invariants.
