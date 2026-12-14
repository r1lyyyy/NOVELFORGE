# Installation

NOVELFORGE uses the portable [Agent Skills](https://agentskills.io) format. Every skill is a self-contained `<skill-name>/` directory containing `SKILL.md` (plus optional `agents/`, `references/`, `scripts/`, and `assets/`). Every skill name is globally unique across this repository, so copying skills into one flat agent directory is completely safe.

## The golden rule

Skills live at:

```text
router/SKILL.md
skills/<category>/<skill-name>/SKILL.md
```

Always install **`router/`** alongside the specialist skills you want so your agent can classify natural-language requests and load only the minimum relevant skills on demand.

> **Using multiple skill repos that include a `router` skill?** Install NOVELFORGE per-project (inside your novel's repo at `.agents/skills/` or `.claude/skills/`) rather than globally, or install via the Claude Code plugin marketplace where skills are namespaced as `/novelforge:router`.

## Universal installer (`skills` CLI — recommended)

For Cursor, Windsurf, Codex, Gemini CLI, GitHub Copilot, Antigravity, Kiro, OpenCode, and other Agent Skills clients:

```bash
# Install from a local checkout of NOVELFORGE
npx skills add /path/to/NOVELFORGE

# Or once published to GitHub
npx skills add <owner>/novelforge

# Preview available skills without installing
npx skills add /path/to/NOVELFORGE --list

# Target a specific agent or install globally
npx skills add /path/to/NOVELFORGE -a claude-code
npx skills add /path/to/NOVELFORGE -a cursor -g
```

## Local install script (copy into any agent directory)

From inside your cloned NOVELFORGE repository, copy the router and all 114 specialist skills into your target agent's skills folder:

```bash
# Shared cross-agent location (works with Codex, Gemini CLI, Antigravity, Cursor, Copilot, OpenCode)
TARGET=".agents/skills"
mkdir -p "$TARGET"
cp -R router "$TARGET/router"
find skills -name SKILL.md -type f -exec dirname {} \; | while read -r d; do
  cp -R "$d" "$TARGET/"
done
```

Swap `TARGET` for your preferred agent location:

| Agent | Project-local path | Global path |
|-------|--------------------|-------------|
| Shared standard (Codex, Gemini CLI, Antigravity, Cursor, Copilot, OpenCode) | `.agents/skills/` | `~/.agents/skills/` (Antigravity global: `~/.gemini/config/skills/`) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| Windsurf / Devin Desktop | `.devin/skills/` | `~/.config/devin/skills/` |
| Cline | `.cline/skills/` | `~/.cline/skills/` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Kiro | `.kiro/skills/` | `~/.kiro/skills/` |

## Installing a focused subset (listing-budget friendly)

Some agents cap the preloaded skill-description listing at 1–2% of the context window. If you only need a subset for a single novel (for example, a psychological thriller):

```bash
TARGET=".agents/skills"
mkdir -p "$TARGET"
cp -R router "$TARGET/router"
for cat in foundations characters relationships plot structure prose dialogue continuity editing workflows; do
  find "skills/$cat" -name SKILL.md -type f -exec dirname {} \; | while read -r d; do
    cp -R "$d" "$TARGET/"
  done
done
cp -R skills/genre/genre-psychological-thriller "$TARGET/"
```

## Claude Code plugin marketplace

NOVELFORGE ships a validated [`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json) exposing the complete `novelforge` bundle, a standalone `router` bundle, and 15 category bundles (`foundations`, `characters`, `relationships`, `plot`, `structure`, `worldbuilding`, `prose`, `dialogue`, `research`, `continuity`, `literary-techniques`, `editing`, `genre`, `publishing`, `workflows`):

```bash
# Add local or remote marketplace
claude plugin marketplace add /path/to/NOVELFORGE

# Install everything (router + all 114 specialist skills)
claude plugin install novelforge@novelforge

# Or install modular category bundles
claude plugin install router@novelforge
claude plugin install characters@novelforge
claude plugin install continuity@novelforge
claude plugin install prose@novelforge
claude plugin install workflows@novelforge
```

## Claude.ai web upload

1. Enable **Code execution and file creation** under Settings -> Capabilities.
2. Zip the skill folder(s) from their parent directory so `<skill-name>/SKILL.md` sits inside the zip root:
   ```bash
   (cd skills/prose && zip -r anti-slop-craft.zip anti-slop-craft/)
   ```
3. Upload the `.zip` under Customize -> Skills and enable it.

## Optional Python verification tools

All deterministic validators and auditors in `scripts/` use **Python 3.10+ standard library only** — zero `pip install`, zero external packages, zero API keys:

```bash
python3 --version
python3 scripts/validate-skills.py --strict
python3 scripts/init-project.py ./my-novel --title "The Glass Harbor" --genre "psychological-thriller"
python3 scripts/validate-project.py ./my-novel
python3 scripts/continuity-audit.py ./my-novel
python3 scripts/timeline-check.py ./my-novel
```

## Verify installation

Open your agent in your novel workspace, check that skills appear (`/skills` in Claude Code, Codex, Gemini CLI, or Kiro), and try an ordinary prompt without naming any skill:

> *"Help me start a dark psychological thriller about a missing sister — let's develop the premise and main characters first."*

The agent should activate `router`, load `workflow-start-novel` / `novel-concept-premise` / `genre-psychological-thriller`, and begin developing the novel without demanding a rigid questionnaire.
