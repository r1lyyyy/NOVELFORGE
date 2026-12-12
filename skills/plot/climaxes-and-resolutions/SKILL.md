---
name: climaxes-and-resolutions
description: >
  Designs earned climaxes, denouements, promise fulfillment, and resonant closed,
  bittersweet, tragic, quiet, or deliberately ambiguous endings. Evaluates whether
  plot, character, and thematic arcs converge organically without rushed wrap-ups
  or forced tidiness. Use when planning a finale, auditing an unsatisfying ending,
  balancing open-ended ambiguity with emotional closure, or verifying unresolved
  promises before completion. Not for full third-act structural overhauls (use
  developmental-structural-edit), multi-chapter tension curve tuning (use
  pacing-and-tension), sentence-level restraint and irony (use
  irony-ambiguity-restraint), or multi-book volume handoffs (use
  series-architecture).
---

# Climaxes & Resolutions

Owns the endgame architecture of a novel: turning accumulated causality, character contradiction, and thematic pressure into a decisive climax and a resonant final movement. A satisfying ending does *not* require a neat bow, a happy victory, or an action spectacle—it requires **honest payoff of the novel's own promises**, whether through triumph, tragedy, quiet realization, or disciplined ambiguity.

## When to use

- Designing the climax sequence, decisive choice, or thematic convergence of a novel (`creation`, `development`).
- Crafting an open, ambiguous, bittersweet, or quiet ending that feels intentionally resonant rather than truncated (`development`, `modification`).
- Auditing why a drafted ending feels rushed, anticlimactic, over-explained, or disconnected from the first half (`analysis`, `audit`).
- Running a pre-ending promise audit across `plotlines/`, `indexes/setups.json`, and `CREATIVE-BRIEF.md` (`resolution`, `audit`).

**When not to use:** Hand off multi-chapter third-act rebuilds to `$developmental-structural-edit`, chapter-by-chapter buildup pacing to `$pacing-and-tension`, fine-grained literary restraint and subtext to `$irony-ambiguity-restraint`, and series-wide cliffhanger or cross-volume closure contracts to `$series-architecture`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `indexes/plotlines.json`, `indexes/setups.json`, `indexes/characters.json`, `indexes/relationships.json`, `indexes/knowledge.json`, and the opening chapter(s) (to compare final resonance against opening promises).
- **Write / update (only for development/modification/resolution, never during pure analysis):**
  - Update resolved plotlines in `plotlines/plot-*.md` and `indexes/plotlines.json` (`status: resolved`, `resolved_chapter`, and the *Resolution or open-ending contract* section)—never deleting historical records.
  - Mark deliberately unresolved mysteries or fates `canon_status: deliberately_ambiguous` where intended so future audits do not flag them as mistakes.
  - Update paid-off or intentionally subverted entries in `indexes/setups.json` and log major endgame canon decisions in `revisions/change-log.md`.

## Workflow

1. **Run the Story Promise Inventory.** Read `CREATIVE-BRIEF.md`, Chapters 1–2, active `plot-*` records, and unpaid `setup-*` records. List the four distinct promise tracks:
   - *External / plot question* (what happens to the central conflict or inquiry).
   - *Internal / character question* (who does the protagonist become, fail to become, or refuse to surrender).
   - *Relational question* (where core bonds land).
   - *Thematic / emotional question* (what tonal reverberation the reader carries after the final page).
2. **Design the climax as a crucible of agency.** Ensure the climax is decided primarily by a meaningful character choice, realization, sacrifice, refusal, or consequence of prior choices—not an external rescue or coincidental villain blunder. Even in tragedy or absurdist fiction where agency fails, the protagonist's *attempt* and the cost of the collision carry the meaning.
3. **Align climax scale to the novel's actual register.** Match climax shape to the book—a quiet dinner table ultimatum, a quiet departure at dawn, a legal cross-examination, or a city-wide siege. Never import blockbuster violence into an intimate drama just to "raise stakes."
4. **Decide the resolution contract per track.** Explicitly choose which tracks close cleanly and which stay open:
   - *Closed resolution:* Core question answered; new equilibrium established.
   - *Bittersweet / costly resolution:* External goal achieved at heavy personal cost (or personal integrity saved at external cost).
   - *Open / ambiguous ending:* External outcome left genuinely poised or uncertain, **while** the character's internal stance or thematic meaning crystallizes cleanly.
5. **Calibrate the denouement (aftermath space).** Give the reader enough breathing room after the peak to feel the emotional cost and see the changed world—without dragging into a checklist epilogue that explains every secondary character's future job.
6. **Audit the final image.** Check the last scene and final paragraph against the novel's opening image/state: does the ending echo, invert, or quietly reframe where the reader began—without announcing its own theme?
7. **Sync project memory.** Transition concluded strands to `status: resolved` with `resolved_chapter`, preserve full history, and mark intentional ambiguities explicitly.

## Craft principles and decision rules

### What makes an open or ambiguous ending deeply satisfying

Readers do not hate ambiguity—they hate **incompleteness** (an author who forgot to answer the story's core question or ran out of runway). The difference is structural:

| Unsatisfying (accidental cut-off) | Satisfying open / ambiguous ending |
|-----------------------------------|------------------------------------|
| Core dramatic question is simply dropped mid-sentence | Core *emotional or thematic* question reaches a decisive turn, even if external fate stays poised |
| Ambiguity rests on withheld clarity ("wait, what just happened?") | The facts on the page are crystal clear; the *implication* or *future choice* holds genuine dual resonance |
| Feels like the author couldn't pick an ending | Feels earned by the book's recurring tension from Chapter 1 onward |
| Leaves major setups dangling arbitrarily | Pays off or consciously reframes key setups so the open door feels deliberate (`deliberately_ambiguous`) |

### The three common climax breakdowns

1. **The Decoupled Climax:** The external plot ends with a big confrontation, while the protagonist's internal conflict already resolved three chapters earlier (or gets fixed in a quick speech afterward). *Fix:* Fuse the external crisis and internal fracture into a single moment where the protagonist cannot solve one without confronting the other.
2. **The Over-Explained Denouement:** After the emotional peak lands, three extra chapters summarize every subplot's fate and state the novel's moral aloud. *Fix:* Cut once the new emotional weather is unmistakable; resolve minor subplots *before* or *inside* the climax rather than queuing them afterward.
3. **The Whip-Saw Cutoff:** The climax finishes on paragraph three of the final page and the book abruptly stops before the reader can register grief, relief, or cost. *Fix:* Allow one grounded aftermath beat—often small, sensory, and understated—where the altered reality settles in.

### Promise triage for subplots

Before drafting the final quarter, sort every open `plot-*` into one of three landing zones:
- **Pre-climax convergence:** Resolves just ahead of the climax to raise pressure or strip away a safety net.
- **Climax fusion:** Collides directly into the central crucible.
- **Quiet denouement echo:** Concludes in a brief, resonant post-climax beat (only for emotional/relational threads that need the dust to settle first).

## Gotchas

- **Forcing conventional closure on an unconventional book** -> Turning a literary, noir, or tragic novel into a neat triumphant wrap-up because "endings need closure" -> Check `CREATIVE-BRIEF.md` and `PROJECT.md` tone; honor tragic, cyclical, quiet, or open endings as first-class structures.
- **Deus ex machina victory** -> An unplanted ally, sudden legal loophole, or convenient enemy mistake resolves the climax -> Verify every decisive climactic lever traces to an earlier `setup-*` in `indexes/setups.json` and earned character action.
- **Forgetting emotional resolution after plot resolution** -> The killer is caught or the war is won, yet the central fractured relationship or internal grief goes unacknowledged -> Check all four promise tracks (external, internal, relational, thematic) before calling the draft complete.
- **Theme-sermon final paragraph** -> Ending with an AI-typical grand aphorism ("And she finally understood that forgiveness was the bravest cage of all") -> Anchor the ending in concrete sensory detail, physical action, or quiet subtext (`$anti-slop-craft`, `$irony-ambiguity-restraint`).
- **Deleting resolved plotlines or leaving intentional ambiguities untagged** -> Next continuity audit flags intentional open questions as errors -> Mark concluded threads `status: resolved` with `resolved_chapter`, and tag deliberately open elements `canon_status: deliberately_ambiguous`.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/continuity-audit.py <project-dir>` — verifies no active plotlines or planted setups were unintentionally abandoned before the final chapter.
  - `python3 scripts/validate-project.py <project-dir> --strict` — ensures all resolved plotlines have `resolved_chapter` populated and valid enums.
- **Manual fallback checklist:**
  - The climax places the protagonist (or ensemble) inside a decisive choice or consequence earned by prior chapters.
  - All four promise tracks (plot, character, relationship, theme) are either resolved or intentionally left open in alignment with `CREATIVE-BRIEF.md`.
  - No unplanted tool, rule, or coincidence rescues the protagonist at the peak.
  - The denouement gives emotional resonance room to land without over-explaining or preaching.

## Related skills

- `$foreshadowing-payoff-ledger`: Auditing that setups and promises earned their endgame payoff.
- `$pacing-and-tension`: Calibrating the final acceleration and post-climax decompression.
- `$irony-ambiguity-restraint`: Crafting resonant understatement and intentional ambiguity.
- `$theme-and-meaning`: Ensuring thematic tension crystallizes without turning preachy.
- `$developmental-structural-edit`: Rebuilding a broken third act when endgame issues stem from earlier structure.
- `$series-architecture`: Balancing single-volume satisfaction with multi-book continuity.
