# System Constraints, Ripple Audit & Invariant Checklist

## Contents

- [Hardness calibration matrix](#hardness-calibration-matrix)
- [Machine-checkable world-rules.json authoring](#machine-checkable-world-rulesjson-authoring)
- [Eight-domain societal ripple audit](#eight-domain-societal-ripple-audit)
- [Species and creature ecology checklist](#species-and-creature-ecology-checklist)
- [Secret society OpSec stress-test](#secret-society-opsec-stress-test)
- [Loophole and power-creep triage](#loophole-and-power-creep-triage)

## Hardness calibration matrix

Match the explicitness of a magic, supernatural, or speculative-tech system to its dramatic function — never force one standard across all genres.

| Mode | Narrative role | Reader visibility | Author-side invariant requirement | Common genres |
|------|----------------|-------------------|-----------------------------------|---------------|
| **Hard / Explicit** | Protagonists use the system tactically to solve core plot problems | Capabilities, costs, and hard limits established on page *before* payoff | Strict `capabilities`, `limitations`, `costs`, `forbidden_actions`, and `exceptions` in `indexes/world-rules.json` | Hard SF, heist/tactical fantasy, investigative speculative fiction |
| **Hybrid / Bounded** | Daily tier is tactical; deep origin or rare tier remains uncanny | Everyday rules clear; upper boundary intentionally fuzzy | Hard invariants for everyday tier; `deliberately_ambiguous` tag on metaphysical origin | Epic fantasy, space opera, urban fantasy, cyberpunk |
| **Soft / Mythic / Uncanny** | Generates dread, wonder, moral temptation, or thematic weight | Rules implied through consequence, taboo, and cost — never lectured | Strict `forbidden_actions` and moral/emotional price off-page so the plot never cheats itself | Gothic horror, folklore fantasy, magical realism, weird fiction |

## Machine-checkable world-rules.json authoring

Every entry in `indexes/world-rules.json` should use falsifiable, scene-auditable phrasing rather than vague adjectives so both human reviewers and `scripts/continuity-audit.py` can catch breaches cleanly.

| Field | Weak (uncheckable) | Strong (auditable invariant) |
|-------|--------------------|------------------------------|
| `capabilities` | `"Can manipulate minds"` | `"Induces brief surface-memory recall within 5 meters with unbroken eye contact"` |
| `limitations` | `"Uses lots of energy"` | `"Max duration 90 seconds; fails completely across running water or lead sheeting"` |
| `costs` | `"Hurts the caster"` | `"Causes 12-hour retinal hemorrhage and severe migraine; repeated use within 48h causes temporary blindness"` |
| `forbidden_actions` | `"No overpowered magic"` | `"Cannot reverse brain death; cannot read thoughts without physical line of sight; cannot alter memory permanently"` |
| `exceptions` | `"Sometimes breaks in emergencies"` | `"Blood-bound twin pairs bypass line-of-sight limit at double physiological cost (foreshadowed in ch-003)"` |

**Rule-linking discipline:**
- Assign permanent IDs (`rule-aether-exhaustion`, `rule-ftl-cooldown`, `rule-vampire-threshold`).
- Populate `established_in_chapter` once the rule first appears on page so pre-establishment usage can be audited.
- Log significant uses in `indexes/events.json` (`rule_invocations`) and `indexes/timeline.json` (`world_rules_used`).

## Eight-domain societal ripple audit

Whenever a system is older than a single generation, check every domain below and record live consequences in `world/politics/`, `world/culture/`, or `world/geography/`:

1. **Warfare & security:** How do fortresses, armor, bodyguards, reconnaissance, and sieges adapt? If teleportation, invisibility, drones, or fire magic exist, why do traditional walls or formations still matter (or what replaced them)?
2. **Law, forensics & contracts:** Can truth magic, mind reading, DNA synthesis, or illusions fake evidence or coerce confessions? How do courts authenticate signatures, wills, eyewitnesses, and treaties?
3. **Economy & labor:** What jobs vanish, what guilds lose leverage, and what new extraction industries boom around rare fuels, components, or training? Who owns the patents or monopolies?
4. **Medicine, aging & death:** How do healing magic, cryonics, or resurrection alter mortality rates, inheritance disputes, life insurance, grief rituals, and class lifespan gaps?
5. **Information & communication:** How fast do news, orders, prices, and rumors travel compared to physical armies or cargo? Fast messaging with slow transport creates distinct imperial bureaucracy and stock speculation.
6. **Architecture & urban layout:** Do buildings need grounding rods, warded thresholds, blast shielding, anti-scrying lead walls, landing pads, or quarantine zones?
7. **Religion, stigma & taboo:** Which institutions sanctify, license, fear, or criminalize practitioners? What slurs, superstitions, or class markers attach to users and side effects?
8. **Black markets & counter-measures:** Whatever is banned, rationed, or expensive immediately spawns knockoffs, contaminated street versions, unlicensed operators, and counter-tools.

## Species and creature ecology checklist

Before finalizing a nonhuman species or speculative creature, verify five ecological anchors:

- **Sensory apparatus & umwelt:** What do they perceive that humans miss (infrared, magnetic fields, pheromone decay, infrasound), and what human cues are invisible to them? Let perception shape their architecture, art, and idioms.
- **Caloric & trophic economics:** What fuels an apex predator or large monster? A massive dragon, kraken, or urban vampire population requires a plausible prey base, territory size, dormancy cycle, or metabolic cheat explicitly logged in `world/rules/`.
- **Reproduction, lifespan & generational tempo:** Long-lived species do not simply act like 25-year-old humans with extra birthdays; model memory saturation, slow institutional reform, inheritance bottlenecks, or high-mortality urgency.
- **Internal diversity:** Give sapient species competing polities, dialects, ethical factions, and class tensions — never one universal temperament.
- **Human/nonhuman friction:** Define concrete translation barriers, biological incompatibilities (diet, light, temperature, posture signals), and legal standing.

## Secret society OpSec stress-test

Secret orders fail suspension of disbelief when they behave like giant public corporations that somehow nobody notices. Audit every `org-*` secret society against five operational stresses:

1. **The Scale-vs-Secrecy Ceiling:** Every extra member increases leak probability geometrically. Justify survival via compartmentalized cells, narrow membership, public front institutions, or plausible deniability rather than flawless loyalty.
2. **Funding & paper trail:** How do they pay rent, travel, bribes, and safehouses without triggering tax auditors, bank flags, or jealous heirs?
3. **Recruitment & vetting:** How do they find trustworthy recruits without exposing themselves to infiltrators or rejected candidates who talk?
4. **Exit & discipline:** What happens when a member ages out, develops a conscience, gets arrested for an unrelated crime, or drinks too much? Killing every loose end leaves bodies that attract investigations.
5. **Internal rot:** What factional feud, embezzled fund, or ideological drift threatens the society from inside?

## Loophole and power-creep triage

Run these five adversarial questions before locking a rule into `canon`:

1. **The Cheap-Weapon Test:** If a character uses a mundane utility ability (e.g., telekinesis, portal creation, matter-duplication, localized heat) creatively to assassinate someone or collapse a building, why hasn't every military or assassin already done it?
2. **The Past-Chapter Retroactive Check:** If this capability exists in Chapter 14, why didn't a knowledgeable character use it to prevent the disaster in Chapter 3?
3. **The Infinite-Loop / Free-Energy Check:** Can two abilities combine to bypass the cost (e.g., healer healing caster's backlash indefinitely, replicator printing its own fuel)? Close or price the loop.
4. **The Stakes-Preservation Check:** Does healing, resurrection, time travel, or mind-backup erase emotional consequence? If so, anchor irreversible losses (memory erosion, identity drift, steep material/relational cost).
5. **The Foreshadowing Gate:** If an `exception` will resolve a climax, confirm its earliest clue is logged in `indexes/setups.json` before the climax chapter is drafted.
