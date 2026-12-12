# Voice Fingerprint Worksheet

## Contents

- The ten-axis fingerprint
- Building a fingerprint from biography
- The blind attribution test
- Voice-bleed audit procedure
- Flex rules (audience and state)
- Ensemble contrast charting

## The ten-axis fingerprint

Copy this block per voice into `STYLE-GUIDE.md`:

```markdown
## Voice: <character/narrator name>

1. **Vocabulary register:** <plain / professional / formal / colloquial / mixed>; signature lexicon (<10–15 words this person actually uses>)
2. **Syntax habits:** <avg sentence length; fragments? sub-clauses? run-ons? questions as statements?>
3. **Education & profession:** <terminology they own; terminology they fumble>
4. **Region & generation:** <idiom, dated references, generation-specific defaults>
5. **Humour:** <dry / absurd / none / cruel / nervous> with <frequency>
6. **Emotional expression rules:** <what they say; what they deflect; what is unsayable>
7. **Perception priority:** <what they notice first in any room/person/scene>
8. **Perception avoidance:** <what they refuse to look at or name>
9. **Tics & pet phrases (budgeted):** <1–3, with per-chapter ceiling>
10. **Speech vs thought gap (POV only):** <how interior differs from spoken>
```

## Building a fingerprint from biography

For each axis, force a causal citation from the character record:

- Vocabulary register ← education, reading habits, job jargon, class mobility history.
- Syntax ← how they were taught to speak, how they think under pressure, languages in play.
- Region/generation ← where raised, when, who raised them (parents' idiom persists past geography).
- Humour ← family culture, defence mechanism or connection tool, audience awareness.
- Expression rules ← who punished emotion, who rewarded performance, what cost honesty once.
- Perception priorities ← profession (nurses triage bodies), trauma (exits and hands), obsession (the thing they're solving).
- Avoidance ← the wound, the debt, the person; avoidance is characterization gold — narrate around it so its shape shows.

Rule: no trait without a cause. A trait you cannot source is either (a) not yet written into the biography — go write it, or (b) decoration — cut it.

## The blind attribution test

1. Extract 15–20 dialogue-only lines per major speaker from across the manuscript (no tags, no narration).
2. Shuffle and read. For each line, guess the speaker; record hits and misses.
3. Below ~70% attribution per speaker = voice bleed. For the misses, diagnose which axis failed: did the line use another speaker's lexicon? A wit level they don't own? Syntax out of register?
4. Repeat with interior monologue samples for POV characters, then with narration samples (multi-POV): narration of POV A must not read as POV B.
5. Fix by rebuilding the offending lines from the speaker's fingerprint — not by inserting a tic (tic-banding is the cheap version and reads as such).

## Voice-bleed audit procedure

1. Chart scene co-occurrence: which pairs of speakers share the most scenes?
2. For the top three pairs, extract their exchanges and read only the dialogue. Adjacent speakers should contrast most sharply — if the two who share ten scenes are near-twins, that's the priority repair.
3. Check narration leakage: in POV chapters, do other characters' dialogue tags, actions, and reported speech use the POV character's lexicon? They should use their own.
4. Check crisis flex: extract each speaker's lines under stress (fear, rage, grief) and verify the flex rules (below) apply — fear flattens, rage simplifies, control stiffens. Identical speech in crisis as at ease = patternless consistency (robotic), not voice consistency.
5. Log findings in `revisions/notes-*.md`; route repairs through the relevant chapter-revision workflow.

## Flex rules (audience and state)

Append to each fingerprint:

```markdown
**Flex by audience:** with <boss/child/mother/stranger> this voice <stiffens/simplifies/drops into dialect...>
**Flex by state:** afraid → <flattened vocabulary, short sentences>; angry → <blunt syntax, lost qualifiers>;
intimate → <loosened grammar, private lexicon>; performing for an audience → <rehearsed phrasing>.
```

Consistency means patterned flex, not constant output. A character who speaks identically to their mother, their lawyer, and the man holding a knife has no voice — only a setting.

## Ensemble contrast charting

Build a quick grid for the main cast:

| | A | B | C | D |
|---|---|---|---|---|
| **A** | — | contrast: high (lexicon, humour) | contrast: med (syntax) | contrast: low → REPAIR |
| **B** | | — | ... | |

Mark any pair that shares 3+ scenes AND scores low contrast. For each marked pair, differentiate on the two axes that cost least biographically (usually perception priority and expression rules — cheaper than forcing dialect).

Final check: across the whole cast, count humour styles (should vary or be absent), average sentence lengths (should vary), and lexicon overlaps (signature word lists must not share more than a couple of items). A cast is healthy when the fingerprint blocks read like different people — because they are.
