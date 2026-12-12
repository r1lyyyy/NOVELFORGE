---
name: group-dynamics-triangles
description: >
  Manages ensemble casts, love and loyalty triangles, shifting coalitions,
  social hierarchies, multi-party tension, and faction fractures across
  families, friend groups, squads, or courts. Use when balancing three or more
  interconnected characters, building non-clichéd triangles, tracking who sides
  with whom as pressure mounts, or splitting a group over time. Not for
  two-person relationship baselines (use relationship-architecture), staging
  turn-taking inside a single crowded scene (use group-conversation-staging), or
  macro statecraft (use world-politics-economy).
---

# Group Dynamics & Triangles

Architects how three or more characters actually behave as a living social system — tracking load-bearing dyads, real three-sided triangles (romantic, familial, loyalty, and political), informal versus formal hierarchies, shifting coalitions, and the fault lines along which ensembles fracture or reform under pressure.

## When to use

- Designing or managing an ensemble cast (family, friend group, squad, crew, court, committee, or rebel cell) across multiple chapters (`creation` / `development`).
- Building love triangles, loyalty triangles, mentorship/heir triangles, or family triangulation without turning one party into a passive prize or cardboard obstacle.
- Orchestrating how a shift in one pair (`rel-a-b`) cascades into third-party bonds, forced side-taking, silent resentments, and subgroup schisms (`modification`).
- Auditing an ensemble where supporting characters act like an undifferentiated chorus agreeing with or orbiting only the protagonist (`analysis` / `audit`).

**When not to use:** For creating and detailing individual two-person baseline records, use `$relationship-architecture`. For staging physical blocking, turn-taking, and speaker clarity inside a *single* crowded dialogue scene, use `$group-conversation-staging`. For state-level diplomacy, institutions, and macro political factions, use `$world-politics-economy`.

## Inputs and project memory

- **Read first (when a project exists):** `CANON.md`, `STORY-BIBLE.md`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/knowledge.json`, and any relevant `world/organisations/org-*.md` plus the active `relationships/rel-*.md` files connecting group members.
- **Write / update (only for approved `creation`, `development`, or post-draft sync):**
  - `relationships/rel-*.md` & `indexes/relationships.json` — ensure every *load-bearing* dyad in the group or triangle (including B-to-C, not just Protagonist-to-everyone!) has an independent record.
  - `world/organisations/org-*.md` or `STORY-BIBLE.md` — document group norms, formal vs informal leadership, current coalition alignments, and latent fracture lines by linking `char-*` and `rel-*` IDs.
  - `events/evt-*.md` & `indexes/events.json` — link coalition splits, public slights, or forced votes to concrete `evt-*` triggers.

## Workflow

1. **Map the real dyad graph (not a hub-and-spoke wheel).** List the core members of the group and verify that members have active, independent relationships *with each other* independent of the protagonist. For a 4–6 person core ensemble, establish `rel-*` files for the load-bearing cross-dyads so characters have private alliances, old grievances, and secrets the protagonist does not even control.
2. **Audit formal vs informal hierarchy.** Separate **official rank/role** (captain, eldest sibling, committee chair) from **actual social gravity** (who settles disputes quietly, whose approval people secretly seek, who holds unspoken veto power, who gets cast as scapegoat or truth-teller). Friction between formal and informal authority generates effortless drama.
3. **For triangles, activate all three edges.** Whether romantic, familial, political, or loyalty-based, define:
   - **Edge A–B:** What binds and strains them,
   - **Edge A–C:** What binds and strains them,
   - **Edge B–C:** How B and C actually view *each other* (grudging respect, old shared history, class disdain, protective guilt, rival ambition — never mere jealousy over A).
4. **Identify the group's myth and its latent fault line.** Every stable group runs on an unspoken founding myth ("we tell each other everything," "family comes first," "the mission outranks ego") and hides one structural fracture line (scarce resources, unequal risk, diverging exit plans, an unacknowledged favorite).
5. **Cascade every dyad event outward.** Whenever one bond changes (`$relationship-evolution` or `$betrayal-and-loyalty`), trace how third parties react: who mediates, who secretly benefits from the split, who resents being drafted into someone else's feud, and whose silence speaks loudest.
6. **Track shifting coalitions across chapters.** Keep a lightweight alignment snapshot inside `STORY-BIBLE.md` or `world/organisations/org-*.md` (referencing `char-*` and `evt-*` IDs) so multi-chapter faction drift stays consistent and nobody forgets which side a character chose three chapters ago.

## Craft principles and decision rules

### Four triangle engines beyond cliché romance

| Triangle type | Core structural tension | Why generic versions fail | Craft fix |
|---------------|------------------------|---------------------------|-----------|
| **Romantic triangle** | Competing modes of life, safety vs honesty, or misaligned timing — not "two interchangeable suitors" | Center character stays passive while B and C perform for attention | Make B and C represent genuinely different costs/futures *and* give B and C a real, evolving dynamic with each other |
| **Loyalty / oath triangle** | A owes conflicting fidelity to B and C when B and C's survival or principles collide | Easy last-minute loophole removes the sacrifice | Force an irreversible choice where protecting one visibly injures or alienates the other |
| **Family / emotional triangulation** | A and B route their conflict through C (confidant, golden child, peacekeeper) instead of facing each other | C remains a flat messenger with no breaking point | Show the cumulative toll on C until C refuses the role or weaponizes the information they carry |
| **Mentorship / succession triangle** | Aging authority A plays two heirs B and C against each other (intentionally or blindly) | One heir is blatantly evil and the other blatantly pure | Give both heirs valid claims, distinct strengths, and a shared recognition of A's flaws |

### Ensemble craft rules

- **Eliminate hub-and-spoke ensembles.** If Character B and Character C never disagree, share an inside joke, keep a secret from Character A, or hold distinct opinions about each other, you do not have an ensemble — you have a protagonist plus satellites.
- **Give every recurring member a distinct social function *and* a contradiction.** The group's peacemaker may also be its most ruthless pragmatist when cornered; the abrasive cynic may be the only person who reliably handles quiet logistical care.
- **Coalitions shift on incentives, not static team colors.** In a crisis, two people who dislike each other personally will temporarily align against a reckless ally; two best friends will split silently when one's survival plan endangers the other's family.
- **Respect the "room multiplier."** People behave differently in pairs than in trios or full rooms. A warm private bond (`rel-a-b`) may turn prickly in front of C because of pride, secrecy, or status performance — and that shift itself becomes observable subtext.

## Gotchas

- **Love triangle with two zero-agency edges** -> reducing B and C to "brooding option vs safe option" with zero relationship between B and C -> build `rel-b-c` independently and tie each option to a concrete inner flaw or cost in A, not mere romantic indecision.
- **Undifferentiated ensemble chorus** -> four squadmates or siblings taking turns finishing the same argument in interchangeable voices -> prune redundant members or differentiate their incentives, loyalty priorities, and `$voice-differentiation` signatures.
- **Quarantining a dyad fallout from the rest of the group** -> two core friends have a bitter public rupture in Chapter 6, yet Chapters 7–9 never show the other group members navigating the awkwardness or taking sides -> audit all linked `rel-*` records whenever a public breach occurs.
- **Creating 28 boilerplate `rel-*` files for an 8-person cast** -> drowning project memory in trivial low-impact pairings -> create dedicated `relationships/rel-*.md` files for **load-bearing** dyads (typically 5–12 per novel) and capture lightweight group-level norms in `STORY-BIBLE.md` or `world/organisations/org-*.md`.
- **Conflating macro group dynamics with single-scene blocking** -> trying to fix a chaotic dinner dialogue solely by tweaking faction alignment -> pair `$group-dynamics-triangles` (who aligns with whom and why) with `$group-conversation-staging` (who speaks, moves, interrupts, and holds silence in the room).

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/validate-project.py <project-dir>` and `python3 scripts/continuity-audit.py <project-dir>` to verify all referenced `char-*` and `rel-*` IDs exist and stay synchronized with `indexes/knowledge.json`.
- **Manual fallback checklist:**
  1. The ensemble is a real multi-edge graph (non-protagonist dyads have live dynamics, secrets, or friction), not a hub-and-spoke wheel.
  2. Any triangle has all three sides active (`A-B`, `A-C`, and `B-C`), with distinct stakes rather than stock tropes.
  3. Formal rank and informal social authority are clearly distinguished, and the group's founding myth + latent fracture line are explicit.
  4. Dyad turning points cascade credibly into third-party reactions and coalition shifts across subsequent chapters.
  5. Only load-bearing dyads have full `rel-*` records so project memory stays crisp and navigable.

## Related skills

- `$relationship-architecture`: defines individual `rel-*` dyad records that compose the group graph.
- `$relationship-evolution`: drives longitudinal shifts in individual dyads that trigger group ripple effects.
- `$betrayal-and-loyalty`: designs covert defections and trust collapses that shatter coalitions.
- `$group-conversation-staging`: handles physical blocking, turn-taking, and speaker clarity inside 3+ person scenes.
- `$world-politics-economy`: governs macro institutions, factions, and state-level political structures.
- `$voice-differentiation`: ensures ensemble members sound genuinely distinct in dialogue and thought.
