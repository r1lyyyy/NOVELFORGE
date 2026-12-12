---
name: replace-with-skill-name
description: >
  State the concrete novel-writing capability this skill delivers and the specific
  craft or memory problem it solves. Use when the user asks to ... (use natural
  phrases writers actually say). Not for ... (name the neighbouring skill that
  owns the adjacent job, e.g., use other-skill).
---

# Replace With Skill Title

One-paragraph summary of the exact literary, structural, or memory outcome this skill owns, and how it respects the user's creative vision without imposing rigid formulas.

## When to use

- Use when the user asks to ...
- Use when another workflow hands off ...

**When not to use:** Hand off adjacent work to `$neighbour-skill` (explain boundary).

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, and the relevant `indexes/*.json` or entity files.
- **Write / update (only for execution/modification operations, never during pure analysis):** List exact records updated and any change-log entry required.

## Workflow

1. **Inspect context.** Check existing canon, constraints, tone, and active creative authority mode before proposing or writing anything.
2. **Diagnose or plan.** Identify dependencies, ambiguities, and provisional assumptions (`[ASSUMPTION]`). Ask at most one targeted question only if ambiguity materially changes the outcome.
3. **Execute.** Apply the specialist craft rules below while preserving the author's voice and established canon.
4. **Update memory.** Synchronize Markdown records, JSON indexes, and `revisions/change-log.md` if canon changed.
5. **Verify & hand off.** Run the verification check below and summarize concrete changes, assumptions, and open tensions.

## Craft principles and decision rules

- **Principle 1:** Explain the craft decision and *why* it matters (move the agent off generic AI defaults).
- **Principle 2:** State explicit boundaries, tradeoffs, and genre/voice adaptations.
- **Principle 3:** State what *not* to force on the story.

## Gotchas

- **Symptom or failure mode** -> underlying cause -> concrete remedy and how to verify it.
- **Symptom or failure mode** -> underlying cause -> concrete remedy and how to verify it.

## Verification

- Automated (when Python is available): state exact `python3 scripts/...` command and what passing looks like.
- Manual fallback: concise checklist the agent verifies directly against project files and prose.

## Resources

- Read `references/example.md` when ... (state exact branch condition).

## Related skills

- `$related-skill`: concise description of the adjacent responsibility it owns.
