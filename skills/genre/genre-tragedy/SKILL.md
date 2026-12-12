---
name: genre-tragedy
description: >
  Directs tragedy: the classical and modern tragic arc — a flaw or trap converting
  promise into ruin, inevitability built from character and circumstance, catharsis
  or its refusal, and the ethics of witnessing suffering. Use when the story's
  destination is destruction, downfall, or irreparable loss and the craft question
  is whether that ending is earned. Not for bleak genre registers without tragic
  architecture (use the host genre), comic registers (use genre-satire-comedy), or
  noir's criminal fatalism (use genre-crime-noir).
---

# Tragedy

Owns the oldest architecture: the story that knows where it is going. Tragedy's craft is inevitability without fatalism — the end must feel both unavoidable (built from the protagonist's own nature and the world's rules) and undeserved-enough to matter (promise first, then the fall). Whether classical (flaw, hubris, catharsis) or modern (systems, blindness, quiet ruin), the genre's contract is that suffering be witnessed, not consumed.

## When to use

- Designing tragic arcs: the rise and fall, the flaw's conversion into catastrophe, the sacrifice that fails or succeeds too late (`creation`, `development`).
- Auditing drafts where the fall feels arbitrary, cruel, or unearned — or where catharsis is asserted rather than built (`analysis`, `audit`).
- Calibrating inevitability's signals (foreshadowing, dramatic irony) without telegraphing flatly (`development`).

**When not to use:** Hand off criminal fatalism's specific register to `$genre-crime-noir`, comedic registers to `$genre-satire-comedy`, and grief-craft specifics to `$character-death-legacy`/`$human-emotional-realism`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, the protagonist's record (flaw, want, need — the tragic machinery), `indexes/plotlines.json` (the ruin's causal chain), `indexes/setups.json` (inevitability's signals), `indexes/knowledge.json` (dramatic irony's substrate), `CANON.md`.
- **Write / update:** setups for every inevitability signal; knowledge-ledger entries for irony; the causal chain's event records; prose under approved execution.

## Workflow

1. **Define the tragic equation.** Who they are (flaw, gift, blind spot) + what they want + what the world rewards/punishes = the catastrophe's mechanism. The flaw must be inseparable from the gift (courage becomes recklessness; loyalty becomes complicity) — a flaw that could be amputated without loss is a plot device, not tragedy.
2. **Establish the promise before the fall.** Tragedy costs nothing unless the reader first holds hope: build the character's dignity, love, or possibility in the early acts. The height determines the depth; audit that the promise is real and specific.
3. **Build inevitability from choice, not fate alone.** Each act's escalation should present the protagonist a choice their nature cannot refuse — the reader sees the exit, the character cannot take it. Fate may frame (era, class, war), but *choice under constraint* makes the ruin theirs.
4. **Stage the recognitions.** Tragedy's pivots are knowings: the moment too late, the truth understood after the deed, the flaw finally named. Schedule recognitions against the causal chain; recognition without time to act is the genre's cruellest and best instrument.
5. **Wire dramatic irony deliberately.** The reader's foreknowledge (planted via the knowledge ledger) converts every scene into dread — but the irony must be earned and honest (no narration winking). Calibrate density: sustained irony exhausts; place it at the hinge scenes.
6. **Design the catastrophe's blast pattern.** Who falls, who is spared, who is implicated: the ruin spreads through relationships and institutions (secondary victims are tragedy's echo). Log consequences in the events ledger; the blast pattern is the story's moral geometry.
7. **Choose catharsis or its refusal.** Classical: purge through pity and fear, the world re-weighted after the fall. Modern: the refusal — no absolution, no lesson, the suffering witnessed and unhealed. Both are legitimate; drift between them is not. The ending's stance must be earned by everything above.

## Craft principles and decision rules

- **The flaw and the gift are one thing.** Separable flaws make morality plays; fused ones make tragedy. Audit: if removing the flaw removes nothing the character values, rebuild.
- **Promise precedes fall.** The reader must hold something breakable; hope built in the early acts is the catastrophe's collateral.
- **Choice under constraint, not fate as furniture.** Inevitability comes from who they are inside what the world demands; external doom alone is melodrama.
- **Recognition timed for maximum cost.** Knowing early is suspense; knowing too late is tragedy. Place recognitions where action can no longer save.
- **The blast pattern is the argument.** Who is harmed by the fall states what the story thinks about power, love, and complicity. Design it; don't let it happen by accident.
- **Witnessing, not consuming.** Suffering is rendered with dignity — specific, embodied, unexploited; the genre's ethics forbid suffering as spectacle (`$human-emotional-realism` grounds the rendering).
- **Endings close the equation.** The final state must show the equation's result — the world re-weighted (classical) or the silence after (modern) — with no editorial verdict replacing the consequence.

## Gotchas

- **Detachable flaw** -> the protagonist's weakness could be removed with no loss -> fuse flaw and gift; the tragedy must be in what makes them admirable.
- **Fall without promise** -> the ruin of a character the reader never hoped for -> build the early-act dignity and possibility; audit the height.
- **Fate as furniture** -> doom by prophecy/convenience rather than choice -> convert inevitability into constrained choices the nature cannot refuse.
- **Late recognition** -> self-knowledge arriving with room to act -> time recognitions where action is already spent; check the causal chain.
- **Irony fatigue** -> sustained dramatic irony through whole acts -> concentrate irony at hinges; release between them.
- **Unwitnessed ruin** -> catastrophe rendered as summary -> give the fall its scenes: body, voice, the room after; route rendering to `$human-emotional-realism`.
- **Editorial catharsis** -> narration announcing the lesson -> close through event and image; the verdict belongs to the blast pattern, not to commentary.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Causal chain events consistent; irony setups logged; consequence blast pattern recorded.
- **Manual:** flaw fused with gift; promise built before fall; inevitability via constrained choice; recognitions timed for cost; irony concentrated and honest; blast pattern designed and logged; catharsis-or-refusal chosen and earned; suffering witnessed with dignity.

## Related skills

- `$character-psychology` / `$character-arcs-transformation`: Own the flaw/want machinery and the fall's arc.
- `$human-emotional-realism`: Owns suffering, grief, and shame rendering.
- `$character-death-legacy`: Owns the deaths tragedy delivers.
- `$knowledge-state-tracking`: Owns the irony substrate.
- `$climaxes-and-resolutions`: Owns the catastrophe scene craft.
- `$genre-crime-noir` / `$genre-satire-comedy`: Own adjacent registers (noir fatalism, tragicomic blends).
