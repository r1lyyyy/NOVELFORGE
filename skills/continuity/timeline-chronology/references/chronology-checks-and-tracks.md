# Chronology Modes, Multi-Track Sync & Temporal Verification

## Contents

- [Choosing and honoring `chronology_mode`](#choosing-and-honoring-chronology_mode)
- [Dual-index ordering (`sequence_index` vs `timeline_order`)](#dual-index-ordering-sequence_index-vs-timeline_order)
- [Aligning parallel multi-POV and frame tracks](#aligning-parallel-multi-pov-and-frame-tracks)
- [Age, birthday, and biological window checks](#age-birthday-and-biological-window-checks)
- [Travel-time and seasonal plausibility checks](#travel-time-and-seasonal-plausibility-checks)

## Choosing and honoring `chronology_mode`

| Mode | When to use | `date` field rule | `relative_time` field rule |
|------|-------------|-------------------|----------------------------|
| `relative` | Contemporary timeless fiction, secondary-world fantasy without a fixed calendar, literary novels avoiding date stamps | Strictly `null` — never invent calendar years or months | Required (e.g., `"Day 1, late afternoon"`, `"Week 3, morning after the storm"`, `"Twelve years earlier"`) |
| `absolute` | Historical fiction, procedurals, thrillers with date headers, diaries/epistolary novels | ISO `YYYY-MM-DD` (or custom in-world calendar documented in `world/history/`) | Optional human-readable span (`"Day 4 of the siege"`) |
| `hybrid` | Stories anchored to one real historical year or seasonal milestone with loose intervening gaps | Populated *only* on canonically dated anchors; `null` elsewhere | Required on every chapter/event |

If the user has not specified dates, default to `relative`. Switching from `relative` to `absolute` mid-novel is a consequential canon change — log it in `decisions/dec-NNN.md` and trace existing chapters with `$change-impact-analysis`.

## Dual-index ordering (`sequence_index` vs `timeline_order`)

- **`sequence_index` (1, 2, 3...):** Exact reading order of chapters in the manuscript. Always strictly contiguous and ascending.
- **`timeline_order` (integer spaced by 10s or 100s):** Exact chronological position in story time.
  - Backstory / childhood flashbacks: use negative integers (`-200`, `-100`) or reserve `1000+` for present-day narrative so decades of backstory fit cleanly below `1000`.
  - Present-day main narrative: increment by `10` (`1010`, `1020`, `1030`) so inserted scenes or micro-events (`1015`) never break existing `learned_at_order`, `death_order`, or `planted_order` references across `indexes/*.json`.
  - Flash-forward opening (e.g., Prologue showing the climax): `sequence_index: 1`, `timeline_order: 1950`, `is_flashforward: true`.

## Aligning parallel multi-POV and frame tracks

When two or more storylines run concurrently across separate locations or eras, create dedicated `timelines/track-<slug>.md` files linked back to `timelines/master-timeline.md`:

1. **Establish concrete sync anchors.** Pick at least one shared observable event per act (an eclipse, a radio broadcast, a train arrival, a public arrest, a shared storm) and assign all participating tracks the same `timeline_order` at that anchor.
2. **Audit the handoff boundary.** When Character A leaves POV 1 at `timeline_order: 1040` and arrives in POV 2 at `timeline_order: 1060`, verify:
   - Elapsed hours between `1040` and `1060` cover the distance in `indexes/locations.json`.
   - Any injury, item, or piece of news acquired at `1040` arrives with Character A at `1060`.
   - Character A does not simultaneously appear back in POV 1 at `timeline_order: 1055`.
3. **Frame narratives & nested stories.** Give the framing narrative its own track (e.g., `track-frame-present`, `timeline_order: 2000+`) and the embedded memoir/investigation its own track (`track-embedded-past`, `timeline_order: 1000–1500`). Verify the narrator's present-day knowledge in the frame never retroactively leaks into the embedded past unless marked as retrospective commentary.

## Age, birthday, and biological window checks

Run these checks whenever a chapter states an age, crosses a season/year boundary, or jumps into a flashback:

- **Birthday boundary check:** If `birth_year = 1988` and the story begins in February 2020, a character born in October is `31`, not `32`, until October arrives. Record birth month/season if birthdays matter, or mark birth month `unknown` and allow a ±1 year band without inventing a birthday.
- **Generational & career sanity:** Verify parent/child age gaps, sibling spacing, schooling years, military/medical training duration, and career tenure against `birth_year`.
- **Biological & physical clocks:** Pregnancy trimesters, fracture immobilization (typically 4–8 weeks), stitches removal (~7–14 days), bruising color progression, and seasonal crop/harvest cycles must match elapsed time — unless governed by an explicit `world/rules/rule-*.md` healing/magic rule.

## Travel-time and seasonal plausibility checks

- **Store canonical transit baselines in `indexes/locations.json`** using `travel_times_hours` (keyed by destination `loc-*` ID) with notes on transport mode (foot, horse, carriage, steam rail, car, ship, aircraft, magical transit).
- **Adjust for friction:** Night travel, storms, mountainous terrain, checkpoints, wounded companions, or pursued stealth increase baseline travel time. Flag any scene that reaches a destination faster than baseline without explaining the shortcut.
- **Hemisphere & latitude check:** Confirm seasons match hemisphere (July is winter in Melbourne and Buenos Aires; December has short daylight in Stockholm and Edinburgh). Check sunrise/sunset alignment whenever a scene specifies both clock time and sky light ("the 6:00 PM winter sun still high overhead" in northern Europe is an immediate error).
