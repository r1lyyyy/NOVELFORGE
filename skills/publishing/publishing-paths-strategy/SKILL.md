---
name: publishing-paths-strategy
description: >
  Advises on publishing paths and strategy: traditional vs self-publishing tradeoffs,
  agent targeting, small press vs big five logic, indie platform economics, series and
  pen-name strategy, rights and subsidiary basics — with a hard research-first rule
  that current market facts are verified via web sources when available and
  confidently dated when not. Use when a user asks how to publish, which path fits
  their book, or what the current market wants. Not for writing pitch documents
  (use pitch-synopsis-blurbs and query-submission-packages), or formatting (use
  manuscript-formatting-prep).
---

# Publishing Paths & Strategy

Owns the map of how books reach readers — and the discipline of not inventing the map. Publishing is a fast-moving, rumour-heavy industry: advance norms, platform terms, and agent wish-lists shift yearly. This skill's constitution is therefore research-first: verify current facts through web sources when available, date-stamp what cannot be verified, and separate durable principles from perishable numbers in every answer.

## When to use

- When a user asks which publishing path fits their book and goals (`analysis`, collaborative).
- When planning submission strategy: agent vs publisher-first, big-five vs small press, indie platform choice (`analysis`).
- When researching current market conditions: advances, platform terms, genre trends, comp sales (`researcher` mode — web when available).

**When not to use:** Hand off pitch-document writing to `$pitch-synopsis-blurbs`/`$query-submission-packages`, formatting to `$manuscript-formatting-prep`, and series-bible compilation to `$series-bible-production`.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md` (the book's nature: genre, length, series potential), `PROJECT.md` author-goals section (money vs prestige vs speed vs control), and `research/` for prior market findings.
- **Write / update:** a publishing-strategy memo under `research/` or `decisions/` (recommendations with rationale and dated sources); decisions the user ratifies logged via `$canon-management` if they bind future work.

## Workflow

1. **Define the author's actual goals and constraints.** Money now vs long game, control vs convenience, speed vs prestige, series vs standalone: the path follows the goals. Two goals in tension (big advance + full control) must be named as a tradeoff, not resolved by enthusiasm.
2. **Research current facts before advising.** When web research is available: verify platform terms (royalty rates, exclusivity clauses), agent query windows, current comp sales, and genre market heat from primary/reputable sources; record source + date for each. When unavailable: state durable principles confidently, mark all perishable numbers as unverified-and-dated, and never invent specifics (no fake advance figures, no invented agent preferences).
3. **Lay out the paths against the goals.** Traditional (agent → Big Five/prestige imprints: gatekeeping, advances, slow, rights deals), small/mid press (faster, smaller advances, check contract terms), self/indie (control, speed, higher per-unit royalties, full cost/marketing burden), hybrid (fee-based — audit legitimacy hard: money flows to author, not from). Each with the author's goals scored honestly.
4. **Check the book's fit per path.** Genre/length/series shape fit: literary fiction and most adult debuts traditionally lean agented; serial-friendly genre with fast production often thrives indie; novellas and collections have path-specific markets. Fit facts researched, not assumed.
5. **Assess rights and contract basics.** Durable principles: what rights are being granted (primary, subsidiary, term, reversion), who controls pricing/cover, non-compete and option-clause dangers. Advise professional contract review for any signature — the skill informs; lawyers decide.
6. **Plan the marketing reality per path.** Whoever publishes, the author markets: platform, mailing list, review venues, launch mechanics differ by path. Outline the plan's shape honestly (including costs for indie), researched for current venues when possible.
7. **Deliver a decision memo, not a sermon.** Recommendations with rationale, tradeoffs named, perishable facts dated, and the decision points left to the user. Log ratified decisions; revisit strategy memos when the market research refreshes.

## Craft principles and decision rules

- **Research first; rumour never.** Every current-fact claim carries a source and date — or an explicit "unverified" tag. The industry changes; yesterday's forum post is not today's fact.
- **Durable principles vs perishable numbers.** Rights logic, query mechanics, and path tradeoffs are durable; advances, royalty rates, and platform terms are perishable — tag accordingly and never fake freshness.
- **Goals decide paths.** There is no universally best route; there is the route that scores best on this author's stated goals for this book. Score, don't evangelise.
- **The author markets, wherever they publish.** Any plan that promises marketing-free success on any path is selling something; include the realistic labour and cost.
- **Hybrid means audit.** Fee-charging "publishers" require legitimacy checks (who keeps the rights, who pays whom); the default advice is caution and verification.
- **Contract review is non-negotiable.** The skill maps contract clauses' meanings; signing decisions belong to the author with professional advice.
- **Series strategy is path strategy.** Series economics (read-through, backlist) weigh differently per path; factor the series plan into path choice rather than after it.

## Gotchas

- **Invented market facts** -> specific advance figures/platform terms stated without sources -> research or date-tag as unverified; never fabricate numbers.
- **Stale advice** -> per-2015 forum wisdom as current -> date-stamp all market claims; refresh via web when available.
- **Path evangelism** -> "everyone should self-publish" (or trad) -> score paths against this author's goals; tradeoffs named.
- **Hybrid laundering** -> vanity presses framed as publishing deals -> apply the money-flow test (who pays whom); audit before recommending.
- **Rights carelessness** -> signing away term/subsidiary rights unexamined -> map clauses in plain language; recommend professional review.
- **Marketing fantasy** -> "the publisher handles promotion" -> outline the real marketing labour per path; budget indie costs honestly.
- **Strategy amnesia** -> advice repeated differently each session -> write the strategy memo; log ratified decisions; build on them.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  ```
  Strategy memo linked; sources recorded with dates.
- **Manual checklist:**
  - Author goals/constraints named; tensions surfaced.
  - Every current-fact claim sourced+dated, or explicitly tagged unverified.
  - Paths scored against goals; tradeoffs named; no evangelism.
  - Rights/contract basics mapped; professional review advised.
  - Marketing labour and costs outlined per path.
  - Decision memo delivered; ratifications logged; memo refreshed when research updates.

## Related skills

- `$query-submission-packages`: Owns the trad-path submission mechanics.
- `$pitch-synopsis-blurbs`: Owns the pitch documents any path needs.
- `$manuscript-formatting-prep`: Owns format compliance per path.
- `$series-bible-production`: Owns series apparatus for team/publisher handoff.
- `$domain-research-protocol`: Owns source-verification standards this skill applies to market research.
- `$canon-management`: Owns logging ratified publishing decisions.
