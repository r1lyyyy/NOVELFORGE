---
name: series-architecture
description: >
  Architects multi-book series, trilogies, duologies, and interconnected
  standalones across volume arcs, overarching mysteries, cast carryover, canon
  boundaries, and cross-volume continuity. Use when deciding standalone versus
  series, balancing Book 1 closure against series momentum, allocating
  series-wide secrets and character trajectories across books, or organizing
  multi-volume memory. Not for single-book roadmaps (use novel-roadmap-scope),
  packaging an external series bible (use series-bible-production), or
  single-novel multi-strand plots (use multi-strand-plotting).
---

# Series Architecture

Designs multi-volume fiction — duologies, trilogies, long sagas, detective/procedural runs, and interconnected standalones — so every volume delivers a complete reading experience while advancing macro arcs, protecting cross-book canon, and keeping cast, secrets, and timeline continuity airtight across years of drafting.

## When to use

- Deciding whether a sprawling premise works better as a standalone novel, a duology/trilogy, or an open-ended series (`analysis` / `creation`).
- Designing volume-level arc boundaries: what closes decisively in Book 1 versus what escalates or stays open for Books 2+.
- Planning multi-book mysteries, long-horizon foreshadowing, cast carryover, POV rotation, and aging/time jumps between volumes (`development`).
- Structuring shared series canon versus per-book project memory so later volumes never accidentally contradict or silently retcon published or locked earlier books.

**When not to use:** For scoping a single book's length and planning style, use `$novel-roadmap-scope`. For braiding multiple plotlines inside one book, use `$multi-strand-plotting`. For compiling a clean external team/publisher-ready document from existing memory, use `$series-bible-production`. For single-volume setup tracking, pair with `$foreshadowing-payoff-ledger`.

## Inputs and project memory

- **Read first (when a project or series exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STORY-BIBLE.md`, `indexes/characters.json`, `indexes/plotlines.json`, `indexes/setups.json`, `indexes/timeline.json`, and any parent series-level `SERIES-CANON.md` or `outlines/series-arc.md`.
- **Write / update (only for `creation` or approved `development`):**
  - `outlines/series-architecture.md` (or shared series root `SERIES-CANON.md` + `series-roadmap.md` when organizing multiple volume directories).
  - `CREATIVE-BRIEF.md` & `STORY-BIBLE.md` — series topology, Book 1 closure contract, and multi-book arc boundaries.
  - `indexes/plotlines.json` & `indexes/setups.json` — tag long-horizon strands and series-level setups explicitly (e.g., notes marking intended payoff volume so single-book continuity audits do not misdiagnose deliberate multi-book threads as forgotten orphans).
  - `decisions/dec-NNN.md` — log cross-volume retcon boundaries or volume-split decisions.

## Workflow

1. **Choose the series topology deliberately.** Match the architecture to the story's real engine (table below) rather than defaulting to a trilogy just because trilogies are customary.
2. **Enforce the Book 1 Integrity Contract.** Define the primary dramatic question, emotional arc, and concrete payoff that *fully resolve* in Book 1 — even if a larger threat, secret, or institutional horizon opens at the end. (Only omit Book 1 closure if the user explicitly intends a serialized cliffhanger format.)
3. **Allocate macro arcs, mysteries, and reveals across volumes.** Map which truths surface in Book 1, which reversals reshape the board in Book 2, and what stays hidden until later volumes. Record each long-range clue with both its planting volume/chapter and its target payoff volume.
4. **Plan cast carryover, evolution, and rotation.** Track how protagonists, antagonists, allies, and relationships carry forward: who ages across time skips, who steps back or departs (`absent` / `retired`), who dies permanently (`confirmed_dead`), and which new POVs or counterweights enter in later books.
5. **Define strict series canon boundaries.** Establish which facts from completed volumes are **locked external canon** (never silently altered by Book 2 ideas) versus **mutable future plans** (`tentative_canon` in unwritten volumes). Keep immutable entity IDs (`char-*`, `loc-*`, `org-*`, `rule-*`, `sec-*`) identical across all volumes.
6. **Plan organic Book 2+ onboarding.** Decide how each sequel re-grounds returning and lapsed readers in essential prior facts through active dramatic friction rather than clumsy "previously on..." exposition dumps.

## Craft principles and decision rules

### Four primary series topologies

| Topology | Volume closure vs macro arc | Best fit | Biggest hazard |
|----------|-----------------------------|----------|----------------|
| **Tight Arc (Duology / Trilogy)** | Each book resolves a complete movement while escalating one unified central crisis | Epic fantasy/SF, sweeping historical or political sagas | "Middle-book sag" where Book 2 merely bridges Book 1 and Book 3 with no core drive of its own |
| **Episodic Core + Macro Thread** | Self-contained case, mission, or crisis per book; evolving relationships and slow-burn overarching arc | Detective/mystery, espionage, urban fantasy, procedural series | Protagonist resets emotionally every book or macro threat drags out past reader patience |
| **Interconnected Standalones** | New lead(s) or central conflict per book inside one evolving world/community/family | Romance series, generational sagas, shared-city literary cycles | Cameos hijacking the new protagonist's spotlight or conflicting world timelines |
| **Long Serialized Saga** | Continuous multi-volume tapestry with shifting fronts and deep cast rotation | Sprawling multi-POV political/speculative epics | Cast bloat, forgotten early setups, and timeline drift across parallel fronts |

### Decision rules

- **Give every middle volume its own irreversible core engine.** A Book 2 must never exist solely to move pieces into place for Book 3. Give it its own primary question, antagonist or crucible, relational shift, and permanent change to the status quo.
- **Avoid "trilogy inflation."** If the material only has enough real escalation for one dense book or a tight duology, say so honestly instead of diluting momentum across three volumes.
- **Distinguish locked published/drafted canon from unwritten volume outlines.** Once Book 1 is locked, Book 2 inventions must bend to Book 1's established facts, ages, geography, and rules — unless the author explicitly authorizes a formal Book 1 revision via `$canon-management` and `$change-impact-analysis`.
- **Keep cross-book secrets auditable.** Every multi-book mystery belongs in `indexes/knowledge.json` and `indexes/setups.json` with clear volume tags so later sessions know what readers already saw versus what characters still conceal.
- **Protect relationships from "sequel amnesia."** Relationships forged, damaged, or broken in Book 1 must begin Book 2 carrying the exact residual trust, scars, and debts left at Book 1's closing scene — never silently reset for sequel convenience.

## Gotchas

- **Ending Book 1 mid-breath with zero resolved arc** -> treating Book 1 as Act 1 of one giant book -> design a complete Book 1 dramatic turn and payoff while letting the larger series horizon emerge naturally from its consequences.
- **Silent Book 2 retcons breaking Book 1** -> inventing a cool new backstory rule or lineage in Book 2 that contradicts Book 1's timeline or `world-rules.json` -> verify every sequel invention against prior-volume `CANON.md` and `indexes/` before locking it in.
- **Duplicate or drifting IDs across volume directories** -> giving the same character `char-mara` in Book 1 and `char-mara-vance` in Book 2 -> standardize one shared entity ID registry across the entire series.
- **Clumsy Chapter 1 sequel recaps** -> dumping two pages of "As she remembered from last summer..." summary at the start of Book 2 -> weave essential reminders into immediate conflict, physical consequence, or changed dynamics.
- **Flagging intentional Book 3 payoffs as Book 1 errors** -> forgetting to mark multi-book setups -> tag long-range setups with their target volume in `indexes/setups.json` (`subtlety_note` / `intended_payoff`) so single-book audits distinguish planned series threads from accidental loose ends.

## Verification

- **Automated (when project directories and Python are available):** Run `python3 scripts/series-audit.py <series-dir> --strict` (or `python3 scripts/verify-workflow.py <series-dir> --stage series --strict`) across all registered volumes, checking cross-book character survival, trait invariants, world rules, chronology, and `scope: "series"` setups.
- **Manual fallback checklist:**
  1. Series topology is explicitly chosen and fits the story's real dramatic weight (no forced trilogy stretch).
  2. Book 1 (and every middle book) has its own complete dramatic question and irreversible payoff.
  3. Cross-volume secrets, setups, cast status/aging, and relationship carryover are mapped with consistent immutable IDs.
  4. Locked prior-volume canon is explicitly separated from provisional future-volume plans (`tentative_canon`).
  5. Sequel re-entry relies on dramatic friction rather than summary infodumps.

## Resources

- Read `references/multi-book-arc-blueprints.md` for duology, trilogy, episodic, and interconnected-standalone structural contracts and cross-volume setup discipline.

## Related skills

- `$novel-roadmap-scope`: scopes individual book length and chooses architect, pantser, or headlamp planning style.
- `$series-bible-production`: compiles a clean external or team-ready series bible from project memory.
- `$foreshadowing-payoff-ledger`: tracks long-horizon setups and payoffs across chapters and volumes.
- `$canon-management`: protects locked cross-volume canon and governs explicit retcons.
- `$timeline-chronology`: guards character aging, time jumps, and historical dates across multiple books.
