# Canon Dependency Ripple Matrix (9 High-Risk Mutations)

## Contents

- [How to run a two-hop impact trace](#how-to-run-a-two-hop-impact-trace)
- [1. Character age, birthday, or backstory shift](#1-character-age-birthday-or-backstory-shift)
- [2. Character death or survival retcon](#2-character-death-or-survival-retcon)
- [3. Betrayal or secret timing shift](#3-betrayal-or-secret-timing-shift)
- [4. Location rename, relocation, or destruction](#4-location-rename-relocation-or-destruction)
- [5. World-rule or magic/tech constraint change](#5-world-rule-or-magictech-constraint-change)
- [6. Plotline cut, merge, or major rewrite](#6-plotline-cut-merge-or-major-rewrite)
- [7. Relationship trajectory rewrite](#7-relationship-trajectory-rewrite)
- [8. Timeline compression or expansion](#8-timeline-compression-or-expansion)
- [9. POV reassignment on an existing chapter](#9-pov-reassignment-on-an-existing-chapter)

## How to run a two-hop impact trace

For every mutation below, execute in exact sequence:
1. **Index query:** Find every record in `indexes/*.json` referencing the mutated ID.
2. **Prose grep:** Search `manuscript/chapters/*.md` and `outlines/` for the character name, alias, location name, former name, prop, or key event phrasing.
3. **Hop 2 check:** For every event or chapter found in steps 1–2, check *its* outgoing links into `knowledge.json`, `setups.json`, `relationships.json`, and subsequent chapters.
4. **Classify & record:** Log every hit in `revisions/chg-NNN.md` separated into `Hard contradiction` vs `Soft ripple` and `Written prose` vs `Unwritten plan`.

## 1. Character age, birthday, or backstory shift

- **Hard checks:** Recompute `birth_year` and `age_at_story_start` across every chapter's `character_ages_stated`; verify parent/child and sibling age gaps remain plausible; verify flashback `timeline_order` ages and historical event overlap (e.g., whether the character was old enough to serve in a specific war or attend a school).
- **Soft ripples:** Voice maturity, cultural touchstones/slang, generational power dynamic in `relationships/rel-*.md`, and career experience credibility.

## 2. Character death or survival retcon

- **If retconning alive -> dead earlier:** Move file to `characters/deceased/`, set `death_chapter` / `death_order`, audit *every* subsequent chapter where they appeared or were spoken of in present tense, build delayed-discovery schedule in `indexes/knowledge.json`, reassign any plotline actions or clues they originally delivered, and check grief ripples in every linked `relationships/rel-*.md`.
- **If retconning dead -> alive (or presumed dead):** Move file to `characters/active/` or `characters/absent/`, archive old death decision as `superseded`, audit every funeral/body/witness scene (who saw the corpse? how did they survive?), update `knowledge.json` (`mistaken` for characters who still think them dead), and verify whether surviving characters' grief arcs still hold weight.

## 3. Betrayal or secret timing shift

- **Hard checks:** Re-verify `learned_at_order` for every character in `indexes/knowledge.json`; audit every chapter between the old and new reveal points for premature suspicion (if moved later) or inexplicable ignorance (if moved earlier); update `reader_knows_at_order` and `indexes/setups.json` (`planted_order < payoff_order`).
- **Soft ripples:** Re-evaluate foreshadowing subtlety — moving a reveal earlier may require sharper earlier clues, while moving it later may require an intermediate red herring or complication to prevent sagging tension.

## 4. Location rename, relocation, or destruction

- **Hard checks:** Keep the stable `loc-*` ID unchanged; move the old name into `former_names` in `indexes/locations.json`; scan all chapters for the old name (distinguishing historical dialogue where the old name is still accurate from narrator drift); recalculate `travel_times_hours` if relocated; if destroyed at `evt-*`, verify no subsequent non-flashback chapter visits it intact.
- **Soft ripples:** Regional dialect, weather/climate cues, local institutional jurisdictions (`world/politics/`), and recurring sensory motifs tied to the place.

## 5. World-rule or magic/tech constraint change

- **Hard checks:** Inspect every entry in `events.json` (`rule_invocations`) and `timeline.json` (`world_rules_used`). Flag any earlier scene that violates a newly added `forbidden_actions` rule or skips a newly added `costs` consequence. Check whether the planned climax solution still obeys the revised rule without an ad-hoc loophole.
- **Soft ripples:** Societal and economic implications in `world/politics/` and `world/culture/` (if magic now leaves permanent scars or costs blood, institutions and black markets react differently).

## 6. Plotline cut, merge, or major rewrite

- **Hard checks:** Mark cut plotline `status: abandoned` with `decisions/dec-NNN.md` link (never delete silently); scan `indexes/setups.json` for every `setup-*` linked to that plotline (either remove from earlier chapters, repurpose cleanly, or convert to atmospheric texture); inspect characters whose primary motivation or introduction depended on the cut plotline.
- **Soft ripples:** Pacing gaps left in chapters where the subplot previously provided relief, contrast, or parallel tension (`$pacing-and-tension`).

## 7. Relationship trajectory rewrite

- **Hard checks:** Update `relationships/rel-*.md` and `indexes/relationships.json` (`current_status`, `historical_statuses`, `turning_points`, `secrets_between`); check every joint scene before and after the altered turning point for dialogue/subtext continuity; check third-party characters in group coalitions or triangles who reacted to the old dynamic.
- **Soft ripples:** Emotional carryover into solo scenes — a character who never reconciled with a sibling enters unrelated high-stress scenes with different defensive armor.

## 8. Timeline compression or expansion

- **Hard checks:** Recompute `elapsed_hours_from_prev` across affected chapters; verify every `travel_times_hours` pair; verify injury recovery windows (`active_injuries`), daylight/weather shifts, and deadlines (warrants, trials, voyages, sieges).
- **Soft ripples:** Psychological plausibility of bond formation or deterioration (a slow-burn romance or deep estrangement rarely feels earned if compressed from six months into 48 hours without recalibrating beats).

## 9. POV reassignment on an existing chapter

- **Hard checks:** Load the new POV character's exact `indexes/knowledge.json` slice at `timeline_order`; strip every interior thought, observation, or clue only the old POV could see or interpret; verify the new POV is physically present (`present_characters`) for the entire scene or account for how they witness off-room beats.
- **Soft ripples:** Voice fingerprint (`STYLE-GUIDE.md` + character voice profile), narrative distance, sensory priorities (what this character notices first in a room), and multi-POV screen-time balance (`$multi-pov-architecture`).
