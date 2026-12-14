# Prose Skills (`skills/prose/`)

The Prose category owns the sentence layer and its integrity: composition craft, narrative voice, description and tone, anti-slop discipline, deep anti-AI-pattern revision, and voice differentiation. Its constitution: quality through specificity and variation, the author's voice preserved, and no detector-evasion claims — ever.

## Skills in this category

| Skill | Core responsibility | Primary project files |
|-------|---------------------|-----------------------|
| `prose-craft-composition` | Drafting manuscript prose: sentence construction, rhythm, diction, show vs controlled tell. | manuscript, `STYLE-GUIDE.md` |
| `narrative-voice-style` | The authorial/narrator style contract: register, distance, consistency. | `STYLE-GUIDE.md` |
| `description-atmosphere-tone` | Sensory description, scene atmosphere, tone calibration, transitions. | manuscript |
| `anti-slop-craft` | Detection and removal of generic AI-flavoured writing: stock images, inflation, forced profundity, filters. | manuscript, `revisions/notes-*.md` |
| `anti-ai-pattern-revision` | Structural de-uniformising: template paragraphs, rhetorical tics, formulaic endings — rebuilt, not synonym-swapped. | manuscript, `revisions/notes-*.md` |
| `voice-differentiation` | Per-character speech/thought fingerprints; blind-attribution discipline; narration/dialogue wall. | `STYLE-GUIDE.md` voice signatures |
| `literary-style-dna` | Bespoke novel Style DNA: literary movement synthesis, sentence architecture, atmospheric register, and `scripts/prose-baseline.py` fingerprinting. | `STYLE-GUIDE.md`, `continuity/prose-baseline.json` |

## Typical composition

- **Drafting:** `prose-craft-composition` + `anti-slop-craft` (prevention during generation) → `scripts/prose-audit.py` after.
- **"Feels AI-generated":** `anti-slop-craft` first (words), then `anti-ai-pattern-revision` (architecture), then `line-and-prose-edit` (polish).
- **Ensemble casting:** `voice-differentiation` → fingerprints into `STYLE-GUIDE.md` → dialogue skills consume them.
