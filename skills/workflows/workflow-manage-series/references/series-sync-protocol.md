# Series Sync & Volume Handoff Protocol

## 1. Volume Handoff Checklist (Book N -> Book N+1)

Before drafting Chapter 1 of Book N+1:

1. Lock Book N's final `indexes/*.json` and run `python3 scripts/verify-workflow.py books/book-0N --stage publish`.
2. Copy surviving characters' **ending** states (`status`, `birth_year`, `physical_traits`, lasting injuries/scars, key possessions) into Book N+1's `indexes/characters.json`.
3. Carry forward `confirmed_dead` entries so `series-audit.py` guards against accidental reappearance.
4. Copy shared `indexes/world-rules.json` invariants unchanged.
5. List all `scope: "series"` entries from Book N's `indexes/setups.json` in Book N+1's planning notes and `indexes/series-arcs.json`.
6. Record Book N+1 in `indexes/series-manifest.json` with accurate `chronology_mode` (`sequential`, `prequel`, `parallel`, or `spinoff`).

## 2. Master vs Local Canon Sync

- **Master (`indexes/series-*.json`):** Immutable character facts, cross-book death ledger, overarching mystery states, shared world rules, and recurring motifs.
- **Local (`books/book-XX/indexes/*.json`):** Volume-specific scenes, temporary injuries, chapter timelines, and local subplots.
- **Audit cadence:** Run `python3 scripts/series-audit.py <series-root>` at volume start, midpoint, and volume lock.
