# Contributing to NOVELFORGE

Thank you for helping grow NOVELFORGE! Every contribution must preserve three pillars: **portability across Agent Skills clients**, **authentic literary craft without rigid formulas**, and **deterministic validation**.

## Before authoring a skill

1. Read [`docs/SKILL-FORMAT.md`](docs/SKILL-FORMAT.md) and [`docs/QUALITY-STANDARDS.md`](docs/QUALITY-STANDARDS.md).
2. Start from [`templates/SKILL.template.md`](templates/SKILL.template.md).
3. Verify the job is not already owned by an existing skill in [`docs/SKILL-CATALOG.md`](docs/SKILL-CATALOG.md). If it overlaps, either extend the existing skill's `references/` or define crisp `Not for ...` boundaries in both skills.

## Authoring checklist

- Place the skill at `skills/<category>/<skill-name>/SKILL.md` with `name` matching the folder name exactly.
- Frontmatter contains **only** `name` and `description`.
- `description` is third-person, concrete, 240–650 characters (max 1,024), free of `<` or `>`, and ends with a `Not for ...` clause naming neighbouring skills.
- Body is under 500 lines and includes `## Gotchas`, concrete project-memory hooks, and a verification check (automated script + manual fallback).
- Add `agents/openai.yaml` with `display_name`, `short_description` (25–64 chars), and `default_prompt` mentioning `$<skill-name>`.
- Reference files over 100 lines include `## Contents` within the first 30 lines and never link to other reference files.
- Register the skill in `router/references/skill-catalog.md` (and `router/SKILL.md` / `router/references/conflict-resolution.md` if needed).
- Add routing test cases in `tests/routing/routing-cases.json`.

## Verification commands

Run all checks before opening a pull request:

```bash
python3 scripts/generate-catalog.py
python3 scripts/validate-skills.py --strict
python3 scripts/reference-check.py
python3 scripts/run-routing-tests.py
python3 -m unittest discover -s tests -v
```

All commands must exit `0` with zero errors and zero warnings.
