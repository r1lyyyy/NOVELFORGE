# Line-Edit Sweep Order

## Contents

- Why order matters
- The eight sweeps
- Keep-vs-cut judgment tests
- Bloat class catalogue
- Dialogue tag and beat rules
- Change report format

## Why order matters

Sweeps run from largest unit to smallest: paragraph joints → sentences → words → punctuation. Editing words first means polishing sentences you later delete. Each sweep reads the *whole* target through one lens before moving down — lens-switching mid-read produces mush.

## The eight sweeps

**S1 — Purpose pass (no edits).** One line per paragraph: what it does. Mark any paragraph with no function — candidates for deletion regardless of quality.

**S2 — Joint pass.** Paragraph boundaries: does each open where the last closed? Cut paragraph-closing summaries that restate the paragraph; let the next paragraph's first line turn. Check transitions for fog ("Meanwhile", "Later") doing no work.

**S3 — Bloat cut.** Sweep the bloat classes (catalogue below); mark, then cut. Target: 10–25% reduction on typical first drafts without loss of content. Cut before polish, always.

**S4 — Exposition compress.** Summary blocks: keep load-bearing facts, compress delivery; verify no fact exists only in the cut text (check neighbours). Scene-restating summary dies.

**S5 — Sentence rhythm.** Read aloud (mentally); mark pileups, uniform lengths, participial chains, breathless run-ons. Re-derive from content: where the beat wants a stop, stop; where the mind runs, run. Fix by content-first rewrites, not by rule.

**S6 — Diction sharpen.** Vague nouns → the item; propped verbs → precise verbs; fog words (thing, stuff, somehow) → the actual. No upward decoration: never replace a correct plain word with a fancier one.

**S7 — Dialogue mechanics.** Tags to "said"/structural; placement for rhythm; beats only where time/attention shifts; speaker fingerprints untouched; dialect untouched.

**S8 — Final ear pass.** Read the whole target aloud once; fix any surviving friction; verify no meaning drift by spot-comparing paragraph functions against S1's list.

## Keep-vs-cut judgment tests

For any marked sentence, ask in order:

1. **Load-bearing?** Does it carry a fact, clue, plant, or turn found nowhere else? (Check setups ledger + neighbours.) If yes → keep, maybe compress.
2. **Signature?** Is the roughness the author's chosen voice (STYLE-GUIDE, prior notes, consistency with the rest)? If yes → keep, log as kept-deliberate.
3. **Doing work at a lower level?** Does it set rhythm, deliver a beat, or hold a POV tic? If yes → keep if the work is needed here; compress if it can do the work in half the words.
4. **Nothing?** → cut. The report logs the cut by class.

When two readings are plausible (signature vs accident): keep and flag in the report for the author's confirmation. Editors guess conservatively; authors decide.

## Bloat class catalogue

- **Filters:** "she saw/felt/noticed/heard that" → render the perception direct (slop skill owns the deep pass; line edit catches stragglers).
- **Throat-clearers:** "There were three things...", "It was ... that ...", "The fact of the matter was".
- **Doubles:** "each and every", "first began", "completely finished", "nodded her head".
- **Hedges stacks:** "somewhat rather", "sort of almost".
- **Emotion restatements:** action beat + "she was angry" — the beat already said it; cut the label.
- **As-you-know fragments in narration:** narration re-explaining what dialogue just dramatised.
- **Adverb-propped verbs:** "said quietly" → the quietness shown in diction or beat.
- **Arrival logistics:** "They drove to the house and parked and went inside" → land in the kitchen.

## Dialogue tag and beat rules

- **Default tag is "said"/"asked"** — invisible in the best sense; creative tags (exhorted, chortled) draw attention to the writer.
- **Tag placement** serves rhythm: early for long speeches, late for short, middle for pauses; never uniform.
- **Beats** (action instead of tags) at meaningful moments only; a beat after every line is padding — cut to 1 per 4–6 lines in fast exchanges.
- **Adverbial tags** ("said angrily") die unless the anger is truly not in the line; check the line first.
- **Fingerprints untouched:** a character's dialect, pet phrase, or broken grammar is content (`$voice-differentiation`); line edits fix *mechanics*, never voices.

## Change report format

```markdown
# Line Edit Report — <chapter> — <date>

**Reduction:** <x>% (from N to M words)

| Sweep | Changes | Notes |
|---|---|---|
| Joints | n | |
| Bloat cuts | n | classes: filters x, doubles y... |
| Exposition compress | n | facts verified against neighbours |
| Rhythm | n | |
| Diction | n | |
| Dialogue mechanics | n | fingerprints preserved |

**Kept-deliberate:** <items kept as signature, with rationale>
**Flagged for author:** <ambiguous calls — deleted? kept? why unsure>
**Continuity:** zero new violations (continuity-audit run <date>)
```
