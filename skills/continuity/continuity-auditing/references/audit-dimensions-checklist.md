# 16-Dimension Continuity Audit Checklist

## Contents

- [How to use this checklist](#how-to-use-this-checklist)
- [Character and biological dimensions (1–6)](#character-and-biological-dimensions-16)
- [Relational, epistemic, and plot dimensions (7–11)](#relational-epistemic-and-plot-dimensions-711)
- [World, spatial, and temporal dimensions (12–16)](#world-spatial-and-temporal-dimensions-1216)
- [False-positive exclusion filter](#false-positive-exclusion-filter)
- [Audit report output format](#audit-report-output-format)

## How to use this checklist

Use this matrix for full-manuscript audits and whenever Python scripts (`scripts/continuity-audit.py`, `scripts/validate-project.py`) are unavailable. Every dimension maps directly to its canonical NOVELFORGE JSON index and entity directory so checks stay deterministic and repeatable.

## Character and biological dimensions (1–6)

| # | Dimension | Primary sources | Concrete checks |
|--:|-----------|-----------------|-----------------|
| 1 | **Identity & naming** | `indexes/characters.json`, `characters/*/` | Stable `char-*` ID unchanged; first/last name spelling consistent; aliases/nicknames used only by characters who know them; no accidental name duplication across minor cast. |
| 2 | **Lifecycle & existence** | `indexes/characters.json`, `indexes/timeline.json` | No on-page non-flashback appearance before `introduction_order` (mention allowed only if `first_mention_chapter` exists); no post-`death_order` living action unless `status: resurrected` and `timeline_order >= resurrection_order`; directory matches status (`active/`, `absent/`, `deceased/`). |
| 3 | **Age & birthdays** | `characters.json` (`birth_year`, `age_at_story_start`), `timeline.json` (`character_ages_stated`) | Stated age matches `story_year - birth_year` (accounting for whether birthday has passed that year); parent/sibling age gaps remain biologically and canonically consistent across flashbacks and time skips. |
| 4 | **Physical description** | `characters.json` (`physical_traits`), `events.json` (`trait_observations`), prose | Eye color, hair color/length, height/build, scars, tattoos, handedness, voice qualities, and permanent disabilities remain consistent unless an explicit logged event changed them (haircut, scarring, aging). |
| 5 | **Injuries & recovery** | `characters.json` (`active_injuries`), `events.json` (`injuries_inflicted`, `injuries_healed`) | Unhealed injuries affect physical capability, posture, pain, or stamina in subsequent scenes; recovery times match medical reality (or documented world healing rules); bruises/casts/stitches do not vanish overnight. |
| 6 | **Possessions & wardrobe** | `characters.json` (`possessions`), chapter prose | Keys, weapons, letters, phones, talismans, and distinct clothing persist across continuous scenes; lost, stolen, or handed-off items do not reappear in a character's pocket without retrieval. |

## Relational, epistemic, and plot dimensions (7–11)

| # | Dimension | Primary sources | Concrete checks |
|--:|-----------|-----------------|-----------------|
| 7 | **Locations & simultaneous presence** | `characters.json` (`current_location`), `timeline.json` (`present_characters`), `locations.json` | No character appears in two non-adjacent locations at the same `timeline_order`; scene exits and entrances account for how each character arrived in the room; destroyed or closed locations are not casually visited. |
| 8 | **Relationship continuity** | `indexes/relationships.json`, `relationships/rel-*.md` | Emotional tone, trust, hostility, and intimacy in a scene match `current_status` and `last_updated_chapter`; no warm banter immediately after a devastating betrayal without an intervening scene or explicit masking subtext. |
| 9 | **Secrets & character knowledge** | `indexes/knowledge.json`, `timeline.json` (`referenced_secrets_used`) | Characters only reference, act on, or grieve facts where their `state` is `knows` (or `suspects` for tentative inference) and `learned_at_order <= current timeline_order`; mistaken characters act on their mistaken model, not ground truth. |
| 10 | **Plotline vitality & dependencies** | `indexes/plotlines.json`, `plotlines/plot-*.md` | Active plotlines advance within `dormant_threshold_chapters` unless explicitly `suspended`; resolved plotlines have `resolved_chapter`; abandoned plotlines link a `decisions/dec-*`; dependent plotlines respect `depends_on_events`. |
| 11 | **Setups, clues & payoffs** | `indexes/setups.json`, `events.json` | Every payoff (`status: paid_off`) has a `planted_order < payoff_order`; major mystery clues were fairly planted on page; late-novel drafts account for all `planted`/`reinforced` setups (resolved, deliberately subverted, or marked `deliberately_ambiguous`). |

## World, spatial, and temporal dimensions (12–16)

| # | Dimension | Primary sources | Concrete checks |
|--:|-----------|-----------------|-----------------|
| 12 | **Chronology & elapsed time** | `indexes/timeline.json`, `timelines/master-timeline.md`, `events.json` | Monotonic `timeline_order` across non-flashback chapters; `elapsed_hours_from_prev` reconciles day/night cycles, weekday names, and stated intervals ("three days ago"). Unspecified dates remain `null` in `relative` mode. |
| 13 | **Travel feasibility** | `locations.json` (`travel_times_hours`), `timeline.json` | Character movement between `loc-a` and `loc-b` fits within elapsed hours for the era's transport mode, weather, and injury state. |
| 14 | **Seasons, weather & light** | `locations.json` (`climate`), `timelines/`, chapter prose | Sunrise/sunset, temperature, snow/rain, foliage, and clothing stay consistent across contiguous scenes and calendar progression (hemisphere-accurate for real-world settings). |
| 15 | **World rules & systems** | `indexes/world-rules.json`, `world/rules/rule-*.md`, `events.json` (`rule_invocations`) | Magic, technology, legal procedures, and institutional constraints obey documented `limitations`, `costs`, and `forbidden_actions`; any exception is explicitly logged under `exceptions` rather than hand-waved. |
| 16 | **Canon authority & proposal hygiene** | `CANON.md`, all `indexes/*.json`, `decisions/` | Zero records with `canon_status: proposed` treated as active canon in drafted chapters; zero silent concretization of `deliberately_ambiguous` anchors; every `file` path in `indexes/*.json` resolves cleanly. |

## False-positive exclusion filter

Before reporting any finding, verify all five exclusions:

1. **Flashback / flash-forward:** `is_flashback: true` or `is_flashforward: true` legitimately permits pre-death appearances, younger ages, intact buildings, or older relationship states — verify against the *flashback's* `timeline_order`, not the chapter's `sequence_index`.
2. **In-universe deception:** A character lying in dialogue about an alibi, age, or relationship does not contradict canon; verify the lie is tagged in `indexes/knowledge.json` or clear in context.
3. **Unreliable narrator:** An intentionally biased POV misremembering a detail is valid if the character's reliability profile documents the distortion and ground truth remains clear in canonical records.
4. **Deliberate ambiguity:** Anything listed in `CANON.md` under `deliberately_ambiguous` must NOT be flagged as "missing" or "unresolved."
5. **Intentional fictional license:** Real-world deviations explicitly tagged `fictional_invention` in `research/res-*.md` are exempt from historical-error alerts.

## Audit report output format

Save reports to `continuity/audit-YYYY-MM-DD.md` using four crisp sections:

1. **Scope & tool run:** Chapters audited, scripts executed + exit codes, or manual fallback note.
2. **Critical & Major contradictions:** Each item cites `Dimension`, `Entity/Chapter IDs`, `Source A`, `Source B`, `Authority status` (cross-level vs same-level halt), and `Recommended repair path`.
3. **Minor issues:** Small surface/setting slips safe for quick targeted copyedits.
4. **Sync drift & hygiene:** Index/Markdown mismatches and stale pointers ready for deterministic reconciliation.
