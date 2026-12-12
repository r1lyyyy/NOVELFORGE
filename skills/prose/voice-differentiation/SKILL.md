---
name: voice-differentiation
description: >
  Differentiates narrator and character voices so no two people on the page sound,
  think, or perceive alike: building per-character speech and thought fingerprints
  (vocabulary, syntax, education, region, age, profession, humour, what they notice
  and avoid), diagnosing uniform-voice syndrome, and keeping multi-narrator and
  dialogue voices distinct without caricature. Use when "all the characters sound the
  same", when adding a new narrator to an ensemble, or when dialogue reads as one
  witty person in many bodies. Not for naturalistic dialogue mechanics (use
  natural-dialogue-craft), dialogue subtext and confrontation content (use
  dialogue-subtext-conflict), or the authorial style contract itself (use
  narrative-voice-style).
---

# Voice Differentiation

Owns the fingerprints that make minds distinguishable on the page. A novel is a hall of voices: the narrator's, each viewpoint character's interior, and every speaker's mouth. When all of them share one cadence, one lexicon, and one wit, the reader stops believing in people and starts hearing one performer. This skill builds, documents, and polices the differences — grounded in who each person is, not in dialect costume.

## When to use

- When a user reports that characters or narrators sound identical, or that everyone is "equally clever" (`analysis` → approved `modification`).
- When creating a new character or POV whose voice must be designed and registered before drafting (`creation`, `development`).
- When auditing a manuscript for voice bleed between narrators, or between dialogue and narration (`audit`).

**When not to use:** Hand off conversation mechanics (turn-taking, interruption, silence) to `$natural-dialogue-craft`, what a confrontation is *about* to `$dialogue-subtext-conflict`, and the project-wide authorial style contract to `$narrative-voice-style`.

## Inputs and project memory

- **Read first (when a project exists):** `STYLE-GUIDE.md` (voice signatures section), `indexes/characters.json` (each speaker's education, origin, age, profession), `characters/active/char-*.md` (biography, verbal habits), the manuscript's dialogue and interior passages, and `CREATIVE-BRIEF.md` for register expectations.
- **Write / update:** voice fingerprint blocks in `STYLE-GUIDE.md` (one per narrator and major speaker); verbal habits in the relevant `char-*.md`; voice-bleed findings in `revisions/notes-*.md`.
- **Never:** give a character a voice register their biography cannot support (a retired dockworker is not the novel's philosopher) without flagging the mismatch to the user.

## Workflow

1. **Inventory the existing voices.** Extract dialogue-only samples per speaker (strip narration) plus a paragraph of each narrator's prose. Read them cold: can you attribute each quote without a tag? List every axis where voices collide (all aphoristic, all use semicolons, all answer questions indirectly).
2. **Build the fingerprint for each voice** across ten axes: vocabulary register and lexicon set; sentence length and syntax habits (fragments? sub-clauses? run-ons?); education and professional terminology; regional and generational idiom; humour style (or its absence); emotional expression rules (what is said, what is deflected, what is never said out loud); what they notice first in any scene; their verbal tics and pet phrases (budgeted, not repeated to death); listening behaviour (interrupter, finisher, waiter); and the gap between speech and thought for POV characters.
3. **Ground every axis in biography.** Each fingerprint decision must trace to the character record: where they grew up, what they do, whom they learned to speak from, what they are hiding. A voice is a biography rendered in syntax — if you cannot cite the biographical cause, the trait is decoration.
4. **Differentiate by perception, not costume.** The strongest differentiation is cognitive: two characters in the same room notice different things. A mechanic reads the car; a widow reads the wedding ring. Assign each viewpoint character a perception priority and an avoidance (what they refuse to look at) — then let narration through their eyes obey it.
5. **Register the fingerprints and test against the page.** Write each fingerprint into `STYLE-GUIDE.md`, then re-check existing chapters: flag and revise lines where speakers exceed their register (the dockworker philosophising, the teenager delivering polished epigrams) or drift toward the narrator's cadence.
6. **Budget the tics.** Pet phrases and catchwords get a per-chapter ceiling (usually one or two); a tic repeated every appearance becomes a cartoon. Rotate between tic, habit, and plain speech so recognisability survives without parody.
7. **Maintain the wall between narration and dialogue.** In first person and close third, narration is the viewpoint character's mind — it should share their fingerprint (within readability), while *other* characters' dialogue keeps theirs. The narrator's wit must not colonise every mouth.

## Craft principles and decision rules

- **Differentiation is subtraction first.** Start by removing the default voice — the clever, balanced, metaphor-friendly register that generated prose falls into — from every character, then rebuild each from biography. One shared default voice is the disease; fifteen "colourful" voices layered on top of it is a costume party.
- **Voice is what the person notices, avoids, and can't say** — not just how they pronounce. Speech reflects who they are talking *to* (power, intimacy, audience) and how they feel *right now*: fear flattens vocabulary, rage simplifies syntax, intimacy loosens grammar.
- **Not everyone is witty.** A cast in which every speaker lands repartee is a single comedy writer with fifteen pens. Distribute humour styles at most to those whose biography explains them, and let most characters be serious, dull, or funny in broken ways.
- **Dialect is rhythm and lexicon, not misspelling.** Render regional and class speech through syntax, word choice, and idiom — eye-dialect ("gonna", dropped g's spelled out) at most sparingly, or it becomes caricature (deep craft belongs to `$dialect-multilingual-speech`).
- **Contrast is calibrated by adjacency.** Voices need difference mainly from their *neighbours*: the two characters who share scenes most must contrast most sharply. Chart scene co-occurrence before finalising fingerprints.
- **Interior voice ≠ spoken voice.** POV characters think in what they'd never say: more honest, less guarded, differently ordered. Design both registers and the gap between them — the gap is characterization.

## Gotchas

- **The uniform wit** -> every character delivering polished comebacks -> identify the narrator's default register, strip it from all dialogue, and rebuild each speaker from biography; most characters should be *worse* at talk than the narrator is.
- **Tic overload** -> a catchphrase or verbal habit deployed every appearance -> budget tics per chapter, rotate with plain speech, and retire or evolve a tic when it starts drawing attention to itself.
- **Register biography violation** -> the least-educated character delivering the novel's most articulated philosophy -> check the fingerprint's biographical grounding; if the user *wants* this contrast, make it a marked character trait (others notice), not an unexplained default.
- **Narrator colonisation** -> first-person narration's cadence leaking into every other character's mouth -> separate the fingerprint blocks in `STYLE-GUIDE.md` and audit dialogue-only samples against the narrator's fingerprint.
- **Context-free consistency** -> characters speaking identically at work, at home, and in crisis -> voices flex by audience and state; encode the flex rules (formal at work, clipped when afraid) so consistency is patterned, not robotic.
- **Head-hop vocabulary** -> in multi-POV, POV A's chapter describing POV B's dialogue uses A's idiom in B's speech tags or actions -> keep each POV's descriptive lexicon inside its own fingerprint; run a voice-bleed pass across chapter boundaries.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/prose-audit.py <manuscript-dir>
  ```
  STYLE-GUIDE voice fingerprints link cleanly; prose-audit uniformity flags reviewed for dialogue sections.
- **Manual fallback checklist:**
  - Blind attribution test: reading quotes without tags, each major speaker is identifiable.
  - Every fingerprint axis traces to a biographical cause in the character record.
  - Adjacent characters (most co-occurring) show the sharpest contrasts.
  - Tics budgeted per chapter; no catchphrase over its ceiling.
  - Narration/dialogue wall intact: other characters' speech does not inherit the narrator's cadence.
  - Voice flex rules encoded (by audience, by emotional state) and consistent with established scenes.

## Resources

- Read [references/voice-fingerprint-worksheet.md](references/voice-fingerprint-worksheet.md) when building fingerprints for a new character or narrator, running a full-cast voice audit, or repairing uniform-voice syndrome across an existing manuscript.

## Related skills

- `$natural-dialogue-craft`: Owns conversation mechanics — turn-taking, interruption, silence — that differentiated voices operate within.
- `$dialogue-subtext-conflict`: Owns what conversations are about beneath their content.
- `$dialect-multilingual-speech`: Owns regional dialect, period idiom, and code-switching depth craft.
- `$narrative-voice-style`: Owns the authorial/narrator style contract this skill differentiates characters against.
- `$character-voice-mannerisms`: Owns biography-level verbal habits and physical mannerisms feeding the fingerprints.
- `$character-creation`: Owns the biography that every fingerprint decision must trace to.
