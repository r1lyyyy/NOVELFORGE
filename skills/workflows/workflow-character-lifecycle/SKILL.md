---
name: workflow-character-lifecycle
description: >
  Orchestrates cross-cutting character lifecycle operations — introducing a new
  character, executing a long disappearance, capture, departure, or return, or
  executing an earned character death, presumed death, or posthumous legacy —
  across character profiles, directories (active, absent, deceased), relationships,
  plotlines, knowledge ledgers, manuscript chapters, and continuity audits. Not
  for routine chapter drafting (use workflow-write-chapter) or isolated character
  profile creation (use character-creation).
---

# Workflow: Character Lifecycle

Coordinates the high-stakes, cross-subsystem transitions in a character's narrative life so major cast changes ripple realistically through every corner of the novel rather than happening in a vacuum. A character introduction reshapes group dynamics and foreshadowing; a 100-page disappearance requires off-page time accounting and changed relationships on return; a devastating death demands explicit authorization, realistic grief and institutional fallout, delayed knowledge propagation across absent survivors, and permanent historical preservation in `characters/deceased/` (never deletion).

## When to use

- **Introduction + longitudinal arc:** Introducing a major new character into an ongoing novel (especially one with a hidden agenda, deepening bond, betrayal, or eventual exit).
- **Long absence / disappearance / capture / departure / return:** Taking a character off-page across many chapters (`missing`, `absent`, `captured`, `presumed_dead`, `departed`, `retired`) and/or staging their return.
- **Death / presumed death / fake death / authorized resurrection:** Killing off an established character (`confirmed_dead`), faking or ambiguating their death (`presumed_dead` / `unknown`), or orchestrating a rule-bound resurrection (`resurrected`).

**When not to use:** Hand off drafting a single standalone character bio without narrative integration to `$character-creation`, routine chapter drafting with no lifecycle transition to `$workflow-write-chapter`, and general non-character retcons (timeline/location/world-rule edits) to `$change-impact-analysis`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CANON.md`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/plotlines.json`, `indexes/knowledge.json`, `indexes/setups.json`, `indexes/timeline.json`, target character's `characters/*/char-*.md`, linked `relationships/rel-*.md`, and surrounding manuscript chapters.
- **Write / update (ONLY after required authorization gates pass):**
  - Character profile created or moved between `characters/active/`, `characters/absent/`, and `characters/deceased/` — **NEVER deleted**; `char-*` ID stays permanently immutable.
  - `indexes/characters.json` (`status` from the 14 controlled states, `file` path updated, `introduction_chapter`/`order`, `death_chapter`/`order`/`death_type`, `resurrection_chapter`/`order`).
  - `relationships/rel-*.md` + `indexes/relationships.json` (new links or grief/estrangement/betrayal updates).
  - `plotlines/plot-*.md`, `events/evt-*.md`, `indexes/knowledge.json` (especially delayed discovery!), `indexes/setups.json`, `decisions/dec-NNN.md`, `revisions/chg-NNN.md`, `revisions/change-log.md`.
  - Target manuscript chapter(s) via `$workflow-write-chapter` or `$workflow-revise-chapter`.

## Workflow

1. **Classify the exact lifecycle operation and check safety gates.**
   - Distinguish **Removal** (`absent`, `missing`, `captured`, `departed`, `retired`, `presumed_dead`) from **Death** (`confirmed_dead`) — never conflate them.
   - **Hard authorization gate:** Never move an established character to `confirmed_dead` or `resurrected` without explicit Level 1–2 user instruction. If the user is brainstorming ("what if we kill Marcus?"), stay in `analysis` mode and tag all concepts `proposed`.
   - Confirm stable `char-*` ID (existing or newly minted kebab-case ID).
2. **Wave 1 — Architecture, psychology & ripple trace.**
   - **For Introduction:** Run `$character-creation` (including cast-duplication check) -> `$character-psychology` -> `$character-voice-mannerisms` -> `$relationship-architecture` -> `$plot-architecture` (plus `$betrayal-and-loyalty`, `$character-secrets-knowledge`, `$foreshadowing-payoff-ledger` if carrying a hidden arc).
   - **For Absence / Return:** Run `$character-disappearance-return` -> `$timeline-chronology` (account for off-page elapsed time and aging/change) -> `$relationship-evolution` -> `$foreshadowing-payoff-ledger` -> `$change-impact-analysis` (if modifying existing chapters).
   - **For Death / Exit:** Run `$canon-management` (log `decisions/dec-NNN.md`) -> `$character-death-legacy` (10-point earned-death evaluation) -> `$human-emotional-realism` -> `$narrative-events-consequences` (witnesses, body, legal/practical/estate fallout) -> `$change-impact-analysis` -> `$relationship-evolution`.
3. **Map the epistemic and relational ripple schedule.**
   - Before drafting a single line of prose, update or plan `indexes/knowledge.json`: who witnesses the entrance/disappearance/death directly (`learned_at_order = T`), who learns later by letter/rumor/police (`learned_at_order > T`), and who remains `unaware` or `mistaken` (e.g., believing a `presumed_dead` character is gone forever).
   - Identify every linked `relationships/rel-*.md` record whose dynamic transforms immediately or on delayed discovery.
4. **Wave 2 — Manuscript execution.**
   - Draft the new entrance, disappearance, return, or death chapter using `$workflow-write-chapter` (adding `$character-introduction` for entrances, `$irony-ambiguity-restraint` + `$human-emotional-realism` for devastating deaths) — or revise an existing chapter surgically via `$workflow-revise-chapter`.
5. **Wave 3 — Directory transition, index sync & audit.**
   - Move the character file to match the exact controlled lifecycle directory:
     - `characters/active/` -> `planned`, `unintroduced`, `introduced`, `active`, `injured`, `resurrected`.
     - `characters/absent/` -> `missing`, `absent`, `captured`, `presumed_dead`, `retired`, `departed`, `unknown`.
     - `characters/deceased/` -> `confirmed_dead` (retain full history + `posthumous_legacy` notes).
   - Sync `indexes/characters.json` (`file` field matches moved path!), `events.json`, `relationships.json`, `knowledge.json`, `plotlines.json`, `setups.json`, and `revisions/change-log.md`.
   - Run `$continuity-auditing` + `scripts/validate-project.py` + `scripts/continuity-audit.py` + `scripts/timeline-check.py`.

## Controlled lifecycle routing map

| Transition | Primary craft skills | Directory move | Mandatory ripple check |
|------------|---------------------|----------------|------------------------|
| **Introduce new character** | `$character-creation`, `$character-psychology`, `$character-introduction`, `$relationship-architecture` | Create in `characters/active/` | Cast-duplication check; `introduction_order` set; initial `knowledge.json` & `setups.json` entries |
| **Long absence / disappearance** | `$character-disappearance-return`, `$timeline-chronology`, `$relationship-evolution` | `active/` -> `absent/` | Off-page timeline reality; how remaining cast interprets absence (`knowledge.json`); planted return breadcrumbs |
| **Return after long absence** | `$character-disappearance-return`, `$relationship-evolution`, `$human-emotional-realism` | `absent/` -> `active/` | Elapsed time, age/scar/habit changes, mismatched expectations, secrets accumulated off-page |
| **Confirmed death** | `$character-death-legacy`, `$human-emotional-realism`, `$narrative-events-consequences` | `active/` or `absent/` -> `deceased/` | User authorization (`dec-NNN.md`); delayed discovery schedule; body/legal/estate fallout; zero post-`death_order` living appearances |
| **Presumed / fake / ambiguous death** | `$character-death-legacy`, `$character-disappearance-return`, `$knowledge-state-tracking` | `active/` -> `absent/` (`presumed_dead` or `unknown`) | Distinct ground truth vs survivors' `mistaken` state; register in `CANON.md` if `deliberately_ambiguous` |

## Gotchas

- **Deleting a dead character's file or stripping their relationships** -> destroys historical continuity, breaks earlier chapter references, and erases posthumous resonance -> ALWAYS move to `characters/deceased/` with `status: confirmed_dead`, keep all `rel-*` records intact (updating `current_status`), and preserve `char-*` ID forever.
- **Forgetting to update the `file` field in `indexes/characters.json` after moving directories** -> breaks `scripts/validate-project.py` and `reference-check.py` immediately -> update `characters.json` `file` path in the same step as moving the Markdown file.
- **Instant telepathic grief across the cast** -> distant characters mourn an off-page death before any message could travel -> build the delayed-discovery table in `indexes/knowledge.json` before drafting follow-up chapters.
- **Returning a long-absent character completely unchanged** -> a character gone for six months or 150 pages walks back into Chapter 19 acting like they stepped out for coffee -> track off-page elapsed time, new habits/wounds, and shifted relationships via `$character-disappearance-return`.
- **Treating a brainstorming query as death authorization** -> user asks "could killing Elena raise the stakes?" and agent moves `char-elena.md` into `characters/deceased/` -> stay in `analysis` mode (`proposed`) until explicit approval is logged in `decisions/dec-NNN.md`.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/validate-project.py <project-dir> --strict
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Verify exit code `0`: zero pre-introduction appearances, zero post-death living violations, zero broken `file` links after directory moves, and zero epistemic leaks.
- **Manual fallback checklist:**
  - Character directory (`active/`, `absent/`, `deceased/`) matches exact controlled `status` in `indexes/characters.json`.
  - No character record, relationship record, or historical event was deleted.
  - Authorization (`decisions/dec-NNN.md`) and impact memo (`revisions/chg-NNN.md`) exist for any death, resurrection, or retroactive insertion.
  - Delayed discovery states are logged in `indexes/knowledge.json` for every affected survivor/ally.

## Resources

- Read `references/lifecycle-transition-playbooks.md` for step-by-step execution playbooks across three high-complexity transitions: (A) New Character with Hidden Betrayal & Long Arc, (B) 100-Page Disappearance & Return, and (C) Devastating Death & Posthumous Legacy.

## Related skills

- `$character-creation`: creates canonical character biographies, traits, and cast-contrast checks.
- `$character-introduction`: crafts memorable, paced first appearances and controlled reader impressions.
- `$character-disappearance-return`: designs off-page absence arcs, captures, departures, and earned returns.
- `$character-death-legacy`: evaluates earned deaths, grief psychology, and posthumous resonance.
- `$change-impact-analysis`: maps downstream ripples when a lifecycle transition affects already-written chapters.
- `$knowledge-state-tracking`: enforces delayed discovery and mistaken-belief tracking after off-page transitions.
