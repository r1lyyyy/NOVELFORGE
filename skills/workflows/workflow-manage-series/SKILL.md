---
name: workflow-manage-series
description: >
  Orchestrates multi-book series and shared-universe production: initializes series
  workspaces via scripts/init-series.py, manages master series memory alongside local
  volume canon, coordinates volume handoffs, publication-vs-chronological ordering,
  long-term character arcs, series-scoped setups/payoffs, and cross-book continuity
  auditing via scripts/series-audit.py. Use when starting a multi-book series, adding a
  sequel/prequel/spin-off, or auditing continuity across multiple novels. Not for
  single-novel drafting (use workflow-write-chapter) or compiling a static external
  reference bible alone (use series-bible-production).
---

# Workflow — Series & Shared Universe Management

Manages a multi-book series with a two-tier memory architecture: a master series workspace (`SERIES.md`, `SERIES-BIBLE.md`, `SERIES-CANON.md`, `indexes/series-*.json`) governing cross-book invariants, while each individual novel under `books/` retains its own full NOVELFORGE local canon.

## When to use

- When starting a trilogy, duology, ongoing series, or shared universe of interconnected standalones.
- When launching Book 2+ (carrying over character states, world rules, and unresolved series setups from prior volumes).
- When auditing continuity, chronology, lore, or stylistic consistency across multiple books.

**When not to use:** Use `$workflow-start-novel` for a standalone book, `$series-architecture` for macro arc design before scaffolding, and `$series-bible-production` for formatting an external handoff bible.

## Inputs and project memory

- **Read first:** `SERIES.md`, `SERIES-CANON.md`, `indexes/series-manifest.json`, `indexes/series-characters.json`, `indexes/series-arcs.json`, `indexes/series-lore.json`, and the prior volume's `indexes/*.json`.
- **Write / update:** Maintain `indexes/series-manifest.json` and master series records; never silently alter a locked/published prior volume's `manuscript/` without explicit retcon authorization.

## Workflow

1. **Initialize or inspect the series workspace.** For a new series, run:
   `python3 scripts/init-series.py <series-dir> --title "<Title>" --genre "<genre>" --planned-books N --scaffold-books M`
2. **Configure chronology & volume contracts.** Record each book in `indexes/series-manifest.json` with `volume`, `status`, and `chronology_mode` (`sequential`, `prequel`, `parallel`, `spinoff`).
3. **Execute volume handoff (Book N -> Book N+1).** Carry forward surviving characters' final statuses, active injuries/traumas, evolved relationships, immutable world rules, and `scope: "series"` setups into Book N+1's `indexes/`. Keep `confirmed_dead` characters dead unless explicitly authorized for flashback or world-rule resurrection.
4. **Track long-term arcs & motifs.** Record multi-book mysteries, thematic progressions, and recurring symbols in `indexes/series-arcs.json` and `SERIES-BIBLE.md`.
5. **Run cross-book continuity verification.** Execute `python3 scripts/series-audit.py <series-dir> --strict` (or `python3 scripts/verify-workflow.py <series-dir> --stage series --strict`) after every volume handoff or major lore update.

## Craft principles and decision rules

- **Two-tier canon authority:** Locked prior volumes outrank active volume drafts. Any deliberate change to an earlier book's established fact requires a formal ruling in `SERIES-CANON.md`.
- **Book-level satisfaction + series momentum:** Every volume must deliver its own complete dramatic arc while advancing the overarching series inquiry.
- **Publication vs chronological clarity:** Explicitly mark prequels and parallel timelines in `series-manifest.json` so automated chronology checks verify intent rather than raising false alarms.

## Gotchas

- **Accidentally resurrecting a dead character in Book 2** -> copying a Book 1 starting cast list instead of its ending state -> always seed Book N+1 from Book N's *final* `indexes/characters.json` and run `scripts/series-audit.py`.
- **Silent world-rule drift across books** -> loosening a magic/tech limitation in Book 3 breaks Book 1 stakes -> mirror shared rules in `indexes/series-lore.json` and verify with `series-audit.py`.
- **Forgotten series-wide setups** -> tagging a clue in Book 1 without `scope: "series"` hides it from cross-book checks -> tag multi-book clues with `"scope": "series"` in `indexes/setups.json`.

## Verification

- Automated: `python3 scripts/verify-workflow.py <series-dir> --stage series --strict` (runs `scripts/series-audit.py`).
- Manual: Confirm volume handoff checklist in `references/series-sync-protocol.md` is complete and `SERIES-CANON.md` logs any cross-book rulings.

## Resources

- Read `references/series-sync-protocol.md` for the volume handoff checklist and master-vs-local canon sync rules.

## Related skills

- `$series-architecture`: Designs macro multi-book arcs and volume promises.
- `$series-bible-production`: Compiles an external-ready series bible digest.
- `$canon-management`: Arbitrates retcons when a later volume collides with an earlier one.
