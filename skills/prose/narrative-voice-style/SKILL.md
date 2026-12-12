---
name: narrative-voice-style
description: >
  Establishes, audits, and preserves a novel's authorial voice, narrative voice,
  narrative distance, syntactic signature, and project style guide
  (STYLE-GUIDE.md) across long manuscripts. Use when defining a book's prose
  register, calibrating psychic distance, matching an existing manuscript's
  distinctive voice, fixing chapters that feel tonally off-model, or updating
  STYLE-GUIDE.md conventions. Not for sentence-level drafting mechanics (use
  prose-craft-composition), differentiating characters from each other (use
  voice-differentiation), POV epistemic reliability (use character-pov-reliability),
  or free indirect thought transitions (use interiority-free-indirect).
---

# Narrative Voice & Style

Defines and guards the distinctive linguistic identity of a novel—its authorial sensibility, narrative persona, psychic distance range, lexical boundaries, and `STYLE-GUIDE.md` rules—so Chapter 24 belongs unmistakably to the same book as Chapter 1.

## When to use

- Use at project setup or early drafting to codify POV, tense, narrative persona, psychic distance, punctuation/spelling rules, and diction boundaries in `STYLE-GUIDE.md`.
- Use when matching an author's existing voice in an imported manuscript or continuing a novel mid-draft (`continue writing`, `match my style`).
- Use when later chapters drift into generic polished narration, tonal inconsistency, or accidental shifts in narrative distance.

**When not to use:** Hand off general sentence mechanics and cadence drafting to `$prose-craft-composition`, separating distinct cast members' speech/thought fingerprints to `$voice-differentiation`, individual character linguistic profiles to `$character-voice-mannerisms`, POV selection and narrator unreliability mechanics to `$character-pov-reliability`, deep free indirect discourse craft to `$interiority-free-indirect`, and mechanical spelling/punctuation proofreading to `$copyedit-and-proofread`.

## Inputs and project memory

- **Read first (when a project exists):** `STYLE-GUIDE.md`, `PROJECT.md` (genre, subgenre, literary ambition, audience), `CREATIVE-BRIEF.md` (author's explicit voice preferences, stylistic constraints, or sample passages), `indexes/characters.json` (active POV characters and `voice_signature` fields), and 2–3 representative pages from `manuscript/chapters/` (the strongest voice anchor scenes, especially Chapter 1 and the most recently approved chapter).
- **Write / update:**
  - Create or update `STYLE-GUIDE.md` when establishing or refining project voice rules.
  - Log deliberate book-wide style shifts (e.g., tense change, persona adjustment, new banned clichés) in `revisions/change-log.md`.
  - Read-only when diagnosing voice drift in an existing chapter.

## Workflow

1. **Separate authorial voice from character-POV voice.** Identify what stays constant across the entire book (authorial sensibility: sentence-length appetite, irony tolerance, sensory bias, restraint level, punctuation norms) versus what shifts whenever the POV character changes (vocabulary, emotional blind spots, domain metaphors, social register).
2. **Extract an empirical voice fingerprint (if pages already exist).** Sample 500–800 words of author-approved prose and measure concrete traits:
   - Default psychic distance on the 1–5 scale (see `shared/writing-standards/voice-and-pov.md`: panoramic, social/observational, close observational, free indirect, raw stream).
   - Syntax profile: fondness for parataxis (short linked clauses) vs hypotaxis (layered subordination), fragment tolerance, em-dash/semicolon habits, dialogue-tag restraint.
   - Lexical altitude: plainspoken, clinical, baroque, vernacular, dryly ironic, lyric—and what words are *forbidden* because they break the book's spell.
   - Relationship to the reader: confiding, coolly detached, slyly humorous, urgent, retrospective/reflective.
3. **Codify actionable rules in `STYLE-GUIDE.md`.** Replace vague adjectives ("engaging, vivid, compelling") with testable constraints ("Close third-person past, default distance 3–4; plain Anglo-Saxon verbs; no semicolons; dry understatement in crisis; zero narrator editorializing on moral lessons"). Include 2–3 short benchmark sentences or reference passages if available.
4. **Define the allowed distance corridor.** Specify the book's home psychic distance and where it may intentionally pull back (panoramic time skips, historical framing) or push in (crisis, obsession, memory). Unannounced leaps across three distance levels read as sloppiness rather than style.
5. **Audit target scenes for voice drift.** Compare newly drafted or suspect chapters line-by-line against `STYLE-GUIDE.md` and the benchmark sample. Flag spots where the prose snaps back to generic LLM neutrality—over-explained motives, smoothed-out syntax, sudden lyrical inflation, or misplaced modernity.
6. **Preserve voice during revisions.** When editing for clarity or continuity, protect the author's deliberate eccentricities (unusual rhythm, terse dialogue, regional syntax, deliberate sparseness). Never "improve" a distinctive voice by sanding it into smooth workshop prose.

## Craft principles and decision rules

- **Voice is attention plus judgment, not ornamental diction.** Two narrators describing the same kitchen reveal voice through *what they notice first*, *what they omit*, and *the syntactic weight they give it*—not by swapping simple words for rare ones.
- **Style rules must exclude as much as they invite.** A useful `STYLE-GUIDE.md` names what this book *refuses* to do (e.g., no italicized direct thoughts, no present-participle openings in action beats, no pop-psychology jargon, no lyrical weather metaphors).
- **Match narrative distance to genre and emotional contract:**

| Narrative stance | Typical distance | Voice signature | Main risk |
|------------------|------------------|-----------------|-----------|
| Cool noir / procedural | 2–3 (observational to close) | Concrete surfaces, understatement, wry omission | Slipping into melodramatic interior monologues |
| Intimate literary realism | 3–4 (close to free indirect) | Perception colored by bias, quiet associative pivots | Drifting into omniscient narrator wisdom |
| Expansive historical / epic omniscient | 1–3 (panoramic to close) | Confident guiding persona, ironies of scale and time | Accidental head-hopping without a stable narrator persona |
| Unreliable first-person confession | 4–5 (close to raw interiority) | Self-justifying cadence, telling omissions, verbal tics | Making the narrator sound too self-aware or clinical |

- **Respect authorial idiosyncrasy over generic polish.** If the user's manuscript deliberately favors sparse Hemingwayesque declaratives, sinuous Jamesian clauses, blunt vernacular, or cool deadpan irony, calibrate every drafting and editing skill to *that* standard—even where it bends conventional grammar.
- **Lock multi-POV invariants.** In multi-POV novels, keep the *authorial architecture* coherent (punctuation, tense rules, narrative restraint, pacing philosophy) while shifting the *character lens* (diction, cadence, perceptual priorities) cleanly across POV breaks.

## Gotchas

- **Generic "good writing" homogenization** -> revising an edgy, sparse, or quirky voice until it sounds like polite literary magazine boilerplate -> destroys what made the book alive; always compare edits against benchmark passages from the manuscript before accepting changes.
- **Vague style guides** -> filling `STYLE-GUIDE.md` with meaningless aspirations (`immersive, atmospheric, emotionally resonant`) -> gives drafting passes zero enforceable guardrails; convert every trait into concrete do/don't rules.
- **Accidental narrator intrusion in close third** -> letting an outside authorial commentator slip in (`Little did he know the deal was already dead` or `Men like Arthur rarely forgive`) inside a tight third-limited chapter -> shatters psychic distance; keep observations strictly inside the POV's knowledge and idiom.
- **Anachronistic or off-register idioms** -> letting contemporary internet phrasing, corporate jargon, or therapy vocabulary (`boundaries`, `gaslighting`, `unpacking`, `processing`) infiltrate a historical, rural, or hardboiled voice -> breaks immersion instantly; list era/register exclusions in `STYLE-GUIDE.md`.
- **Voice decay after Chapter 5** -> starting a novel with a razor-sharp voice and gradually relaxing into default LLM smoothness over 50,000 words -> re-read `STYLE-GUIDE.md` and the benchmark passage before every drafting session.

## Verification

- **Automated (when Python and drafted prose exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/prose-audit.py <target-chapter-or-dir>
  ```
  Confirm `STYLE-GUIDE.md` is populated and no generic AI-slop lexical or cadence tics are diluting the project's voice.
- **Manual fallback checklist:**
  - `STYLE-GUIDE.md` states concrete rules for POV, tense, psychic distance range, lexical altitude, punctuation conventions, and explicit exclusions.
  - Compare 150 words from the target chapter side-by-side with 150 words from the manuscript's benchmark voice passage: do they sound written by the same author?
  - Every deliberate shift in psychic distance serves a narrative purpose rather than accidental head-hopping or narrator lecturing.
  - Evaluate qualitatively against Axis 1 (Voice fidelity) and Axis 9 (Genre calibration) of `shared/quality-rubrics/prose-evaluation-rubric.md`.

## Related skills

- `$prose-craft-composition`: Executes sentence-level syntax, rhythm, and economy inside the style contract.
- `$voice-differentiation`: Separates distinct character voices across the cast without breaking the book's authorial frame.
- `$character-pov-reliability`: Governs POV selection, perspective bias, and narrator reliability.
- `$interiority-free-indirect`: Manages smooth psychic distance transitions and free indirect discourse.
- `$anti-slop-craft`: Strips default generic phrasing that erodes a distinctive voice.
- `$copyedit-and-proofread`: Enforces spelling, punctuation, and mechanical consistency recorded in `STYLE-GUIDE.md`.
