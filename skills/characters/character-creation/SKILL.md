---
name: character-creation
description: >
  Invents and structures original characters from narrative need, creative briefs,
  or rough sparks, establishing biographies, physical anchors, signature possessions,
  and backstory while checking for cast duplication and phonetic collisions. Assigns
  immutable char-* IDs and creates synchronized character records in active project
  memory. Use when creating a new protagonist, antagonist, mentor, foil, or supporting
  figure, or expanding an ensemble. Not for deep inner conflict or sympathetic
  antagonist design (use character-psychology), staging a first on-page entrance
  (use character-introduction), or creating standalone relationship files
  (use relationship-architecture).
---

# Character Creation

Invents grounded, story-necessary characters and initializes their permanent canonical records without duplicating existing cast functions or bloating the ensemble. Every created character carries an immutable `char-*` identifier, concrete material anchors, and clear initial lifecycle status so downstream drafting, psychology, voice, and continuity skills inherit clean data.

## When to use

- Use when the user asks to invent a new character ("create a rival detective", "I need a sister who works at the harbor", "flesh out the antagonist's lawyer").
- Use when a plotline, scene, or worldbuilding institution requires a new named participant.
- Use during greenfield novel setup or mid-draft cast expansion (`creation` operation).

**When not to use:** Hand off psychological depth and desire/need conflict to `$character-psychology`, first on-page chapter entrances to `$character-introduction`, speech/behavioral fingerprints to `$character-voice-mannerisms`, and multi-character bond records to `$relationship-architecture`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, `indexes/characters.json` (full cast scan for duplicates, name collisions, and role gaps), `indexes/locations.json` (origin/current place validity), and relevant `world/culture/` or `research/` notes for era/regional naming accuracy.
- **Write / update (only on execution/creation, never during pure brainstorming):**
  - Create `characters/active/char-<slug>.md` following the project character profile layout.
  - Append a new entry to `indexes/characters.json` with immutable `id: "char-<slug>"`, `status: "planned"` (or `"unintroduced"` if already slotted into the world/outline), and `canon_status` (`"canon"`, `"tentative_canon"`, or `"proposed"`).
  - Update `STORY-BIBLE.md` cast overview (for major/recurring figures) and append a brief creation entry to `revisions/change-log.md`.

## Workflow

1. **Identify narrative pressure and creative mode.** Determine *why* this character needs to exist (story friction, thematic contrast, institutional necessity, emotional mirror, or user spark) and check active creative mode (`collaborative`, `director`, `autonomous`).
2. **Run cast duplication and collision audit.** Inspect `indexes/characters.json` (active, absent, and deceased) before inventing anything:
   - **Functional overlap:** Could an existing underused character fill this role better than adding a new face? If yes, flag the consolidation option to the user.
   - **Name & phonetic collision:** Check existing `name` and `aliases` for identical initials, near-rhymes, or syllable twins (e.g., `Maren` / `Marin` / `Martin`) in the same storyline.
   - **Visual/archetype overlap:** Avoid cloning age bracket, occupation, or signature trait of an adjacent cast member unless deliberate doubling is the point.
3. **Construct the core identity.** Build concrete material anchors before abstract labels:
   - Legal name, nicknames/aliases, age at story start, `birth_year` (aligned to `timelines/master-timeline.md` if absolute dates exist), occupation/social position, and `current_location`.
   - Observable physical anchors (3–5 durable traits: build, bearing, hands, scars, eye/hair color, grooming habits) that continuity can track across chapters.
   - 2–3 signature possessions or garments that imply history, class, habit, or practical utility.
   - Grounded backstory with ordinary texture (aborted ambitions, family obligations, mundane skills, unhealed grievances) rather than neat single-trauma origin formulas.
4. **Set initial psychological and voice seeds.** Capture concise starting points for surface want, primary tension, and register—leaving deep psychological architecture to `$character-psychology` and full linguistic fingerprinting to `$character-voice-mannerisms`.
5. **Assign immutable ID and initial lifecycle state.** Mint `char-<kebab-slug>` (`^[a-z]+-[a-z0-9]+(?:-[a-z0-9]+)*$`). Never change an ID later even if the character changes names or titles. Set `status` to `"planned"` (concept only) or `"unintroduced"` (exists in canon/outline, awaiting entrance)—never `"active"` before an actual on-page entrance unless importing an already-drafted manuscript.
6. **Persist and synchronize memory.** Write `characters/active/char-<slug>.md`, add the synchronized entry to `indexes/characters.json` (with exact relative `file` path), mark any invented unapproved choices `[ASSUMPTION]` or `canon_status: "proposed"` per creative mode, and log in `revisions/change-log.md`.

## Craft principles and decision rules

- **Build against the ensemble, not in a vacuum.** Every recurring character should complicate at least two existing characters or plotlines. If a character only interacts with the protagonist in isolation, check whether they are a real person with their own agenda or a walking plot dispenser.
- **Concrete material facts beat adjective lists.** Replace "striking, intimidating, sharply intelligent" with observable specifics: ink-stained knuckles, a tailored coat slightly frayed at the cuff, an unhurried habit of checking exit doors before sitting. Concrete details survive prose drafting without becoming cliché.
- **Give minor characters one sharp contradiction or preoccupation.** Even a two-scene clerk or witness feels human when they have an immediate off-plot concern (a dentist appointment, pride in a tedious filing system, distrust of out-of-towners) instead of acting as pure exposition furniture.
- **Backstory serves present behavior, not encyclopedic completeness.** Real people carry unresolved trivia, half-finished degrees, and mundane loyalties. Do not force every character to possess a dramatic childhood tragedy explaining every adult habit.
- **Respect cultural, historical, and setting accuracy.** Match names, ages, career tracks, and material possessions to `world/culture/`, `world/politics/`, or historical period notes; flag uncertain real-world occupational details for `$domain-research-protocol` rather than guessing.
- **Never auto-merge or silently promote.** If brainstorming in `collaborative` or `analysis` mode, present candidate profiles clearly labeled `proposed` rather than writing them straight to `canon`.

### Minimum viable profile by narrative tier

| Cast tier | Required anchors at creation | Defer until needed |
|-----------|------------------------------|--------------------|
| **Lead / POV** | Full identity, age/birth year, 4–5 physical anchors, possessions, social anchor, backstory skeleton, want/tension seed, location | Deep voice cadence (`$character-voice-mannerisms`), full arc map (`$character-arcs-transformation`) |
| **Major supporting / Antagonist** | Identity, age/role, 3–4 physical anchors, independent objective outside protagonist's plot, 2 cast links, location | Granular scene-level habits, exhaustive childhood timeline |
| **Recurring minor / Institutional** | Name, role, 2 distinct sensory/behavioral hooks, immediate preoccupation, location | Extended family tree, multi-chapter arc |

## Gotchas

- **Silent cast bloat** -> inventing a fresh character for every plot errand instead of checking existing cast -> always inspect `indexes/characters.json` first and ask whether an existing character can carry the function with stronger relational payoff.
- **Lookalike / soundalike names** -> picking default LLM favorites (`Elena`, `Marcus`, `Vance`, `Kael`, `Thorne`, `Mira`) that collide across chapters -> scan all `name` and `aliases` fields in `indexes/characters.json` for shared initials, rhymes, and overused stock names before finalizing.
- **Premature `active` status** -> setting `status: "active"` at creation before the character appears in any chapter -> breaks pre-introduction continuity checks; start at `planned` or `unintroduced` and let `$character-introduction` advance status on entrance.
- **Age and timeline arithmetic drift** -> inventing an age and a career history ("twenty years on the force" at age 34) that contradict `timelines/master-timeline.md` -> compute `birth_year` and career milestones explicitly against the story start year.
- **Dossier-only traits that never surface** -> writing 40 lines of trivia (favorite color, blood type, horoscope) with zero narrative leverage -> prioritize observable physical anchors, possessions, obligations, and friction points that change how scenes play.
- **Changing IDs after a name change** -> renaming `char-jane-doe` to `char-jane-smith` after a marriage or alias reveal -> breaks every relationship, event, and timeline reference; keep the original `id` immutable and update `name` / `aliases`.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Confirm zero schema errors, valid `char-*` ID regex, valid `status` (`planned` or `unintroduced`) and `canon_status`, matching `file` path in `indexes/characters.json`, and no age/birth-year contradictions.
- **Manual fallback checklist:**
  - `id` is unique, kebab-case (`char-*`), and matches the filename `characters/active/char-<slug>.md`.
  - No phonetic or role collision with existing entries in `indexes/characters.json`.
  - Physical description uses concrete observable anchors, not vague dramatic adjectives.
  - `age_at_story_start`, `birth_year`, and backstory timeline are arithmetically consistent.
  - `canon_status` reflects actual user authorization (`proposed` / `tentative_canon` if unapproved).

## Related skills

- `$character-psychology`: Deepens the character's want vs need, core flaws, contradictions, worldview, and antagonist intelligibility.
- `$character-introduction`: Orchestrates the character's first mention vs actual entrance into a chapter and transitions status to `introduced`/`active`.
- `$character-voice-mannerisms`: Builds the character's linguistic, cadence, humor, and physical mannerism fingerprint.
- `$relationship-architecture`: Creates standalone `relationships/rel-*.md` records anchoring the new character to existing cast members.
- `$domain-research-protocol`: Verifies occupational, legal, medical, or historical specifics implied by the character's biography.
