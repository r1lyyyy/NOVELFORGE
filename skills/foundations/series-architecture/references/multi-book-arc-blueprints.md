# Multi-Book Arc Blueprints & Volume Contracts

## 1. Series Structures

| Structure | Book 1 promise | Middle volume danger | Finale requirement |
|-----------|----------------|----------------------|--------------------|
| **Duology** | Complete personal turn + macro rupture | N/A | Pays off both halves symmetrically |
| **Trilogy** | Standalone victory that reveals larger cost | Book 2 "bridge sag" — must have its own decisive shift | Converges character, plot, and thematic inquiries |
| **Episodic / Detective Series** | Self-contained case + evolving protagonist wound | Stagnant protagonist or soap-opera escalation | Each book closes its case while shifting relational/moral baseline |
| **Interconnected Standalones** | Complete story for POV A in shared world | Contradicting locked canon from prior books | Shared lore & timeline invariants verified via `scripts/series-audit.py` |

## 2. Cross-Volume Setup Discipline

- Tag multi-book clues with `"scope": "series"` in `indexes/setups.json` so `scripts/series-audit.py` tracks them across volumes.
- Every book must resolve **at least 70% of its local questions** while leaving 1–3 deliberate series-level tensions open.
- Never silently retcon a locked prior volume; log any required adjustment in `SERIES-CANON.md`.
