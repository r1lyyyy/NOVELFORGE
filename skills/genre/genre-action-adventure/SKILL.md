---
name: genre-action-adventure
description: >
  Directs action and adventure fiction: kinetic set-pieces, pursuit and escape,
  survival treks, treasure and quest momentum, competence under pressure, and
  escalating physical stakes across exotic terrain. Use when plotting set-piece
  rhythm, chase and escape logic, expedition logistics, or pulp-adjacent momentum —
  and when auditing for logistics truth and stake escalation. Not for war's command
  and moral-injury register (use genre-political-war), espionage tradecraft (use
  genre-espionage), or survival as social collapse (use
  genre-dystopian-post-apocalyptic).
---

# Action & Adventure

Owns velocity. The genre's promise is motion with meaning: bodies in perilous motion across demanding terrain — chases, expeditions, heists-turned-run, quest marches — staged so clearly the reader never loses the geography, and escalating so each set-piece costs and changes something. Craft duties: set-piece choreography with spatial clarity, logistics that bind (water, fuel, light, injuries), competence that earns victories, and momentum that never forgets stakes.

## When to use

- Designing action/adventure: quest and treasure momentum, survival treks, pursuit plots, disaster escapes, expedition narratives (`creation`, `development`).
- Choreographing set-pieces: fights, chases, collapses, crossings — with spatial grammar and turn logic (`execution`).
- Auditing drafts for logistics holes, geography fog, or stakes that reset (`analysis`, `audit`).

**When not to use:** Hand off war's institutional register to `$genre-political-war`, spy mechanics to `$genre-espionage`, and injury-state tracking to `$character-physical-state`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/geography/` (terrain, distances, climate — the choreography's canvas), `indexes/characters.json` + physical-state records (injuries bind), `indexes/plotlines.json` (the quest's ledger), `research/` (terrain, equipment, physiology), `indexes/timeline.json` (travel arithmetic).
- **Write / update:** physical-state changes (injuries, exhaustion, supplies); travel times; plotline progress (milestones); prose under approved execution.

## Workflow

1. **Design the momentum spine.** Adventures run on want → obstacle → complication → narrow escape → new information → bigger obstacle. Chart the spine's beats across acts; each set-piece must advance the want (progress, loss, or revelation) — pure spectacle with no ledger change is a treadmill.
2. **Bind everything with logistics.** Water, food, fuel, light, ammunition, money, time: the inventory is the genre's tension engine. Depletion must be tracked (`$character-physical-state`); the rescue that arrives without cost is the genre's cardinal sin.
3. **Choreograph set-pieces with spatial grammar.** Establish the geography before motion: the reader needs the room, the ridge, the ship's deck. Then stage in beats — intention, obstacle, reversal, cost, resolution — with camera-discipline (one POV, one continuous space, trackable bodies). Fights and chases obey physics and injury.
4. **Make competence specific.** Victories come from named skills used at the right moment (the knot, the current, the language, the repair) — planted before they pay (`$foreshadowing-payoff-ledger`). Luck may complicate, never resolve.
5. **Escalate through terrain and stakes together.** Each set-piece raises both the physical demand (higher, colder, deeper, tighter) and the personal stake (closer to the want, costlier to fail). Terrain is a character: research its real behaviour (weather, altitude, water) and obey it.
6. **Keep the cast moving as people.** Under velocity, relationships still shift — trust earned in danger, friction from exhaustion. The quiet camp-scene beat is the genre's necessary exhale; route its depth to `$scene-intelligence`.
7. **Audit the arithmetic.** Distances, travel times, supplies, and injuries must reconcile (`scripts/timeline-check.py`, physical-state records). Adventure readers forgive wonders, not arithmetic.

## Craft principles and decision rules

- **Every set-piece pays.** A set-piece that changes nothing (no information, no loss, no progress) is filler; cut or give it a ledger cost.
- **Geography first, motion second.** Ten seconds of spatial establishment buys a minute of clear motion; fog choreography loses readers faster than slow pacing.
- **Supplies are suspense.** The dwindling inventory converts spectacle into stakes; track it ruthlessly.
- **Competence is planted.** Skills pay off only when established; the helicopter skill that appears in the climax is a cheat.
- **Terrain obeys research.** Real environments have real rules (altitude, tide, cold); the researched detail is the genre's texture and its honesty.
- **Exhales earn the sprints.** Camp scenes (relationship, repair, planning) reset tension and bind the cast; without them, escalation numbs.
- **Injuries persist.** Wounds degrade capacity across chapters; healing obeys time (`$character-physical-state`); the impossible recovery breaks the contract.

## Gotchas

- **Treadmill set-pieces** -> spectacle without ledger change -> attach progress/loss/revelation to each; cut pure decor.
- **Logistics ghosts** -> endless supplies, unexplained fuel -> track inventory per act; bind decisions to depletion.
- **Geography fog** -> chases unreadable, bodies teleporting -> re-establish space at each set-piece's start; one POV; trackable movements.
- **Convenient rescue** -> escape by luck or sudden help -> victories via planted competence and paid cost; luck complicates only.
- **Stakes reset** -> near-death with no behavioral cost -> carry injuries, exhaustion, and fear forward (`$human-emotional-realism`).
- **Tone-defying terrain** -> environment misbehaving for drama -> verify terrain behaviour via research; obey the real rules or declare fictional ones.

## Verification

- **Automated:**
  ```bash
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Travel arithmetic valid; injuries/supplies synced; setups for planted skills logged.
- **Manual:** momentum spine charted with per-set-piece ledger changes; logistics tracked; spatial grammar present in every set-piece; competence planted before payoff; terrain researched and obeyed; exhale beats present; injuries persist and heal on schedule.

## Related skills

- `$character-physical-state`: Owns injuries, supplies, and physical whereabouts.
- `$timeline-chronology`: Owns travel-time arithmetic.
- `$world-geography-places`: Owns the terrain canon.
- `$foreshadowing-payoff-ledger`: Owns planted skills and tools.
- `$scene-intelligence`: Owns the camp-scene exhales.
- `$genre-political-war`: Owns military command registers.
