# Anachronism Audit Matrix & Period Calibration Guide

## Contents

- [Six-axis anachronism audit checklist](#six-axis-anachronism-audit-checklist)
- [Technology adoption-lag vs survival-lag rubric](#technology-adoption-lag-vs-survival-lag-rubric)
- [Stealth conceptual and idiom leak watchlists](#stealth-conceptual-and-idiom-leak-watchlists)
- [Anachronism severity triage](#anachronism-severity-triage)
- [Consensus vs scholarly dispute reporting pattern](#consensus-vs-scholarly-dispute-reporting-pattern)

## Six-axis anachronism audit checklist

Inspect every historical scene, outline, or dossier across all six dimensions anchored to the exact **year, month, locality, and character class**:

### 1. Technology & material culture
- **Fasteners, textiles & surfaces:** Zippers, Velcro, nylon/polyester blends, stainless steel, plastics, plywood, aluminum foil, fluorescent tubes — verify commercial availability for that class and decade.
- **Communications & recording:** Mail delivery cycles, telegram tariffs, party-line telephones, pagers, fax machines, cellular coverage dead zones, film speed/flash bulbs, tape/digital storage.
- **Everyday packaging & consumables:** Glass vs tin vs cardboard vs plastic, refrigeration/icebox limits, seasonal produce availability, match/lighter types, tobacco/coffee/tea customs.

### 2. Institutions, law, medicine & money
- **Currency & purchasing power:** Check both denomination names (shillings, francs, pre-decimal coins, silver certificates) and real wage ratios (what one week's clerk pay actually buys in rent, meals, or train fare).
- **Legal & policing workflow:** Search standards, warrant authority, fingerprinting/serology/DNA maturity, booking logs, jurisdiction splits, right to counsel, bail norms.
- **Medical standard of care:** Antisepsis/antibiotics/anesthesia maturity, diagnostic imaging, triage equipment, common mortality causes, asylum/clinic customs, pharmaceutical trade names in that year.

### 3. Built environment & political geography
- **Place names & borders:** Country names, colonial borders, renamed streets, municipal annexations, and currency unions change sharply by decade (check `former_names` for real cities too).
- **Skyline & infrastructure:** Bridges, subway lines, highways, electrified streets, indoor plumbing, central heating, and specific landmark construction/demolition dates.

### 4. Speech, idiom & conceptual ceilings
- **Lexical ceiling:** Words coined or shifted in meaning *after* the target year (e.g., *teenager* popularized 1940s, *robot* 1920, *radar* 1940, *DNA* in everyday public use post-1953/1980s forensics).
- **Conceptual metaphor ceiling:** Even when individual words existed earlier, certain metaphors originate from later technologies or disciplines (see watchlists below).

### 5. Social norms, privacy & mentalities
- **Access & boundaries:** Who could legally sign a lease, open a bank account, enter a club/university, vote, testify, or travel unescorted in that locality and year.
- **Domestic & public rhythm:** Working hours, Sabbath/holiday closures, mail/milk/coal deliveries, boarding houses, servants, street lighting after dark, class markers in hats, gloves, and address titles.

### 6. Sensory & logistical baseline
- **Soundscape & smellscape:** Coal smoke, wood fires, horse manure, leaded gasoline exhaust, unmuffled engines, mechanical typewriters, steam whistles, church bells, radio static.
- **Latency & travel friction:** Real road conditions, mud/snow closures, timetable frequency, border customs delays, how long news of a death or bank run actually takes to arrive.

## Technology adoption-lag vs survival-lag rubric

Never verify an object by its invention or patent date alone. Plot it across five lifecycle stages for the target setting:

| Lifecycle stage | Operational question | Narrative implication |
|-----------------|----------------------|-----------------------|
| **1. Invention / prototype** | When was it patented or demonstrated in a lab? | Virtually invisible to ordinary characters unless the POV is an inventor or elite insider |
| **2. Institutional / wealthy early adoption** | When did militaries, major hospitals, big corporations, or elites buy it? | Signals high status, state funding, or cutting-edge specialization |
| **3. Urban commercial rollout** | When did mid-tier businesses, city agencies, and middle-class homes adopt it? | Normal in major cities; still scarce in underfunded departments or rural counties |
| **4. Mass everyday ubiquity** | When did working-class households treat it as unremarkable? | Safe background furniture without special explanation |
| **5. Survival lag (obsolescence tail)** | What *older* technology was still sitting on desks, shelves, and streets? | Mixing older gear alongside new tech creates instant lived authenticity (e.g., 1994 detectives using pagers, payphones, carbon forms, and one shared precinct PC) |

## Stealth conceptual and idiom leak watchlists

Scan dialogue and close-POV narration for metaphors that silently betray a 21st-century authorial mind:

| Conceptual source | High-risk modern leaks to flag in earlier eras | Period-safer mental frames |
|-------------------|------------------------------------------------|----------------------------|
| **Popular psychology & therapy** | *gaslighting*, *trauma-bonded*, *triggered*, *emotional labor*, *boundaries*, *closure*, *projection*, *codependent*, *narcissist* (casual), *safe space*, *unpacking* | Guilt, nerves, hauntedness, cruelty, pride, duty, grief, holding a grudge, being played for a fool, losing one's nerve |
| **Computing & internet** | *hardwired*, *bandwidth*, *download/upload*, *glitch*, *algorithm*, *echo chamber*, *viral*, *default setting*, *reboot*, *ping*, *firewall*, *offline* | Habit, bone-deep, capacity, snag, rumor spreading like brushfire, starting fresh, shutting someone out |
| **Modern corporate / PR** | *optics*, *leverage* (as verb for personal pressure), *unpack*, *pivot*, *narrative* (casual PR sense), *toxic*, *incentivize*, *stakeholder*, *on brand* | Appearances, scandal, pressure, turn, story/rumor, rotten, bribe/interest, partner |
| **Industrial / aviation / electrical** | *on the same wavelength*, *radar*, *autopilot*, *short-circuit*, *burnout*, *high-octane*, *streamlined*, *greenlight*, *blow off steam* (pre-steam era!) | Match the era's actual machinery: clocks, looms, mills, sailing rigging, ledgers, agriculture, weather, Scripture |

*Note:* Distinguish **character speech / close-POV thought** (must respect period conceptual ceilings) from **deliberately modern retrospective or omniscient narration** (check `STYLE-GUIDE.md` before flagging narrator-level diction).

## Anachronism severity triage

Rank every audit flag so the author fixes structural breaks first without drowning in trivial pedantry:

1. **Plot-Breaking:** A mystery clue, alibi, legal outcome, medical survival, or physical travel chain depends on something impossible in that year/place. Must resolve (fix facts or mark explicit `fictional_invention`).
2. **Immersion-Breaking:** Conspicuous object, institution, skyline error, or glaring modern slang/therapy-speak that jolts informed readers out of the era. Strong recommendation to revise.
3. **Subtle / Specialist:** Minor terminology, uniform detail, or price nuance noticeable mainly to historians or field veterans. Log cleanly for polish pass.
4. **Tiffany-Problem Tension:** Historically *accurate* fact that feels anachronistic to modern readers. Do not falsely call it an error; advise whether to keep with one grounding cue or swap for smoother verisimilitude.
5. **Approved License (`fictional_invention`):** Previously authorized departure in `CANON.md` or `research/`. Acknowledge and skip without nagging.

## Consensus vs scholarly dispute reporting pattern

When historians disagree (e.g., medieval armor mobility, exact casualty figures, enforcement rates of a historic statute, or motives behind a political crisis), never fabricate false certainty. Record:

- **Shared consensus (`verified_fact` / `strongly_supported`):** What primary evidence reliably establishes.
- **Active dispute (`uncertain` / scholarly debate):** The 2–3 main competing interpretations and *why* the sources leave room for debate.
- **Author's working choice:** Which interpretation this novel adopts (or whether it leaves the tension deliberately ambiguous in characters' competing viewpoints).
