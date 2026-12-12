---
name: novel-roadmap-scope
description: >
  Scopes a novel's length, narrative ambition, planning style, and developmental
  milestones across architect, pantser, and headlamp hybrid workflows without
  forcing rigid beat sheets or formulas. Use when sizing whether an idea fits a
  novella, novel, or epic, deciding how much to plan before drafting, building
  an adaptive milestone roadmap, or diagnosing an over-scoped or under-fueled
  plan. Not for named structural models (use narrative-frameworks), multi-book
  series planning (use series-architecture), or revising an existing draft (use
  developmental-structural-edit and revision-planning).
---

# Novel Roadmap & Scope

Right-sizes a novel's length, narrative complexity, planning granularity, and developmental milestones to match both the story's real weight and how the author actually likes to write — supporting architect, discovery/pantser, and headlamp/hybrid workflows without imposing beat-sheet orthodoxy.

## When to use

- Estimating whether a concept naturally supports a novella, tight novel, standard novel, or expansive doorstopper (`creation` / `development`).
- Choosing or adapting a planning mode (architect, pantser/discovery, or headlamp/hybrid) before or during drafting.
- Building a flexible milestone roadmap in `outlines/` that tracks narrative momentum, dependencies, and readiness without choking discovery.
- Diagnosing a project whose cast, world, and subplots have outgrown one book — or whose premise is stretched thin across too many padded chapters (`analysis`).

**When not to use:** When the user specifically wants a named dramatic structure (three-act, five-act, Kishōtenketsu, seven-point, circular), use `$narrative-frameworks`. When planning nonlinear or experimental forms, use `$nonlinear-experimental-structure`. When spanning multiple books, use `$series-architecture`. When fixing an already-drafted manuscript, use `$developmental-structural-edit` and `$revision-planning`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STORY-BIBLE.md`, `indexes/characters.json`, `indexes/plotlines.json`, and any existing files in `outlines/`.
- **Write / update (only for `creation` or approved `development`, never forcing an outline when the user prefers discovery drafting):**
  - `PROJECT.md` — `target_word_count`, `pov_structure`, `chronology_mode`, and current stage.
  - `outlines/` — optional planning roadmap calibrated strictly to the chosen planning style (full chapter roadmap for architects, horizon map for headlamp writers, or lightweight compass + rolling continuity capture for discovery writers).
  - `decisions/dec-NNN.md` — log intentional scope expansions, cuts, or planning-mode switches.

## Workflow

1. **Measure the story's real narrative weight.** Count the load-bearing variables already implied by `CREATIVE-BRIEF.md`: POV count, active plotlines, major character arcs, worldbuilding onboarding burden, time span, and genre/readership expectations.
2. **Calibrate target scope honestly.** Compare the story's weight against realistic length bands (table below). Flag mismatches plainly — e.g., five POVs + three political factions + a magic system will choke inside 65,000 words, while a single intimate two-hander crisis will feel padded at 140,000 words unless expanded structurally.
3. **Select the author's planning mode (never force Architect mode).** Ask or infer from `CREATIVE-BRIEF.md` and `creative_modes` how much advance blueprint helps vs suffocates the author:
   - **Architect:** Build a chapter-or-sequence roadmap in `outlines/` with cause-and-effect checkpoints, POV allocation, and setup/payoff windows.
   - **Headlamp / Hybrid:** Lock the next 3–5 chapters clearly, sketch 2–4 loose mid/late horizon landmarks (`tentative_canon`), and leave the space between open for organic discovery.
   - **Pantser / Discovery:** Skip a full outline entirely. Capture a one-page **Story Compass** (premise tension, opening state, active desires/pressures, non-negotiable constraints) and rely on post-chapter memory sync (`indexes/`, `timelines/`) to keep continuity airtight as the novel unfolds.
4. **Define developmental milestones by story function, not arbitrary page percentages.** Instead of forcing "Inciting Incident at 12% / Dark Night at 75%," track concrete story milestones (e.g., *Opening status quo destabilized*, *First irreversible commitment*, *Mid-novel paradigm shift or complication*, *Convergence of strands*, *Primary question confronted*, *Aftermath settled* — omitting or reshaping any milestone that doesn't fit the book's form).
5. **Set scope guardrails and review gates.** Define simple check-in triggers (e.g., every 4–6 chapters or after each major movement) to check pacing drift, cast creep, and dormant plotlines via `indexes/plotlines.json` and `indexes/setups.json`.
6. **Persist the roadmap as a living Plan (Level 5 canon), not a prison.** Record `target_word_count` in `PROJECT.md` (or `null` if intentionally open) and mark unwritten roadmap entries `planned` / `tentative_canon` so drafting discoveries can supersede them cleanly.

## Craft principles and decision rules

### Scope calibration guide (diagnostic ranges, never rigid quotas)

| Format / Scope | Typical word range | Natural structural capacity | Warning sign of mismatch |
|----------------|-------------------:|-----------------------------|--------------------------|
| **Novella** | 20k – 45k | 1–2 POVs, 1 primary tension, tight timeline, minimal world onboarding | More than 2 major subplots or sprawling travel/history |
| **Tight / Focused Novel** | 55k – 80k | 1–2 POVs, 1 main plot + 1–2 intimate subplots (literary, noir, horror, tight thriller) | Huge secondary-world lore or large ensemble needing equal screen time |
| **Standard Novel** | 80k – 115k | 1–4 POVs, 1 primary arc + 2–4 interwoven subplots, grounded world depth | Thin premise stretched with repetitive dialogue or delay scenes |
| **Expansive / Epic Novel** | 120k – 180k+ | Multi-POV ensemble, braided plotlines, complex institutions or secondary world | Low escalation or wandering cast without unifying thematic/causal gravity |

### Planning principles

- **Outlines are Level 5 canon, below drafted prose (Level 4) and user direction (Level 1).** When a character makes a truer choice during drafting than the outline predicted, adapt the roadmap rather than forcing lifeless compliance — then trace ripple effects with `$change-impact-analysis`.
- **Match planning granularity to volatility.** Early chapters and immutable canon deserve sharper detail; late-book chapters in discovery or hybrid projects should stay provisional (`tentative_canon`) until early dynamics prove themselves on the page.
- **Separate productive discovery from scope creep.** A new character or subplot that deepens the central tension is discovery; adding a fourth POV in Chapter 14 to solve a logistics convenience is scope creep. Audit new additions against remaining room before locking them in.
- **Chapter count is a pacing tool, not a contract.** Never pad scenes to hit an arbitrary chapter length or word quota, and never compress a pivotal turn into summary just to finish by Chapter 20.

## Gotchas

- **Forcing a detailed 30-chapter outline on a discovery writer** -> kills creative energy and makes the user abandon the project -> offer the Story Compass + Headlamp option immediately when the user resists heavy upfront plotting.
- **Under-sizing an ambitious cast or world** -> trying to cram 6 POVs and a revolution into 75,000 words creates rushed summaries and shallow relationships -> either narrow the POV/strand count or expand the target length / split into a series (`$series-architecture`).
- **Over-sizing a lean premise into a 120k novel** -> results in a sagging middle filled with artificial delays, side quests, and repeated arguments -> verify that the premise has enough genuine turning points or embrace a sharper 65k–80k novel or novella scope.
- **Importing rigid beat-sheet percentages unasked** -> stamping "Fun and Games" or "All Is Lost at 75%" onto literary, episodic, or nonlinear fiction -> design milestones strictly from the specific novel's dramatic contract and genre.
- **Treating `outlines/` as immutable truth after drafting diverges** -> causes later chapters to follow stale outline notes instead of what actually happened in Chapter 7 -> update `outlines/` (or archive superseded versions) whenever drafted chapters intentionally pivot.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/validate-project.py <project-dir>` to verify `PROJECT.md` metadata (`target_word_count`, `pov_structure`, `chronology_mode`) and index validity.
- **Manual fallback checklist:**
  1. Target scope honestly matches the novel's POV count, subplot load, and worldbuilding weight.
  2. Planning depth matches the user's chosen style (architect, pantser/discovery, or headlamp/hybrid) with zero forced beat sheets.
  3. Unwritten milestones are clearly tagged as living plans (`planned` / `tentative_canon`), subordinate to written canon and user changes.
  4. Periodic check-in gates are defined to catch pacing drift, cast creep, or orphaned setups before they compound.

## Related skills

- `$novel-concept-premise`: tests whether the premise has enough weight for the chosen scope.
- `$series-architecture`: handles projects whose natural weight exceeds a single standalone volume.
- `$narrative-frameworks`: supplies optional named dramatic structures when the user wants one.
- `$nonlinear-experimental-structure`: designs roadmaps for non-chronological, framed, or experimental forms.
- `$pacing-and-tension`: calibrates scene/chapter rhythm and solves sagging middles once drafting starts.
- `$revision-planning`: sequences multi-pass revision roadmaps for already-drafted manuscripts.
