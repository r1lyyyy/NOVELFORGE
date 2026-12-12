# Source Tiers, Domain Playbooks & Fiction-Myth Audits

## Contents

- [Five-tier epistemic decision tree](#five-tier-epistemic-decision-tree)
- [Source authority evaluation rubric](#source-authority-evaluation-rubric)
- [Domain research playbooks (20 domains)](#domain-research-playbooks-20-domains)
- [Offline degradation and verification checklist](#offline-degradation-and-verification-checklist)

## Five-tier epistemic decision tree

Use this decision order for every claim entered into `research/res-*.md`:

1. **Did the author deliberately invent or alter this detail for the story?**
   - Yes -> **`fictional_invention`**. Record both the real baseline (if known) and the deliberate story departure so continuity audits protect it.
2. **Did you directly inspect an authoritative primary record, statutory text, official manual, archival document, or peer-reviewed institutional publication confirming this exact claim (with jurisdiction and date match)?**
   - Yes -> **`verified_fact`**. Cite author/institution, title, date, and URL or archival location.
3. **Is the claim supported by multiple credible specialist secondary sources or overwhelming scholarly/clinical consensus, with minor contextual variation noted?**
   - Yes -> **`strongly_supported`**. Cite the credible secondary source(s) and note relevant caveats.
4. **Is exact documentation unavailable, but the claim follows logically from verified neighboring facts (e.g., inferring local winter transit delay from verified road grade and contemporary weather logs)?**
   - Yes -> **`reasonable_inference`**. Prefix `[INFERENCE]` and state the verified premises it rests on.
5. **Are sources conflicting, is the claim drawn solely from unverified model memory, or are lookup tools offline?**
   - Yes -> **`uncertain`**. Prefix `[VERIFY]` and name the exact source type needed to verify it before final publication.

## Source authority evaluation rubric

| Priority | Source class | Examples | Appropriate use |
|---------:|--------------|----------|-----------------|
| 1 | **Primary & official records** | Enacted statutes, court transcripts, police department General Orders, military Field Manuals, CDC/WHO/clinical guidelines, census tables, contemporary Sanborn/OS maps, diaries/letters, archival newspapers | Gold standard for `verified_fact`, exact terminology, timelines, procedures |
| 2 | **Academic & institutional** | Peer-reviewed journals, university press monographs, Smithsonian/British Museum/national archive essays, professional association standards (AMA, ABA, IEEE) | Strong basis for `verified_fact` (when citing primary evidence) or `strongly_supported`, historiographical nuance |
| 3 | **Specialist practitioner** | Memoirs, trade manuals, interviews with verified detectives, ER nurses, master mariners, structural engineers, trial litigators | High-value lived texture, informal workarounds, sensory reality; cross-check statutory or clinical dates against Priority 1 |
| 4 | **General secondary / tertiary** | Major encyclopedias, reputable long-form journalism, museum blogs | Rapid orientation and lead discovery only; cross-check any load-bearing plot hinge against Priority 1–2 |
| X | **Unreliable / do not cite as fact** | Unsourced blogs, fan wikis, TV/film tropes, AI summaries without primary citations, pop-history clickbait | Never promote beyond `uncertain`; actively screen out myth contamination |

## Domain research playbooks (20 domains)

### 1. Law, criminal justice & police procedure
- **Primary targets:** Jurisdiction-specific penal/procedural codes, appellate decisions, municipal police department General Orders / SOPs, prosecutor charging manuals, forensic laboratory quality manuals, court dockets.
- **Common fiction myths to check:** Missing-persons "24-hour waiting period" (false in US/UK/most jurisdictions); Miranda required immediately upon arrest even without custodial interrogation (false); instant ballistic/DNA/toxicology returns (real labs run days to months); detectives working solo outside supervisory sign-off and paperwork.

### 2. Medicine, clinical science & psychology
- **Primary targets:** Peer-reviewed clinical guidelines (NEJM, Lancet, CDC, NICE, WHO), contemporary editions of medical textbooks (crucial for period settings!), forensic pathology references, DSM/ICD diagnostic criteria (matched to era), hospital triage protocols.
- **Common fiction myths to check:** Shocking asystole/flatline rhythms (defibrillators treat ventricular fibrillation/pulseless VT, not flatline); instant unconsciousness from chloroform or a clean knock on the head with zero concussion/brain hemorrhage; CPR reliably reviving patients within 30 seconds; tidy cathartic "one-session" trauma cures.

### 3. Science, technology & transportation
- **Primary targets:** Technical standards (IEEE, ISO, FAA/NTSB, IMO, FRA), patent dates paired with commercial adoption statistics, accident investigation reports, contemporary railway/shipping timetables, engineering handbooks.
- **Common fiction myths to check:** Instant satellite re-tasking and photographic "enhance"; batteries/radios working cleanly underground or inside reinforced basements without repeaters; ignoring fuel, maintenance downtime, weather minimums, or freight schedules in aviation/maritime/rail transit.

### 4. History, social history & material culture
- **Primary targets:** National and municipal archives, parish/census registers, probate inventories, contemporary trade catalogs (e.g., Sears, army surplus, guild price lists), household manuals, cookbooks, newspaper classifieds.
- **Common fiction myths to check:** Uniform medieval filth or universal early death (confusing high infant mortality with adult lifespan); Victorian prudes devoid of urban vice; compressing decades of industrial or social transition into a single year.

### 5. Geography & architecture
- **Primary targets:** Topographic surveys (USGS, Ordnance Survey), historic fire-insurance maps (Sanborn, Goad), municipal zoning/building codes, historic weather station records, architectural restoration plans.
- **Common fiction myths to check:** Buildings existing before construction or standing after demolition; impossible sightlines across neighborhoods; ignoring heating, plumbing, load-bearing walls, fire codes, acoustic transmission, or local soil/drainage.

### 6. Politics, economics & military affairs
- **Primary targets:** Legislative records, budget appropriations, central bank/inflation indices, diplomatic cables/treaties, official military doctrine manuals, regimental war diaries, logistics/supply tables (tooth-to-tail ratios).
- **Common fiction myths to check:** Converting historic currency mechanically without checking purchasing power and wages; armies marching indefinitely without forage/supply trains; generals commanding real-time maneuvers across smoky or jammed battlefields.

### 7. Culture, religion, languages & occupations
- **Primary targets:** Liturgical texts and denominational canon law, ethnographic monographs, historical dictionaries (`OED`, regional dialect atlases), guild charters, union contracts, occupational safety/licensing rules, contemporary trade journals.
- **Common fiction myths to check:** Treating major religions as uniform monoliths across regions/centuries; misusing clerical titles, sacraments, or calendars; portraying skilled trades (printers, dockworkers, nurses, machinists, paralegals) without realistic shift rhythms, jargon boundaries, physical toll, or hierarchy.

## Offline degradation and verification checklist

When live web or archive lookup is unavailable, include this structured block inside `research/res-<slug>.md` under `Uncertain / needs verification`:

- `[VERIFY] <Exact claim needing confirmation>`
  - **Plot impact:** `load-bearing clue` | `scene texture` | `background context`
  - **Jurisdiction & date:** `<Country/City, Year>`
  - **Primary source to check:** `<Specific statute, manual, archive, textbook edition, or map series>`
  - **Fallback if unverified before publication:** `<Safe phrasing that avoids falsifiable specificity, or deliberate fictional_invention decision>`

Never fill an offline gap with an invented citation, approximate statutory section number, or guessed URL.
