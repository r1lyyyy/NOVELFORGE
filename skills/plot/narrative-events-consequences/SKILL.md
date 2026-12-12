---
name: narrative-events-consequences
description: >
  Records canonical narrative events (evt-*) in events/ and indexes/events.json
  and runs the Narrative Consequence Engine to evaluate plausible short- and
  long-term fallout across witnesses, evidence, investigations, law, psychology,
  relationships, reputation, finances, and politics—calibrated to setting and
  genre without mechanically triggering every possible consequence. Use after any
  consequential scene (crime, murder, scandal, injury, breakup, theft, public
  crisis) to ground realistic aftermath. Not for character death eligibility and
  grief portraits (use character-death-legacy), plotline lifecycle tracking (use
  plot-architecture), travel/date math (use timeline-chronology), or retcon ripple
  audits (use change-impact-analysis).
---

# Narrative Events & Consequences

Owns the canonical record of what actually happens in the novel (`events/evt-*.md` and `indexes/events.json`) and operates the **Narrative Consequence Engine**. Real stories feel weighty because actions disturb the surrounding world—leaving witnesses, scars, gossip, invoices, legal exposure, shifted loyalties, or delayed blowback. Equally important, real worlds are messy and imperfect: institutions miss things, witnesses stay quiet out of fear, and consequences arrive unevenly. This skill models plausible fallout calibrated to the novel's setting, era, social reality, and tone without mechanically firing every consequence on a checklist.

## When to use

- Logging a significant plot, character, relational, or world event into `events/evt-*.md` and `indexes/events.json` (`creation`, `execution`).
- Mapping realistic fallout after a violent act, crime, scandal, betrayal, financial loss, disaster, public failure, or rule violation (`development`, `analysis`).
- Auditing why dramatic acts in a draft feel weightless or "reset" by the next chapter (`audit`, `analysis`).
- Tracing delayed consequences that should surface chapters later as `delayed_effects` (`development`).

**When not to use:** Hand off character-death design, funeral/legacy craft, and deceased-file archival to `$character-death-legacy`, high-level plotline lifecycles to `$plot-architecture`, exact chronology and travel math to `$timeline-chronology`, and auditing ripple edits from changing already-written canon to `$change-impact-analysis`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `indexes/events.json`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/locations.json`, `indexes/timeline.json`, `indexes/world-rules.json`, and relevant `world/politics/` or `research/` dossiers for era/institutional realism.
- **Write / update (only for creation/development/execution, never during pure analysis):**
  - Create or update `events/evt-<slug>.md` with full event facts and the Consequence Ledger.
  - Synchronize `indexes/events.json` (`id`, `title`, `timeline_order`, `canon_status`, `file`, `chapter`, `scene`, `date`, `relative_time`, `location`, `participants`, `causes`, `immediate_effects`, `delayed_effects`, `information_revealed`, `information_concealed`, `related_plotlines`, `related_relationships`, `is_flashback`, `is_flashforward`, `injuries_inflicted`, `injuries_healed`, `character_status_changes`, `trait_observations`, `rule_invocations`, `importance`).
  - Propagate confirmed physical/relational/epistemic state updates to `indexes/characters.json`, `indexes/relationships.json`, `indexes/knowledge.json`, and `indexes/plotlines.json` (never silently altering unapproved canon).
  - Log canon-shaping event records in `revisions/change-log.md`.

## Workflow

1. **Capture the canonical event facts.** Assign a stable `evt-<slug>` ID (or open the existing record). Record exact `timeline_order`, `chapter`, `location`, `participants`, `causes` (prior `evt-*` or choices), what was revealed vs. concealed, physical injuries, status transitions, and any world rules invoked.
2. **Calibrate the world baseline.** Before projecting fallout, check the novel's era, setting, social hierarchy, and genre contract (`PROJECT.md`, `world/`, `research/`). A gunshot in a 2024 Chicago apartment, a 1920s logging camp, a magical guild citadel, and a noir dreamscape trigger radically different responses.
3. **Scan the nine consequence domains.** Consult `references/consequence-domains.md` to sweep across: (1) physical/forensic trace, (2) witnesses & bystanders, (3) law/investigation/institutional friction, (4) psychological & somatic aftermath, (5) relational & loyalty fallout, (6) reputation & social standing, (7) financial/material/livelihood cost, (8) political/factional power shifts, and (9) delayed/latent blowback.
4. **Apply the Consequence Selection Filter (anti-bloat rule).** Never mechanically trigger all nine domains just because they exist. Sort plausible consequences into three buckets:
   - **Active on-page consequences (2–4 highest-leverage):** Those that deepen character, raise dramatic pressure, or test theme.
   - **Background world texture:** Subtle off-page ripples mentioned in passing so the world feels continuous.
   - **Suppressed / muted in-world (explicit reason):** Domains where fallout *doesn't* hit—and why (bribed official, frightened witness, bureaucratic backlog, social privilege, storm washing away tracks). Explaining *why* a consequence fails to bite is often richer storytelling than triggering it.
5. **Split `immediate_effects` from `delayed_effects`.** Separate what hits within minutes/hours (blood, panic, missed train, angry call) from slow-burn ripples arriving chapters later (audit notice, rumor reaching a spouse, chronic wound flare-up, shifting alliance).
6. **Sync downstream ledgers.** Update `indexes/events.json`, attach `evt-*` IDs to affected `plotlines/` and `relationships/`, log any hidden evidence or witness knowledge in `indexes/knowledge.json`, and register delayed blowback hooks in `indexes/setups.json` if needed.
7. **Verify consistency.** Run project and continuity checks.

## Craft principles and decision rules

### Calibrated plausibility over checklist realism

Generic AI drafting fails in two opposite extremes:
- **Consequence amnesia (vacuum world):** A character shoots someone in a crowded alley, commits fraud, or loses their job—and two chapters later walks around with zero police scrutiny, zero sleep loss, and unchanged rent money.
- **Mechanical consequence piling (punishment simulator):** Every single action immediately triggers maximum police response, media outrage, simultaneous betrayal, and financial ruin, burying the actual story under procedural clutter.

Good consequence design asks: **Given *this* setting, *this* character's social power, and *this* genre contract, what ripples are unavoidable, what ripples can be dodged only at a new cost, and what ripples quietly fester off-page?**

### Asymmetric consequence by status and setting

Consequences never fall equally on all characters. Account for power, geography, and institutional competence:
- **Social insulation:** Wealth, political protection, or institutional cover may erase legal exposure while multiplying blackmail leverage or private shame.
- **Institutional friction:** Police, courts, hospitals, guilds, and bureaucracies move slowly, misfile paperwork, chase the wrong lead, or act selectively—realistic friction beats omniscient instant enforcement.
- **Physical and domestic drag:** Real aftermath lives in small unglamorous details—explaining a bruised knuckle to a child, hiding a stained coat, missing a shift, paying an unexpected bribe, losing sleep before an important meeting.

### When to create an `evt-*` file

Not every coffee conversation deserves an `evt-*` file. Create a canonical `evt-*` record whenever an event:
- Changes a character's lifecycle status, physical condition, location permanently, or core worldview.
- Alters a relationship's trust/power balance, exposes or creates a secret, or establishes a piece of evidence.
- Shifts a plotline's lifecycle state or triggers delayed consequences in a later chapter.
- Forms a dated anchor on `timelines/master-timeline.md`.

## Gotchas

- **Clean-slate next chapter** -> A traumatic, violent, or humiliating scene ends Chapter 6, and Chapter 7 opens with the character bantering casually as if nothing happened -> Record immediate psychological, physical, and practical aftermath in `immediate_effects` and check emotional carryover before drafting the next scene (`$scene-intelligence`).
- **Omniscient modern forensics in the wrong era** -> Applying 2020s DNA databases, CCTV, or instant phone tracking to a 1978, 1890, or low-magic setting (or ignoring CCTV and cell towers in a 2025 urban crime thriller) -> Cross-check era capabilities via `$historical-period-accuracy` or `$domain-research-protocol` before finalizing evidence fallout.
- **Consequence bloat hijacking the genre** -> A literary domestic novel or mythic fantasy gets derailed into three chapters of tax-law minutiae because the engine checked every box -> Select only the domains that serve the story's emotional/thematic lens and document why others stay off-page or muted.
- **Unrecorded delayed fallout** -> A witness escapes in Chapter 4 and is never accounted for again -> Log them in `delayed_effects` and `indexes/knowledge.json` so they either return intentionally or their silence is explained.
- **Duplicating event prose inside five files** -> Copying paragraphs of event summary into character, relationship, and plotline records causes drift during edits -> Store full canonical facts once in `events/evt-*.md` + `indexes/events.json`, and link via `evt-*` ID everywhere else.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/validate-project.py <project-dir> --strict` — validates `events.json` schema, ID syntax, and file paths.
  - `python3 scripts/continuity-audit.py <project-dir>` — checks injuries inflicted/healed, status changes, and dangling `related_plotlines` / `participants` references.
  - `python3 scripts/timeline-check.py <project-dir>` — validates `timeline_order` and chronological consistency of causes vs. effects.
- **Manual fallback checklist:**
  - `events/evt-*.md` and `indexes/events.json` agree on `timeline_order`, participants, injuries, and status changes.
  - Consequence domains were screened and deliberately calibrated to setting, era, social status, and genre (neither ignored nor mechanically over-triggered).
  - Both `immediate_effects` and `delayed_effects` are recorded, and witness/evidence updates synced to `indexes/knowledge.json`.

## Resources

- Read `references/consequence-domains.md` when running the Narrative Consequence Engine on any major event, calibrating fallout by era/setting/social power, or filtering which consequences stay active vs. muted.

## Related skills

- `$plot-architecture`: Connecting event fallout into escalating plotline causality.
- `$character-death-legacy`: Specialized protocol when an event involves confirmed, presumed, or fake death.
- `$character-physical-state`: Tracking ongoing injuries, healing timelines, and lost/damaged possessions.
- `$relationship-evolution`: Modeling relational shifts caused by canonical events.
- `$domain-research-protocol` / `$historical-period-accuracy`: Grounding legal, medical, forensic, or period institutional responses.
- `$knowledge-state-tracking`: Updating who witnessed, learned, or suspects facts generated by the event.
