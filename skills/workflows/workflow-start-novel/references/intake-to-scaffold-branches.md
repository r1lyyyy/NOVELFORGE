# Intake-to-Scaffold Branching Recipes

## Contents

- [Branch 1: One-sentence spark](#branch-1-one-sentence-spark)
- [Branch 2: Medium concept with tone and partial cast](#branch-2-medium-concept-with-tone-and-partial-cast)
- [Branch 3: Comprehensive creative brief or world bible](#branch-3-comprehensive-creative-brief-or-world-bible)
- [Branch 4: "Just start writing Chapter 1 right now"](#branch-4-just-start-writing-chapter-1-right-now)
- [Starter `STYLE-GUIDE.md` calibration matrix](#starter-style-guide-calibration-matrix)

## Branch 1: One-sentence spark

*Example: "I want to write a dark literary thriller about an archivist who discovers her late mother's voice on a classified tape."*

1. Do **not** ask more than 2 focused questions — and only ask before scaffolding if the user explicitly wants to brainstorm first.
2. Propose a crisp opening foundation directly:
   - Core story tension & thematic undercurrent.
   - Primary genre + secondary shading (e.g., literary psychological thriller).
   - Lean starter cast (protagonist + 2 pressure-bearing relationships, tagged `tentative_canon`).
   - Primary setting (`loc-*`) and opening situation (no full-book beat sheet yet).
3. Scaffold `<novel-slug>/` via `scripts/init-project.py` (or manual structure), preserve the original sentence in `CREATIVE-BRIEF.md`, log confirmed premise in `CANON.md`, and list provisional names/POV/tense under `PROJECT.md` open assumptions.
4. Offer three frictionless next steps: confirm/adjust assumptions, deepen the cast/mystery architecture, or draft `ch-001.md`.

## Branch 2: Medium concept with tone and partial cast

*Example: 2–5 paragraphs naming 3 characters, a fictional city, POV, and a rough act-one premise.*

1. Lock every named character, setting detail, POV, tense, and constraint as `canon` (`CANON.md` + entity files + `indexes/*.json`).
2. Run a quick internal gap scan: are any two supplied details already in subtle tension (e.g., an impossible age gap or conflicting tone)? If yes, surface that single tension constructively rather than silently overriding it.
3. Build only the missing load-bearing glue needed for the opening chapters:
   - Independent `relationships/rel-*.md` records for each core pair (never bury relationships inside one character's file).
   - Initial `indexes/knowledge.json` entries for secrets already active before Chapter 1 starts.
   - A calibrated `STYLE-GUIDE.md` reflecting the user's stated tone, prose rhythm, and negative constraints ("no melodrama, dry humor").
4. Ask whether the user wants a loose milestone roadmap (`outlines/`), a deeper world/character pass, or straight into `$workflow-write-chapter`.

## Branch 3: Comprehensive creative brief or world bible

*Example: User pastes 1,500–10,000 words covering cast bios, history, factions, magic rules, subplots, and planned twists.*

1. Preserve the entire supplied brief verbatim in `CREATIVE-BRIEF.md` (or split source appendices under `revisions/source-brief.md` linked from `CREATIVE-BRIEF.md`).
2. Decompose into clean NOVELFORGE memory records in deterministic order:
   - `CANON.md` (immutable anchors + any explicit `deliberately_ambiguous` items).
   - `world/` + `indexes/locations.json` + `indexes/world-rules.json` (recording `capabilities`, `limitations`, `costs`, `forbidden_actions`).
   - `characters/active/` (or `deceased/` for pre-story dead figures like a murdered mentor!) + `indexes/characters.json`.
   - `relationships/` + `indexes/relationships.json`.
   - `plotlines/` + `indexes/plotlines.json` + `indexes/setups.json` (planned setups tagged `status: planned` or tracked in outline until planted on page).
   - `indexes/knowledge.json` (starting knowledge asymmetry before Page 1).
   - `timelines/master-timeline.md` (pre-story historical anchors with negative or sub-1000 `timeline_order`).
3. Run `scripts/validate-project.py` and `scripts/continuity-audit.py` immediately on the seeded bible to catch accidental contradictions inside the brief itself before Chapter 1 is written.

## Branch 4: "Just start writing Chapter 1 right now"

*Example: "Write Chapter 1 of a tense 1990s Chicago precinct drama where a rookie finds a tampered evidence bag."*

1. Honor the user's momentum — do **not** stall them with setup chatter.
2. Quietly scaffold a lean, valid `<novel-slug>/` project (`PROJECT.md` in `autonomous` + `ghostwriter` mode, `CREATIVE-BRIEF.md`, `CANON.md`, `STYLE-GUIDE.md`, starter protagonist/location records, and empty valid `indexes/*.json`).
3. If factual period details matter (e.g., 1990s Chicago policing procedure), run a fast targeted pass with `$domain-research-protocol` / `$historical-period-accuracy` or mark uncertain specifics `[VERIFY]` in `research/`.
4. Hand directly to `$workflow-write-chapter` to draft `manuscript/chapters/ch-001.md`, run anti-slop & continuity verification, sync indexes from what Chapter 1 established, and append a brief closing note listing `[ASSUMPTION]` choices made so the user can steer Chapter 2 effortlessly.

## Starter `STYLE-GUIDE.md` calibration matrix

Before drafting Chapter 1, ensure `STYLE-GUIDE.md` locks concrete stylistic rails instead of vague adjectives ("good writing"):

- **POV & distance:** Exact perspective (`first-person retrospective`, `tight third-person limited`, `alternating dual-POV`, `distant omniscient`) and whether free indirect discourse is heavy, moderate, or restrained.
- **Tense & register:** `past` or `present`; sentence-cadence bias (spare/clipped, conversational/vernacular, layered/periodic, brisk procedural).
- **Sensory & emotional lens:** What the narrator notices first (architectural wear, social status cues, physical threat, financial cost, weather) and how emotion surfaces (subtext and physical behavior vs explicit interior reflection).
- **Project-specific anti-slop boundaries:** Explicit clichés or genre tropes the author wants banned in this specific book.
