---
name: series-bible-production
description: >
  Compiles a clean external series bible from project memory: a standalone document
  (or document set) covering premise, characters, relationships, world rules,
  timeline, book-by-book arcs, and open threads — formatted for co-writers, editors,
  publishers, or future-session continuity, derived from canonical records without
  altering them. Use when a user asks for a series bible, a showrunner-style
  reference document, or a team-ready project digest. Not for day-to-day canon
  maintenance (use canon-management), or pitch documents (use pitch-synopsis-blurbs).
---

# Series Bible Production

Owns the compilation layer: turning a project's distributed memory (CANON.md, indexes, character/world/plotline records) into one clean, standalone, audience-ready document. The bible is a *rendering*, not a new authority — it must faithfully reflect canonical records, carry provenance for anything uncertain, and never silently invent, resolve, or "tidy" open threads. Its craft is organisation, compression, and honesty about what is fixed versus still open.

## When to use

- When a user asks for a series bible for a co-writer, editor, publisher, or showrunner-style pitch (`creation` — compilation only).
- When a fresh session or collaborator needs the whole project digested without loading every record (`creation`).
- When a publisher/team requests a series overview document (`creation`).

**When not to use:** Hand off canonical record maintenance to `$canon-management` (the bible derives from it, never overrides it), pitch documents to `$pitch-synopsis-blurbs`, and market strategy to `$publishing-paths-strategy`.

## Inputs and project memory

- **Read first (the bible's sources — all of them):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STORY-BIBLE.md` (working version), `indexes/*.json` (characters, relationships, plotlines, events, locations, timeline, knowledge, setups, world rules), `characters/` records, `relationships/`, `plotlines/`, `events/`, `world/`, `timelines/`, `decisions/dec-*.md`.
- **Write:** the bible document(s) under `manuscript/` or a dedicated folder — clearly labelled as a rendering of canon as of a date, with its source list. **Never write to canonical records from this skill.**

## Workflow

1. **Define the bible's audience and depth.** Co-writer (needs rules + open threads + voice notes), editor (needs arcs + continuity surface), publisher (needs premise + market position + series plan), future-session (needs everything load-bearing). Depth and spoiler policy follow the audience — confirm with the user.
2. **Inventory the canonical sources.** Walk every record family; note the canon-status of each item (established, deliberately_ambiguous, proposed, superseded). The bible reports statuses faithfully — proposed ideas are labelled proposed, ambiguity stays ambiguity.
3. **Compile the premise layer.** Series premise, genre/audience positioning, the through-line question, book-by-book loglines (from approved plans only — proposed book arcs labelled as such).
4. **Compile the character layer.** Every significant character: identity, role, arc status (per book), key relationships (as of latest canon), status (active/deceased/absent), voice notes for co-writers. Deceased characters appear with death data and posthumous presence notes — the bible never resurrects or deletes.
5. **Compile the world layer.** Settings, timeline spine (absolute + relative, flashbacks marked), world rules (each system's capabilities/limits/costs), institutions, and established facts most load-bearing for continuity. Flag each fact's book of establishment.
6. **Compile the continuity layer.** Open plotlines with their states; unresolved setups (the payoff ledger's outstanding entries); deliberately_ambiguous anchors (named as such); knowledge-state highlights (who knows the load-bearing secrets); open obligations (foreshadowed returns, promised confrontations).
7. **Provenance and caveats.** Date the compilation ("canon as of YYYY-MM-DD"), list sources consulted, mark inferred/uncertain items, and state what remains user-decided. The bible's authority is its honesty about its own edges.
8. **Format for use and maintainability.** Consistent cross-references (IDs from the indexes so the bible maps back to records), navigable structure (contents, per-book sections), and a regeneration note (how to refresh from records — rerun this skill after canon changes).

## Craft principles and decision rules

- **The bible is a rendering, never a rival.** Canonical records outrank the bible; any conflict is resolved in the records, and the bible regenerates. A bible that starts making decisions becomes a second, worse canon.
- **Statuses travel with facts.** Established / deliberately_ambiguous / proposed / superseded — the bible's reader must never mistake a proposal for canon. Label everything.
- **Spoilers follow audience.** A publisher bible may need full arcs; a co-writer bible needs everything; a marketing document is a different artifact (route to `$pitch-synopsis-blurbs`). Confirm the policy before compiling.
- **Open threads are assets.** The unresolved-setups section is often the bible's most valuable page — it is the fuel for future books. Never "tidy" an open thread into resolution for cleanliness.
- **The dead stay dead (in the bible too).** Deceased characters appear in the bible with their death data and posthumous presence; accidental resurrection in a summary is a continuity bug.
- **IDs bind the bible to the records.** char-/rel-/plot-/evt-/rule- identifiers make every bible entry traceable back to its canonical source and forward to regeneration.

## Gotchas

- **Bible as rival canon** -> the summary "improves" facts and drifts from records -> derive exclusively from canonical records; conflicts resolve in records; regenerate.
- **Proposal laundering** -> proposed book arcs or ideas rendered as established -> status-label everything; proposed content marked visibly.
- **Ambiguity resolution by tidiness** -> a deliberately_ambiguous anchor "clarified" in the bible -> ambiguity stays ambiguous; name it as designed.
- **Silent resurrection** -> a deceased character described in present tense with no death note -> carry status and death data into every character entry.
- **Stale bible** -> compiled once, drifted since -> date every compilation; note the regeneration procedure; never edit the bible without regenerating from records.
- **Audience mismatch** -> full-spoiler bible sent where a marketing overview was wanted -> confirm audience and spoiler policy first; route marketing documents elsewhere.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Bible links resolve to records; IDs valid; compilation dated.
- **Manual checklist:**
  - Audience and spoiler policy confirmed before compiling.
  - Every layer compiled from canonical records only; sources listed.
  - Canon statuses (proposed/ambiguous/superseded) labelled throughout.
  - Deceased characters carry death data; no silent resurrections.
  - Open threads preserved and listed, not tidied.
  - IDs used for traceability; regeneration note present.
  - Compilation dated; conflicts (if found) flagged to `$canon-management`, not resolved in the bible.

## Related skills

- `$canon-management`: Owns the canonical records this bible renders.
- `$pitch-synopsis-blurbs`: Owns the marketing/pitch documents (different artifact).
- `$series-architecture`: Owns the series plan the bible's book-by-book layer reflects.
- `$knowledge-state-tracking`: Owns the knowledge-state highlights the bible summarises.
- `$foreshadowing-payoff-ledger`: Owns the open-setups list the bible preserves.
- `$continuity-auditing`: Owns verifying the bible's continuity layer against records.
