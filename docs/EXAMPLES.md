# Worked Examples: Plain Language to Skill Composition

These examples demonstrate how ordinary user requests — using zero skill names and zero technical jargon — route through `router/SKILL.md`, compose specialist skills in order, and interact with persistent project memory.

## 1. Starting a psychological thriller from one sentence

**User says:** *"Help me write a psychological thriller."*

- **Detected state:** `greenfield` · **Operation:** `creation` · **Mode:** `collaborative`
- **Skills loaded:** `workflow-start-novel` -> `novel-concept-premise` -> `genre-psychological-thriller` -> `creative-brief-intake`
- **What happens:** Proposes 2–3 distinct psychological-thriller premises with sharp paranoia engines (not generic amnesia clichés), asks at most 2–3 high-leverage creative direction questions, and offers to scaffold the novel project immediately once a seed clicks.

## 2. Multi-arc character introduction with hidden betrayal and sacrificial death

**User says:** *"Introduce a new character in chapter four who becomes the protagonist's closest friend, secretly betrays them near the end, and eventually dies protecting them."*

- **Detected state:** `existing_novelforge_project` · **Operation:** `introduction` + `development` + `execution`
- **Staged skill waves:**
  1. **Design & architecture:** `character-creation`, `character-psychology`, `relationship-architecture`, `betrayal-and-loyalty`, `character-secrets-knowledge`, `foreshadowing-payoff-ledger`, `character-death-legacy`
  2. **Chapter 4 entrance:** `character-introduction`, `scene-intelligence`, `prose-craft-composition`, `natural-dialogue-craft`
  3. **Audit & sync:** `anti-slop-craft`, `knowledge-state-tracking`, `continuity-auditing`
- **Memory updates:** Creates `characters/active/char-<slug>.md` (`status: introduced`), creates `relationships/rel-*.md`, plants foreshadowing entries in `indexes/setups.json`, records the planned betrayal motive in `indexes/knowledge.json` (protagonist `unaware`!), and tags endgame death as `planned` (NOT dead yet in Ch. 4).

## 3. Emotionally devastating character death

**User says:** *"Kill off the protagonist's brother, but make it emotionally devastating."*

- **Operation:** `removal` (explicit death authorization) + `execution`
- **Skills loaded:** `character-death-legacy` -> `human-emotional-realism` -> `narrative-events-consequences` -> `relationship-evolution` -> `knowledge-state-tracking` -> `prose-craft-composition` -> `irony-ambiguity-restraint` -> `anti-slop-craft`
- **What happens:** Evaluates earned-vs-shock criteria, uses emotional restraint rather than melodrama, maps delayed notification so characters who weren't present don't magically know, moves brother's profile to `characters/deceased/` (preserving history!), updates `status: confirmed_dead` and `death_order`, and logs survivor relationship ripples.

## 4. 100-page disappearance and unexpected return

**User says:** *"I want this character to disappear for 100 pages and return unexpectedly."*

- **Operation:** `removal` (NOT death!) + `development`
- **Skills loaded:** `character-disappearance-return` -> `timeline-chronology` -> `foreshadowing-payoff-ledger` -> `relationship-evolution` -> `continuity-auditing`
- **Critical guard:** Does NOT invoke `character-death-legacy` unless the user wants them *presumed* dead. Moves profile to `characters/absent/` (`status: missing`), logs their off-page timeline and unresolved obligations, seeds subtle reminders across the 100-page gap, and prepares an earned return.

## 5. Gradual relationship deterioration

**User says:** *"Make the relationship between these two characters deteriorate gradually."*

- **Operation:** `development`
- **Skills loaded:** `relationship-evolution` -> `human-emotional-realism` -> `dialogue-subtext-conflict` -> `scene-intelligence`
- **What happens:** Plans 4–6 incremental friction points driven by concrete events, small withheld truths, and mismatched expectations across chapters, logging each turning point in `relationships/rel-*.md` rather than flipping affection to hatred overnight.

## 6. Eliminating AI-sounding prose

**User says:** *"Rewrite this chapter so it feels less AI-generated."*

- **Operation:** `modification` + `execution` · **Mode:** `editor` + `ghostwriter`
- **Skills loaded:** `anti-slop-craft` -> `anti-ai-pattern-revision` -> `line-and-prose-edit` -> `voice-differentiation` -> `narrative-voice-style`
- **What happens:** Runs `scripts/prose-audit.py` on the chapter, diagnoses structural uniformity (antithesis tics, triads, tidy wrap-ups, cliché tells, identical speaker voices), archives the prior draft in `manuscript/archived/`, rewrites from concrete POV perception matching `STYLE-GUIDE.md`, and avoids any false "detector-proof" claims.

## 7. Historical procedural research

**User says:** *"Research how police investigations actually work in 1990s Chicago."*

- **Operation:** `analysis` · **Mode:** `researcher`
- **Skills loaded:** `domain-research-protocol` -> `historical-period-accuracy` -> `research-to-canon-integration`
- **What happens:** Investigates CPD Detective Division organization (Area headquarters, Violent Crimes vs Property Crimes, ASA felony review, paper case files, 1990s forensics limits), tags every finding on the 5-tier epistemic scale (`verified_fact` through `uncertain`), persists `research/res-1990s-chicago-cpd.md`, and flags any conflict with existing canon without silently altering chapters.

## 8. Natural heated argument

**User says:** *"Make the dialogue sound like two real people arguing."*

- **Operation:** `modification` + `execution`
- **Skills loaded:** `dialogue-subtext-conflict` -> `natural-dialogue-craft` -> `voice-differentiation` -> `human-emotional-realism`
- **What happens:** Replaces symmetrical on-the-nose thesis statements with overlapping interruptions, deflection, old grievances surfacing indirectly, uneven eloquence, and silence beats rooted in each speaker's voice profile.

## 9. Fictional city with depth and internal consistency

**User says:** *"Create a fictional city with a convincing history, economy, culture and geography."*

- **Operation:** `creation`
- **Skills loaded:** `world-geography-places` -> `world-history-lore` -> `world-politics-economy` -> `world-society-culture` -> `world-consistency-integration`
- **What happens:** Ties geography (river mouth, seasonal fog, harbor silting) directly into founding history, trade/smuggling economy, class geography, dialect, and local customs; records `world/geography/loc-*.md` and `indexes/locations.json`.

## 10. Three converging storylines

**User says:** *"I want three interconnected storylines that eventually collide."*

- **Operation:** `creation` / `development`
- **Skills loaded:** `multi-strand-plotting` -> `plot-architecture` -> `multi-pov-architecture` -> `timeline-chronology` -> `pacing-and-tension`
- **What happens:** Registers three independent `plot-*` lifecycles with explicit cross-strand dependency events, aligns shared `timeline_order` anchors, balances strand cadence so none goes cold, and engineers the convergence point.

## 11. Whole-manuscript inconsistency audit

**User says:** *"Find inconsistencies in everything I've written so far."*

- **Operation:** `audit` · **Mode:** `continuity_supervisor`
- **Skills loaded:** `continuity-auditing` -> `timeline-chronology` -> `knowledge-state-tracking` -> `foreshadowing-payoff-ledger` (plus `workflow-import-manuscript` if not yet indexed)
- **What happens:** Runs `scripts/validate-project.py`, `scripts/continuity-audit.py`, `scripts/timeline-check.py`, and `scripts/reference-check.py`, cross-checks prose against records, and reports every contradiction with exact file/chapter references without silently modifying canon.

## 12. Sympathetic yet unexcused antagonist

**User says:** *"Make the antagonist sympathetic without excusing their actions."*

- **Operation:** `development`
- **Skills loaded:** `character-psychology` -> `human-emotional-realism` -> `character-arcs-transformation` -> `theme-and-meaning`
- **What happens:** Grounds the antagonist in a recognizable human wound, coherent internal logic, and genuine affection or principle while letting the narrative show the real unvarnished harm caused by their choices — refusing both cartoonish villainy and moral absolution.

## 13. Seamless cross-session continuation

**User says:** *"Continue writing from where we left off."*

- **Operation:** `execution` · **Mode:** `ghostwriter`
- **Skills loaded:** `workflow-continue-writing` -> `workflow-write-chapter` -> `prose-craft-composition` -> `anti-slop-craft` -> `continuity-auditing`
- **What happens:** Reads `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, the last drafted chapter, active injuries/emotional carryover, and current knowledge states, drafts the next chapter cleanly, audits prose and continuity, and updates `indexes/`.

## 14. Complete third-act restructuring

**User says:** *"Completely restructure the third act."*

- **Operation:** `modification` + `retcon` · **Mode:** `editor`
- **Skills loaded:** `developmental-structural-edit` -> `pacing-and-tension` -> `climaxes-and-resolutions` -> `change-impact-analysis` -> `revision-planning`
- **What happens:** Diagnoses what failed in the old Act III, traces upstream setups/character arcs that must shift (`revisions/chg-NNN.md`), archives superseded Act III chapters in `manuscript/archived/`, and lays out a dependency-ordered rebuild plan before editing prose.

## 15. Ambiguous yet deeply satisfying ending

**User says:** *"Make the ending ambiguous but satisfying."*

- **Operation:** `resolution`
- **Skills loaded:** `climaxes-and-resolutions` -> `irony-ambiguity-restraint` -> `reader-experience-diagnostics` -> `theme-and-meaning`
- **What happens:** Resolves the core emotional/thematic question cleanly while leaving a specific external outcome or moral judgment intentionally open (`canon_status: deliberately_ambiguous`), ensuring readers feel invited to reflect rather than cheated of an answer.

## 16. Unattended drafting until the novel is finished

**User says:** *"Keep writing until the novel is finished, chapter after chapter."*

- **Operation:** `execution` · **Mode:** `autonomous` or `ghostwriter`
- **Skills loaded:** `workflow-infinite-writing` -> `workflow-write-chapter` (per iteration) -> `plot-architecture` / `pacing-and-tension` (arc plan) -> `anti-slop-craft` + `continuity-auditing` (gates) -> `climaxes-and-resolutions` (stop condition)
- **What happens:** Locks a loop contract (stop target, guardrails, pre-authorizations) into `outlines/write-loop.json`, derives the remaining arc plan, then iterates the full write-chapter pipeline chapter after chapter — every iteration re-reads state from records, passes four quality gates, and syncs all indexes before the next chapter. Deep audits every 5 chapters and reader pulses every 10 catch voice drift and pacing flatline; irreversible canon actions pause the loop for authorization; the loop ends cleanly with an exit report when the story is complete, the target is reached, the safety cap trips, or a gate cannot pass. Afterwards `python3 scripts/loop-report.py <project>` distills the whole run's telemetry (lost chapters, length inflation, slop regression, cadence flattening) into one dashboard.

## 17. Parallel audit of an entire 40-chapter manuscript

**User says:** *"Audit the whole 40-chapter manuscript and tell me everything that's inconsistent."*

- **Operation:** `audit`
- **Skills loaded:** `workflow-fanout-audit` -> `continuity-auditing` + `timeline-chronology` + `knowledge-state-tracking` (per-chunk parallel waves) -> `foreshadowing-payoff-ledger` + `continuity-auditing` (whole-manuscript layer) -> `workflow-revise-chapter` (repair routing)
- **What happens:** Partitions the manuscript into 3–6 chapter chunks audited by read-only parallel workers, each applying the continuity/knowledge/timeline/prose batteries to its span only; one consolidator merges and dedupes findings across chunk boundaries and runs the global layer (timeline ordering, setups ledger, plotline dormancy — plus `scripts/loop-report.py` if a writing loop recently ran); one ranked report lands in `continuity/audit-report-<date>.md`, with fixes routed chapter by chapter rather than rewritten wholesale.
