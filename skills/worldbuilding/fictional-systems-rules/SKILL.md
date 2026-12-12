---
name: fictional-systems-rules
description: >
  Designs magic systems, speculative science-fiction technologies, supernatural rules,
  mythologies, nonhuman species, creatures, and specialized secret societies with
  explicit capabilities, costs, limitations, societal consequences, and machine-checkable
  invariants in world/rules/ and indexes/world-rules.json. Use when creating or auditing
  magic, FTL/AI/biotech rules, monster ecology, or secret orders. Not for conventional
  governments and trade (use world-politics-economy), weaving rules smoothly into prose
  (use world-consistency-integration), full-manuscript continuity checks (use
  continuity-auditing), or genre story contracts (use genre-fantasy or genre-science-fiction).
---

# Fictional Systems & Rules

Architects speculative systems — magic, sci-fi technology, supernatural laws, mythologies, nonhuman species, creatures, and secret societies — so their capabilities, costs, failure modes, and societal ripples stay coherent across an entire novel or series. Persists detailed rules in `world/rules/rule-*.md` and machine-checkable invariants in `indexes/world-rules.json`.

## When to use

- Designing a magic system, supernatural covenant, psychic mechanic, speculative technology, or anomalous physical law (`creation`).
- Creating nonhuman species, creature ecologies, supernatural predators, or secret societies bound by esoteric protocols (`creation` / `development`).
- Stress-testing a system for plot-breaking loopholes, power creep, unearned deus ex machina solutions, or unexamined societal fallout (`analysis` / `audit`).
- Encoding formal `limitations`, `costs`, `forbidden_actions`, and `exceptions` into `indexes/world-rules.json` so automated continuity checks can guard chapters (`development` / `modification`).

**When not to use:** Hand off non-speculative governments, courts, and economies to `$world-politics-economy`, prose-level exposition management to `$world-consistency-integration`, full manuscript rule-violation audits across chapters to `$continuity-auditing`, and genre-wide reader contract decisions to `$genre-fantasy`, `$genre-science-fiction`, `$genre-horror-gothic`, or `$genre-magical-realism`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `indexes/world-rules.json`, `indexes/events.json`, `indexes/timeline.json`, and existing records in `world/rules/`, `world/politics/`, `world/culture/`, and `world/organisations/`.
- **Write / update (only during execution, creation, or modification — never during pure analysis):**
  - Create or update `world/rules/rule-<slug>.md` using permanent kebab-case `rule-*` IDs, `canon_status`, hardness level, capabilities, limitations, costs, access/gatekeeping, edge cases, and societal consequences.
  - Sync `indexes/world-rules.json` (`id`, `name`, `domain`, `canon_status`, `file`, `capabilities`, `limitations`, `costs`, `forbidden_actions`, `exceptions`, `established_in_chapter`).
  - Record specialized secret societies or order structures in `world/organisations/org-<slug>.md` linked to their governing `rule-*` IDs.
  - Append a change entry to `revisions/change-log.md` (plus `revisions/chg-NNN.md` after `$change-impact-analysis`) before modifying any already-established rule.

## Workflow

1. **Calibrate system hardness to the novel's narrative role.** Inspect `CREATIVE-BRIEF.md` and `PROJECT.md`. Never force rigid "hard magic" mechanics onto a gothic, mythic, or magical-realist story! Choose the exact spot on the hardness spectrum the work needs:
   - *Hard / explicit:* Characters rely on the system to solve plot problems; readers need clear capabilities, costs, and limits *before* the climax.
   - *Hybrid:* Everyday mechanics are concrete and bounded while deeper origins or rare anomalies remain mysterious.
   - *Soft / uncanny / mythic:* The system generates awe, dread, or moral weight rather than tactical puzzle solutions; even here, maintain strict author-side invariants (`forbidden_actions`, thematic/moral price) so the narrative never cheats.
2. **Define the five structural pillars.** For every `rule-*`, specify:
   - **Capabilities:** What it reliably accomplishes and under what conditions.
   - **Limitations & `forbidden_actions`:** What it strictly cannot do, range/scale ceilings, material counters, and hard prohibitions.
   - **Costs & side effects:** Physical, cognitive, economic, ecological, or moral price — and *who* pays it (the caster/operator, bystanders, future generations, or scarce resources).
   - **Access & gatekeeping:** Who can use it (training, bloodline, capital, hardware, state license, trauma) and how scarcity creates power asymmetry.
   - **Known `exceptions`:** Deliberate rare edge cases logged explicitly up front so they feel foreshadowed instead of retconned.
3. **Run the second-order societal ripple test.** Consult `references/system-constraints-checklist.md` to trace how the system warps warfare, law/forensics, medicine, wealth, architecture, religion, and black markets.
4. **Ground species, creatures, and secret societies in real constraints.** For nonhuman species/creatures, define sensory worldview, caloric/ecological niche, reproduction/lifespan economics, and social conflict rather than human-with-makeup archetypes. For secret societies, solve the *secrecy-vs-scale paradox* (how they recruit, fund operations, and silence leaks without collapsing).
5. **Encode machine-checkable invariants.** Write crisp, falsifiable strings into `capabilities`, `limitations`, `costs`, `forbidden_actions`, and `exceptions` in `indexes/world-rules.json`, and note `established_in_chapter` once introduced on page.
6. **Guard existing canon.** If tightening or expanding an established rule during drafting, run `$change-impact-analysis` to verify earlier chapters did not break the new boundary.

## Craft principles and decision rules

- **Limitations generate better drama than powers:** Knowing a telepath gets migraines after ninety seconds and cannot read through running water creates ten times more narrative tension than giving them limitless mind control.
- **Costs must bite in scenes, not just in lore:** A "draining" magic system where the hero feels mildly dizzy for two paragraphs and then fights a duel has no real cost. Costs must force painful choices, visible physical fallout (`character-physical-state`), moral compromise, or tangible resource scarcity.
- **Respect the mystery boundary when the genre wants wonder or dread:** In horror, surrealism, or magical realism, over-explaining the supernatural kills the atmosphere. Keep the *on-page* explanation sparse while storing strict *off-page* consistency rules in `world/rules/rule-*.md` (`forbidden_actions` prevents accidental self-contradiction without turning ghosts into physics spreadsheets).
- **Avoid convenient climax-only loopholes:** If a character exploits an edge case to survive Act III, either establish the underlying principle earlier (and log it in `indexes/setups.json`) or make the loophole carry a devastating unforeseen cost.
- **Power-creep defense:** Whenever a character unlocks a stronger tier of magic or tech, escalate its structural cost, collateral risk, or institutional attention proportionally so earlier stakes are not retroactively trivialized.

## Gotchas

- **Forcing hard-magic rules onto soft-magic genres** -> applying Brandon-Sanderson-style rulebooks to folklore, gothic horror, or magical realism -> calibrate transparency to whether the system solves problems or creates atmosphere/meaning.
- **Unexamined society-breaking capabilities** -> adding cheap teleportation, truth serum, resurrection, or universal mind-reading while keeping standard medieval castles, murder trials, and inheritance laws intact -> run the 8-domain ripple audit in `references/system-constraints-checklist.md`.
- **Cosmetic-only costs** -> listing "it drains life force" in `world-rules.json` while never letting that cost stop, maim, or constrain a protagonist in a chapter -> enforce cost tracking via `events.json` (`rule_invocations`) and `characters.json` (`active_injuries`).
- **Omniscient secret societies with thousands of flawlessly loyal members** -> designing a global conspiracy with zero defectors, funding trails, or bureaucratic incompetence -> constrain secret orders via cell structure, plausible deniability, narrow goals, and active leak-containment failures.
- **Vague, uncheckable rule entries** -> writing `limitations: ["very hard to use"]` in `indexes/world-rules.json` -> state concrete, auditable boundaries (`"cannot heal necrotic tissue older than 6 hours"`, `"FTL jumps require 14-hour capacitor cool-down"`).
- **Silently retconning a rule to rescue a stuck chapter** -> quietly deleting a `forbidden_action` mid-draft -> escalate to user choice, log `decisions/dec-NNN.md`, and run `$change-impact-analysis` across all earlier chapters.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/validate-project.py <novel-dir> --strict` — confirm `indexes/world-rules.json` matches schema, all `rule-*` IDs are valid kebab-case, and every `file` resolves.
  - `python3 scripts/continuity-audit.py <novel-dir>` — verify no recorded chapter (`world_rules_used`) or event (`rule_invocations`) violates `forbidden_actions` or pre-establishment timing.
  - `python3 scripts/reference-check.py <novel-dir>` — confirm all `rule-*` and `org-*` links resolve.
- **Manual fallback checklist:**
  - Every `world/rules/rule-*.md` record is mirrored in `indexes/world-rules.json` with identical `id`, `name`, `domain`, `canon_status`, and `file`.
  - Hardness level matches the novel's genre and `CREATIVE-BRIEF.md` intent.
  - Every problem-solving capability has concrete limitations, costs paid on page, and audited societal ripples.
  - Any modification to a `canon` rule has explicit user authorization and a `revisions/change-log.md` record.

## Resources

- Read `references/system-constraints-checklist.md` when calibrating system hardness, designing machine-checkable `world-rules.json` invariants, running the 8-domain societal ripple audit, designing nonhuman species/creatures, or stress-testing secret societies and loopholes.

## Related skills

- `$world-politics-economy`: models how governments, courts, militaries, and markets regulate, tax, weaponize, or black-market the system.
- `$world-society-culture`: translates speculative rules and species into taboos, religions, slang, and everyday etiquette.
- `$world-consistency-integration`: introduces rules into prose through stakes and friction rather than textbook lectures.
- `$continuity-auditing`: verifies chapters and events against `indexes/world-rules.json` across the full manuscript.
- `$change-impact-analysis`: traces chapter and plotline ripples before modifying an established rule.
- `$genre-fantasy`, `$genre-science-fiction`, `$genre-horror-gothic`, `$genre-magical-realism`: align system transparency with genre reader contracts.
