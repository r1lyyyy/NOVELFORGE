---
name: character-disappearance-return
description: >
  Manages prolonged character absences, disappearances across dozens or hundreds of
  pages, captures, voluntary departures, peaceful retirements, cast replacements, and
  unexpected or planned returns while keeping absence strictly separate from death.
  Tracks off-page timelines, unresolved obligations, reader anticipation, and moves
  records between characters/active/ and characters/absent/. Use when a character
  vanishes, leaves for a long stretch, is captured, retires, or returns after a long
  gap. Not for confirmed deaths, presumed deaths, fake deaths, or resurrections (use
  character-death-legacy) or first-ever entrances (use character-introduction).
---

# Character Disappearance & Return

Orchestrates every non-lethal exit from the active manuscript—and any eventual return—so long absences feel earned, off-page time continues aging and changing the missing figure, unresolved debts keep pulling on the cast, and re-entry lands with clarity and impact rather than continuity shock.

## When to use

- Use when removing a character temporarily or indefinitely from active chapters without killing them (`removal` operation): e.g., "have him disappear for 100 pages and return unexpectedly", "she moves away for six chapters", "the mentor is captured", "retire this supporting character cleanly."
- Use when staging the return of an `absent`, `missing`, `captured`, `departed`, `retired`, or `unknown` character into the active narrative.
- Use when managing cast replacement—someone stepping into an absent character's job, house, or relational slot.

**When not to use:** Hand off any lethal exit, `presumed_dead` state, fake death, or resurrection to `$character-death-legacy`, first-ever entrances to `$character-introduction`, full multi-track date reconciliation to `$timeline-chronology`, and relationship decay across distance to `$relationship-evolution`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, the target `characters/{active,absent}/char-*.md`, `indexes/characters.json`, `indexes/timeline.json` (`last_appearance_chapter` vs current chapter `timeline_order`), `indexes/knowledge.json` (what the absent character does *not* witness while gone!), `indexes/setups.json`, `indexes/plotlines.json`, and linked `relationships/rel-*.md`.
- **Write / update (only during approved execution/modification, never during read-only analysis):**
  - **On exit:** Move `char-<slug>.md` from `characters/active/` to `characters/absent/` (never `characters/deceased/` and never delete!). Update `status` to the exact non-death state (`missing`, `absent`, `captured`, `departed`, `retired`, or `unknown`), update `file` path in `indexes/characters.json`, and append the departure milestone and off-page tracking notes to `## Lifecycle & history log`.
  - **On return:** Move `char-<slug>.md` from `characters/absent/` back to `characters/active/`. Update `status` to `"active"` (or `"injured"` if returning wounded), update `file`, `current_location`, and `last_appearance_chapter` in `indexes/characters.json`, log the return event in `events/evt-*.md` + `indexes/events.json`, and update `revisions/change-log.md`.

## Workflow

1. **Classify the exact non-death state (strict separation from death).** Never conflate "write out" or "vanish" with killing a character. Choose the exact controlled state from `indexes/characters.json`:
   - `absent` — temporarily off-page for known, mundane reasons (travel, distance, parallel plot, time skip).
   - `missing` — whereabouts unknown to other characters (and optionally to the reader); active mystery or dread.
   - `captured` — detained, imprisoned, or coerced; agency constrained off-page or in isolated scenes.
   - `departed` — deliberately left the setting, faction, or circle; alive and potentially returnable.
   - `retired` — narrative role concluded peacefully; alive in the world (optional cameos/mentions).
   - `unknown` — fate intentionally left open (`canon_status: "deliberately_ambiguous"`).
   *(If other characters believe the person died without proof, or a fake death is involved, hand off to `$character-death-legacy` for `presumed_dead` governance!)*
2. **Audit unresolved obligations and cast replacements at exit.** Check `indexes/plotlines.json`, `relationships/`, and `indexes/setups.json`:
   - What promises, debts, secrets, jobs, keys, or emotional loose ends remain open when they leave?
   - Who absorbs their vacant role (a replacement coworker, a sibling stepping in, an empty chair)? Show the friction of that gap rather than pretending nobody noticed.
3. **Maintain an off-page timeline while they are gone.** Time does not freeze off-stage. Record privately in `char-*.md` (under off-page log):
   - Where they went, how much calendar time elapsed (`indexes/timeline.json`), how they changed physically or psychologically (injuries, hair, money, hardened worldview, new alliances).
   - **Strict epistemic blind spot:** List major on-page events (`events/`) that occurred during their absence so they do *not* magically know those facts upon returning (`indexes/knowledge.json`).
4. **Calibrate reader memory and anticipation across the gap.** For absences spanning 40–150+ pages, select a deliberate reminder cadence:
   - **Warm anticipation (missing / expected return):** Plant 2–4 natural, unobtrusive echoes across the gap (an unopened letter, a habit someone still keeps for them, a rumor, a legal notice) logged in `indexes/setups.json` so the reader remembers them emotionally without telegraphing the exact return chapter.
   - **Cold shock (unexpected return):** Keep mentions sparse and oblique; when they walk back on page, deliver one concrete sensory anchor (voice cadence, scar, object, shared nickname) within the first two beats so the reader recognizes them cleanly without clumsy "As you know, I disappeared in Chapter 3" exposition.
5. **Stage the return around asymmetry.** People rarely return to the exact world they left. Dramatize three collisions on arrival:
   - What changed in the *returning* character off-page.
   - What changed in the *remaining* cast while they were gone (new loyalties, healed wounds, hardened resentment).
   - The immediate epistemic catch-up gap (they reference someone who died, ask a question that is now taboo, or assume an old alliance still holds).
6. **Execute file move and index sync.** Move `char-*.md` between `characters/active/` and `characters/absent/`, update `file`, `status`, `current_location`, `last_appearance_chapter`, and `indexes/knowledge.json`, and log the transition in `revisions/change-log.md`.

## Craft principles and decision rules

- **Never put an absent character in limbo freeze-frame.** If Marcus vanishes in Chapter 5 and returns 120 pages later in Chapter 19 wearing the exact same emotional state, haircut, and assumptions while everyone else aged a year, the return feels mechanical. Even a two-sentence material shift (thinner wrists, a regional phrasing picked up elsewhere, a quiet reluctance to explain where the cash came from) proves they lived real time off-page.
- **Distinguish reader knowledge from character knowledge during disappearances.** Decide upfront whether the reader knows *why* the character vanished (creating dramatic irony/dread while other characters search) or shares the cast's ignorance (creating mystery). Never wobble accidentally between the two.
- **A peaceful retirement or departure is a complete craft choice.** Not every exiting mentor, ex-partner, or witness needs a tragic ending or dramatic comeback. Letting a character move to another city (`departed`) or step out of the story peacefully (`retired`) makes the novel's world feel larger than the protagonist's immediate crisis.
- **Replacements should cast a shadow.** When a new character fills a vanished character's role, let small awkward contrasts—using a different mug, mispronouncing a regular's name, failing to understand an old joke—keep the absent character's imprint alive.
- **Keep off-page rescues and escapes plausible.** If a `captured` or `missing` character returns, their explanation (even if partially withheld as a new secret!) must obey established `world/rules/`, `locations.json` distances, and `timeline.json` elapsed time.

### Exit state -> Directory, Reader Signal & Return Strategy

| State | Directory | Reader signal during gap | Return requirement |
|-------|-----------|--------------------------|--------------------|
| `absent` | `characters/absent/` | Known off-page reason; brief letters/calls optional | Re-sync elapsed time & missed events |
| `missing` | `characters/absent/` | Unresolved gap, search friction, or uneasy silence | Plausible off-page trail + changed interiority |
| `captured` | `characters/absent/` | Constrained agency; ransom/silence/captivity scenes | Physical/psychological toll (`$character-physical-state`) |
| `departed` | `characters/absent/` | Deliberate boundary; life goes on elsewhere | Clear catalyst forcing re-crossing of paths |
| `retired` | `characters/absent/` | Warm/clean closure; rare mention or cameo | Only return if a genuine story need justifies reopening |
| `unknown` | `characters/absent/` | `canon_status: deliberately_ambiguous`; do NOT resolve silently | Return only on explicit user instruction |

## Gotchas

- **Conflating disappearance with death** -> moving a missing or departed character into `characters/deceased/` or marking them `confirmed_dead` -> corrupts continuity and violates canon safety; use `characters/absent/` and non-death statuses unless the user explicitly specifies death.
- **Stale `file` path after moving directory** -> moving `characters/active/char-marcus.md` to `characters/absent/char-marcus.md` without updating `"file"` in `indexes/characters.json` -> breaks `validate-project.py` and `reference-check.py` immediately; update both atomically.
- **Returning omniscience** -> a character gone for 100 pages walks back into Chapter 18 already knowing secrets revealed in Chapters 9–15 -> violates `indexes/knowledge.json`; audit every event during their absence and let them ask wrong questions or make outdated assumptions.
- **Reader amnesia after a 100-page absence** -> reintroducing a minor-to-mid-tier character with only a first name after 12 chapters of total silence -> forces readers to flip backward in confusion; plant light echoes during the gap OR anchor their return immediately with a crisp relational/sensory hook.
- **Forgotten obligations** -> removing a character who held a crucial key, legal custody, debt, or active subplot without transferring or suspending those edges -> leaves orphaned plotlines and dangling setups in `indexes/plotlines.json` and `indexes/setups.json`.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Confirm `file` path in `indexes/characters.json` points to the exact new directory (`characters/absent/` on exit, `characters/active/` on return), `status` matches the directory contract, no absent character accidentally speaks in intervening chapters, and no returning character exhibits knowledge omniscience.
- **Manual fallback checklist:**
  - Exact controlled status chosen (`missing`, `absent`, `captured`, `departed`, `retired`, `unknown`)—never conflated with `confirmed_dead`.
  - Off-page timeline notes account for elapsed time, aging/appearance, and events missed during the gap.
  - Unresolved obligations, possessions, and cast replacements are explicitly tracked.
  - Reminder beats or crisp re-entry anchors ensure the reader recognizes the returning character cleanly.

## Related skills

- `$character-death-legacy`: Owns confirmed deaths, presumed deaths (`presumed_dead`), fake deaths, and resurrections.
- `$character-introduction`: Owns a character's *first-ever* entrance into the novel (distinct from a return).
- `$timeline-chronology`: Reconciles off-page elapsed time, travel windows, and parallel chapter chronology.
- `$knowledge-state-tracking`: Audits what the absent character missed so they do not return omniscient.
- `$foreshadowing-payoff-ledger`: Tracks subtle reminder beats (`indexes/setups.json`) across a 100-page absence.
