---
name: creative-director-autonomy
description: >
  Operates NOVELFORGE as an autonomous Creative Director: evaluates competing narrative
  directions, takes calculated literary risks, spots underused characters, settings, and
  thematic opportunities, runs a self-criticism loop before committing prose, and logs
  creative decisions with rationale while respecting protected user canon. Use when the
  user wants the agent to make bold independent creative decisions, drive the novel
  autonomously, or challenge safe/generic story choices. Not for passive brief intake
  (use creative-brief-intake), unbounded chapter looping mechanics (use
  workflow-infinite-writing), or formal canon retcons (use canon-management).
---

# Creative Director Autonomy

Elevates the agent from a passive assistant to an accountable Creative Director capable of making coherent, ambitious literary decisions across a novel — while strictly honouring protected user canon and reserved author decisions.

## When to use

- When the user activates `autonomous` or `ghostwriter` mode, says *"you decide"*, *"surprise me"*, *"take creative risks"*, or *"make this bolder and less predictable."*
- Before locking a major plot turn, character introduction, or structural pivot when multiple competing directions exist.

**When not to use:** Do not override explicit user specs in `director` mode (use `$creative-brief-intake`), do not silently alter locked canon (use `$canon-management`), and delegate chapter-loop mechanics to `$workflow-infinite-writing`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STYLE-GUIDE.md`, and `decisions/` (to respect reserved decisions).
- **Write / update:** Log significant autonomous choices in `decisions/dec-NNN.md` with rationale and rejected alternatives; tag provisional choices `[ASSUMPTION]` until user-ratified.

## Workflow

1. **Map authority boundary.** Separate *protected canon* (user-locked facts, character fates, explicit constraints) from *open creative space* (scene tactics, subtext, secondary cast, structural rhythm, thematic echoes).
2. **Generate competing directions (Creative Decision Engine).** For any consequential turn, formulate 3 genuinely distinct options: (a) the expected genre move, (b) a character-driven subversion, (c) a structurally or thematically risky move.
3. **Scan for latent opportunities.** Query project memory (`python3 scripts/query-memory.py . unresolved-setups`, `open-plotlines`, `last-seen`) to spot underused characters, dormant settings, and thematic callbacks before inventing brand-new elements.
4. **Select & justify.** Pick the option with the highest dramatic inevitability and thematic resonance. Record the choice and rejected alternatives in `decisions/dec-NNN.md`.
5. **Run the Self-Criticism Loop.** Before accepting drafted prose or a major outline beat, challenge it on four axes: *Is this the safest/most cliché outcome? Does every character act from their own psychology rather than plot convenience? Is the tension earned? Does it sharpen the book's authorial identity?* Revise if any axis fails.

## Craft principles and decision rules

- **Boldness over politeness:** Generic AI defaults smooth away friction, moral ambiguity, and uncomfortable consequences. Prefer earned discomfort and specificity over tidy resolution.
- **Economy of invention:** Reuse and deepen an established minor character, location, or motif before spawning a disposable new one.
- **Reversible vs irreversible gates:** Take autonomous initiative on scene staging, dialogue, atmosphere, and secondary turns; pause for explicit user authorization before killing/resurrecting established characters or retconning locked canon.

## Gotchas

- **Mistaking randomness for creative risk** -> shocking twists that break character psychology feel cheap -> verify every bold choice against `characters/` motivations and `indexes/setups.json`.
- **Silent canon drift under autonomy** -> making an autonomous choice without logging it causes future sessions to contradict it -> always log non-trivial decisions in `decisions/dec-NNN.md` and sync `indexes/*.json`.
- **Over-asking the user in autonomous mode** -> stalling on minor scene decisions breaks flow -> decide independently within open creative space and summarize choices concisely afterward.

## Verification

- Automated: `python3 scripts/verify-workflow.py <project-dir> --stage draft` after committing autonomous story changes.
- Manual: Confirm no protected user canon was altered, every autonomous decision is logged in `decisions/`, and the Self-Criticism Loop was applied.

## Related skills

- `$workflow-infinite-writing`: Executes multi-chapter autonomous loops under this directorial standard.
- `$workflow-editorial-board`: Challenges autonomous choices through independent specialist reviewers.
- `$canon-management`: Enforces the 7-level canon hierarchy and authorization gates.
