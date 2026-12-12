---
name: timeline-chronology
description: >
  Manages absolute dates, relative chronology, elapsed time, character ages,
  travel-time feasibility, simultaneous multi-POV events, flashbacks,
  flash-forwards, seasonal progression, and order of narrative revelation across
  timelines/ and indexes/timeline.json without inventing unspecified dates. Use
  when sequencing chapters, verifying ages or travel times, or aligning parallel
  tracks. Not for non-temporal continuity checks (use continuity-auditing) or
  nonlinear narrative design craft (use nonlinear-experimental-structure).
---

# Timeline & Chronology

Maintains the temporal skeleton of a novel across `timelines/master-timeline.md`, specialized parallel or historical tracks (`timelines/track-*.md`), `indexes/timeline.json`, and `indexes/events.json`. This skill keeps narrative order (`sequence_index`) strictly separated from chronological order (`timeline_order`), enforces travel-time and age arithmetic, protects intentionally unspecified calendar dates from accidental invention, and verifies chronology deterministically via `scripts/timeline-check.py`.

## When to use

- When establishing or updating chapter order, elapsed time, calendar dates, or relative day markers (`Day 1`, `Three weeks later`).
- When coordinating simultaneous events across multiple POV strands, locations, or frame narratives.
- When placing flashbacks (`is_flashback: true`) or flash-forwards (`is_flashforward: true`) without breaking character ages, injuries, or epistemic state.
- When verifying character age arithmetic, pregnancy/healing windows, travel durations between locations, or seasonal/weather progression.

**When not to use:** Hand off artistic design of nonlinear, fragmented, or epistolary structures to `$nonlinear-experimental-structure`, POV rotation pacing to `$multi-pov-architecture`, full non-temporal audits (traits, world rules, setups) to `$continuity-auditing`, and pre-edit impact tracing of moving an event to `$change-impact-analysis`.

## Inputs and project memory

- **Read first:** `PROJECT.md` (`chronology_mode`), `CANON.md` (especially `deliberately_ambiguous` date anchors), `indexes/timeline.json`, `indexes/events.json`, `indexes/locations.json` (`travel_times_hours`, `climate`), `indexes/characters.json` (`birth_year`, `age_at_story_start`), and `timelines/master-timeline.md`.
- **Write / update:**
  - `indexes/timeline.json` (chapter entries: `sequence_index`, `timeline_order`, `date`, `relative_time`, `elapsed_hours_from_prev`, `primary_location`, `is_flashback`, `is_flashforward`, `character_ages_stated`).
  - `indexes/events.json` (`timeline_order`, `date`, `relative_time`, `location`, `is_flashback`, `is_flashforward`).
  - `timelines/master-timeline.md` and any parallel/historical `timelines/track-*.md`.
  - Chapter YAML frontmatter (`sequence_index`, `timeline_order`, `date`, `relative_time`).

## Workflow

1. **Respect `chronology_mode` unconditionally.** Check `PROJECT.md` and `indexes/timeline.json`:
   - `relative`: Track time via `timeline_order`, `relative_time` ("Day 1, dusk", "Two weeks later"), and `elapsed_hours_from_prev`. Leave `date: null`. **NEVER invent calendar years, months, or weekdays the user did not establish.**
   - `absolute`: Record ISO dates (`YYYY-MM-DD`) consistently; verify weekday names, historical anchors, and calendar lengths (leap years, 30 vs 31 days).
   - `hybrid`: Anchor specified historical or milestone events to exact dates while keeping intervening spans relative.
2. **Assign dual ordering keys.** Give every chapter a monotonically increasing reading position (`sequence_index`: 1, 2, 3...) and a chronological key (`timeline_order`: spaced in tens like 10, 20, 30 so later insertions fit cleanly without renumbering the entire novel).
3. **Anchor flashbacks, flash-forwards, and simultaneous tracks.**
   - A flashback gets a higher `sequence_index` than the previous chapter but a *lower* `timeline_order` (and `is_flashback: true`).
   - Simultaneous chapters across two POVs share overlapping `timeline_order` windows and explicitly reference a shared sync point (storm, broadcast, bell toll, explosion) in `timelines/track-*.md`.
4. **Verify four quantitative constraints on every new or moved beat:**
   - **Elapsed time & circadian rhythm:** Dawn/noon/dusk/night cues match `elapsed_hours_from_prev` and sleep/fatigue reality.
   - **Travel feasibility:** Movement from `loc-a` to `loc-b` satisfies `elapsed_hours >= travel_times_hours[loc-a->loc-b]` adjusted for transport mode, era, weather, and injuries.
   - **Age & biological math:** Every stated age matches `birth_year` / `age_at_story_start` + elapsed years; sibling/parent age gaps and injury healing durations hold across flashbacks and time skips.
   - **Season, hemisphere & weather:** Daylight hours, temperature, foliage, and storms progress plausibly across consecutive scenes and calendar months.
5. **Distinguish event chronology from revelation chronology.** Record when an event *happened* (`timeline_order`) separately from when the reader/characters *learn* about it (`reader_knows_at_order` / `learned_at_order` in `indexes/knowledge.json`).
6. **Sync and validate.** Update `timelines/master-timeline.md`, `indexes/timeline.json`, and `indexes/events.json`, then run `scripts/timeline-check.py`.

## Decision rules and chronological discipline

| Scenario | Correct NOVELFORGE handling | Anti-pattern to reject |
|----------|-----------------------------|------------------------|
| User leaves the year unspecified ("an autumn in a coastal town") | Keep `chronology_mode: relative`, `date: null`, register in `CANON.md` if `deliberately_ambiguous` | Silently writing `date: "2024-10-14"` because a template has a `date` field |
| Chapter 6 flashes back 12 years before Chapter 1 | `sequence_index: 6`, `timeline_order: -120` (or lower positive key than Ch 1), `is_flashback: true` | Giving the flashback `timeline_order: 60` so audits flag younger ages and living dead characters |
| Two POV chapters occur during the exact same evening | Share `timeline_order` window (e.g., `50` and `50` or `50` and `51` with `elapsed_hours_from_prev: 0`), verify zero overlapping characters in different places | Treating POV B as happening the next day and accidentally double-booking a shared character |
| Character crosses 180 miles in 1890s winter rain | Check historical rail/horse speed (`domain-research-protocol` if uncertain), log `travel_times_hours` in `locations.json` | Having them arrive "before dinner" because the plot wants them there |
| Nonlinear novel reveals the ending in Chapter 1 | Track `sequence_index` (reading order) cleanly while sorting `master-timeline.md` by `timeline_order` and tagging Chapter 1 `is_flashforward: true` | Collapsing reading order and story chronology into one number |

## Gotchas

- **Inventing calendar dates in a `relative` project** -> agent fills in "Tuesday, October 12, 2023" to make prose feel concrete, accidentally locking the novel to real-world smartphones, weekdays, or historical events -> preserve `date: null` and use seasonal/relative markers unless the user authorizes `absolute` mode.
- **Rubber-band travel times** -> a journey that took three days in Chapter 2 takes four hours in Chapter 11 because pacing sped up -> store canonical distances/durations in `indexes/locations.json` (`travel_times_hours`) and honor them unless transport mode or route explicitly changes.
- **Unflagged flashbacks breaking downstream audits** -> forgetting `is_flashback: true` causes `continuity-audit.py` to report dead characters alive, missing scars, and wrong ages -> always set `is_flashback: true` AND assign the true historical `timeline_order`.
- **Sequential integer `timeline_order` (1, 2, 3) causing mass renumbering** -> inserting a new scene or flashback between 2 and 3 forces editing dozens of `events.json` and `knowledge.json` keys -> space `timeline_order` by 10s (10, 20, 30...) or 100s from the start.
- **Calendar and weekday drift in `absolute` mode** -> Chapter 4 says "Friday, March 14" and Chapter 7 says "three days later, Tuesday" -> always check calendar arithmetic and weekday alignment before finalizing `absolute` timestamps.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/timeline-check.py <project-dir> --strict
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Verify exit code `0`: no sequence/order inversion on non-flashback chapters, no impossible travel times, no simultaneous double-location presence, and no unflagged `date` invention in `relative` mode.
- **Manual fallback checklist:**
  - Confirm `chronology_mode` matches whether `date` fields are populated or `null`.
  - Walk `indexes/timeline.json` sorted by `timeline_order` and verify elapsed time, travel feasibility, daylight/weather, and character age math across every transition.
  - Confirm every flashback/flash-forward carries its boolean flag and accurate historical `timeline_order`.
  - Confirm no character appears in two non-adjacent locations within the same overlapping `timeline_order` window.

## Resources

- Read `references/chronology-checks-and-tracks.md` when aligning multi-POV parallel tracks, nonlinear/frame narratives, historical age math, or era-specific travel feasibility.

## Related skills

- `$continuity-auditing`: runs combined project audits incorporating timeline checks alongside character, plot, and world checks.
- `$knowledge-state-tracking`: anchors `learned_at_order` and `reader_knows_at_order` directly to this skill's `timeline_order` backbone.
- `$nonlinear-experimental-structure`: owns the artistic architecture of fragmented, nested, and non-chronological narratives.
- `$change-impact-analysis`: traces temporal and causal ripples before shifting an established event date or chapter sequence.
- `$historical-period-accuracy`: verifies real-world historical dates, transit speeds, daylight, and period calendars.
