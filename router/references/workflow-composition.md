# Workflow Composition & Staged Loading

## Contents

- [Standard execution order](#standard-execution-order)
- [Staged loading for complex requests](#staged-loading-for-complex-requests)
- [Canonical multi-skill playbooks](#canonical-multi-skill-playbooks)
- [Dynamic pivot protocol](#dynamic-pivot-protocol)

## Standard execution order

When a request activates multiple skills, execute them in this deterministic order so upstream decisions inform downstream prose and audits catch errors before handoff:

1. **Project & Canon Intake:** Read `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, and relevant `indexes/*.json` (`creative-brief-intake`, `canon-management`).
2. **Impact & Research Gate:** If modifying/retconning canon, run `change-impact-analysis`. If factual/period details are needed, run `domain-research-protocol` / `historical-period-accuracy`.
3. **Narrative Architecture:** Design characters, relationships, plotlines, worldbuilding, or structure (`characters/*`, `relationships/*`, `plot/*`, `structure/*`, `worldbuilding/*`, `genre/*`).
4. **Prose & Dialogue Execution:** Draft or revise actual manuscript pages (`prose-craft-composition`, `natural-dialogue-craft`, `dialogue-subtext-conflict`, `literary-techniques/*`).
5. **Craft & Anti-Slop Pass:** Run `anti-slop-craft` / `anti-ai-pattern-revision` / `voice-differentiation` on drafted or revised prose.
6. **Continuity & Memory Sync:** Update entity Markdown files, synchronized `indexes/*.json`, and `revisions/change-log.md`; run `continuity-auditing`, `timeline-chronology`, and `knowledge-state-tracking` (plus deterministic Python scripts when available).

## Staged loading for complex requests

Do NOT read 12 `SKILL.md` files upfront if the request unfolds across distinct phases. Load in waves:

- **Wave 1 (Plan & Canon):** Load only intake + architecture + impact skills; produce the plan and confirm any blocking decision.
- **Wave 2 (Drafting):** Load prose + dialogue + genre + scene skills; write the chapter or scene.
- **Wave 3 (Verification):** Load anti-slop + continuity + timeline skills; audit and update persistent memory.

## Canonical multi-skill playbooks

### Playbook A: Long-arc character introduction with hidden betrayal and sacrificial death
- **Wave 1:** `character-creation` -> `character-psychology` -> `relationship-architecture` -> `betrayal-and-loyalty` -> `character-secrets-knowledge` -> `foreshadowing-payoff-ledger` -> `character-death-legacy`.
- **Wave 2 (Chapter entrance):** `character-introduction` -> `scene-intelligence` -> `prose-craft-composition` -> `natural-dialogue-craft`.
- **Wave 3:** `anti-slop-craft` -> `knowledge-state-tracking` -> `continuity-auditing`.

### Playbook B: Devastating character death in an ongoing novel
- **Wave 1:** Confirm authorization (`canon-management`) -> evaluate earned impact (`character-death-legacy`, `human-emotional-realism`, `narrative-events-consequences`) -> trace ripple effects (`change-impact-analysis`, `relationship-evolution`).
- **Wave 2:** Draft scene (`scene-intelligence`, `prose-craft-composition`, `irony-ambiguity-restraint`).
- **Wave 3:** Move profile to `characters/deceased/`, update `indexes/characters.json`, `events.json`, `knowledge.json` (delay knowledge for absent survivors!), run `continuity-auditing`.

### Playbook C: Third-act restructuring
- **Wave 1:** `manuscript-audit-diagnostics` -> `developmental-structural-edit` -> `climaxes-and-resolutions` -> `pacing-and-tension` -> `change-impact-analysis`.
- **Wave 2:** `revision-planning` -> `targeted-scene-chapter-revision` (chapter by chapter, archiving superseded drafts).
- **Wave 3:** `foreshadowing-payoff-ledger` -> `continuity-auditing` -> `timeline-chronology`.

### Playbook D: Research-grounded historical/procedural chapter
- **Wave 1:** `domain-research-protocol` + `historical-period-accuracy` -> save `research/res-*.md` -> `research-to-canon-integration`.
- **Wave 2:** `workflow-write-chapter` + `prose-craft-composition` + `description-atmosphere-tone`.
- **Wave 3:** `anti-slop-craft` + `continuity-auditing`.

## Dynamic pivot protocol

Re-consult `router/SKILL.md` mid-task only when:
- Drafting exposes an unresearched factual dependency -> load `domain-research-protocol`.
- Drafting exposes a canon contradiction -> halt and load `canon-management` + `change-impact-analysis`.
- The user pivots from brainstorming to drafting (or from drafting to full manuscript critique) -> switch mode and load the corresponding `execution` or `editing` skill.
