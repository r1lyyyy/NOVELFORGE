# NOVELFORGE Terminology Glossary

Standardized terms shared across all skills, router rules, templates, and validation scripts.

- **Canon (`canon`):** Established, binding fictional truth in the novel project.
- **Canon Authority Hierarchy:** The 7-level precedence order resolving conflicts from current user instruction (Level 1) down to agent suggestions (Level 7).
- **Canon Dependency Graph:** Directed map linking Characters -> Relationships -> Events -> Plotlines -> Chapters/Scenes -> Worldbuilding -> Timeline -> Knowledge -> Setups.
- **Creative Authority Mode:** One or more combinable operating stances (`collaborative`, `autonomous`, `director`, `editor`, `researcher`, `continuity_supervisor`, `ghostwriter`) defining how much initiative the agent takes.
- **Deliberately Ambiguous (`deliberately_ambiguous`):** A fact intentionally left unresolved by the author; protected from accidental "completion."
- **Epistemic Ledger (`indexes/knowledge.json`):** Per-character record of who knows, suspects, mistakes, or conceals each fact/secret and at what `timeline_order` they learned it.
- **Operation Type:** The router's 10-way classification of user intent: `creation`, `introduction`, `development`, `modification`, `removal`, `resolution`, `retcon`, `analysis`, `execution`, `audit`.
- **Provisional Assumption (`[ASSUMPTION]` / `tentative_canon`):** A reasonable working choice made so creative momentum isn't blocked by missing details, clearly flagged for user confirmation.
- **Setup / Payoff Ledger (`indexes/setups.json`):** Tracker of foreshadowing, planted clues, Chekhov's guns, reader/character awareness, and resolution status.
- **Slop (AI Slop):** Generic, formulaic, inflated, rhythmically uniform, or emotionally clichéd prose produced by unguided LLM defaults.
- **Stable ID:** Immutable kebab-case entity identifier (`char-*`, `rel-*`, `plot-*`, `evt-*`, `loc-*`, `org-*`, `rule-*`, `sec-*`, `setup-*`, `ch-*`, `sc-*`, `res-*`, `dec-*`, `chg-*`).
- **Timeline Order (`timeline_order`):** Monotonic numeric key establishing chronological sequence even when absolute calendar dates are intentionally omitted (`chronology_mode: relative`).
