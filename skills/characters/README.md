# Characters Skills (`skills/characters/`)

The Characters category is NOVELFORGE's deepest department: creation, psychology, introduction, arcs, voice, secrets, physical state, absence/return, death/legacy, POV reliability, and emotional realism — the full lifecycle of fictional people, each with its own record discipline and authorization gates.

## Skills in this category

| Skill | Core responsibility | Primary project files |
|-------|---------------------|-----------------------|
| `character-creation` | Invents characters from narrative purpose, checks the existing cast for duplication, writes biographies with evidence-grade detail. | `characters/active/char-*.md`, `indexes/characters.json` |
| `character-psychology` | Wants vs needs, flaws, contradictions, fears, values, worldviews, sympathetic antagonists. | `characters/*/char-*.md` psychology sections |
| `character-introduction` | First appearance vs first mention, reader impression, reveal/withhold discipline, introduction circumstances. | chapter records, `indexes/characters.json` |
| `character-arcs-transformation` | Growth, corruption, redemption, regression, deterioration, flat arcs — change earned through scenes. | character records, `indexes/plotlines.json` |
| `character-voice-mannerisms` | Verbal habits, mannerisms, vocabulary, education/age/regional speech traits. | `STYLE-GUIDE.md`, character records |
| `character-secrets-knowledge` | Concealed backstory, secret reveals, information asymmetry between characters. | `indexes/knowledge.json`, `characters/*/char-*.md` |
| `character-physical-state` | Injuries, healing timelines, possessions, clothing, current whereabouts. | `indexes/characters.json`, `indexes/timeline.json` |
| `character-disappearance-return` | Non-lethal absences: disappearances, captures, departures, retirements, unexpected returns. | `characters/absent/`, `indexes/characters.json` |
| `character-death-legacy` | Earned deaths (confirmed/presumed/fake/ambiguous), grief fallout, posthumous legacy, strict authorization. | `characters/deceased/`, `events/`, `indexes/knowledge.json` |
| `character-pov-reliability` | Person/tense/distance selection, narrator reliability classes, fair tells, POV-contract audits. | `STYLE-GUIDE.md` narration contract, `indexes/knowledge.json` |
| `human-emotional-realism` | Emotion as behaviour/thought/body rather than labels: grief, shame, guilt, obsession, denial, moral ambiguity. | character records (qualitative states), manuscript |

## Typical composition

- **New character:** `character-creation` → `character-psychology` → `character-introduction` → `relationship-architecture`.
- **Major exit:** `character-disappearance-return` or `character-death-legacy` (distinguished first!) → `knowledge-state-tracking` → `narrative-events-consequences`.
- **Voice problems:** `character-voice-mannerisms` → `voice-differentiation` (prose) → audit via `$manuscript-audit-diagnostics`.
