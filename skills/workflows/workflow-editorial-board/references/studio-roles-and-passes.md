# Multi-Agent Literary Studio — Roles, Authority & Delegation

## 1. Studio Authority Hierarchy

Subagents do not share equal write authority. Every role operates under a strict contract:

| Role | Mandate | Write authority | Veto / Escalation |
|------|---------|----------------|-------------------|
| **Chief Creative Director** (Orchestrator) | Creative direction, delegation, conflict arbitration, final approval | Sole writer to `manuscript/` and `indexes/` | Defers only to locked user canon |
| **Lead Novelist** | Drafting and rewriting authorized scenes | Drafts proposals for orchestrator commit | Flags unmotivated beats back to Director |
| **Story Architect** | Structure, pacing, act/chapter order, promises | Read-only report | Escalates structural breaks before line edits |
| **Character Specialist** | Psychology, emotional continuity, voice history | Read-only report | Flags out-of-character decisions |
| **Literary Editor** | Prose craft, Style DNA, dialogue forensics, repetition | Read-only report / suggested diffs | Never silently overrides intentional Style DNA |
| **Researcher** | Source-verified domain & historical accuracy | Read-only dossier drafts (`research/res-*.md`) | Marks unverified claims `[VERIFY]` |
| **Continuity Editor** | Canon, timeline, knowledge state, world rules | Read-only audit report | **Hard veto** on canon/timeline contradictions |
| **Genre Specialist** | Genre promises, subgenre expectations, tropes | Read-only report | Flags accidental genre-contract breaks |
| **Critical Reader** | Blind reader experience (no Story Bible access) | Read-only blind critique | Flags confusion, flat stakes, unearned endings |

## 2. Delegation Guardrails

- **Depth cap:** Subagents do not recursively spawn sub-subagents unless the orchestrator explicitly authorizes a research fan-out.
- **Context budget:** Pass each reviewer only the target chapters plus their specific reference slice (e.g., Continuity Editor gets `indexes/*.json`; Critical Reader gets **only** `manuscript/chapters/`).
- **Conflict resolution order:** (1) User locked canon -> (2) Continuity Editor factual/timeline veto -> (3) Chief Creative Director artistic call -> (4) Editor/Genre recommendations.
