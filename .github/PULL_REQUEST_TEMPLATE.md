## Description

<!-- What does this PR change and why? Reference any related issues. -->

## Type of change

- [ ] New skill (`skills/<category>/<skill-name>/`)
- [ ] Skill edit (existing `SKILL.md`, `references/`, or `agents/openai.yaml`)
- [ ] Router / composition change (`router/`)
- [ ] Shared schema, rubric, or template (`shared/`, `templates/`)
- [ ] Python tooling or tests (`scripts/`, `tests/`)
- [ ] Documentation (`docs/`, `README.md`, community files)
- [ ] Repository infrastructure (CI, packaging, config)

## Checklist

- [ ] I have read [CONTRIBUTING.md](../CONTRIBUTING.md) and, for new or edited skills, [docs/SKILL-FORMAT.md](../docs/SKILL-FORMAT.md) and [docs/QUALITY-STANDARDS.md](../docs/QUALITY-STANDARDS.md)
- [ ] Skills follow the format: frontmatter contains **only** `name` + `description`; description is 240–650 chars, third-person, ends with a `Not for ...` clause
- [ ] Body is under 500 lines with `## Gotchas`, project-memory hooks, and a verification check
- [ ] New skills are registered in `router/references/skill-catalog.md` and covered by routing cases in `tests/routing/routing-cases.json`
- [ ] `agents/openai.yaml` present with `display_name`, `short_description` (25–64 chars), and `$<skill-name>` in `default_prompt`
- [ ] All verification commands pass with zero errors and zero warnings:

  ```bash
  python3 scripts/generate-catalog.py
  python3 scripts/validate-skills.py --strict
  python3 scripts/reference-check.py --strict
  python3 scripts/run-routing-tests.py
  python3 -m unittest discover -s tests -v
  ```

- [ ] `docs/SKILL-CATALOG.md` and `.claude-plugin/marketplace.json` regenerated (`python3 scripts/generate-catalog.py`)
- [ ] User intent remains the source of truth — no imposed formulas, arcs, or AI-polished voice
