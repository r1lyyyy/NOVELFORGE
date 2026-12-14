---
name: workflow-planning-studio
description: >
  Provides a dedicated, non-destructive planning studio that operates independently of
  manuscript drafting: Concept Explorer, Story Possibility Engine, Plot Simulator,
  Ending Laboratory, Character Relationship Mapper, Chapter/Scene Architect, and Story
  Stress Tester. Explores competing plot branches in outlines/sandbox/ without
  contaminating canon until authorized, and tracks outline-to-draft sync via
  scripts/outline-sync.py. Use when brainstorming, outlining, testing alternative
  endings, or simulating plot consequences before writing. Not for drafting finished
  prose (use workflow-write-chapter) or revising existing chapters (use
  workflow-revise-chapter).
---

# Workflow — Non-Destructive Planning Studio

Separates creative exploration from canonical execution so authors and agents can test five competing plot directions, simulate consequences, stress-test endings, and architect chapters without ever corrupting `CANON.md`, `indexes/*.json`, or `manuscript/chapters/`.

## When to use

- When the user wants to brainstorm, outline, compare alternative plot branches or endings, stress-test a story idea, or plan chapters/scenes before drafting.
- When entering `collaborative` or `analysis` mode on an existing project and exploring *"what if..."* scenarios.

**When not to use:** Do not use this studio when the user asks to write finished prose (`$workflow-write-chapter`) or surgically edit an existing chapter (`$workflow-revise-chapter`).

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STORY-BIBLE.md`, `outlines/`, and `indexes/*.json` (read-only during exploration).
- **Write / update:** Write exploratory branches **only** to `outlines/sandbox/<branch-slug>.md` with `canon_status: proposed`. Promote a chosen branch to `outlines/chapters.json`, `STORY-BIBLE.md`, and `decisions/dec-NNN.md` only after explicit approval (or Creative Director lock in autonomous mode).

## Workflow

1. **Select the planning mode** (see `references/planning-modes-guide.md`):
   - *Concept Explorer* — stress-test premises and originality.
   - *Story Possibility Engine* — generate 3–5 genuinely divergent directions from the current story state.
   - *Plot Simulator* — trace second- and third-order consequences of a proposed turn across characters, factions, and timelines.
   - *Ending Laboratory* — compare closed, bittersweet, tragic, quiet, and ambiguous endings against reader promises.
   - *Chapter & Scene Architect* — build `outlines/chapters.json` and scene cards (`outlines/scenes/`), or rolling 3-chapter headlamp plans for discovery writers.
   - *Story Stress Tester* — attack the proposed plan for plot holes, passive protagonists, coincidence crutches, and sagging middles.
2. **Work non-destructively.** Keep all unapproved exploration inside `outlines/sandbox/`. Never mutate `manuscript/chapters/` or `indexes/*.json` during planning.
3. **Promote & sync.** Once a plan is approved, log the decision in `decisions/dec-NNN.md`, update `outlines/chapters.json`, and run `python3 scripts/outline-sync.py <project>` to check alignment with any already-drafted chapters.

## Craft principles and decision rules

- **Respect planning style:** Support architects (full chapter/scene maps), discovery/headlamp writers (rolling 3-chapter horizon), and hybrid workflows equally — never force a rigid beat sheet.
- **Divergent options, not cosmetic variations:** When generating possibilities, vary the *dramatic engine* (stakes, allegiance, reveal timing, moral cost), not just surface scenery.
- **Explicit promotion gate:** Unapproved sandbox ideas remain `proposed` forever so continuity auditors never confuse them with canon.

## Gotchas

- **Leaking sandbox ideas into `indexes/*.json`** -> causes continuity audits to flag phantom characters or contradictory events -> keep `indexes/` untouched until explicit promotion.
- **Over-planning a discovery writer** -> kills momentum with 40-chapter beat sheets -> default to a 3-chapter headlamp horizon unless the user requests a full outline.
- **Ignoring already-drafted chapters during replanning** -> creates outline-to-draft drift -> always run `scripts/outline-sync.py` before and after updating `outlines/chapters.json`.

## Verification

- Automated: `python3 scripts/verify-workflow.py <project> --stage plan` (runs `validate-project.py` + `outline-sync.py`).
- Manual: Confirm `manuscript/chapters/` was not modified and unapproved branches remain tagged `proposed` in `outlines/sandbox/`.

## Resources

- Read `references/planning-modes-guide.md` for structured templates for the Plot Simulator, Ending Laboratory, Story Stress Tester, and `outlines/chapters.json` schema.

## Related skills

- `$novel-roadmap-scope`: Sizes project length and architect vs headlamp planning scope.
- `$scene-intelligence`: Designs individual scene objectives, conflicts, and information deltas.
- `$creative-director-autonomy`: Evaluates and locks competing directions in autonomous mode.
