---
name: prose-craft-composition
description: >
  Guides publication-grade manuscript prose composition: sentence construction,
  syntax variation, rhythm and cadence, diction and lexical precision, paragraph
  architecture, literary economy, show versus controlled telling, tense
  consistency, and sensory grounding. Use when drafting new manuscript scenes or
  chapters, tightening flat or bloated sentences, calibrating prose cadence to
  scene pace, or balancing dramatized action with crisp summary. Not for
  authorial style guides or POV distance rules (use narrative-voice-style),
  stripping generic AI-writing clichés (use anti-slop-craft), structural
  AI-pattern rewrites (use anti-ai-pattern-revision), or multi-pass sentence
  polishing of an existing draft (use line-and-prose-edit).
---

# Prose Craft & Composition

Composes grounded, publication-grade fiction prose where syntax, rhythm, diction, paragraph shape, and sensory selection do active narrative work rather than decorating a scene with generic eloquence.

## When to use

- Use when drafting new scenes or chapters (`drafting`) and choosing how sentences, clauses, and paragraphs carry motion, mood, and meaning.
- Use when prose feels flat, mechanical, wordy, or breathlessly overwritten even though the plot beats are sound.
- Use when deciding what to dramatize moment-by-moment versus compress with controlled summary, or when locking tense consistency across shifts in recollection.

**When not to use:** Hand off style-guide creation and narrative persona boundaries to `$narrative-voice-style`, setting atmosphere and mood work to `$description-atmosphere-tone`, diagnosing and removing AI clichés to `$anti-slop-craft`, deep structural rewrites of uniform synthetic syntax to `$anti-ai-pattern-revision`, spoken-exchange mechanics to `$natural-dialogue-craft`, and holistic editorial polish passes on finished chapters to `$line-and-prose-edit` or `$copyedit-and-proofread`.

## Inputs and project memory

- **Read first (when a project exists):** `STYLE-GUIDE.md` (tense, POV, psychic distance, diction bans, spelling convention), `PROJECT.md` (genre register and ambition), `CANON.md`, active `indexes/characters.json` and `indexes/knowledge.json` (what the POV character can perceive and knows right now), active scene plan or previous chapter tail (`manuscript/chapters/ch-*.md`) so cadence bridges smoothly across chapter boundaries.
- **Write / update:**
  - Draft or revise target files in `manuscript/chapters/` or `manuscript/scenes/` as requested.
  - Do not silently invent canon facts, character injuries, or world rules to fill a nice image; flag provisional inventions clearly or record authorized changes in `revisions/change-log.md` and relevant entity files.

## Workflow

1. **Lock the stylistic contract before writing a sentence.** Confirm tense (past vs present, plus how anterior past/pluperfect is handled), POV filter, psychic distance, and genre register from `STYLE-GUIDE.md`. Check the final 2–3 paragraphs of the preceding scene so rhythm and continuity flow cleanly.
2. **Map scene energy to syntactic pacing.** Before drafting each beat, note whether the moment calls for compression (summary), steady observation (medium-grain dramatization), pressure/crisis (taut clauses, stripped modifiers), or lingering stillness (unhurried periodic or cumulative sentences).
3. **Anchor every paragraph in concrete perception and agency.** Build sentences on load-bearing subjects and exact verbs first; add modifiers only when they alter meaning or sharpen what *this* POV character notices. Keep filter verbs (`she saw`, `he heard`, `she felt`, `he noticed`, `she realized`) sparse unless distance or cognitive hesitation is the point.
4. **Vary clause architecture organically, not cosmetically.** Alternate simple, compound, complex, and periodic structures according to thought and physical action. Avoid both monotonous mid-length smoothness and performative staccato fragments.
5. **Control show versus tell deliberately.** Dramatize moments that change relationships, power, or interior state; compress routine travel, administrative intervals, and low-stakes transitions in 1–3 crisp telling sentences so dramatic scenes have oxygen.
6. **Shape paragraph rhythm and exits.** Treat paragraph breaks as beats of attention, time, or perspective shift. End paragraphs on physical movement, concrete detail, or an unresolved shift—rarely on neat thematic explanation.
7. **Read-aloud cadence pass.** Scan the drafted passage for unintended word echoes, awkward sibilance or meter, tense slips (especially around flashbacks and simultaneous actions), and bloated prepositional chains; verify against `STYLE-GUIDE.md` and run `$anti-slop-craft` / `scripts/prose-audit.py`.

## Craft principles and decision rules

- **Let ordinary sentences stay ordinary.** Prose gains force from contrast. When every line tries to be quotable, lyrical, or intense, the reader goes numb and genuinely pivotal sentences lose their lift.
- **Put the strongest information at sentence ends (end-focus).** English sentences naturally weight their final clause. Place the revealing detail, twist of perception, or sharpest concrete noun at the stress position rather than burying it under trailing participial phrases (`..., making her feel uneasy`).
- **Choose verbs and nouns before reaching for adjectives or adverbs.** One exact noun (`linoleum`, `tourniquet`, `ledger`) or verb (`wedged`, `skimmed`, `halted`) outperforms three stacked modifiers. Keep an adverb when it genuinely contradicts or complicates the verb (`smiled dutifully`, `apologized briskly`).
- **Calibrate sentence shape to cognitive load:**

| Scene condition | Syntactic leverage | Pitfall to avoid |
|-----------------|-------------------|------------------|
| Routine transition or compressed time | Clean declarative summary; swift temporal bridges | Dramatizing every door handle, mug sip, and hallway turn |
| High physical urgency or shock | Shorter clauses, active concrete verbs, stripped subordinate clutter | Turning the entire page into breathless one-word fragments |
| Ambivalence, memory, or social calculation | Longer cumulative or periodic clauses that delay the main point as the mind hedges | Run-on fog that drops the grammatical subject |
| Emotional impact or quiet realization | Understated literal observation; stop one sentence earlier than expected | Explaining the emotion the image already delivered |

- **Manage tense transitions cleanly.** In past-tense narration, enter a flashback with 1–2 pluperfect cues (`had locked`, `had promised`), pivot into simple past once the reader is anchored inside the memory, and signal the return with one clean pluperfect or temporal anchor. In present-tense narration, reserve simple past strictly for prior events and avoid slipping unconsciously into past during action sequences.
- **Watch participial openings (`-ing` clauses).** Leading with `Turning the corner, he saw...` implies strict simultaneity; `Opening the envelope, he read the letter` is physically impossible simultaneously and flattens sequence when repeated. Use sequence verbs (`He slit the envelope and read...`) unless two actions truly happen at once.
- **Economy is not minimalism.** Literary economy cuts *redundancy*—not richness, texture, or idiosyncratic character thought. A 45-word sentence where every clause shifts weight or perception is economical; a 7-word cliché is bloat.

## Gotchas

- **Filter-verb buffer bloat** -> writing `She saw the coat hanging on the hook and felt a cold dread rise in her chest` -> puts a pane of glass between reader and scene; render the perception directly (`The coat still hung on the brass hook, sleeves damp at the cuffs`) unless emphasizing dissociation.
- **Choppy-equals-punchy illusion** -> stacking short fragments (`Darkness. Cold stone. No way out.`) to manufacture intensity -> reads melodramatic and exhausting within half a page; earn a short sentence by setting it against a longer, breathing sentence beforehand.
- **Trailing participial tails** -> ending consecutive sentences with `, letting the silence settle`, `, wishing he had spoken`, `, knowing she wouldn't answer` -> creates a mechanical sing-song rhythm and weakens sentence endings; split into main verbs or cut the explanatory tail.
- **Unmotivated tense drift** -> sliding between past and present tense during fast action or interiority without stylistic intent -> breaks narrative authority; audit all finite verbs inside dialogue tags, flashbacks, and habitual-action descriptions.
- **Over-dramatizing low-stakes logistics** -> spending 400 words staging a character getting into a cab and paying fare when nothing changes -> stalls momentum; compress non-turning intervals with controlled telling and enter the next scene late.
- **Thesaurus diction drift** -> swapping clean Anglo-Saxon verbs (`walked`, `looked`, `said`) for fussy Latinate substitutes (`ambulated`, `scrutinized`, `opined`) unrelated to the POV voice -> sounds strained and artificial; elevate vocabulary only when precision or character register demands it.

## Verification

- **Automated (when Python and drafted prose exist):**
  ```bash
  python3 scripts/prose-audit.py <target-chapter-or-dir>
  ```
  Resolve surface pattern warnings (`uniform-sentence-cadence`, `repetitive-openings`, `intensifier-density`, `slop-phrase`) by revising underlying sentence construction, not cosmetic synonym swaps.
- **Manual fallback checklist:**
  - Read two consecutive paragraphs aloud: do sentence lengths, openings, and clause shapes vary naturally with the beat?
  - Tense and POV boundaries match `STYLE-GUIDE.md` with zero accidental slips or knowledge leaks against `indexes/knowledge.json`.
  - Routine transitions are compressed cleanly; pivotal emotional or conflict moments are concretely dramatized.
  - Ending sentences of paragraphs and scenes land on action, perception, or unsettled detail rather than explanatory summaries.
  - Evaluate qualitatively against `shared/quality-rubrics/prose-evaluation-rubric.md` (especially Axes 2, 3, 5, and 7).

## Related skills

- `$narrative-voice-style`: Sets the authorial persona, psychic distance, and `STYLE-GUIDE.md` contract this skill drafts inside.
- `$description-atmosphere-tone`: Shapes selective sensory world-rendering, atmosphere, and scene transitions.
- `$anti-slop-craft`: Catches and eliminates generic AI clichés, inflated modifiers, and forced profundity.
- `$anti-ai-pattern-revision`: Performs deep structural revision when prose shows uniform synthetic syntax patterns.
- `$interiority-free-indirect`: Controls psychic distance transitions and free indirect thought inside prose.
- `$line-and-prose-edit`: Applies targeted sentence-level revision to an already drafted manuscript without losing author voice.
