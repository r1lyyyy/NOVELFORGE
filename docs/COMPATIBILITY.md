# Agent Compatibility & Graceful Degradation

NOVELFORGE targets the smallest portable subset of the [Agent Skills open specification](https://agentskills.io/specification): YAML frontmatter with `name` and `description` only, Markdown playbooks under 500 lines, and self-contained relative `references/`, `scripts/`, and `assets/` folders.

## Supported clients

| Client / Agent | Native discovery path | Activation mechanism | Notes |
|----------------|-----------------------|----------------------|-------|
| **Claude Code** | `.claude/skills/` or plugin marketplace | Auto by description · `/skill-name` · `/skills` | Supports modular category bundles via `.claude-plugin/marketplace.json` |
| **Cursor** | `.agents/skills/` or `.cursor/skills/` | Auto by description · `/skill-name` | Also reads `.claude/skills/` |
| **OpenAI Codex** | `.agents/skills/` | Implicit · `$skill-name` · `/skills` | Reads bundled `agents/openai.yaml` metadata for every skill |
| **Gemini CLI** | `.agents/skills/` or `.gemini/skills/` | Description match + consent · `/skills` | Full progressive disclosure support |
| **Antigravity** | `.agents/skills/` (global `~/.gemini/config/skills/`) | Auto by description · `/skill-name` | Native `SKILL.md` loading |
| **GitHub Copilot** | `.github/skills/`, `.agents/skills/`, `.claude/skills/` | Auto by description | Works with `gh skill` preview CLI |
| **Windsurf / Devin Desktop** | `.devin/skills/`, `.agents/skills/` | Auto by description · `/skill-name` | Zero conversion required |
| **Cline** | `.cline/skills/`, `.claude/skills/` | Auto by description · `/skill-name` | Individual on/off toggles in skills panel |
| **Kiro** | `.kiro/skills/` | Auto by description · `/skill-name` | Default agent auto-discovers |
| **OpenCode / Goose / Roo Code** | `.agents/skills/` or tool-specific path | Auto by description | Portable Markdown core |
| **Claude.ai** | Uploaded `.zip` per skill | Auto in chat | Upload zipped `<skill-name>/` directory |

## Managing skill listing budgets

Installing all 115 skills (router + 114 specialists) may exceed compact preloaded listing budgets in some hosts (for example, 1% of context window in Claude Code or 2% in Codex). Two clean mitigations:

1. **Install modularly:** Install `router` + core categories (`foundations`, `characters`, `relationships`, `plot`, `prose`, `dialogue`, `continuity`, `editing`, `workflows`) + only the 1–3 `genre/*` skills relevant to your active novel.
2. **Raise host listing budget** where supported (e.g., `skillListingBudgetFraction` in Claude Code or `skills.max_context_tokens` in Codex).

## Graceful degradation matrix

NOVELFORGE works with ordinary agent file access and degrades cleanly when optional capabilities are absent:

| Environment capability | Full mode behavior | Degraded fallback (no breakage) |
|------------------------|--------------------|---------------------------------|
| **Python 3.10+ shell access** | Runs `init-project.py`, `validate-project.py`, `continuity-audit.py`, `timeline-check.py`, `prose-audit.py`, `reference-check.py` | Every skill embeds an equivalent manual verification checklist over `indexes/*.json` and Markdown files |
| **Web search / research tools** | Verifies facts against primary sources, records URLs and dates (`verified_fact` / `strongly_supported`) | Labels unverified domain facts `uncertain` (`[VERIFY]`) or `reasonable_inference` (`[INFERENCE]`), never fabricates citations |
| **Single-skill standalone install** | Full multi-skill routing via `router` | Every skill directory is self-contained with zero broken relative links outside its folder |
| **Model independence** | Works with any capable reasoning/writing LLM | Zero model-specific APIs, prompt hacks, or hardcoded vendor tooling |
