# Character Lifecycle Transition Playbooks

## Contents

- [Playbook A: New character introduction with long-arc payoff](#playbook-a-new-character-introduction-with-long-arc-payoff)
- [Playbook B: Long disappearance, absence, and return](#playbook-b-long-disappearance-absence-and-return)
- [Playbook C: Devastating death and posthumous legacy](#playbook-c-devastating-death-and-posthumous-legacy)
- [Directory and index state transition table](#directory-and-index-state-transition-table)

## Playbook A: New character introduction with long-arc payoff

*Use when introducing a new character mid-novel who will bond deeply with the cast, harbor a secret or betrayal, or carry major late-book weight.*

1. **Cast & voice distinctness check (Wave 1):** Read `indexes/characters.json` summaries to verify the new character does not duplicate an existing cast member's narrative function, name sound/initials, or verbal cadence. Mint immutable `char-<slug>`.
2. **Design layered foundations:**
   - Profile (`characters/active/char-<slug>.md`): concrete physical traits, possessions, psychology (`desire` vs `need`, contradictions, moral limits), and distinct speech fingerprint (`$character-voice-mannerisms`).
   - Independent relationship record (`relationships/rel-*.md`) for each meaningful pairing — starting baseline, tension points, and trajectory.
   - Secret & foreshadowing architecture: log hidden motives in `indexes/knowledge.json` (`state: concealing`, `reader_knows_at_order: null` until revealed) and plant subtle, fair early cues in `indexes/setups.json` (so a late betrayal or sacrifice feels inevitable in hindsight, never tacked on).
3. **Check retroactive continuity (if introduced mid-novel):** Ask: *if this character already lived in this city/unit/family, why didn't earlier chapters mention them?* Either establish a clean reason they arrive now, or run `$change-impact-analysis` if the user wants to seed an earlier mention in Chapters 1–3 (`first_mention_chapter`).
4. **Stage the entrance (Wave 2):** Draft via `$workflow-write-chapter` + `$character-introduction`. Establish sensory specificity and active behavior first; withhold backstory exposition until earned.
5. **Sync (Wave 3):** Set `status: introduced` (or `active`), `introduction_chapter`, `introduction_order`, and `last_appearance_chapter` in `indexes/characters.json`. Verify with `scripts/continuity-audit.py`.

## Playbook B: Long disappearance, absence, and return

*Use when a character vanishes, is captured, departs, or drops off-page for dozens or hundreds of pages before returning.*

1. **Departing phase:**
   - Choose the exact controlled state (`missing`, `absent`, `captured`, `departed`, `presumed_dead`, or `retired`) — never lazily mark them `confirmed_dead` if they will return unless an actual resurrection rule applies.
   - Move profile from `characters/active/` to `characters/absent/` and update `file` + `status` in `indexes/characters.json`.
   - Record the departure event (`events/evt-*.md`) and update `indexes/knowledge.json`: what each remaining character *believes* happened (`unaware`, `mistaken`, `suspects`).
   - Plant 1–2 subtle off-page echo setups in `indexes/setups.json` (an unanswered letter, a possession left behind, an institutional search) if the absence should stay emotionally alive without over-telegraphing the return.
2. **Off-page reality tracking (while absent):**
   - Keep a compact off-page timeline block inside `characters/absent/char-*.md` (or a dedicated `timelines/track-*.md`): elapsed time, physical changes (injuries, scars, aging, weight loss, new skills/possessions), and psychological shifts experienced away from the main POV.
3. **Return phase:**
   - Verify elapsed time and travel feasibility via `$timeline-chronology`.
   - Model relational asymmetry via `$relationship-evolution`: returning characters never step back into frozen relationships; those left behind moved on, grieved, hardened, or kept secrets.
   - Move profile back from `characters/absent/` to `characters/active/`, set `status: active` (or `injured`), update `current_location`, `physical_traits` / `active_injuries`, and `last_appearance_chapter`.
   - Draft the return chapter via `$workflow-write-chapter`, then run `scripts/continuity-audit.py` and `scripts/timeline-check.py`.

## Playbook C: Devastating death and posthumous legacy

*Use when killing off an established character so the loss lands with genuine weight and permanent narrative consequences.*

1. **Authorization & earned-death gate (Wave 1):**
   - Confirm explicit Level 1–2 user authorization; log `decisions/dec-NNN.md`.
   - Evaluate against the 10-point death rubric (`$character-death-legacy`): classification (confirmed vs presumed vs ambiguous vs fake, witnessed vs off-page), narrative transformation, fair setup/vulnerability, emotional investment, practical/legal/investigative fallout (`$narrative-events-consequences`), and posthumous legacy.
   - Run `$change-impact-analysis` (`revisions/chg-NNN.md`) if any already-written later chapters or planned plotlines assume the character lives.
2. **Build the survivor cascade BEFORE drafting:**
   - In `indexes/knowledge.json`, map exact `learned_at_order` and `source_channel` for every connected survivor so absent allies remain `unaware` until news plausibly reaches them.
   - Map grief/guilt/rage/relief ripples for each survivor (`$human-emotional-realism`) — avoid identical uniform mourning; give each relationship its own jagged reaction.
   - Identify unresolved practical threads: body recovery, witnesses, investigation/law, possessions/estate, promises left unkept.
3. **Draft with restraint (Wave 2):**
   - Execute via `$workflow-write-chapter` paired with `$irony-ambiguity-restraint` and `$human-emotional-realism`. Ground devastation in concrete detail, physical shock, silence, and interrupted mundane expectations rather than inflated melodrama.
4. **Archive and lock continuity (Wave 3):**
   - Move `char-<slug>.md` to `characters/deceased/char-<slug>.md` (NEVER delete). Append a `## Posthumous legacy` section tracking ongoing influence (memories, letters, debts, reputation).
   - Update `indexes/characters.json`: `status: "confirmed_dead"`, `file: "characters/deceased/char-<slug>.md"`, `death_chapter`, `death_order`, `death_type`.
   - Update `relationships.json`, `events.json`, `plotlines.json`, `knowledge.json`, and `revisions/change-log.md`.
   - Run `scripts/validate-project.py --strict`, `scripts/continuity-audit.py`, and `scripts/reference-check.py`.

## Directory and index state transition table

| `status` value | Required directory | Allowed future appearances |
|----------------|--------------------|----------------------------|
| `planned`, `unintroduced` | `characters/active/` | Mentions only (`first_mention_chapter`) until introduced |
| `introduced`, `active`, `injured`, `resurrected` | `characters/active/` | Full on-page presence (respect `active_injuries` and `resurrection_order`) |
| `missing`, `absent`, `captured`, `presumed_dead`, `retired`, `departed`, `unknown` | `characters/absent/` | Flashbacks, intentional off-page POV/captivity, letters/reports, or explicit return |
| `confirmed_dead` | `characters/deceased/` | Strictly flashbacks (`is_flashback: true`), memories, recordings, letters, corpse, or rule-governed ghosts |
