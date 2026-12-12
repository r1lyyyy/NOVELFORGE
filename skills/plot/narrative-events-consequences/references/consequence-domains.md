# Narrative Consequence Engine: Domains & Calibration

## Contents

- [How to use this reference](#how-to-use-this-reference)
- [The nine consequence domains](#the-nine-consequence-domains)
- [Setting, era, and genre calibration matrix](#setting-era-and-genre-calibration-matrix)
- [The Consequence Selection Filter](#the-consequence-selection-filter)
- [Delayed-effect timing patterns](#delayed-effect-timing-patterns)
- [Event record template checklist](#event-record-template-checklist)

## How to use this reference

Run this sweep after any major canonical event (`evt-*`)—murder, assault, theft, public scandal, betrayal, financial collapse, magical transgression, escape, or political coup—to surface realistic fallout options before choosing which ripples belong on page. **Never trigger every domain mechanically.** A grounded story picks the 2–4 consequences that carry real dramatic, psychological, or thematic weight and honestly explains why other domains are delayed, muted, or bypassed.

## The nine consequence domains

### 1. Physical, material, and forensic traces
- **Questions to ask:** What broke, spilled, burned, went missing, or changed location? What biological, chemical, digital, magical, or mechanical trace remains? What must be cleaned, repaired, replaced, or hidden—and how long does that take?
- **Often overlooked:** Small mundane remnants (torn cuff, missing key, odometer mileage, mud transfer, spent casing, scorch smell, magic residue) that outlast the dramatic moment.

### 2. Witnesses, bystanders, and indirect observers
- **Questions to ask:** Who saw the act directly? Who *heard* it from behind a wall or down the street? Who saw a character arriving, leaving, or acting strange five minutes before or after?
- **Crucial realism check:** Witnesses are not heroic civic robots. Ask why a witness might stay silent (fear, distrust of authorities, complicity, indifference), misremember details, sell the information, or tell the wrong person.

### 3. Law, investigation, and institutional friction
- **Questions to ask:** Which formal or informal authority has jurisdiction (police, guild wardens, corporate compliance, church court, syndicate enforcers, military command)? What actually triggers their notice (missing-person report, noise complaint, audit discrepancy, hospital mandatory reporting)?
- **Realism guardrail:** Institutions have backlogs, turf wars, incompetence, political bias, and scarce budgets. An investigation may start late, target an innocent scapegoat, or quietly get buried by someone higher up.

### 4. Psychological and somatic aftermath
- **Questions to ask:** How does the body react once adrenaline fades (shaking hands, nausea, insomnia, hypervigilance, numbness, inappropriate dark humor, dissociation)? What defensive rationalizations does the character build to live with what they did or survived?
- **Avoid cliché:** Skip instant Hollywood PTSD montages or tidy moral speeches; show small behavioral leaks—flinching at a radiator clank, obsessing over a trivial chore, snapping at an innocent spouse.

### 5. Relational and loyalty fallout
- **Questions to ask:** Who was put in danger without consent? Who had to lie to protect whom? Who learns about the event second-hand instead of from the person they trusted?
- **Asymmetry:** Even shared survival or complicity can fracture two allies—one wants to confess, the other doubles down on secrecy. Sync changes into `relationships/rel-*.md`.

### 6. Reputation, rumor, and social standing
- **Questions to ask:** What story circulates in the neighborhood, workplace, court, or press—and how distorted is it compared to the truth? Who loses status, credibility, invitations, or protection because of *perception* rather than proven guilt?
- **Story leverage:** Rumor moves faster than truth and mutates as it travels; characters often spend more energy fighting a false version of an event than the real one.

### 7. Financial, logistical, and livelihood cost
- **Questions to ask:** Who pays for damages, medical care, bribes, legal counsel, or sudden travel? Whose shift, harvest, contract, or license is jeopardized? What everyday bills or obligations collide with going into hiding?
- **Why it grounds fiction:** Money and logistics quietly constrain agency—running away looks effortless in flat fiction and gruelingly specific in believable fiction.

### 8. Political, factional, and power realignment
- **Questions to ask:** Does this event create a power vacuum, embarrass a patron, violate a truce, or give a rival an excuse to move? Who benefits from the chaos—even if they didn't cause it?
- **Note:** Opportunistic third parties seizing on an unrelated mistake are one of the sharpest engines of organic plot escalation.

### 9. Latent / delayed blowback
- **Questions to ask:** What consequence is invisible today because a ledger hasn't been audited yet, a letter is still at sea, a wound will get infected in four days, or a child who watched won't speak until asked the right question?
- **Bookkeeping:** Record every latent consequence in `delayed_effects` in `indexes/events.json` so it does not evaporate between sessions.

## Setting, era, and genre calibration matrix

| Setting / Era | High-visibility domains | Muted / slower domains | Typical blind spot to avoid |
|---------------|-------------------------|------------------------|-----------------------------|
| **Contemporary urban realism** | Digital logs (cell towers, cards, CCTV), mandatory hospital/employer reporting, rapid media/social rumor | Slow courts, stretched municipal investigations | Treating a modern city like an unmonitored 1950s alley |
| **Mid-20th-century / noir** | Neighborhood witnesses, paper trails, corrupt local power brokers, newspaper gossip, union/precinct leverage | Instant cross-jurisdiction records, modern forensics | Importing 2020s forensic certainty into 1947 or 1982 |
| **Pre-modern / historical / secondary fantasy** | Community/kinship witness networks, reputation & honor, patronage/feudal justice, infection/injury recovery, travel delays | Centralized policing, rapid long-distance verification | Assuming isolated villages don't notice strangers or missing goods |
| **Closed system (ship, manor, station, boarding school)** | Confined proximity, rumor speed, resource scarcity, inescapable social friction | External legal intervention (until arrival/rescue) | Allowing characters to avoid each other effortlessly in a tiny space |
| **Cozy / comedic / stylized genre** | Social embarrassment, relational awkwardness, local gossip, comic complications | Graphic somatic trauma, bleak legal grinding | Letting grim procedural realism crush an intentionally light or mythic tone |

## The Consequence Selection Filter

After sweeping the nine domains, run every candidate consequence through four filters before promoting it into the plot:

1. **Tone & genre fit:** Does this fallout belong in the novel the user is writing, or does it drag a domestic drama into a courtroom procedural?
2. **Causal honesty:** Would a savvy reader immediately notice and resent its *absence* if skipped? (If yes, either show it or supply a plausible in-world reason it was neutralized.)
3. **Character pressure:** Does this consequence force an uncomfortable choice, expose a flaw, or deepen a relationship rather than just adding busywork?
4. **Budget discipline:** Choose **2–4 active consequences** (mixing immediate and delayed), fold 1–2 minor echoes into background texture, and explicitly mark any bypassed domains with their in-world blocker (e.g., *"Legal exposure muted: precinct captain owes `org-harbor-syndicate` a favor"*).

## Delayed-effect timing patterns

- **The Echo (1–2 chapters later):** Physical soreness, missed obligation, a witness asking an awkward question. Keeps continuity warm immediately.
- **The Slow Burn (4–10 chapters later):** An audit clears, an infection worsens, a whispered rumor finally reaches a spouse or superior, a rival capitalizes on the vulnerability.
- **The Reckoning (late act / climax):** A seemingly buried early compromise returns at the worst possible moment—turning earlier survival choices into the final moral test.

## Event record template checklist

Every `events/evt-<slug>.md` should capture concisely:
- **Core anchor:** `id`, `timeline_order`, `chapter`, `date`/`relative_time`, `location`, `participants`.
- **Causal chain:** `causes` (prior choices/`evt-*`) -> what actually happened -> `information_revealed` vs. `information_concealed`.
- **State mutations:** `injuries_inflicted`, `injuries_healed`, `character_status_changes`, `rule_invocations`.
- **Calibrated Consequence Ledger:**
  - *Active immediate effects* (next 24–72 hours)
  - *Active delayed effects* (future chapters + trigger condition)
  - *Muted / bypassed domains* (explicit in-world explanation)
