---
name: literary-analysis-inspiration
description: >
  Conducts close literary analysis, comparative precedent discovery, thematic and
  mythological reference gathering, and Research-to-Story Translation — turning
  real-world discoveries, archival details, and literary craft analysis into original
  character behaviour, plot opportunities, conflict, symbolism, and narrative structure
  without copying sources or overwriting canon. Use when studying mentor texts, hunting
  original story inspiration, or translating research into dramatic fuel. Not for factual
  accuracy verification alone (use domain-research-protocol), historical anachronism
  audits (use historical-period-accuracy), or initial one-line premise testing (use
  novel-concept-premise).
---

# Literary Analysis & Inspiration Engine

Transforms external literary study, cultural/mythological references, and real-world discoveries into original narrative fuel — while keeping external facts strictly subordinate to the novel's own canon.

## When to use

- When the user asks to analyze how a literary tradition, structure, or mentor text achieves an effect and adapt the *mechanism* (never the plot) to their novel.
- When brainstorming original premises, unusual real-world inspirations, mythological/symbolic parallels, or thematic counter-arguments.
- When a factual research dossier (`research/res-*.md`) exists and needs **Research-to-Story Translation** into concrete scene and character possibilities.

**When not to use:** Route pure factual/procedural verification to `$domain-research-protocol`, era anachronism checks to `$historical-period-accuracy`, and canon-conflict reconciliation to `$research-to-canon-integration`.

## Inputs and project memory

- **Read first:** `CREATIVE-BRIEF.md`, `STORY-BIBLE.md`, `CANON.md`, and relevant `research/res-*.md` dossiers.
- **Write / update:** Save structured inspiration and analysis dossiers under `research/res-<slug>.md` with explicit `epistemic_tier` and source URLs (when web research is used); mark unverified leads `[VERIFY]`.

## Workflow

1. **Clarify the creative hunger.** Identify whether the goal is *craft deconstruction* (how a technique works), *precedent & inspiration discovery* (unusual historical events, folklore, psychology, cultural systems), or *Research-to-Story Translation*.
2. **Gather & verify references.** When web search is available, use authoritative literary criticism, historical archives, folklore scholarship, and primary texts; cite URLs in `research/res-*.md`. When offline, label gaps `[VERIFY]` and never invent citations.
3. **Deconstruct mechanisms, not surfaces.** Separate *portable craft mechanics* (e.g., delayed disclosure, structural mirroring, tonal dissonance) from *non-portable surface plots* to guarantee originality.
4. **Run Research-to-Story Translation (7 levers).** Map each discovery to concrete story opportunities:
   1. *Character behaviour* (habits, blind spots, occupational reflexes)
   2. *Plot opportunities* (procedural bottlenecks, leverage, unexpected reversals)
   3. *Setting authenticity* (lived sensory and spatial constraints)
   4. *Conflict* (institutional, moral, or resource friction)
   5. *Themes & symbolism* (organic motifs that evolve over the book)
   6. *Dialogue & terminology* (precise idiom without jargon dumps)
   7. *Narrative structure* (epistolary, documentary, or rhythmic forms suggested by the material)
5. **Canon boundary check.** Mark every translated idea `proposed` until the user (or Creative Director in autonomous mode) promotes it into `STORY-BIBLE.md` / `indexes/`.

## Craft principles and decision rules

- **Originality via collision:** Strong original concepts emerge from colliding two unrelated real-world systems or inverting a familiar trope's hidden assumption — never from recombining surface clichés.
- **Never lecture the reader:** Every inspired detail must earn its place by changing a character's choice, raising stakes, or deepening atmosphere.
- **Respect source integrity:** Distinguish verified facts, scholarly interpretations, and fictional extrapolations (`[INFERENCE]`).

## Gotchas

- **Accidental pastiche or derivative plotting** -> studying one mentor text too closely copies its beats -> analyze at least 2–3 contrasting precedents and extract only abstract mechanics.
- **Dumping research notes into dialogue** -> characters explain facts they already know -> translate facts into *friction* (what goes wrong because of the fact) instead of explanation.
- **Unverified claims leaking into canon** -> offline inspiration notes treated as historical fact -> run `scripts/research-audit.py` before locking chapters.

## Verification

- Automated: `python3 scripts/research-audit.py <project-dir> --strict`.
- Manual: Confirm every dossier has sources or `[VERIFY]` tags, and every translated story idea is marked `proposed` until approved.

## Resources

- Read `references/craft-deconstruction-method.md` when performing comparative literary analysis or running the combinatorial originality matrix.

## Related skills

- `$domain-research-protocol`: Owns primary-source factual verification across real-world domains.
- `$research-to-canon-integration`: Reconciles verified facts against established fictional canon.
- `$theme-and-meaning`: Aligns translated motifs with the novel's central thematic inquiry.
