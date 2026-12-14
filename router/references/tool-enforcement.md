# Tool Enforcement, Delegation & Workflow Reliability

## 1. Mandatory Skill & Deterministic-Tool Rules

1. **Read before improvising:** Never execute a specialized workflow (death, retcon, research, 7-pass edit, series handoff, export) without loading its owning `SKILL.md` first.
2. **Query indexes before loading whole directories:** Use `python3 scripts/query-memory.py <project> <subcommand>` (`who-knows`, `unresolved-setups`, `open-plotlines`, `where-is`, `last-seen`, `timeline`, `rules`, `search`) instead of bulk-reading every file.
3. **Stage-aware verification gate:** Run `python3 scripts/verify-workflow.py <project> --stage <plan|draft|revise|publish|series>` before handing off any milestone. Never report a milestone clean without checking its exit code.
4. **Research & citation enforcement:** When factual accuracy matters, verify with web/primary sources or explicitly tag `[VERIFY]` / `[INFERENCE]`. Run `scripts/research-audit.py` before locking chapters as canon.
5. **Checkpointing for long tasks:** Any multi-chapter or multi-pass task must maintain persistent state via `python3 scripts/workflow-state.py <project> init|checkpoint|status|complete` so interrupted sessions resume cleanly.

## 2. File Integrity & Write Gates

- **`analysis` / `planning` operations:** Strictly read-only over `manuscript/chapters/` and `indexes/*.json`. Write exploratory branches only to `outlines/sandbox/` with `canon_status: proposed`.
- **`modification` / `retcon` operations:** Archive prior chapter drafts into `manuscript/archived/` before overwriting; run `$change-impact-analysis` when altering established canon.
- **No silent deletions:** Deceased characters move to `characters/deceased/`; retired plotlines stay in `indexes/plotlines.json` with `status: resolved` or `abandoned`.

## 3. Multi-Agent Studio Delegation Contract

- **Single-writer lock:** Parallel subagents (Editorial Board reviewers, fan-out auditors, researchers) are strictly **read-only** over `manuscript/` and `indexes/`. Only the Chief Creative Director (orchestrator) commits edits after consolidating findings.
- **Authority order:** User locked canon -> Continuity Editor factual/timeline veto -> Chief Creative Director artistic call -> Specialist recommendations.
- **No duplicate work:** Assign non-overlapping mandates and chapter slices; pass the Critical Reader **only** manuscript prose (never `STORY-BIBLE.md`) for blind review.
