---
name: character-death-legacy
description: >
  Designs, evaluates, and records character deaths, presumed deaths, fake deaths,
  ambiguous fates, world-rule-permitted resurrections, survivor grief, investigative
  fallout, and posthumous legacy without ever deleting historical character records.
  Enforces strict user authorization before killing or resurrecting any established
  character. Use when planning or executing a character death, testing whether a
  death is earned versus cheap shock, archiving deceased records, or tracking
  posthumous echoes. Not for non-lethal absences or long disappearances (use
  character-disappearance-return) or general character creation (use character-creation).
---

# Character Death & Legacy

Governs one of fiction's highest-stakes irreversible transitions: evaluating whether a character's death is narratively earned, classifying its exact epistemic and causal form, executing realistic survivor grief and practical fallout, preserving historical canon forever in `characters/deceased/`, and tracking how the dead continue reshaping the living.

## When to use

- Use when the user asks to kill off a character, stage a presumed or fake death, design a sacrificial/accidental/murder/natural death, or plan a resurrection under established world rules (`removal`, `development`, `execution`).
- Use when evaluating whether a proposed death is earned and devastating versus cheap shock or lazy cast cleanup (`analysis`).
- Use when updating deceased status, archiving a character record to `characters/deceased/`, or mapping posthumous legacy (letters, recordings, memories, estate, reputation).

**When not to use:** Hand off non-lethal disappearances, captures, departures, or retirements to `$character-disappearance-return`, broader police/legal/scandal consequence chains to `$narrative-events-consequences`, and general human emotional craft outside death governance to `$human-emotional-realism`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, the target `characters/*/char-*.md`, `indexes/characters.json`, `indexes/relationships.json` + all connected `relationships/rel-*.md`, `indexes/plotlines.json`, `indexes/setups.json`, `indexes/knowledge.json`, `indexes/timeline.json`, and `indexes/world-rules.json` (mandatory before any resurrection or ghostly posthumous presence!).
- **Write / update (ONLY after explicit user instruction or authorization; NEVER mutate canon on unapproved proposals):**
  - **Unapproved brainstorm / suggestion:** Do NOT move files or alter `CANON.md`; record options strictly as `canon_status: "proposed"`.
  - **Approved `confirmed_dead`:** Log authorization in `decisions/dec-NNN.md` (if altering an established canon anchor or mid-draft plan). Move `char-<slug>.md` to `characters/deceased/` (**NEVER delete historical records**). Update `indexes/characters.json` (`status: "confirmed_dead"`, `file: "characters/deceased/char-<slug>.md"`, `death_chapter`, `death_order`, `death_type`). Record the death event in `events/evt-*.md` + `indexes/events.json`, update `indexes/knowledge.json` (staggered discovery!), update affected `relationships/rel-*.md`, and log in `revisions/change-log.md`.
  - **Approved `presumed_dead` / fake death:** Move `char-<slug>.md` to `characters/absent/` (NOT `characters/deceased/`!), set `status: "presumed_dead"`, record epistemic belief vs reality in `indexes/knowledge.json`, and preserve real whereabouts privately in the file.
  - **Approved `resurrected` (ONLY if `world/rules/` explicitly permits it):** Move `char-<slug>.md` from `characters/deceased/` to `characters/active/`, set `status: "resurrected"`, populate `resurrection_chapter` and `resurrection_order`, and **retain all prior `death_chapter`, `death_order`, `death_type`, and `death_history` permanently**.

## Workflow

1. **Enforce the authorization gate first.** Verify explicit user instruction or approval before killing or resurrecting any established character. If the user asks "what if we killed Marcus?" or an outline suggests a death without sign-off, run the evaluation in `analysis` mode and tag every artifact `canon_status: "proposed"`.
2. **Classify the death cleanly across four axes:**
   - **Origin:** Planned vs unplanned/emergent (emergent ideas still require user sign-off before canonizing).
   - **Certainty:** `confirmed_dead` (`characters/deceased/`) vs `presumed_dead` (`characters/absent/`) vs deliberately ambiguous (`status: "unknown"`, `canon_status: "deliberately_ambiguous"`, `characters/absent/`).
   - **Witnessing mode:** Reader-witnessed, character-witnessed, off-page (delayed confirmation via messenger/artifact/forensics), or ambiguous.
   - **Causal type & permanence:** `sacrificial`, `accidental`, `murder`, `combat`, `natural`, `illness`, `delayed_confirmation`, `fake_death`, permanent vs reversible (check `indexes/world-rules.json` before entertaining reversibility).
3. **Run the 10-point earned-vs-shock evaluation.** Assess narrative justification, fair foreshadowing (or deliberate thematic senselessness), concrete reader emotional investment, survivor relational ripples, practical/investigative fallout, knowledge delay, and posthumous resonance before drafting.
4. **Architect staggered discovery & varied human grief.** Map *who learns of the death, when, and through what channel* in `indexes/knowledge.json` so survivors never experience instant telepathic grief. Differentiate how each survivor reacts (numb task-focus, guilt over an unresolved fight, misplaced rage, secret relief, denial, delayed breakdown days later).
5. **Map practical, investigative, and posthumous consequences.** Account for the body, witnesses, institutional/legal response (hand off deep procedural webs to `$narrative-events-consequences`), inheritance/possessions redistribution (`$character-physical-state`), cancelled obligations, and lasting legacy channels (letters, voicemails, recordings, half-finished projects, distorted mythologizing of the dead).
6. **Execute archival move and full dependency sync.** Move `char-*.md` to `characters/deceased/` (for `confirmed_dead`) or `characters/absent/` (for `presumed_dead`), update `indexes/characters.json`, `events/`, `relationships/`, `indexes/knowledge.json`, `indexes/plotlines.json`, and `revisions/change-log.md`. Audit any already-written later chapters via `$change-impact-analysis` to guarantee no dead character walks or speaks post-`death_order`.

## Craft principles and decision rules

- **Never delete history.** A dead character's file is permanent historical memory. Archiving to `characters/deceased/` preserves their voice, relationships, secrets, and timeline for flashbacks, investigations, letters, and continuity audits.
- **Earned devastation beats shock-value cruelty.** A death hurts deeply when the character had active unfinished business, unresolved love or friction with survivors, and tangible presence on the page—not when they are introduced solely to be killed ("fridging") or eliminated to tidy a crowded cast.
- **Suddenness can be earned without neat foreshadowing—when thematically intentional.** Real life includes senseless accidents and sudden violence. If a novel intentionally rejects tidy foreshadowing to capture fragility or war's randomness, earn the death instead through *depth of prior characterization* and *unflinching aftermath*, never casual disposability.
- **Grief is rarely synchronized or cinematic.** Avoid lining up every survivor to weep eloquently over a grave. Real grief disrupts logistics: who cancels the phone plan, who keeps reaching to text them, who gets furious over a trivial errand, who feels guilty for feeling relieved.
- **Fake deaths and resurrections carry steep trust taxes.** Never execute a fake death by lying directly inside an omniscient narrator or cheating what the reader directly witnessed; plant honest loopholes (`presumed_dead`). Never resurrect a `confirmed_dead` character unless `world/rules/` established the mechanism beforehand and the return carries an irreversible cost so mortality stakes stay real.
- **Enforce strict posthumous appearance rules.** After `death_order`, a `confirmed_dead` character may appear *only* in `is_flashback: true` scenes, memories, pre-recorded letters/audio/video, physical remains, or world-rule-authorized supernatural manifestations.

### Quick confirmation & directory decision table

| Scenario | `status` | Directory | `death_chapter` / `death_order` | Allowed post-event live scenes? |
|----------|----------|-----------|---------------------------------|---------------------------------|
| Confirmed dead on page or verified off-page | `confirmed_dead` | `characters/deceased/` | Required | No (flashbacks, memories, remains, recordings, or rule-valid ghosts only) |
| Characters/reader believe dead; actually alive or unverified | `presumed_dead` | `characters/absent/` | `null` (record belief in `knowledge.json`) | Hidden survival scenes or reveal return |
| Deliberately left unresolved forever | `unknown` (`canon_status: deliberately_ambiguous`) | `characters/absent/` | `null` | Per user intent only; never "fix" |
| World-rule resurrection approved by user | `resurrected` | `characters/active/` | Retained in `death_history` + `resurrection_order` set | Yes, strictly after `resurrection_order` |

## Gotchas

- **Unauthorized character killing** -> deciding autonomously to kill an established mentor or side character "to raise the stakes" without user approval -> severe canon violation; always propose first with `canon_status: "proposed"` and wait for explicit authorization.
- **Deleting the character file on death** -> deleting `char-*.md` or removing the entry from `indexes/characters.json` after death -> erases continuity history and breaks every past event, relationship, and flashback check; always archive to `characters/deceased/`.
- **Telepathic grief** -> survivors in another city mourn or mention the death in Chapter 13 before anyone could have informed them -> always record discovery channels and timestamps in `indexes/knowledge.json`.
- **Ghostly continuity zombie** -> a `confirmed_dead` character accidentally speaks, moves, or appears in `present_characters` in a later non-flashback chapter -> fails `continuity-audit.py`; inspect all subsequent chapters and outlines immediately upon archiving.
- **Marking a fake death `confirmed_dead`** -> setting `confirmed_dead` when the author secretly plans a survival reveal -> breaks index truthfulness and misleads continuity checks; use `presumed_dead` in `characters/absent/` and track who believes them dead in `indexes/knowledge.json`.
- **Erasure of aftermath ("next-chapter reset")** -> killing a beloved character at the climax of Chapter 11 and writing Chapter 12 as cheerful plot business-as-usual -> hollows out the emotional core; map immediate practical, relational, and long-tail legacy ripples before drafting the next chapter.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Verify zero dead-character violations, zero unapproved proposals masquerading as canon, valid `characters/deceased/` (or `characters/absent/` for `presumed_dead`) file sync, and zero knowledge-omniscience leaks around discovery of the death.
- **Manual fallback checklist:**
  - Explicit user authorization confirmed (or strictly tagged `proposed` with zero canon mutations).
  - Classification across planned/unplanned, confirmed/presumed/ambiguous, witnessing mode, cause, and permanence is explicit.
  - Historical `char-*.md` preserved in `characters/deceased/` (never deleted) with `death_chapter`, `death_order`, and `death_type` populated.
  - Epistemic discovery chain logged so no survivor grieves before learning the news.
  - Practical, investigative, relational, and posthumous legacy effects mapped into downstream chapters and records.

## Resources

- Read [references/death-consequence-matrix.md](references/death-consequence-matrix.md) when evaluating earned-vs-shock quality across death types, mapping multi-layer grief/investigative/posthumous fallout, executing a `presumed_dead` or fake-death reveal cleanly, or governing a world-rule-permitted resurrection.

## Related skills

- `$character-disappearance-return`: Owns non-lethal absences, disappearances, captures, retirements, and returns.
- `$narrative-events-consequences`: Models institutional, legal, forensic, social, and reputation fallout of a death or murder.
- `$human-emotional-realism`: Grounds survivor grief, guilt, numbness, relief, and delayed sorrow in authentic psychology.
- `$knowledge-state-tracking`: Enforces staggered discovery of the death across characters (`indexes/knowledge.json`).
- `$relationship-evolution`: Updates surviving relationships reshaped by shared grief, blame, or severed loyalty.
- `$change-impact-analysis`: Traces downstream breakage if a newly approved death invalidates already-drafted later chapters.
