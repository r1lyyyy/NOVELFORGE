---
name: character-physical-state
description: >
  Tracks and enforces tangible physical continuity for characters across scenes and
  chapters, including canonical physical traits, acute injuries and realistic healing
  trajectories, chronic conditions, fatigue, signature possessions and carried
  inventory, story-relevant clothing, appearance shifts, and current physical
  whereabouts. Use when updating wounds, inventory, wardrobe, or location, or fixing
  forgotten injuries and teleporting characters. Not for initial physical design at
  character creation (use character-creation), full chronological travel-time audits
  (use timeline-chronology), or permanent character death (use character-death-legacy).
---

# Character Physical State

Grounds characters in physical reality across an entire novel so bodies fatigue and heal on believable clocks, wounds constrain real action, objects obey conservation of ownership, clothing carries scene history, and nobody appears in two places at once.

## When to use

- Use when a character sustains or recovers from an injury, illness, exhaustion, or lasting physical change (`development`, `modification`).
- Use when tracking carried items, stolen/transferred objects, signature possessions, or story-relevant wardrobe/appearance changes across contiguous scenes.
- Use when updating a character's physical whereabouts (`current_location`) or auditing a chapter for forgotten injuries, disappearing props, or contradictory physical descriptions (`audit`).

**When not to use:** Hand off initial physical trait creation to `$character-creation`, manuscript-wide travel-time and date arithmetic to `$timeline-chronology`, whole-project contradiction sweeps to `$continuity-auditing`, prolonged off-page absences to `$character-disappearance-return`, and fatal injuries resulting in death to `$character-death-legacy`.

## Inputs and project memory

- **Read first (when a project exists):** `CANON.md`, the target `characters/*/char-*.md` (`## Physical profile & continuity anchors`), `indexes/characters.json` (`physical_traits`, `active_injuries`, `possessions`, `current_location`, `status`), `indexes/locations.json` (`travel_times_hours`), `indexes/timeline.json` (`elapsed_hours_from_prev`, `primary_location`), `indexes/world-rules.json` (if speculative healing/tech alters baseline human physiology), and the character's most recent scene in `manuscript/chapters/`.
- **Write / update (only during approved execution/modification, never during read-only analysis):**
  - Update `## Physical profile & continuity anchors` and `## Lifecycle & history log` in `characters/*/char-*.md`.
  - Sync `indexes/characters.json`: `status` (set `"injured"` while active with non-empty `active_injuries`; return to `"active"` when recovered), `active_injuries`, `possessions`, `physical_traits` (if permanent scar/change occurs), and `current_location`.
  - Record `injuries_inflicted`, `injuries_healed`, and `trait_observations` in the corresponding `events/evt-*.md` and `indexes/events.json`, plus `revisions/change-log.md` if an established trait was retconned (only with authorization).

## Workflow

1. **Snapshot current physical baseline before drafting or editing.** Read `indexes/characters.json` and the character's last on-page appearance to pull four live states: (a) immutable/baseline traits (eye color, handedness, height, scars), (b) `active_injuries` and chronic conditions, (c) carried `possessions` and current attire, and (d) `current_location` + time elapsed since last sighting.
2. **Apply injury and healing physics.** Whenever a character is harmed:
   - Log exact location on the body (left vs right, dominant vs non-dominant side), severity, onset chapter/order, functional limitations, treatment received, and realistic recovery horizon (consult `$domain-research-protocol` for clinical accuracy unless `world/rules/` specifies non-human healing).
   - Transition `status` to `"injured"` in `indexes/characters.json` while `active_injuries` is non-empty and the character remains active on page.
   - Track secondary cascades: sleep disruption, stiff movement the morning after, infection risk, bandage maintenance, cognitive fog from blood loss, concussion, or medication, and permanent scarring if applicable.
3. **Enforce object conservation (`possessions`).** Track meaningful props (weapons, keys, documents, rings, cash, phones, heirlooms) strictly across handoffs:
   - When an item is handed over, lost, confiscated, broken, or hidden at a location, remove it from the loser's `possessions` and record its new holder or `loc-*` destination.
   - Verify no scene uses an item left behind in an earlier chapter unless retrieval is shown or accounted for.
4. **Track clothing, weather, and immediate physical wear.** Across adjacent scenes separated by minutes or hours, carry forward wetness, bloodstains, ripped hems, bruised knuckles, exhaustion, intoxication, and temperature exposure until a plausible reset (washing, changing, resting, eating) occurs.
5. **Verify physical whereabouts (`current_location`).** Confirm the character can physically reach the scene's `loc-*` given their previous `current_location`, `elapsed_hours_from_prev` in `indexes/timeline.json`, and `travel_times_hours` in `indexes/locations.json`.
6. **Synchronize records and audit.** Update `char-*.md`, `indexes/characters.json`, and `indexes/events.json` (`injuries_inflicted`, `injuries_healed`, `trait_observations`), and verify no established physical trait was contradicted.

## Craft principles and decision rules

- **Injuries are active constraints, not one-scene drama props.** A character stabbed in the forearm in Chapter 7 cannot smoothly climb a chain-link fence or brace a shotgun in Chapter 8 without paying a concrete physical and tactical price. Let physical limits *generate* creative problem-solving, dependence on allies, or quiet humiliation.
- **Handedness and dominant-side consistency matter.** Note whether a character is right- or left-handed when relevant to combat, writing, surgery, or injury; injuring a dominant hand changes mundane tasks (buttons, coffee mugs, doorknobs) in vividly human ways.
- **Portray chronic conditions and disabilities with continuity and respect.** Never forget a character's asthma, tinnitus, cane, hearing aid, migraine triggers, prosthetic, or insulin routine during action chapters—and never treat disability solely as a metaphor or magically erase it for convenience.
- **Distinguish permanent changes from temporary states.** A fresh black eye belongs in `active_injuries` and fades over 10–14 days; a facial scar, missing finger, or shaved head updates `physical_traits` (with the `timeline_order` it began so earlier flashbacks stay accurate!).
- **Let physical state color perception without repetitive complaining.** Fatigue, fever, hunger, and chronic pain narrow patience, distort judgment, and sharpen minor sensory irritations—weave that friction into prose selectively rather than repeating "his ribs ached" every third paragraph.

### Quick healing & physical state reference (ordinary human baseline)

| Condition | Immediate constraint (0–48 hrs) | Mid-term horizon | Common fiction error |
|-----------|---------------------------------|------------------|----------------------|
| **Concussion** | Nausea, light sensitivity, memory gaps, slowed processing | Days to weeks; second impact dangerous | Knocked out cold for hours, wakes up sharp and runs a mile |
| **Cracked / bruised ribs** | Sharp pain on deep breath, laughing, twisting, lifting | 3–6 weeks; worse on days 2–4 | Fights normally the next morning |
| **Deep laceration / stitches** | Bleeding, grip loss, swelling, infection risk | Stitches out ~7–14 days; pulls under strain | Torn open repeatedly with zero weakness or sepsis |
| **Fractured wrist / collarbone** | Immobilized limb, no weight bearing, sleep disruption | 6–8+ weeks in sling/cast; stiffness after | Cast vanishes three chapters later without time skip |
| **Severe sleep deprivation (36+ hrs)** | Irritability, microsleeps, clumsy hands, poor risk judgment | Requires sustained recovery sleep | Functioning like an alert tactician after 48 hours awake |

*(Verify high-stakes clinical timelines with `$domain-research-protocol`; override only where explicit `world/rules/` govern speculative physiology.)*

## Gotchas

- **Vanishing injuries ("Hollywood healing")** -> inflicting a dramatic gunshot or broken arm in Chapter 6 and writing agile two-handed choreography in Chapter 7 -> breaks immersion and triggers `injuries_ignored_check` audits; check `active_injuries` before drafting every physical scene.
- **Physical trait mutation** -> describing green eyes in Chapter 1 and dark brown eyes in Chapter 11, or forgetting which cheek carries a scar -> always check `physical_traits` in `indexes/characters.json` and never silently resolve a contradiction between two canonical files (escalate via `$canon-management`).
- **Teleporting characters** -> placing a character in two locations at overlapping `timeline_order` slots or crossing 400 miles in two hours without air travel -> verify `current_location` against `indexes/locations.json` and `indexes/timeline.json`.
- **Schrödinger's inventory** -> pulling out a gun, journal, or coat that was confiscated, burned, or left in a locked car two chapters earlier -> update `possessions` immediately on every transfer, loss, or destruction.
- **Status desync on recovery** -> clearing `active_injuries` while leaving `status: "injured"` (or vice versa, keeping `status: "active"` while `active_injuries` lists a broken leg) -> update `status` and `active_injuries` atomically in both `char-*.md` and `indexes/characters.json`.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Confirm zero contradictory `physical_traits`, zero forgotten `active_injuries` (`injuries_ignored_check`), valid `status: "injured"` sync, and zero impossible simultaneous locations or travel violations.
- **Manual fallback checklist:**
  - Every active injury in `indexes/characters.json` visibly affects—or plausibly accommodates—action in the current scene.
  - All possessions used on page exist in the character's current `possessions` list or were visibly acquired in scene.
  - Contiguous scenes preserve wet/damaged/stained clothing and fatigue until an explicit reset occurs.
  - Physical trait mentions match `char-*.md` canonical anchors (including left/right chirality).
  - `current_location` matches the chapter's `primary_location` and feasible travel time from the previous appearance.

## Related skills

- `$character-creation`: Establishes initial baseline physical anchors, handedness, and starter possessions.
- `$timeline-chronology`: Audits elapsed hours/days, aging, and travel-time feasibility across chapters.
- `$continuity-auditing`: Runs manuscript-wide sweeps for physical trait drift, forgotten injuries, and location conflicts.
- `$domain-research-protocol`: Verifies realistic clinical trauma, illness progression, and healing windows.
- `$character-death-legacy`: Handles fatal physical events and irreversible transition to `confirmed_dead`.
