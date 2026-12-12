---
name: world-geography-places
description: >
  Designs continents, nations, cities, neighborhoods, streets, buildings, natural
  environments, climates, terrain, and transit networks with lived spatial realism,
  creating synchronized world/geography/loc-*.md records and indexes/locations.json
  entries with travel-time matrices and preserved former names. Use when building a
  fictional city or setting, mapping travel times, designing climate or terrain
  constraints, or renaming/destroying an established place. Not for historical lore
  (use world-history-lore), governments and economies (use world-politics-economy),
  sensory scene drafting (use description-atmosphere-tone), or chapter chronology
  auditing (use timeline-chronology).
---

# World Geography & Places

Designs physical spaces at any scale — from an archipelago or border region down to a tenement stairwell — so terrain, weather, architecture, and transit exert believable friction on characters and plot. Maintains permanent `loc-*` records in `world/geography/` and synchronized travel-time matrices in `indexes/locations.json`, preserving place history across renames and physical destruction.

## When to use

- Creating a new continent, region, city, town, neighborhood, street, building, wilderness zone, or transit hub (`creation`).
- Deepening an existing location with districts, weather patterns, seasonal hazards, architectural details, or spatial bottlenecks (`development`).
- Mapping realistic travel durations across transport modes and terrain so scenes and timelines stay physically feasible (`development` / `audit`).
- Recording a location rename, rebuilding, storm damage, or destruction without breaking historical references (`modification` / `retcon`).

**When not to use:** Hand off historical eras and myths to `$world-history-lore`, cultural customs and social life to `$world-society-culture`, state power and trade economies to `$world-politics-economy`, prose-level sensory drafting to `$description-atmosphere-tone`, and manuscript elapsed-time auditing to `$timeline-chronology`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STORY-BIBLE.md`, `indexes/locations.json`, and any parent or neighboring `world/geography/loc-*.md` records. Also inspect `world/history/` and `world/politics/` when borders, naming, or infrastructure depend on past conflicts or state investment.
- **Write / update (only during execution, creation, or modification — never during pure analysis):**
  - Create or update `world/geography/loc-<slug>.md` (immutable `loc-*` ID, `former_names`, `type`, `parent_location`, `canon_status`, `status`, geography/climate, landmarks, transit table, narrative events).
  - Sync `indexes/locations.json` (`id`, `name`, `former_names`, `type`, `parent_location`, `region`, `climate`, `status`, `canon_status`, `file`, `travel_times_hours`, `notes`).
  - Update `STORY-BIBLE.md` for major settings and append an entry to `revisions/change-log.md` whenever an established location changes name, status, or travel geometry (with `revisions/chg-NNN.md` for retcons).

## Workflow

1. **Match geographic granularity to story need.** Determine which scales the novel actually visits: macro (climate belts, borders, supply corridors), meso (districts, transit lines, class boundaries), or micro (sightlines, exits, acoustics, lighting). Do not invent 12 continents for a single-neighborhood thriller.
2. **Inspect existing spatial canon.** Read `indexes/locations.json` and parent `loc-*.md` files to verify regional climate, elevation, naming conventions, and already-established travel times so new places fit cleanly into the parent-child tree (`parent_location`).
3. **Anchor physical causality.** Establish *why* the settlement or structure sits where it does (fresh water, harbor depth, mountain pass, rail junction, defensible ridge, flood risk) and derive layout, building materials, drainage, and microclimate from those constraints.
4. **Build lived spatial friction and transit matrices.** Define routes, choke points, seasonal disruptions (winter ice, mud season, monsoon flooding, commuter bottlenecks), and mode-specific `travel_times_hours` — noting directional asymmetries (upstream vs downstream, uphill vs downhill, night vs rush hour).
5. **Persist records cleanly.** Write `world/geography/loc-<slug>.md`, assign an immutable `loc-*` ID, sync `indexes/locations.json`, and mark unapproved inventions `tentative_canon` or `proposed` according to the active creative mode.
6. **Handle renames and destruction non-destructively.** If a place is renamed (regime change, gentrification, colloquial shift), keep the original `loc-*` ID and append the previous name to `former_names`. If a building or district is damaged or destroyed, update `status` (e.g., `damaged`, `destroyed`, `abandoned`, `rebuilt`) and log the causing `evt-*` rather than deleting the record.
7. **Trace ripples and verify.** If changing an established place's distance, layout, or survival, check already-written chapters and `indexes/timeline.json` for broken travel durations or characters visiting ruined sites.

## Craft principles and decision rules

- **Geography drives plot friction, not just backdrop:** A narrow bridge with one tollhouse, an unlit alley with a locked fire exit, or a windward tannery district creates organic obstacles, surveillance zones, and escape dilemmas without contriving villain omnipotence.
- **Climate is behavioral, not decorative:** Weather dictates rooflines, clothing weight, work hours, food preservation, road passability, and interior smells (coal smoke, cedar damp, salt corrosion, dry dust). Always tie seasonal conditions to the story calendar in `indexes/timeline.json`.
- **Every city has internal seams:** Divide urban spaces along realistic gradients — elevation, wind direction (upwind wealth vs downwind industry), floodplains, transit access, and zoning scars — rather than neat fantasy "thieves' quarter / mages' quarter" theme-park wedges.
- **Distance means nothing without infrastructure and friction:** Record travel in hours by specific mode (`foot`, `horse`, `ferry`, `rail`, `car`, `airship`), explicitly separating clear-weather best times from bad-weather or checkpoint-delayed times:

| Scale | What must be defined | What can stay provisional until needed |
|-------|----------------------|----------------------------------------|
| Macro (continent / nation / region) | Climate bands, major barriers, trade corridors, seasonal closures | Minor towns outside the plot path |
| Meso (city / town / district) | Water/elevation geometry, transit arteries, class boundaries, key landmarks | Unvisited residential blocks |
| Micro (street / building / room) | Sightlines, entry/exit points, acoustics, light sources, physical wear | Decorative inventory unrelated to scene action |

- **Respect genre and realism level:** Contemporary realism requires alignment with real-world geography (pair with `$domain-research-protocol` or `$historical-period-accuracy`); secondary-world or speculative geography still requires internal physical consistency unless an explicit `rule-*` explains an anomaly.

## Gotchas

- **Rubber-band travel times** -> inventing a "three-day ride" in Chapter 2 and crossing the same stretch in an afternoon in Chapter 9 because pacing felt urgent -> record `travel_times_hours` in `indexes/locations.json` on first mention and check `timeline.json` before drafting transit scenes.
- **Single-biome cities and nations** -> treating an entire country as uniform desert, snow, or rain-soaked neon -> vary microclimates by elevation, coast vs inland, season, and time of day.
- **Theme-park districting** -> labeling neighborhoods exclusively by one occupation or plot function ("the Dock District", "the Crime District") -> give districts mixed uses, commuting overlap, and historic remnants of older uses.
- **Erasing old place names on rename** -> overwriting `name` and discarding the previous name -> always preserve old names in `former_names` so older characters, maps, and earlier chapters remain coherent.
- **Deleting a destroyed building's record** -> removing `loc-*.md` after a fire or bombing -> keep the file and index entry with updated `status: destroyed` and link the causing `evt-*` so ruins, memories, and earlier chapters stay resolvable.
- **Sensory monotony** -> describing every place purely visually -> pair visual layout with characteristic acoustics, air movement, surface wear, and ambient smell in the location record (without drafting full scene prose inside the reference file).

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/validate-project.py <novel-dir> --strict` — confirm `indexes/locations.json` matches schema, all `loc-*` IDs are valid kebab-case, and every `file` path resolves.
  - `python3 scripts/timeline-check.py <novel-dir>` — verify chapter transitions against `travel_times_hours`.
  - `python3 scripts/reference-check.py <novel-dir>` — confirm `parent_location` and `evt-*` references resolve cleanly.
- **Manual fallback checklist:**
  - Every new or edited place has a matching `world/geography/loc-*.md` file and `indexes/locations.json` entry with identical ID, `name`, `canon_status`, and `status`.
  - Renamed places keep their original `loc-*` ID and list prior names in `former_names`.
  - Travel times between connected locations account for mode, terrain, and direction, and match any elapsed hours already written in `manuscript/chapters/`.
  - No established location was silently relocated, renamed, or destroyed without explicit authorization and a `revisions/change-log.md` entry.

## Related skills

- `$world-history-lore`: supplies the founding events, wars, and scars that shaped a place's physical layout and monuments.
- `$world-society-culture`: populates places with local communities, customs, dialects, food, and daily life.
- `$world-politics-economy`: models municipal governance, borders, policing, trade routes, and illicit networks operating through these spaces.
- `$world-consistency-integration`: weaves geographic details into prose without infodumps and audits spatial ripples.
- `$description-atmosphere-tone`: turns factual location records into vivid, POV-filtered scene atmosphere during drafting.
- `$timeline-chronology`: audits elapsed time, seasonal alignment, and travel feasibility across chapters.
- `$change-impact-analysis`: traces downstream breakage before altering or retconning established geography.
