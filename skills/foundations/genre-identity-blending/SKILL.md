---
name: genre-identity-blending
description: >
  Establishes a novel's primary genre, subgenres, target readership, literary
  ambition, and deliberate genre-blending or subversion contracts so reader
  expectations align cleanly. Use when positioning a hybrid or cross-genre book,
  choosing which contract dominates in a mashup, calibrating literary versus
  commercial register, or intentionally breaking genre rules without feeling
  accidental. Not for single-genre craft specifics (use the matching genre-*
  skill), premise testing (use novel-concept-premise), or marketing blurbs and
  comp positioning (use pitch-synopsis-blurbs and query-submission-packages).
---

# Genre Identity & Blending

Defines the novel's genre identity, subgenre placement, readership contract, literary ambition, and deliberate blending or subversion rules so every subsequent plotting, pacing, and prose choice reinforces one coherent experience rather than pulling against competing conventions.

## When to use

- Identifying the primary genre, secondary genres, and subgenre positioning of a new or evolving novel (`creation` / `development`).
- Designing a cross-genre mashup (e.g., noir sci-fi romance, gothic legal thriller, comic historical tragedy) where conflicting genre contracts must be arbitrated explicitly.
- Deliberately subverting a genre expectation (e.g., a whodunit with an unpunished culprit, a romance without a conventional HEA, an anti-heroic fantasy) so the break feels intentional and earned rather than broken.
- Calibrating narrative ambition and readership register (literary, upmarket, commercial, YA/crossover, experimental) without collapsing literary depth and genre pleasure into false opposites.

**When not to use:** Once the genre contract is chosen, hand off single-genre execution craft to the matching `skills/genre/genre-*` skill(s) (loading at most 2–3). Hand off premise viability to `$novel-concept-premise`, thematic inquiry to `$theme-and-meaning`, and external comp-title pitch copy to `$pitch-synopsis-blurbs` or `$query-submission-packages`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STYLE-GUIDE.md`, and `CANON.md`.
- **Write / update (for `creation` / approved `development`, never during read-only `analysis`):**
  - `PROJECT.md` — `primary_genre` and `subgenres` frontmatter fields.
  - `CREATIVE-BRIEF.md` — genre contract, literary ambition, and explicit subversion rules under story promises / constraints.
  - `STYLE-GUIDE.md` — tonal register boundaries informed by the chosen genre contract.
  - `decisions/dec-NNN.md` — log intentional genre pivots or deliberate breaking of core reader expectations.

## Workflow

1. **Audit what the premise already promises.** Inspect `CREATIVE-BRIEF.md` for emotional temperature, plot engine, prose ambition, and reader appetite. A bleak character study with a murder inside it is not automatically a fair-play whodunit.
2. **Assign a strict genre hierarchy (never an unweighted mashup).** Name:
   - **One Primary Genre** (governs the core emotional contract and ending satisfaction),
   - **Zero to Two Secondary Genres** (contribute plot engines, milieu, or relational arcs),
   - **Tonal / Aesthetic Textures** (influences like gothic atmosphere or noir diction that color the surface without hijacking structure).
3. **Arbitrate colliding contracts explicitly.** Use the contract matrix below to decide which genre wins on ending obligations, pacing cadence, epistemic fairness, violence/intimacy tone, and moral temperature.
4. **Design deliberate subversions with clear signaling.** Whenever the author chooses to break a pillar of their primary genre, specify how the novel will signal its real contract early so readers experience deliberate surprise or tragedy rather than betrayal by careless craft.
5. **Calibrate readership and literary ambition.** Establish age category (adult, YA, crossover), narrative register (spare literary realism, propulsive commercial thriller, lush gothic, experimental), and prose complexity — documenting both in `CREATIVE-BRIEF.md` and `STYLE-GUIDE.md`.
6. **Hand off cleanly to specialist `genre-*` skills.** Recommend the exact 1–3 `skills/genre/genre-*` skills to load during plotting and drafting, explicitly noting which rules from those skills are honored and which are intentionally overridden by user intent.

## Craft principles and decision rules

### Contract arbitration matrix for blended genres

When two genres collide, decide ownership row by row instead of averaging them into mush:

| Narrative axis | Question to decide | Example: Noir Sci-Fi Romance |
|----------------|--------------------|------------------------------|
| **Core emotional question** | What must resolve for the ending to feel true? | Romance governs relational truth OR Noir governs moral compromise (pick one!) |
| **Plot engine** | What drives chapter-to-chapter urgency? | Noir investigation & double-crosses |
| **World & rules** | What provides external constraints and wonder? | Sci-fi speculative systems (hard limits, social fallout) |
| **Epistemic contract** | Must clues be fair-play, or is paranoia subjective? | Fair-play clues on the case; psychological ambiguity on motives |
| **Ending contract** | HEA/HFN, bittersweet survival, tragic fall, or open ambiguity? | Explicit choice recorded in `CREATIVE-BRIEF.md` (e.g., bittersweet HFN amidst institutional rot) |

### Decision rules

- **Never blend more than three active genre engines.** A "cozy cyberpunk grimdark historical romance satire" leaves readers with zero stable gravity. Fold extras down into texture or cut them.
- **Honor reader contracts — or break them on purpose, early.** Breaking romance's HEA/HFN expectation or mystery's fair-play clue rule is completely legitimate in literary, tragic, or subversive fiction, *provided* the prose, framing, and tonal promises signal that this book plays by darker or more ambiguous rules.
- **Literary ambition is orthogonal to genre.** Crime, science fiction, fantasy, horror, historical fiction, and romance can operate at full literary depth. Never advise "stripping out genre elements" to make a novel serious, and never advise "dumbing down prose" to make a genre novel readable.
- **Respect explicit user subversions over textbook conventions.** User intent (`CREATIVE-BRIEF.md`) always outranks default genre templates. Record every intentional subversion explicitly so downstream `genre-*` skills reinforce it instead of "fixing" it back to convention.

## Gotchas

- **50/50 tonal cancellation in mashups** -> alternating slapstick comedy and earnest grief or cozy warmth and nihilistic horror without a unifying governing voice -> assign one primary tonal register and force secondary genres to bend to its gravity.
- **Accidental genre mislabeling** -> calling a psychological character drama a "mystery" just because a death occurs, then frustrating readers who expect clues and deduction -> distinguish *genre engine* (what structures reader expectation) from *story element* (a crime or romance occurring inside another genre).
- **Surprise subversion that reads as amateur execution** -> promising a fair-play mystery or conventional romance for 280 pages, then abandoning the payoff at the end without thematic or tonal preparation -> plant tonal honesty and thematic foreshadowing from the opening chapters.
- **Loading five `genre-*` skills simultaneously** -> contradictory pacing and convention rules bloat context and produce confused prose -> cap active specialist genre loads at 1 primary + 1–2 secondary skills.
- **Conflating YA with "simpler writing"** -> talking down to adolescent readers or misclassifying an adult novel with a young protagonist as YA -> judge category by coming-of-age threshold focus, voice framing, and thematic lens, not protagonist age alone.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/validate-project.py <project-dir>` to verify `PROJECT.md` frontmatter (`primary_genre`, `subgenres`) and anchor files.
- **Manual fallback checklist:**
  1. Exactly one primary genre is designated, with at most two active secondary genre engines.
  2. Every collision between blended genres has an explicit winner on ending contract, tone, pacing, and epistemic rules.
  3. Any intentional subversion of genre convention is documented in `CREATIVE-BRIEF.md` with early reader-signaling strategy.
  4. Target readership and narrative register match `STYLE-GUIDE.md` without treating literary depth and genre craft as opposites.
  5. Downstream `genre-*` skill handoffs are named cleanly.

## Related skills

- `$novel-concept-premise`: tests the core premise and dramatic engine before or alongside genre positioning.
- `$theme-and-meaning`: ensures genre subversions serve genuine thematic inquiry rather than shock value.
- `$narrative-voice-style`: translates genre register and literary ambition into concrete prose voice rules in `STYLE-GUIDE.md`.
- `$pitch-synopsis-blurbs`: converts finalized genre positioning into reader-facing pitches and blurbs.
- Matching `genre-*` skills (e.g., `$genre-literary-fiction`, `$genre-crime-noir`, `$genre-fantasy`, `$genre-romance`, `$genre-science-fiction`): own single-genre craft mechanics once the contract is set.
