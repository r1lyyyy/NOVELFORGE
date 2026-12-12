# Skill Authoring Standard

NOVELFORGE follows the [Agent Skills open specification](https://agentskills.io/specification) using its smallest portable subset so every skill loads natively in Claude Code, Cursor, Windsurf, Cline, Codex, Gemini CLI, GitHub Copilot, Antigravity, Kiro, OpenCode, and any other compatible agent without conversion.

## Directory contract

Every skill lives in its own directory whose folder name matches its frontmatter `name`:

```text
skills/<category>/<skill-name>/
├── SKILL.md                 # required (< 500 lines)
├── agents/openai.yaml       # optional Codex UI metadata
├── references/              # optional deep guides loaded on demand
├── scripts/                 # optional standalone deterministic helpers
└── assets/                  # optional templates or starter data
```

The master router follows the exact same contract at `router/`. Keep all resource paths inside a skill strictly relative to that skill's own directory so copying `<skill-name>/` into any agent's skills folder works standalone with zero broken links.

## Required frontmatter

Every committed `SKILL.md` starts with YAML frontmatter containing **only** `name` and `description`:

```yaml
---
name: character-death-legacy
description: >
  Designs, evaluates, and records character deaths, presumed deaths, fake deaths,
  resurrections, and posthumous legacy without deleting historical records. Use when
  killing off a character, assessing whether a death is earned, tracking grief and
  investigative fallout, or updating deceased status. Not for character disappearances
  or long absences (use character-disappearance-return) or general character creation
  (use character-creation).
---
```

### `name` rules

- 1 to 64 characters.
- Lowercase ASCII letters, digits, and single hyphens only (`^[a-z0-9]+(?:-[a-z0-9]+)*$`).
- Must exactly equal the containing directory name.
- Globally unique across the entire repository (safe to flatten into `.agents/skills/`).

### `description` rules

- Non-empty, at most 1,024 characters (target 250–600 characters).
- Written in third person, concrete and actionable, stating **what the skill does** and **when to activate it** using natural user phrasing.
- Must end with a `Not for ...` boundary clause naming the closest neighbouring skill(s) (except `router/SKILL.md`, which dispatches everything).
- Must contain no angle brackets (`<` or `>`) and no vague marketing filler.

Optional Agent Skills fields (`license`, `compatibility`, `metadata`, `allowed-tools`) are intentionally omitted from `SKILL.md` for maximum cross-client portability. Repository licensing lives in `LICENSE`, version metadata in `VERSION`, and Codex presentation metadata in `agents/openai.yaml`.

## Body design

A NOVELFORGE skill is an operational craft playbook — not a textbook lecture and not a rigid formula. Keep every `SKILL.md` under 500 lines (typically 85–220 lines) with this consistent shape:

1. **Title + one-paragraph mandate:** State the concrete craft and memory responsibility this skill owns.
2. **`## When to use`:** Clear activation cues, operation types supported, and an explicit `**When not to use:**` handoff line naming neighbouring skills.
3. **`## Inputs and project memory`:** Which project files (`CANON.md`, `indexes/*.json`, `characters/`, `STYLE-GUIDE.md`, etc.) to inspect before acting, and which records this skill updates (or that it is read-only for analysis).
4. **`## Workflow`:** Numbered, actionable steps from inspection through execution to memory sync.
5. **`## Decision rules` / `## Craft principles`:** High-leverage literary or operational judgment rules that move an AI model off its generic defaults — explaining *why*, never forcing one formula.
6. **`## Gotchas`:** Exact heading `## Gotchas`. Real failure modes formatted as **Symptom** -> likely cause -> concrete remedy.
7. **`## Verification`:** How the agent verifies its own output before finishing (deterministic script command when available + manual checklist when running without Python).
8. **`## Resources` & `## Related skills`:** Direct links to bundled `references/`, `scripts/`, or `assets/` (saying *when* to read each) and `$skill-name` pointers to collaborating skills.

## Bundled resources

### `references/`

- Move long taxonomies, matrices, diagnostic rubrics, or branch-specific recipes into `references/`.
- Every file in `references/` must be directly linked from `SKILL.md` with an explicit condition ("Read `references/foo.md` when ...").
- Any reference file longer than 100 lines must include a `## Contents` list within its first 30 lines.
- Reference files must **never** link to other reference files (no multi-hop chains; link both from `SKILL.md`).

### `scripts/`

- Python 3.10+ standard library only, read-only by default, no network calls, clear `--help`.
- Standard CLI shape: `script.py TARGET [--json] [--strict] [--max-issues N]`.
- Standardized exit codes: `0` clean, `1` errors (or warnings under `--strict`), `2` invalid path or usage error.

### `agents/openai.yaml`

```yaml
interface:
  display_name: "Character Death & Legacy"
  short_description: "Manage earned character deaths, fallout, and legacy"
  default_prompt: "Use $character-death-legacy to design and record a character death."
```

- `short_description` must be 25–64 characters.
- `default_prompt` must reference `$<skill-name>`.

## Wiring checklist for adding a skill

A skill is not complete until all of the following pass:

1. Created under `skills/<category>/<skill-name>/SKILL.md` (with `agents/openai.yaml` and any `references/`).
2. Registered in `router/SKILL.md` (if a primary category anchor) and `router/references/skill-catalog.md` + `router/references/routing-rules.md`.
3. Added to `.claude-plugin/marketplace.json` (both the full `novelforge` bundle and its category bundle).
4. Added to `tests/routing/routing-cases.json` with trigger cases.
5. `python3 scripts/generate-catalog.py` run to sync `docs/SKILL-CATALOG.md` and skill counts.
6. `python3 scripts/validate-skills.py --strict` passes with zero errors and zero warnings.
7. `python3 -m unittest discover -s tests -v` passes completely.
