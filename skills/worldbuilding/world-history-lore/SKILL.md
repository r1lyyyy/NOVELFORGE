---
name: world-history-lore
description: >
  Constructs fictional historical timelines, founding events, wars, revolutions,
  political transitions, historical figures, cultural shifts, myths, and collective
  memories that exert live pressure on present-day scenes and characters. Persists
  layered records in world/history/ and historical timeline tracks. Use when building
  a world's past, designing origin myths, charting past conflicts, or explaining
  present-day grievances and ruins. Not for real-world historical accuracy audits
  (use historical-period-accuracy), primary-source research (use domain-research-protocol),
  present-day state mechanics (use world-politics-economy), or chapter chronology
  (use timeline-chronology).
---

# World History & Lore

Builds believable fictional history — timelines, founding myths, wars, regime transitions, cultural shifts, and contested collective memories — engineered to create live emotional, political, and physical pressure in the novel's present. Stores structured historical records in `world/history/` while keeping factual canon distinct from in-world propaganda, rumor, and myth.

## When to use

- Designing a secondary world's or fictional town's past: founding moments, wars, uprisings, migrations, plagues, treaties, or collapses (`creation`).
- Deepening historical figures, ruined monuments, inherited grudges, or contested origin stories so they actively shape present-day dialogue and choices (`development`).
- Checking whether a fictional timeline has plausible generational spacing, institutional evolution, and demographic recovery (`analysis` / `audit`).
- Revising historical canon while tracing downstream impacts on character ages, family backstories, borders, and existing chapters (`modification` / `retcon`).

**When not to use:** Hand off real-world historical verification and anachronism detection to `$historical-period-accuracy` and `$domain-research-protocol`, present-day governments and institutions to `$world-politics-economy`, everyday customs and religion to `$world-society-culture`, and story-present chronology to `$timeline-chronology`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STORY-BIBLE.md`, `timelines/master-timeline.md`, `indexes/timeline.json`, `indexes/locations.json`, and existing files in `world/history/`, `world/geography/`, and `world/politics/`. Check `indexes/characters.json` for birth years and elder-generation overlaps.
- **Write / update (only for execution, creation, or modification — never during pure analysis):**
  - Create or update topical/era records in `world/history/` (e.g., `world/history/era-founding-charter.md`, `world/history/war-of-the-salt-straits.md`) with clear `canon_status` headers.
  - Record major dated milestones in `timelines/historical-timeline.md` (or the historical section of `timelines/master-timeline.md`) without colliding with story-present chapter ordering in `indexes/timeline.json`.
  - Update the `History & collective memory` section of affected `world/geography/loc-*.md` files and summarize high-level anchors in `STORY-BIBLE.md`.
  - Log canon-altering historical edits in `revisions/change-log.md` (plus `revisions/chg-NNN.md` for retcons).

## Workflow

1. **Identify present-day narrative pressures.** Ask what tensions in the novel's present need historical roots: a border dispute, a stigmatized surname, a half-repealed law, a hollow treaty, a family secret, or a revered martyr whose legacy traps the protagonist.
2. **Audit existing anchors and constraints.** Read `CANON.md`, `timelines/master-timeline.md`, and `indexes/characters.json` so dates align with living characters' ages, parents' memories, and established place names (`former_names` in `indexes/locations.json`).
3. **Separate the four layers of historical truth.** For every major historical event, explicitly record:
   - *Canonical baseline* (what actually happened — or `deliberately_ambiguous` if the story intentionally keeps the truth unrecoverable).
   - *Official record* (what states, schools, churches, or victors teach).
   - *Subaltern / local memory* (what families, losers, veterans, or laborers remember privately).
   - *Mythologized distortion* (compressed timelines, composite heroes, moralized legends).
4. **Calibrate generational horizons and pacing.** Space events realistically across living memory (0–70 years), grandparent memory (70–150 years), archival memory (150–400 years), and mythic horizons (400+ years). Avoid multi-millennia technological or dynastic stasis unless an explicit world rule explains it.
5. **Trace surviving scars and material residue.** Tie each historical phase to concrete present-day evidence: street renames, war-widow pensions, architectural layers, linguistic loanwords, censored archives, or lingering distrust between factions.
6. **Persist and cross-link.** Save records in `world/history/`, update `timelines/`, sync affected `world/geography/loc-*.md` records, and tag unapproved proposals `proposed` or `tentative_canon`.

## Craft principles and decision rules

- **The Living-Pressure Rule:** Every historical detail promoted into canon should exert at least one observable force in the present — a law, a grudge, a physical ruin, a taboo, an economic distortion, or a lie someone still defends. Pure encyclopedia chronology with zero story traction stays brief in notes rather than bloating chapters.
- **No unanimous world history:** Real societies argue bitterly over what happened twenty years ago, let alone three centuries ago. Give rival factions incompatible narratives about the same treaty, rebellion, or founder — that disagreement is dramatic fuel.
- **Gradual institutional change beats single-cataclysm clichés:** Empires rarely fall in one clean afternoon and stay frozen in rubble forever. Model succession crises, fiscal exhaustion, partial reforms, surviving bureaucratic habits, and opportunistic heirs who repurpose old symbols for new regimes.
- **Generational memory shapes emotional tone:**

| Elapsed time | Dominant memory carrier | Typical present-day narrative effect |
|--------------|-------------------------|--------------------------------------|
| 0–30 years | Direct participants, active rivals | Raw trauma, awkward silences, legal liability, suppressed evidence |
| 30–80 years | Aging eyewitnesses, their children | Inherited loyalty or shame, contested pensions/property, selective nostalgia |
| 80–250 years | Family lore, local monuments, legal precedent | Structural inequality, regional rivalries, institutionalized half-truths |
| 250+ years | Scripture, national myth, archaeology | Weaponized origin claims, invented traditions, radically altered meanings |

- **Protect deliberate historical mysteries:** If the user wants a founding crime or vanished civilization left genuinely unresolved, mark the baseline `canon_status: deliberately_ambiguous` and flesh out competing in-world theories instead of secretly settling the answer.

## Gotchas

- **Three-thousand-year medieval stasis** -> writing an epic backstory spanning millennia where borders, language, and technology never shift -> compress major dynasties to plausible centuries (typically 50–400 years) or establish concrete institutional/magical reasons for stagnation in `$fictional-systems-rules`.
- **Single-cause monolithic history** -> attributing an entire nation's character to one ancient battle -> layer overlapping economic, religious, climatic, and succession turning points so history feels lived-in.
- **Character-age collisions with history** -> placing a war "fifty years ago" while a 38-year-old character claims to have fought in it -> verify every dated historical event against `birth_year` and `age_at_story_start` in `indexes/characters.json`.
- **Omniscient agreement among peasants and scholars** -> every character reciting the same neat textbook summary of an ancient coup -> filter historical recall through class, education, faction loyalty, and personal stake.
- **Lore-dumping disguised as prologue** -> dumping 1,500 years of dynastic chronology into Chapter 1 -> keep deep timelines in `world/history/` and hand prose integration to `$world-consistency-integration`.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/validate-project.py <novel-dir> --strict` — verify project structure and index integrity after updates.
  - `python3 scripts/timeline-check.py <novel-dir>` — verify no chronological collision between historical anchors and chapter dates.
  - `python3 scripts/reference-check.py <novel-dir>` — ensure `loc-*`, `org-*`, and `char-*` IDs referenced in `world/history/` exist.
- **Manual fallback checklist:**
  - Every major historical event separates canonical truth (or `deliberately_ambiguous`) from official and popular narratives.
  - Dates align with character birth years, generational gaps, and `former_names` in `indexes/locations.json`.
  - Every historical arc connects to at least one present-day institutional, physical, or emotional pressure.
  - Unapproved historical proposals remain marked `proposed` or `tentative_canon`, not `canon`.

## Related skills

- `$world-geography-places`: anchors historical events in real terrain, ruined landmarks, and renamed places (`former_names`).
- `$world-society-culture`: translates historical trauma, migrations, and myths into living customs, dialects, and holidays.
- `$world-politics-economy`: models how past wars, treaties, and revolutions shaped current laws, regimes, and class wealth.
- `$world-consistency-integration`: introduces historical weight into scenes organically without exposition walls.
- `$historical-period-accuracy`: audits real-world historical fiction for period fidelity and anachronisms.
- `$timeline-chronology`: enforces chronological consistency across present-day chapters and flashbacks.
- `$change-impact-analysis`: traces ripple effects before modifying established historical dates or lineages.
