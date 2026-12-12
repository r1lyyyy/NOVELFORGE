# Style Sheet Template

## Contents

- Full style sheet template
- Adjudication rules for common disputes
- Protected-voice list
- Copyedit report template

## Full style sheet template

Copy into the project's `STYLE-GUIDE.md` (or a linked `style-sheet.md`) before any copyedit:

```markdown
## Project Style Sheet

### Grammar & mechanics
- **Tense:** <past/present> mainline; exceptions: <flashback policy, present-tense chapters...>
- **POV:** <third limited / first / rotation record reference>; head-hopping: <not permitted / declared omniscient>
- **Fragments:** <permitted in <contexts> / author signature>
- **Contractions:** narration <yes/no>; dialogue always

### Punctuation
- **Dialogue:** <double quotes, single for quotes-within; em-dash interruptions as — >
- **Serial comma:** <yes/no>
- **Dash:** <em-dash unspaced / spaced en-dash>
- **Ellipsis:** <three fixed dots, no leading space>
- **Thought:** <free indirect uncased / italics policy>

### Numbers, dates, times
- **Numbers:** <spell out one–ninety / numerals except sentence-start>
- **Dates:** <format>; **times:** <format>
- **Ages:** <numerals / words>

### Capitalisation & terms
- **Invented terms:** <list with fixed spelling — world terms, ranks, species>
- **Titles of people:** <lowercase generic, cap specific + name>
- **Places:** <canonical spellings from indexes/locations.json>

### Names canon (from indexes/characters.json)
- **Aliases:** <who is known by what, per knowledge state>
- **Deprecated spellings:** <old spellings that must not appear>

### Hyphenation list
- <word list with fixed hyphenation>

### Protected voice (do not "correct")
- <dialect speakers + their conventions — see dialect glossary>
- <characters with signature fragments/tics>
- <invented-term spellings that look like typos>
```

## Adjudication rules for common disputes

When the style sheet is silent, decide by this order and record the ruling:

1. **Manuscript's own dominant practice** (count occurrences; majority wins).
2. **The project's declared register** (literary formality vs commercial accessibility).
3. **Standard authority** (one chosen house style, applied consistently — record which).
4. **Readability** (the choice that reads most cleanly in this manuscript's voice).

Common disputes, pre-ruled: ellipsis before/after em-dash interruptions (pick one, apply); capitalising invented species/ranks (cap only + proper name); "toward/towards" (pick per register: US/UK or voice); italics for emphasis (minimal; prefer syntax); thoughts in italics (avoid if free indirect is in use — mixing both confuses the contract).

## Protected-voice list

Before the pass, extract from voice fingerprints and dialect notes:

- Each dialect speaker's conventions (syntax features, lexicon spellings) — a "misspelling" in dialect is canon.
- Characters with signature fragments, run-ons, or pet phrases.
- Invented terms whose spelling looks wrong to a spellchecker.
- Deliberate archaisms, period idioms, or broken-grammar narrators.

Mechanics inside protected voice: fix genuine typos (a doubled word in dialect dialogue is still a typo) but never "standardise" the system. When a correction would change the voice, flag it instead.

## Copyedit report template

```markdown
# Copyedit Report — <manuscript/section> — <date>

**Scope:** chapters <range>; passes run: grammar / tense / POV / names / timeline labels / style / proofread-on-copy

**Fixes by category:**
| Category | Count | Notes |
|---|---|---|
| Spelling & typos | n | incl. n name-canon fixes |
| Grammar & agreement | n | |
| Punctuation style | n | rulings: <list> |
| Tense consistency | n | flashback signalling: <ok/fixed/flagged> |
| POV consistency | n | head-hops flagged: <list, not rewritten> |
| Names & places | n | variants retired: <list> |
| Timeline labels | n | conflicts flagged to timeline-chronology: <list> |
| Style sheet rulings made | n | recorded in STYLE-GUIDE |
| Cross-refs & typography | n | |

**Flagged for author / other skills:** <judgment calls, continuity suspicions, voice-ambiguous items>
**Known limitations:** <what this pass did not cover>
```
