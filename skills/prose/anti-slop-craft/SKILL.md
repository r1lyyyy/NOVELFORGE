---
name: anti-slop-craft
description: >
  Detects and removes generic AI-generated writing patterns at the drafting and
  revision level: stock metaphors, inflated adjectives and adverbs, forced profundity,
  overexplaining, formulaic emotional beats, repetitive sentence openings, filtered
  perception, and generic transitions. Use when prose "feels AI-generated", when
  drafting fresh manuscript, or when a user asks to make writing feel human, specific,
  and unforced. Never claims detector evasion — the goal is authentic literary quality.
  Not for deep structural syntax rewrites (use anti-ai-pattern-revision), line-edit
  passes preserving an existing voice (use line-and-prose-edit), or dialogue-specific
  tics (use natural-dialogue-craft).
---

# Anti-Slop Craft

Owns the active avoidance and surgical removal of generic AI-flavoured writing. Slop is not a word list — it is a set of habits: abstraction where particulars belong, intensity where precision belongs, profundity where observation belongs, and symmetry where life is asymmetric. This skill encodes the habits, their detections, and the concrete replacement disciplines, for drafting fresh prose and for revising flagged text.

## When to use

- When a user says writing "feels AI-generated", "generic", "flat", or "overwritten", or asks to humanise prose (`analysis`, `modification`).
- While drafting any manuscript prose — this skill's disciplines apply during generation, not only after (`execution`).
- When auditing a chapter or full manuscript for slop patterns before or after other edits (`audit`).

**When not to use:** Hand off whole-passage syntactic restructuring (triads, antithesis tics, uniform rhythm) to `$anti-ai-pattern-revision`, general line editing that preserves a polished existing voice to `$line-and-prose-edit`, and dialogue-specific formula ("As you know", quip balance) to `$natural-dialogue-craft`.

## Inputs and project memory

- **Read first (when a project exists):** the target manuscript text, `STYLE-GUIDE.md` (the project's declared voice register — slop is judged against the intended register, not a universal one), and neighbouring chapters for repetition context.
- **Write / update:** revision notes in `revisions/notes-*.md` when running a slop pass; the manuscript text itself only under approved `modification`/`execution`, preserving the author's meaning and voice per `$line-and-prose-edit` discipline.
- **Never:** rewrite for taste beyond the user's request; slop removal is subtraction and re-grounding, not style substitution.

## Workflow

1. **Read the target passage twice — once for meaning, once for pattern.** First pass: what is this passage actually saying and doing? (You cannot cut slop without knowing the load-bearing content.) Second pass: mark pattern hits using the detection catalogue below, with quotes.
2. **Re-ground abstractions in particulars.** Every generic noun (beauty, darkness, silence, memories, a feeling), every unspecific emotion ("she felt a surge of something"), every placeless image (moonlight on water, dust motes) is a placeholder for a specific the story owns. Replace with the particular this character, this place, this moment would actually produce — or cut if the particular adds nothing.
3. **Reduce intensity, raise precision.** Strip intensifiers (very, suddenly, completely, deeply), stacked adjectives (2+ per noun is a flag), and adverb-propped weak verbs ("walked quickly" → one precise verb or one concrete behaviour). Intensity that survives on precise nouns and verbs needs no inflation.
4. **De-profundise.** Delete or rewrite: thematic summaries at scene ends ("nothing would ever be the same"), moral explanations of what just happened, universal claims ("grief does strange things to a person"), and symmetric aphorisms. End scenes on concrete action, image, or unsettled dialogue — meaning should be reconstructible, not stated.
5. **Un-filter the perception.** Remove camera-crew phrasing — she saw/felt/noticed/watched/realized + image — and render the image directly in the character's idiom (see reference catalogue). Keep filters only when the act of perceiving is itself the event.
6. **Vary the sentence entries and shapes.** Flag 3+ consecutive sentences with the same opening word or syntactic shape, participial-phrase openers in series, and triadic constructions; vary by re-grounding content first, structure second (deep structural rewrite belongs to `$anti-ai-pattern-revision`).
7. **Run the script, then judge by hand.** Execute `scripts/prose-audit.py` on the target for deterministic flags (triads, antithesis tics, intensifier density, repetitive openings, formulaic wrap-ups); treat output as leads to verify in context, never as auto-fixes. The tool is a surface diagnostic; literary judgment governs.
8. **Reread aloud (mentally) for the ear test.** Slop often survives the eye and fails the ear: rhythm so even it hums, emphasis on every line, drama in every paragraph. The target is variation — some sentences flat, plain, and short on purpose.

## Craft principles and decision rules

- **Not every sentence needs to be impressive.** The strongest paragraphs mix flat declaratives with one charged image. If every line performs, the reader's trust in any line's sincerity collapses — performance inflation reads as insincerity.
- **Specificity is the universal solvent.** Nearly every slop pattern is abstraction wearing decoration. The cure is rarely a better adjective; it is the actual thing: the actual brand, street, gesture, dish, wound, weather.
- **Emotion is rendered through behaviour, physics, and thought-shape** — what the person does with their hands, what they fail to hear, what their attention locks onto instead (`$human-emotional-realism` owns the psychology). Generic physical reactions (heart pounding, breath catching, blood running cold) are placeholders for the character's actual body and history.
- **Ordinary language is not a failure.** "She was tired" is often the right sentence. The pattern to avoid is reaching for elaborate synonyms ("a lassitude settled over her") as a default register — lexical decoration is slop's most respectable disguise.
- **Imperfection is allowed where a person would be imperfect.** Real narrators notice the wrong detail, lose the thread, misjudge. Sanitised perfection of observation is itself a slop signature.
- **Subtext over statement.** If a line explains the emotional meaning of the scene it ends, cut the explanation and let the last concrete beat carry it; overexplaining is the most common single slop marker in scene endings.
- **Detector honesty.** Never claim revised text evades AI detectors; no reliable guarantee exists. The objective is authentic quality, originality, and stylistic individuality — state this plainly if a user asks for detector evasion.

## Gotchas

- **The thesaurus spiral** -> replacing flagged words with fancier flagged words ("indomitable resolve", "cacophony of emotions") -> slop is abstraction, not vocabulary; always replace toward the specific and the plain, never toward the ornate.
- **Cutting the human with the slop** -> a "generic" sentence was actually the only moment of the character's personality in the scene -> verify what is load-bearing before deletion; re-ground in character rather than amputating voice.
- **Register mismatch** -> stripping all lyricism from a novel whose `STYLE-GUIDE.md` declares lush prose -> slop is judged against the declared register; a lush style still earns each image concretely but is not required to be plain.
- **Surface-tool trust** -> accepting every `prose-audit.py` flag as truth -> the tool flags surface patterns; rhetorical triads and filters are legitimate when deliberate and sparse; judge each in context and record deliberate exceptions.
- **Rhythm flattening** -> de-sloping every sentence to the same medium length and plainness -> uniform plainness is its own monotony; the goal is variance, not a new uniform.
- **Meaning drift** -> slop passes that silently change what happens or what a character intends -> every replacement must preserve the beat's function; if the slop was load-bearing (the only clue, the only motive signal), rewrite rather than delete.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/prose-audit.py <manuscript-file-or-dir> --strict
  ```
  Compare issue counts before/after; under `--strict` zero remaining issues is the target for final-polish passes. Note: the tool is a surface diagnostic; combine with human literary evaluation per `shared/quality-rubrics/prose-evaluation-rubric.md`.
- **Manual fallback checklist:**
  - Zero generic emotional reactions without character-specific grounding.
  - Zero scene-ending thematic summaries or moral explanations.
  - Intensifier and stacked-adjective density visibly reduced; weak verbs propped by adverbs replaced or justified.
  - No 3+ consecutive same-shape sentence entries; filtered perception removed except where perception is the event.
  - Every surviving image is particular to character, place, or moment.
  - Meaning and voice preserved; changes reported, not silent.

## Resources

- Read [references/slop-pattern-catalogue.md](references/slop-pattern-catalogue.md) when you need the full detection catalogue with before/after rewrites, register-specific calibration (sparse vs lush styles), or guidance for a chapter-level slop pass.
- Run `scripts/prose-audit.py` (repository level) for deterministic surface flags on any file or directory.

## Related skills

- `$anti-ai-pattern-revision`: Owns deep structural rewrites of uniform syntax, triads, and formulaic architecture beyond word-level slop.
- `$line-and-prose-edit`: Owns full line-edit passes (rhythm, economy, exposition) preserving an established voice.
- `$natural-dialogue-craft`: Owns dialogue-specific anti-formula craft.
- `$human-emotional-realism`: Owns replacing generic emotion with psychologically grounded rendering.
- `$narrative-voice-style`: Owns the voice contract that defines each project's target register.
- `$prose-craft-composition`: Owns positive sentence craft; this skill removes what undermines it.
