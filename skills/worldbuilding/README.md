# Worldbuilding Skills (`skills/worldbuilding/`)

Six specialist skills for designing cohesive, lived-in settings — from contemporary neighborhoods and historical towns to secondary worlds and speculative civilizations — while synchronizing world canon into persistent Markdown records (`world/`) and machine-validated JSON indexes (`indexes/locations.json`, `indexes/world-rules.json`).

## Skills in this category

| Skill | Primary focus | Persistent project memory |
|-------|---------------|---------------------------|
| `world-geography-places` | Continents, nations, cities, neighborhoods, buildings, climate, terrain, transit matrices, and non-destructive renames/destruction | `world/geography/loc-*.md`, `indexes/locations.json` |
| `world-history-lore` | Historical timelines, wars, revolutions, regime shifts, myths, and contested collective memories exerting live present-day pressure | `world/history/*.md`, `timelines/` |
| `world-society-culture` | Languages, naming, dialects, religions as practiced, customs, etiquette, social class, kinship, food, fashion, art, and daily life | `world/culture/*.md` |
| `world-politics-economy` | Governments, legal codes, courts, policing, militaries, corporations, trade, labor, factions, corruption, and shadow economies | `world/politics/*.md`, `world/organisations/org-*.md` |
| `fictional-systems-rules` | Magic systems, sci-fi tech, supernatural laws, species, creatures, secret societies, costs, limits, societal ripples, and rule invariants (`references/system-constraints-checklist.md`) | `world/rules/rule-*.md`, `indexes/world-rules.json`, `world/organisations/org-*.md` |
| `world-consistency-integration` | Weaving worldbuilding organically into prose without infodumps, auditing mid-draft inventions for cross-domain ripples, and harvesting new canon | `world/*`, `indexes/locations.json`, `indexes/world-rules.json`, `manuscript/chapters/` |

## Typical composition patterns

- **Create a fictional city from scratch:** `world-geography-places` + `world-history-lore` + `world-society-culture` + `world-politics-economy` -> `world-consistency-integration` when drafting.
- **Design a magic or sci-fi system with societal fallout:** `fictional-systems-rules` -> `world-politics-economy` & `world-society-culture` -> `continuity-auditing`.
- **De-infodump a lore-heavy opening chapter:** `world-consistency-integration` + `reader-experience-diagnostics` + `prose-craft-composition`.
- **Modify established geography or rules mid-novel:** `change-impact-analysis` + `canon-management` + the relevant worldbuilding domain owner.
