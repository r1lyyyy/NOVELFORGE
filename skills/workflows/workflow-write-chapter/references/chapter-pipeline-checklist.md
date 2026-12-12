# Chapter Pipeline: Context Manifest & Post-Draft Memory Sync

## Contents

- [Pre-draft selective context manifest](#pre-draft-selective-context-manifest)
- [Drafting gate checklist](#drafting-gate-checklist)
- [Post-draft memory synchronization matrix](#post-draft-memory-synchronization-matrix)
- [Post-chapter handoff brief template](#post-chapter-handoff-brief-template)

## Pre-draft selective context manifest

Load *only* these files before drafting `ch-NNN.md`:

| Step | Files to read | What to extract |
|-----:|---------------|-----------------|
| 1 | `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md` | Active creative mode, `chronology_mode`, immutable anchors, `deliberately_ambiguous` bounds, POV/tense/voice rails, open `[ASSUMPTION]`s |
| 2 | `manuscript/chapters/ch-(N-1).md` (and `ch-(N-2).md` only if alternating POV skips `ch-(N-1)`) | Closing emotional state, exact voice cadence, final physical location, weather/light, unresolved physical action |
| 3 | `outlines/` or `manuscript/scenes/sc-NNN-*.md` (if present) | Optional chapter goal, beats, planned setups/payoffs (Level 5 — subject to organic drafting discovery) |
| 4 | Filtered `indexes/timeline.json` (last 3 entries) + `indexes/locations.json` (target & prior location) | Next `sequence_index`, `timeline_order`, `elapsed_hours_from_prev`, `travel_times_hours`, climate/season |
| 5 | Filtered `indexes/characters.json` + matching `characters/*/char-*.md` | Only present & referenced characters: `status`, `physical_traits`, `active_injuries`, `possessions`, `current_location`, `voice_signature` |
| 6 | Filtered `indexes/relationships.json` + `relationships/rel-*.md` | Current trust/resentment/conflict/secrets between every pair sharing the chapter |
| 7 | Filtered `indexes/knowledge.json` | Exact whitelist (`knows` / `suspects` / `mistaken` / `concealing` / `unaware`) at target `timeline_order` |
| 8 | Filtered `indexes/plotlines.json`, `indexes/setups.json`, `indexes/world-rules.json` | Active/dormant threads due a touch, clues to plant/pay off, active rule limits/costs |

## Drafting gate checklist

Verify these five gates before writing line 1:

1. **Authorization gate:** Does the planned chapter kill an established character, destroy a core setting, or reverse Level 3 canon? If yes and unauthorized, halt and confirm via `$canon-management`.
2. **Research gate:** Does the chapter rely on procedural, medical, legal, technical, or historical details not yet verified in `research/`? If yes, run `$domain-research-protocol` / `$historical-period-accuracy` first.
3. **Epistemic gate:** Can every beat happen legally using only what the POV and speakers know at `timeline_order`?
4. **Spatial/temporal gate:** Does every character in the opening beat have a plausible physical path and elapsed travel time from their `current_location`?
5. **Voice gate:** Have you absorbed the prose rhythm and sensory texture of the last two pages of `ch-(N-1).md`?

## Post-draft memory synchronization matrix

After the chapter prose passes Wave 3 (anti-slop) and Wave 4 (continuity), update every touched record in this exact order:

| File / index | Update condition | Exact fields to update |
|--------------|------------------|------------------------|
| `manuscript/chapters/ch-NNN.md` | Always | Complete YAML frontmatter + clean prose body (no bracketed meta-notes) |
| `events/evt-*.md` + `indexes/events.json` | Every significant plot, relational, physical, or discovery event | `id`, `title`, `timeline_order`, `chapter`, `location`, `participants`, `causes`, `immediate_effects`, `delayed_effects`, `information_revealed`, `injuries_inflicted`, `character_status_changes` |
| `characters/*/char-*.md` + `indexes/characters.json` | Any appearance, introduction, injury, healing, item transfer, move, or status shift | `status` (move directory if `active` <-> `absent` / `deceased`), `introduction_chapter`/`introduction_order`, `last_appearance_chapter`, `active_injuries`, `possessions`, `current_location` |
| `relationships/rel-*.md` + `indexes/relationships.json` | Any meaningful relational shift, breach, bond, or secret change | `current_status`, `historical_statuses`, `trust`/`affection`/`resentment`, `secrets_between`, `turning_points`, `last_updated_chapter` |
| `indexes/knowledge.json` | Any fact learned, suspected, lied about, or disproved | Per-character `state`, `learned_at_order`, `learned_in_chapter`, `source_channel`, `belief_history`, `reader_knows_at_order` |
| `plotlines/plot-*.md` + `indexes/plotlines.json` | Any plotline introduced, advanced, complicated, suspended, or resolved | `status`, `last_touched_chapter`, `events`, `resolved_chapter` |
| `indexes/setups.json` | Any new clue/foreshadowing planted, reinforced, paid off, or subverted | `id`, `status`, `planted_chapter`/`planted_order`, `payoff_chapter`/`payoff_order`, `reader_awareness` |
| `indexes/locations.json` + `world/` | Any new setting or rule introduced | New `loc-*` / `rule-*` file + index entry (`canon_status: canon` or `tentative_canon`) |
| `indexes/timeline.json` + `timelines/master-timeline.md` | Always | Append chapter entry (`sequence_index`, `timeline_order`, `elapsed_hours_from_prev`, `present_characters`, `referenced_secrets_used`, `character_ages_stated`, `world_rules_used`) |
| `PROJECT.md` | Always | Update `current_chapter`, stage/status, `Last continuity audit`, and any new `[ASSUMPTION]` bullets |
| `revisions/change-log.md` | If status transition, death, or canon shift occurred | Append Change ID / operation / summary row |

## Post-chapter handoff brief template

Deliver a concise 6-bullet operational brief after the chapter:
- **Chapter saved:** Path, word count, POV, `timeline_order`, `relative_time` / `date`.
- **Canon & state updates:** Key events logged, character injuries/moves/status shifts, relationship shifts.
- **Knowledge & setups:** Facts revealed/concealed; clues planted or paid off.
- **Provisional assumptions (`[ASSUMPTION]`):** Any unconfirmed working details added during drafting.
- **Verification results:** Output summary of `prose-audit.py`, `validate-project.py`, `continuity-audit.py`, and `timeline-check.py` (or manual checklist pass).
- **Open momentum for next chapter:** Active emotional carryover, immediate stakes, and any approaching dormant plotlines.
