---
name: description-atmosphere-tone
description: >
  Crafts selective, concrete sensory description, setting atmosphere, mood,
  tonal calibration, grounded scene transitions, and emotional restraint without
  purple prose, travelogue bloat, or cinematic cliché. Use when rendering places,
  weather, objects, and physical environments through a character's state of
  mind, fixing white-room syndrome, tightening overwritten scenery, or smoothing
  scene-to-scene transitions. Not for inventing world geography or canonical
  locations (use world-geography-places), integrating worldbuilding lore without
  infodumps (use world-consistency-integration), figurative symbolism systems
  (use imagery-metaphor-symbolism), or overall sentence rhythm (use
  prose-craft-composition).
---

# Description, Atmosphere & Tone

Renders physical environments, sensory detail, mood, tonal shifts, and scene transitions through sharp, selective perception—anchoring scenes in a tangible world without stalling momentum under purple prose or stock atmospheric clichés.

## When to use

- Use when a scene feels like floating dialogue in a blank white room and needs lived-in spatial, physical, and sensory grounding.
- Use when descriptive passages read like overwritten travel brochures, cinematic camera directions, or predictable weather-equals-mood melodrama.
- Use when calibrating emotional tone (dread, comic dryness, tenderness, grief, mundane fatigue) or transitioning cleanly across shifts in time, place, or mood.

**When not to use:** Hand off creating canonical locations, maps, climate, and geography records to `$world-geography-places`, weaving lore and social systems cleanly into scenes to `$world-consistency-integration`, fresh metaphor and recurring motif design to `$imagery-metaphor-symbolism`, ironized or understated structural omission to `$irony-ambiguity-restraint`, and general sentence-construction mechanics to `$prose-craft-composition`.

## Inputs and project memory

- **Read first (when a project exists):** `STYLE-GUIDE.md` (tonal register, descriptive restraint, banned atmospheric clichés), `indexes/locations.json` and active `locations/loc-*.md` files (canonical layout, lighting, smell, wear, season, architecture), `indexes/timeline.json` (time of day, weather, season, elapsed time since prior scene), and active `characters/*/char-*.md` (what this POV character notices, ignores, or physically feels right now).
- **Write / update:**
  - Draft or revise descriptive passages and transitions in `manuscript/chapters/` or `manuscript/scenes/`.
  - If a scene establishes durable physical facts about a recurring place (e.g., a broken stair tread, north-facing light, a noisy boiler), record them in `locations/loc-*.md` and `indexes/locations.json` so later chapters stay consistent.

## Workflow

1. **Establish the spatial anchor in 1–3 concrete strokes.** Orient the reader early in the scene: where bodies are, what separates them, what light/temperature/sound dominates, and what physical friction exists (tight booth, wet pavement, fluorescent hum, heavy coat). Avoid exhaustive room inventories.
2. **Filter every detail through POV attention and emotional stake.** Ask *who* is looking and *what they want or dread right now*. A grieving widow, a building inspector, and a pickpocket notice three completely different details in the same train station.
3. **Select telling specifics over five-sense checklists.** Do not mechanically tick sight, sound, smell, taste, and touch in every paragraph. Choose 1–2 concrete sensory details—often tactile, acoustic, olfactory, or kinetic rather than purely visual—that carry double duty (place + class, place + history, or place + mood).
4. **Build atmosphere through friction, omission, and rhythm rather than moody adjectives.** Dread comes from a latch that doesn't catch or a corridor smelling faintly of bleach and boiled cabbage—not from calling the hallway `eerie`, `ominous`, or `oppressive`. Let mood rise out of concrete facts and pacing.
5. **Calibrate tone and resist melodramatic weather.** Decide whether environment should reinforce the scene's mood or *counterpoint* it (a devastating phone call in bright grocery-store fluorescent light under upbeat radio pop often cuts deeper than rain at midnight).
6. **Craft purposeful scene transitions.** Choose the cleanest bridge for the pacing goal: hard cut (blank line/scene break with immediate time-place re-orientation in the first two sentences), sensory/image echo, tonal contrast, or compressed summary bridge. Never burn 150 words watching characters pack bags, lock doors, and drive across town unless something turns en route.
7. **Audit for continuity and restraint.** Cross-check season, lighting, weather, and physical layout against `indexes/timeline.json` and `locations/loc-*.md`; trim redundant adjectives and atmospheric cliché phrases.

## Craft principles and decision rules

- **The Rule of Two Concrete Anchors:** Most scenes need far less scenery than writers fear. Two sharp, unexpected physical specifics (`a radiator knocking out of time`, `salt crust drying white along his boot seams`) make the reader's imagination build the entire room; twelve generic details blur into grey noise.
- **Let description move with action.** Embed sensory detail inside gestures, obstacles, and dialogue beats rather than halting the scene for a static three-paragraph backdrop block.
- **Tone lives in proportion and restraint.** Melodrama happens when language shouts louder than the event warrants; tonal authority comes from matching linguistic heat—or cool understatement—to the story's emotional contract.
- **Choose the right transition type for narrative momentum:**

| Transition goal | Technique | Example move |
|-----------------|-----------|--------------|
| High tension or brisk pace | Hard scene cut; open in motion at the new location with an immediate temporal/spatial cue | End on the unreturned call; open after a break with the fluorescent wait of a Tuesday morning corridor |
| Gradual emotional shift or passage of weeks | 1–3 sentence summary bridge anchored in seasonal or bodily change | Compress three weeks of rains and unopened letters into one tight paragraph before landing in the new scene |
| Irony or emotional juxtaposition | Contrast cut from heightened intensity to mundane domesticity (or vice versa) | Cut from a tense boardroom lie directly to scraping burnt toast over a quiet sink |
| Continuous spatial movement | Motivated sensory carry-over (sound, temperature, object carried between rooms) | Follow the hum of the street or a folded receipt from sidewalk into the hallway |

- **Avoid cinematic screenplay camera prose.** Novels inhabit consciousness, not tripod lenses. Cut detached film phrasing (`the camera would have seen`, `in the fading golden light, two silhouettes stood framed against...`, `a beat passed`) in favor of embodied perception—weight, warmth, smell, proximity, and biased judgment.
- **Never let mood labels do sensory work.** Words like `haunting`, `serene`, `chaotic`, `tense`, `oppressive`, `magical`, and `melancholic` announce the intended feeling instead of producing it. Cut the label and show the physical detail that earns it.

## Gotchas

- **White-room dialogue** -> running two pages of bare spoken lines with zero physical anchors -> leaves characters floating in space and flattens tension; ground speakers in posture, objects handled, distance, and ambient interruptions.
- **Five-sense checklist syndrome** -> dutifully inserting sight, smell, sound, touch, and taste in every opening paragraph -> reads stiff and classroom-formulaic; pick only the sensory channel(s) that naturally intrude on the POV character right then.
- **Pathetic fallacy cliché** -> triggering thunder whenever characters fight, rain at every funeral, and golden sunbeams whenever hope returns -> feels manipulative and predictable; use weather realistically from `indexes/timeline.json` and exploit tonal counterpoint.
- **Purple-prose adjective stacking** -> piling ornate modifiers onto every noun (`the bruised, violet twilight spilled across the ancient, whispering cobblestones`) -> slows reading and calls attention to the writer instead of the world; strip to one exact noun and one surprising verb.
- **Disorienting scene cuts** -> jumping across days or cities after a scene break without establishing who, where, and roughly when within the first two sentences -> forces readers to re-read to regain footing; orient swiftly through concrete action rather than header stamps unless the book uses explicit datelines.
- **Spatial or seasonal continuity drift** -> describing autumn leaves in a scene `indexes/timeline.json` places in May, or shifting a café's street-facing window to an alley -> always check `locations/loc-*.md` and `indexes/timeline.json` before locking environmental specifics.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/prose-audit.py <target-chapter-or-dir>
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Verify zero stock atmospheric clichés (`palpable tension`, `silence stretched`, `etched into`, `tapestry of`) and no conflicting location/timeline details.
- **Manual fallback checklist:**
  - Within the first paragraph of every scene, the reader knows the physical footing (where, roughly when, light/space) without wading through a static room catalog.
  - Every descriptive detail filters plausibly through the active POV character's temperament, work, or immediate stress.
  - Mood emerges from concrete objects, friction, and rhythm rather than abstract mood adjectives.
  - Scene transitions preserve orientation and skip dead travel logistics unless action turns during transit.
  - Durable place details added on page are synced to `locations/loc-*.md`.

## Related skills

- `$prose-craft-composition`: Governs sentence rhythm, lexical economy, and show-vs-tell mechanics.
- `$narrative-voice-style`: Sets the book's descriptive restraint and tonal ceiling in `STYLE-GUIDE.md`.
- `$imagery-metaphor-symbolism`: Develops fresh perception-anchored figurative language and motifs.
- `$irony-ambiguity-restraint`: Calibrates emotional understatement and tonal counterpoint.
- `$world-geography-places`: Maintains canonical location files, architecture, climate, and spatial geography.
- `$world-consistency-integration`: Weaves worldbuilding culture and rules naturally into scene description.
