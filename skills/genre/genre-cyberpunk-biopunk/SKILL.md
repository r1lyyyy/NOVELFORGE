---
name: genre-cyberpunk-biopunk
description: >
  Directs cyberpunk, biopunk, solarpunk, post-cyberpunk, and climate-fiction (cli-fi)
  subgenres: corporate/ecological power asymmetry, body modification and bio-ethics,
  high-tech/low-life street texture, adaptive infrastructure, and human agency inside
  extractive or transforming systems. Use when writing cyberpunk, biopunk, solarpunk, or
  climate-fiction novels where socio-technical or ecological systems drive stakes. Not
  for space opera or general hard SF (use genre-science-fiction), pure collapse/survival
  (use genre-dystopian-post-apocalyptic), or designing tech rule invariants alone (use
  fictional-systems-rules).
---

# Genre — Cyberpunk, Biopunk, Solarpunk & Cli-Fi

Governs near-future and socio-technical speculative subgenres where technology, biology, or climate directly reshapes class, bodily autonomy, and daily survival.

## When to use

- When plotting or drafting cyberpunk, biopunk, post-cyberpunk, solarpunk, or climate fiction.
- When calibrating street-level lived texture against institutional/corporate or ecological scale.

**When not to use:** Route broad space opera or first-contact SF to `$genre-science-fiction`, state-collapse survival to `$genre-dystopian-post-apocalyptic`, and formal tech-rule schemas to `$fictional-systems-rules`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `STORY-BIBLE.md`, `indexes/world-rules.json`, and `world/politics/`.
- **Write / update:** Record socio-technical invariants in `indexes/world-rules.json` and factions/corporations in `world/organisations/`.

## Workflow

1. **Anchor the systemic pressure.** Define who owns the infrastructure (compute, gene patents, water, grid, clean air) and who absorbs the externalities.
2. **Ground tech/ecology in bodily cost.** Every augmentation, bio-mod, or climate adaptation requires maintenance, supply chains, side effects, and class stratification.
3. **Calibrate subgenre tone.** Cyberpunk runs on noir street cynicism and asymmetric heist/survival stakes; biopunk on somatic vulnerability and patent ethics; solarpunk on pragmatic community engineering with real scarcity friction (never frictionless utopia); cli-fi on slow-onset displacement and adaptation dilemmas.
4. **Integrate slang and tech organically.** Reveal systems through breakdowns, bills, and workarounds rather than lore lectures.

## Craft principles and decision rules

- **Maintenance beats spectacle:** A glitching implant someone cannot afford to patch creates richer character drama than a flawless chrome showcase.
- **No frictionless solarpunk:** Optimistic ecological futures still require hard political, resource, and intergenerational trade-offs to sustain novel-length tension.
- **Keep human stakes intimate:** Macro corporate or planetary crises must land on a concrete personal debt, relationship, or moral compromise.

## Gotchas

- **Neon-and-rain cliché checklist** -> generic cyberpunk aesthetics without economic logic feel hollow -> build the local economy, grey markets, and maintenance bottlenecks first.
- **Tech-babble exposition dumps** -> stalling scenes to explain neural rigs or CRISPR protocols -> show what breaks when the tool fails and log rules in `indexes/world-rules.json`.
- **Preachy climate lectures** -> turning characters into policy mouthpieces -> dramatize competing survival incentives instead.

## Verification

- Automated: `python3 scripts/continuity-audit.py <project-dir>` (verifies world-rule invariants).
- Manual: Confirm every speculative technology or ecological shift imposes a concrete cost, supply constraint, or class divide on the characters.

## Related skills

- `$genre-science-fiction`: Broader SF speculation and space opera.
- `$genre-crime-noir`: Noir atmosphere and heist/underworld momentum.
- `$fictional-systems-rules`: Formalizing tech/bio rules and forbidden actions.
