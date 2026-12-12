---
name: relationship-architecture
description: >
  Designs and tracks independent relationship records across romance,
  friendship, family, mentorship, professional, political, rivalry, enmity,
  alliance, and unrequited love dynamics in dedicated Markdown files and JSON
  indexes. Use when defining how two characters relate, mapping asymmetric
  trust, affection, resentment, dependence, and power balance, or recording
  shared history and blind spots. Not for longitudinal shifts or reconciliation
  (use relationship-evolution), betrayal plotting (use betrayal-and-loyalty),
  coercive abuse (use power-imbalance-toxic-dynamics), or multi-party ensembles
  (use group-dynamics-triangles).
---

# Relationship Architecture

Models every significant character bond as an independent, first-class narrative entity (`relationships/rel-*.md` + `indexes/relationships.json`) rather than a footnote inside one character's biography. Captures asymmetric feelings, orthogonal emotional dimensions, power leverage, shared history, and mutual blind spots across every human relational domain.

## When to use

- Creating a new bond between two characters across romantic, friendship, family, mentorship, professional, political, rivalry, enmity, alliance, or unrequited love dynamics (`creation`).
- Deepening an existing pair that currently feels flat, generic, or purely transactional (`development`).
- Auditing whether a relationship has clear asymmetry, concrete behavioral habits, and an independent canonical record before drafting shared scenes (`analysis` / `audit`).

**When not to use:** For how a bond deteriorates, estranges, reconciles, or ends across chapters, use `$relationship-evolution`. For covert treason, moles, and broken oaths, use `$betrayal-and-loyalty`. For manipulative, coercive, abusive, or codependent dynamics, use `$power-imbalance-toxic-dynamics`. For 3+ person ensembles, triangles, and shifting coalitions, use `$group-dynamics-triangles`.

## Inputs and project memory

- **Read first (when a project exists):** `CANON.md`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/knowledge.json`, and the two participants' profiles (`characters/*/char-*.md`).
- **Write / update (only for `creation` / approved `development`, never during read-only `analysis`):**
  - `relationships/rel-<slug>.md` — immutable ID (`rel-*`), qualitative baseline across all relational axes, shared history, asymmetric secrets/blind spots, and initial turning-points table.
  - `indexes/relationships.json` — synchronized entry containing required fields (`id`, `participants`, `type`, `current_status`, `canon_status`, `file`) and active dimensions (`trust`, `affection`, `resentment`, `dependence`, `conflict`, `power_balance`, `shared_history`, `secrets_between`, `turning_points`, `last_updated_chapter`).
  - `STORY-BIBLE.md` — add ID link only when summarizing major cast relationships (never duplicate mutable status numbers).

## Workflow

1. **Verify both participants and check for duplicate records.** Inspect `indexes/characters.json` to confirm both `char-*` IDs exist (or delegate missing cast creation to `$character-creation`). Check `indexes/relationships.json` so no pair gets two conflicting `rel-*` files.
2. **Define the relationship independently of either individual ego.** Ask what exists *between* A and B that exists with nobody else — the specific role each casts the other into, the unspoken contract between them, and what each wants from the other that the other cannot or will not fully give.
3. **Map orthogonal, asymmetric dimensions (never one flat "closeness" meter).** Score or anchor each dimension qualitatively *from both directions* (A -> B and B -> A):
   - **Trust** (competence trust vs emotional safety vs secrecy trust),
   - **Affection / warmth** (tenderness, fondness, desire, pride),
   - **Resentment / friction** (unpaid debts, envy, old wounds, status chafing),
   - **Dependence / attachment** (emotional, material, institutional, or survival reliance),
   - **Conflict** (overt friction vs polite avoidance vs ideological clash),
   - **Power balance** (who holds leverage, and in *which* domain).
4. **Anchor the bond in concrete shared history and blind spots.** Establish 1–3 specific prior events (not vague adjectives like "they go way back") plus what A hides from B, what B hides from A, and the mutual blind spot neither recognizes. Read `references/relationship-taxonomy.md` when designing domain-specific dynamics (mentorship, family, political alliance, rivalry, unrequited love, etc.).
5. **Translate abstract psychology into observable scene behavior.** Specify how this dynamic shows up in rooms: who interrupts whom, what subjects are off-limits, what favors feel routine versus dangerous, and how they behave differently alone versus in front of witnesses.
6. **Persist the independent record cleanly.** Create `relationships/rel-<slug>.md` following `templates/relationship/relationship-record.md` conventions, register the exact fields in `indexes/relationships.json`, and log any linked secret IDs (`sec-*`) in `indexes/knowledge.json`.

## Craft principles and decision rules

### Why dimensions must stay orthogonal

Generic fiction collapses relationships onto one slider ("friends" vs "enemies"). Real human bonds hold contradictory states simultaneously:

| Dimension pairing | Real-world human dynamic | Dramatic yield on the page |
|-------------------|--------------------------|----------------------------|
| **High affection + Low trust** | Siblings with an addict, lovers after an old lie, comrades hiding competing orders | Warmth curdles whenever stakes touch money, secrecy, or timing |
| **High trust + Low affection** | Bitter professional rivals, pragmatic political allies, estranged coparents | Reluctant reliability under pressure paired with sharp personal distance |
| **High dependence + High resentment** | Caregiver and aging parent, junior apprentice and tyrannical master, debt-bound partners | Every act of help feels simultaneously vital and humiliating |
| **Asymmetric affection + Asymmetric power** | Unrequited love toward a mentor or patron; loyal lieutenant serving an indifferent leader | The more invested party performs invisible labor while misreading casual kindness |

### Decision rules

- **Relationships never live inside only one character sheet.** Storing "Elena hates Marcus" inside `char-elena.md` alone invites continuity drift where Marcus acts oblivious or uncharacteristically cruel. Both characters point to the shared `rel-elena-marcus` record.
- **Name the domain of power, not just "A dominates B."** Character A may hold financial or rank power while Character B holds emotional leverage, institutional secrets, or indispensable competence. Split leverage creates far stronger scenes than one-sided dominance (for predatory or coercive imbalance, switch to `$power-imbalance-toxic-dynamics`).
- **Keep immutable IDs stable across radical status changes.** If `rel-elena-marcus` shifts from `ally` to `estranged` to `enemy`, the `id` stays `rel-elena-marcus`, `type` / `current_status` update, and prior states move into `historical_statuses`.
- **Give every relationship a private grammar.** Two long-standing people share shorthand, avoided nouns, ritual annoyances, and micro-tests. One specific shared habit conveys ten years of history faster than a paragraph of backstory exposition.

## Gotchas

- **Symmetric mirror relationships** -> writing both characters as feeling the exact same warmth, trust, and stakes -> always specify at least two asymmetries (one party cares more, needs more, hides more, or remembers a shared event differently).
- **Backstory summaries without concrete scenes or artifacts** -> writing "they've been best friends since childhood" with zero lived friction -> anchor shared history in at least one specific past event that left an unhealed debt, inside joke, or silent rule.
- **Forgetting to separate `trust` from `affection`** -> making characters blindly trust everyone they love and distrust everyone they dislike -> model trust and affection as independent fields in `indexes/relationships.json`.
- **Creating duplicate relationship files with reversed names** -> creating both `rel-elena-marcus.md` and `rel-marcus-elena.md` -> sort participant slugs alphabetically (or check `indexes/relationships.json` first) so every pair has one canonical ID.
- **Treating unrequited love or rivalry as one-dimensional tropes** -> flattening the desired person into an oblivious prize or the rival into a cardboard obstacle -> give *both* participants active inner goals, perceptions of the other, and blind spots.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/validate-project.py <project-dir>` and `python3 scripts/continuity-audit.py <project-dir>` to verify `indexes/relationships.json` schema fields, valid `char-*` participant IDs, and matching `relationships/rel-*.md` file paths.
- **Manual fallback checklist:**
  1. The relationship has its own `relationships/rel-*.md` file and synchronized `indexes/relationships.json` entry with zero duplicate pair records.
  2. Both participant IDs exist in `indexes/characters.json` and align with established ages, timelines, and world roles.
  3. At least two meaningful asymmetries (feelings, leverage, knowledge, or expectations) exist between A and B.
  4. Shared history rests on concrete prior events rather than vague labels, and observable behavioral habits are defined for prose scenes.
  5. Linked secrets match `indexes/knowledge.json` with accurate awareness states for both participants.

## Resources

- Read `references/relationship-taxonomy.md` when establishing domain-specific dynamics across romantic, friendship, family, mentorship, professional, political, rivalry, enmity, alliance, or unrequited love pairings.

## Related skills

- `$relationship-evolution`: drives organic change, deterioration, estrangement, reconciliation, and endings across chapters.
- `$betrayal-and-loyalty`: designs covert betrayals, double agents, discovery sequences, and allegiance fallout.
- `$power-imbalance-toxic-dynamics`: handles coercive, abusive, manipulative, or codependent dynamics with psychological rigor.
- `$group-dynamics-triangles`: coordinates multi-party ensembles, triangles, and faction splits built atop `rel-*` dyads.
- `$character-psychology`: supplies each individual's core wounds, desires, and defenses that feed the relational contract.
