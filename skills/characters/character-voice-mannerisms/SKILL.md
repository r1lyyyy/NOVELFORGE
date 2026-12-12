---
name: character-voice-mannerisms
description: >
  Builds and maintains an individual character's linguistic, cognitive, and physical
  behavioral fingerprint: vocabulary, education and occupational register, sentence
  length and cadence, regional or age speech patterns, slang and profanity thresholds,
  verbal habits, humor, emotional expression, and distinct physical mannerisms. Use
  when designing how a character talks and moves or fixing generic, interchangeable
  dialogue for a specific person. Not for cross-cast voice contrast audits (use
  voice-differentiation), regional dialect or multilingual rendering (use
  dialect-multilingual-speech), or scene-level conversation flow (use
  natural-dialogue-craft).
---

# Character Voice & Mannerisms

Gives each character an unmistakable spoken, cognitive, and physical signature rooted in who they are—class, work, education, age, temperament, and defensive habits—rather than relying on cartoon catchphrases or generic bodily clichés.

## When to use

- Use when defining how an individual character talks, thinks, jokes, dodges conflict, and moves (`development` or `creation` follow-up).
- Use when a character's dialogue or interiority sounds like the narrator's voice or generic eloquent LLM prose.
- Use before drafting a POV chapter or dialogue-heavy scene to lock in a character's exact verbal and physical tells.

**When not to use:** Hand off cast-wide contrast auditing across multiple characters to `$voice-differentiation`, phonetic/regional dialect and multilingual code-switching to `$dialect-multilingual-speech`, scene-level dialogue rhythm and subtext to `$natural-dialogue-craft` and `$dialogue-subtext-conflict`, and authorial narrative style to `$narrative-voice-style`.

## Inputs and project memory

- **Read first (when a project exists):** `STYLE-GUIDE.md` (overall diction boundaries, profanity/dialect policy, POV distance), the target `characters/*/char-*.md` (biography, psychology, education, occupation), `indexes/characters.json` (compare existing `voice_signature` fields so this character doesn't duplicate a neighbor), and 1–2 existing `manuscript/chapters/ch-*.md` appearances if the character has already spoken on page.
- **Write / update (only during development/modification, never during read-only analysis):**
  - Update `## Voice, speech, and mannerisms` in `characters/*/char-*.md`.
  - Sync a concise 1–2 line `voice_signature` summary in `indexes/characters.json`.
  - Log canon voice adjustments in `revisions/change-log.md` if modifying an already-drafted character's speech baseline.

## Workflow

1. **Derive voice from lived history, not gimmicks.** Read the character's age, schooling, work, social mobility, region, and defensive habits from `char-*.md`. Ask what environments trained them to speak the way they do (hospital shift handoffs, courtroom cross-examination, crowded family kitchens, solitary rural childhood).
2. **Build the six-axis linguistic profile.** Define concrete parameters (with 2–3 sample lines):
   - **Lexical field & metaphors:** What domain supplies their instinctive comparisons (machinery, finance, cooking, liturgy, sports, bureaucracy, anatomy)?
   - **Syntax & sentence architecture:** Short declarative bursts, layered qualifications, self-interruptions, run-on explanations, dropped subjects, or formal precision?
   - **Register & politeness range:** Contraction frequency, profanity comfort (and what kind—mild, crude, religious, clinical), honorifics, slang currency for their generation.
   - **Conversational strategy:** How do they hold or surrender the floor? (Answers literally, deflects with a question, jokes past vulnerability, over-explains when nervous, lets silence force the other person to talk.)
   - **Humor & emotional expression:** Dry understatement, cruel teasing, self-deprecation, literal-mindedness, loudness when scared, eerie calm when furious.
   - **Verbal blind spots & tics (used sparingly):** One subtle structural habit—never a sitcom catchphrase repeated every page.
3. **Define register shifts across three pressure states.** Map how the voice mutates in: (a) relaxed/private company, (b) guarded/institutional settings, and (c) cornered, exhausted, or furious moments.
4. **Design concrete physical mannerisms.** Pick 3–4 character-specific physical behaviors tied to body, job, or anxiety (e.g., rolling a receipt into a tight cylinder, pausing half a beat before stepping through doorways, cleaning glasses only when stalling an answer) that replace cliché body language.
5. **Run the tagless-line check.** Write 3 short test exchanges responding to the same prompt (e.g., someone accusing them of being late) and verify the character is recognizable with dialogue tags stripped—and distinct from adjacent `voice_signature` entries in `indexes/characters.json`.
6. **Synchronize character memory.** Save the full profile in `characters/*/char-*.md` and write a crisp operational `voice_signature` into `indexes/characters.json`.

## Craft principles and decision rules

- **Syntax differentiates better than vocabulary alone.** Two characters with the same college degree still sound wholly distinct if one speaks in hedged parentheticals ("I mean, assuming the county actually filed it, which—honestly, who knows—we could try Tuesday") and the other strips clauses to bone ("County hasn't filed it. We try Tuesday.").
- **Not every character is articulate, witty, or concise.** Real people trail off, reach for the wrong word, repeat a weak justification twice when cornered, talk past what they were asked, or miss a sharp joke entirely. Let awkwardness, bluntness, or verbosity belong authentically to specific characters.
- **Avoid catchphrase caricature.** Repeating a trademark word ("Indeed," "Listen here, pal," "Fascinating") announces synthetic characterization. Favor *structural habits*—how they open a disagreement, whether they say people's names aloud, whether they soften refusals or deliver them flat.
- **Physical mannerisms should work in context, not loop like video-game idle animations.** A nervous gesture should appear at specific triggers (when lying, when praised, when idle in a waiting room), vary in intensity, and sometimes be *noticed* or misread by another character.
- **Respect historical and generational speech realities.** Avoid injecting contemporary internet phrasing or therapy idioms into period or older characters unless justified by canon; check `world/culture/` and `research/` when anchoring age or era slang.

### Replacing generic AI body language with character-specific mannerisms

| Generic cliché to retire | Grounded character-specific alternative |
|--------------------------|-----------------------------------------|
| "His jaw clenched." | Sets his coffee mug down too carefully, aligning the handle with the table edge. |
| "Her eyes widened in shock." | Stops mid-sentence with her pen still pressed to the margin, letting the ink bleed a dot. |
| "He let out a breath he didn't know he was holding." | Shifts weight back onto his heels and finally drops the keys into his coat pocket. |
| "She crossed her arms defensively." | Reaches up to adjust a collar that doesn't need adjusting and looks past his shoulder. |

## Gotchas

- **Everyone inherits the narrator's eloquence** -> polishing a character's dialogue until every speaker uses balanced rhythms and literary phrasing -> erases individuality; preserve bluntness, hesitation, class register, and unpolished phrasing from `char-*.md`.
- **Catchphrase spam** -> stuffing a signature phrase or physical tic into every single scene ("tugged her braid" syndrome) -> turns a living habit into a distracting punchline; deploy mannerisms selectively when pressure, boredom, or deception triggers them.
- **Static register across all social rooms** -> character speaks identically to a judge, a lover, and a burglar -> ignores real code-switching; always check which pressure state (relaxed, guarded, cornered) the scene occupies.
- **Offensive or heavy-handed phonetic spelling** -> dropping letters clumsily ("gonna", "ain't", eye-dialect apostrophes) for working-class or regional characters while rendering educated characters in crisp standard English -> conveys class bias and slows reading; carry regional/class voice primarily through syntax, cadence, and idiom (hand off full dialect/multilingual rendering to `$dialect-multilingual-speech`).
- **Voice drift across long manuscripts** -> forgetting a character's established cadence by Chapter 18 -> always read `voice_signature` in `indexes/characters.json` and the character's last on-page scene before drafting new dialogue.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/prose-audit.py <project-dir>/manuscript/chapters/
  ```
  Verify `voice_signature` in `indexes/characters.json` is synchronized with `char-*.md`, and check drafted dialogue for flat dialogue-tag patterns or stock physical clichés.
- **Manual fallback checklist:**
  - Strip dialogue tags from 6 consecutive lines of the character's speech: can you still identify who is speaking?
  - Voice profile specifies syntax, lexical field, conversational strategy, and at least two pressure-state register shifts (not just catchphrases).
  - Physical mannerisms are grounded in occupation, body, or temperament and free of stock body clichés.
  - `voice_signature` in `indexes/characters.json` does not collide with an adjacent main character.

## Related skills

- `$voice-differentiation`: Audits contrast *across* the ensemble when multiple characters start sounding alike.
- `$natural-dialogue-craft`: Governs spoken rhythm, interruption, silence, and subtext execution in scenes.
- `$dialect-multilingual-speech`: Handles regional dialect, period idiom, and multilingual code-switching cleanly.
- `$human-emotional-realism`: Grounds emotional expression and micro-behaviors in lived psychology.
- `$narrative-voice-style`: Maintains overall authorial voice boundaries in `STYLE-GUIDE.md`.
