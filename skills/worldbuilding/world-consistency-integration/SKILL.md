---
name: world-consistency-integration
description: >
  Weaves established worldbuilding organically into manuscript prose without
  exposition dumps, diagnoses infodump patterns, harvests improvised scene details
  into project memory, and audits newly invented world elements for cross-domain
  ripples across geography, history, culture, economy, and rules. Use when chapters
  feel bogged down by lore lectures, when blending world details into live scenes,
  or before committing a newly improvised setting detail to canon. Not for building
  world foundations from scratch (use world-geography-places or fictional-systems-rules),
  general prose craft (use prose-craft-composition), integrating real-world research
  (use research-to-canon-integration), or full-manuscript entity audits (use
  continuity-auditing).
---

# World Consistency & Integration

Bridges worldbuilding dossiers and live manuscript prose so the setting feels inhabited rather than lectured, and checks every newly invented setting detail against existing geography, history, culture, economy, and system rules before it quietly creates a cross-domain contradiction.

## When to use

- Revising or planning scenes where worldbuilding currently reads like an encyclopedia entry, prologue lecture, or "As you know, Bob" dialogue (`development` / `modification` / `execution`).
- Auditing a draft chapter to verify that improvised world details (a newly mentioned currency, shortcut, custom, institution, or magical convenience) do not break established canon (`audit` / `analysis`).
- Harvesting valid mid-draft inventions back into `world/*` and `indexes/*.json` so later chapters stay synchronized (`development`).
- Checking whether a proposed world change ripples cleanly across geography, history, culture, politics, and rules (`analysis`).

**When not to use:** Hand off foundational world creation to `$world-geography-places`, `$world-history-lore`, `$world-society-culture`, `$world-politics-economy`, or `$fictional-systems-rules`; general sentence rhythm and voice to `$prose-craft-composition` and `$description-atmosphere-tone`; real-world factual dossiers and canon-vs-fact arbitration to `$research-to-canon-integration`; and full cast/timeline/knowledge auditing to `$continuity-auditing`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, `STORY-BIBLE.md`, `indexes/locations.json`, `indexes/world-rules.json`, `indexes/timeline.json`, relevant `world/{geography,history,culture,politics,organisations,rules}/*.md` records, and the target `manuscript/chapters/ch-*.md` (plus immediate neighbor chapters).
- **Write / update (only during execution or modification — never during pure analysis/audit):**
  - Revise targeted exposition passages in `manuscript/chapters/ch-*.md` (only in `execution` / `editor` / `ghostwriter` mode, honoring `STYLE-GUIDE.md`).
  - Harvest newly canonized details into the appropriate `world/*` record and `indexes/locations.json` or `indexes/world-rules.json` (tagged `tentative_canon` if awaiting user confirmation).
  - Log canon updates in `revisions/change-log.md`; escalate same-level contradictions rather than silently overwriting existing canon.

## Workflow

1. **Determine operation mode.** Check whether the user wants a read-only diagnosis (`analysis` / `audit`), pre-drafting integration guidance (`development`), or actual prose rewrites (`execution`). Never silently rewrite manuscript chapters during pure analysis.
2. **Load minimal relevant world canon.** Pull only the `loc-*`, `org-*`, `rule-*`, history, and culture files touching the active chapter rather than bulk-reading the whole `world/` tree.
3. **Run the five-axis cross-domain ripple check on every new invention.** Before letting an improvised setting detail stand, test it against:
   - **Geography & transit (`indexes/locations.json`):** Does it respect travel times, climate, elevation, and place status?
   - **History (`world/history/`):** Does it fit the timeline, generational memory, and past scars?
   - **Culture (`world/culture/`):** Does it match local class codes, language register, taboos, and material staples?
   - **Politics & economy (`world/politics/`, `world/organisations/`):** Who funds, taxes, enforces, or black-markets it?
   - **System rules (`indexes/world-rules.json`):** Does it obey `limitations`, `costs`, and `forbidden_actions` — and if available now, why wasn't it used in earlier crises?
4. **Audit prose for exposition overload and proper-noun density.** Flag passages where world explanation stalls active scene tension, breaks POV perception, or forces insiders to explain everyday facts to each other.
5. **Convert exposition into lived texture (during drafting/revision).** Replace abstract explanation with friction, character habit, sensory specificity, and deferred curiosity while keeping the author's prose voice intact.
6. **Harvest surviving inventions back into memory.** Record any newly invented place, custom, institution, or rule refinement that stays in the chapter so future chapters inherit it cleanly.

## Craft principles and decision rules

- **The Friction & Habit Rule:** Readers absorb worldbuilding effortlessly when it creates *immediate obstacle or character behavior* — a toll clerk rejecting a provincial coin, a mother instinctively salting a doorframe, a courier squinting at winter fog because the ferry runs late — not when the narrator pauses the scene to explain monetary policy.
- **POV Perception Filter:** An insider never marvels at their own mundane skyline, currency, or religious calendar like a tourist brochure. Filter every world detail through what *this specific POV character* notices, resents, exploits, or takes for granted (an architect checks load-bearing arches; a debtor checks bailiff uniforms; an outsider misreads a polite gesture).
- **Exposition Pacing Budget (Wait-Until-It-Matters):** Hold back background lore until the reader either wants the answer or needs it to understand an active risk. Trust partial context; readers enjoy inferring how a guild stamp or transit pass works from two concrete uses far more than reading a paragraph of glossary definitions.
- **Diagnosing the five infodump archetypes and surgical remedies:**

| Infodump pattern | How to spot it | Concrete craft fix |
|------------------|----------------|--------------------|
| **Encyclopedia Opening** | Chapter starts with 3+ paragraphs summarizing empires, wars, or tech history before anyone acts | Cut to a concrete character pressure shaped by that history; re-insert at most 1–2 essential anchor lines where stakes demand them |
| **Maid-and-Butler Dialogue** | Two insiders recite shared history or rules to each other solely for the reader's benefit | Turn consensus into *disagreement* (one character invokes a rule to trap, shame, or manipulate the other) or cut to shorthand |
| **Glossary Wall** | Five+ unfamiliar invented proper nouns or jargon terms stacked inside the first 500 words | Ration new terms to 1–2 per scene beat; anchor unfamiliar nouns next to concrete physical verbs or familiar analogs |
| **Tour-Guide POV** | A lifelong resident mentally narrates textbook facts about their own neighborhood or profession | Strip textbook labels; show only what changed today, what annoys them, or what threatens their current goal |
| **Convenient Lecture** | A mentor, taxi driver, or captive pauses mid-crisis to deliver a tidy history lesson | Break the lecture across beats, inject interruptions/self-interest/bias, or let the character discover the constraint the hard way |

- **Preserve intentional stylistic register:** Literary, historical, satirical, or omniscient-narrator novels sometimes *deliberately* use rich authorial digression or essayistic voice (`STYLE-GUIDE.md`). Distinguish intentional narratorial voice from clumsy explanatory stalling — never flatten a deliberate omniscient narrator into rigid "show-don't-tell" minimalism.

## Gotchas

- **Mid-draft convenience inventions breaking earlier chapters** -> improvising a rapid message bird, secret tunnel, or cheap healing balm in Chapter 11 to solve a pacing snag -> check whether characters in Chapters 1–10 would have used it; if yes, either add a strict limitation/cost or reject the convenience.
- **Forgetting to harvest improvised canon** -> inventing a tavern name, border tariff, or street custom during drafting and never recording it in `world/` -> sync surviving scene inventions into `world/` and `indexes/` immediately after drafting so Chapter 18 does not contradict Chapter 3.
- **Stripping out all explanation and creating reader confusion** -> cutting so much context in the name of "no infodumps" that readers cannot track stakes or geography -> pair with `$reader-experience-diagnostics` to keep mystery distinct from disorientation.
- **Overwriting deliberate authorial voice** -> flattening a stylized, ironic, or omniscient narrator's commentary into generic clipped minimalism -> check `STYLE-GUIDE.md` before cutting narrative telling; good controlled telling earns its place through voice and insight.
- **Silently resolving a world contradiction** -> noticing that Chapter 4 contradicts `world/politics/` and quietly changing one without asking -> flag both sources (exact file paths and passages) under the canon authority hierarchy and ask the user which stands.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/continuity-audit.py <novel-dir>` — check for world-rule breaches, location contradictions, and canon drift.
  - `python3 scripts/timeline-check.py <novel-dir>` — verify integrated travel or seasonal references match chronology.
  - `python3 scripts/validate-project.py <novel-dir> --strict` — confirm newly harvested `loc-*` or `rule-*` entries match JSON schemas.
- **Manual fallback checklist:**
  - Every newly invented setting detail passed the 5-axis ripple check (geography, history, culture, politics/economy, rules) with zero silent contradictions against earlier chapters.
  - World details enter the scene filtered through POV interest, sensory habit, or active stakes rather than static lectures.
  - Unfamiliar invented terms are paced so readers stay oriented without glossary fatigue.
  - Any newly canonized setting detail was synced into `world/*` and `indexes/*.json` (or marked `tentative_canon`) with a `revisions/change-log.md` entry when modifying existing canon.

## Related skills

- `$world-geography-places`, `$world-history-lore`, `$world-society-culture`, `$world-politics-economy`, `$fictional-systems-rules`: domain owners for building or revising the underlying world records.
- `$prose-craft-composition`: drafts publication-grade prose using integrated world details and controlled show-vs-tell balance.
- `$description-atmosphere-tone`: shapes sensory setting details into mood and narrative tone.
- `$natural-dialogue-craft`: eliminates "As you know" exposition inside spoken conversation.
- `$reader-experience-diagnostics`: tests whether withheld world context builds curiosity or causes reader confusion.
- `$research-to-canon-integration`: owns the parallel task for real-world research dossiers and canon-vs-reality arbitration.
- `$continuity-auditing`: runs full-manuscript continuity checks across characters, knowledge, timelines, and world rules.
