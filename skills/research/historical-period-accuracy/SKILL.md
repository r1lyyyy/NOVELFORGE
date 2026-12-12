---
name: historical-period-accuracy
description: >
  Conducts period-specific historical research and audits manuscripts for
  anachronisms across material culture, institutions, technology adoption curves,
  built environments, social norms, and speech/idiom ceilings (such as 1990s Chicago
  policing, 1920s medicine, or medieval logistics), while distinguishing historical
  consensus from active scholarly dispute. Use when verifying era authenticity,
  checking draft chapters for modern leaks, or calibrating daily life in a specific
  year and place. Not for general contemporary domain research (use
  domain-research-protocol), weaving dossiers into prose or resolving canon conflicts
  (use research-to-canon-integration), secondary-world history (use world-history-lore),
  or historical genre craft (use genre-historical-biographical).
---

# Historical & Period Accuracy

Audits and grounds stories set in specific real-world eras — whether 14th-century Flanders, 1920s Vienna, or 1994 Chicago — by checking material culture, institutional workflows, technology adoption lag, urban geography, mentalities, and lexical/idiom ceilings. Distinguishes firm historical consensus from active scholarly dispute and protects intentional artistic departures (`fictional_invention`).

## When to use

- Grounding a specific year, decade, and locality in accurate daily logistics, institutions, prices, transit, and material culture (`researcher` / `development`).
- Auditing draft scenes, dialogue, or outlines for subtle technological, institutional, architectural, or linguistic anachronisms (`audit` / `analysis`).
- Checking whether an invention, medical test, law, or slang phrase had actually reached the protagonist's specific social class and region by the story's exact date (`researcher` / `audit`).
- Separating settled historical consensus from ongoing scholarly debate so the author knows where historians themselves disagree (`researcher`).

**When not to use:** Hand off general contemporary or non-period specialist research to `$domain-research-protocol`, prose integration and canon-vs-fact arbitration to `$research-to-canon-integration`, fictional secondary-world histories to `$world-history-lore`, and overall historical fiction narrative craft to `$genre-historical-biographical`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STYLE-GUIDE.md`, `timelines/master-timeline.md`, `indexes/timeline.json`, existing `research/res-*.md` dossiers (especially any documented `fictional_invention` choices!), and target `manuscript/chapters/ch-*.md`.
- **Write / update:**
  - Create or update period dossiers in `research/res-<period-slug>.md` using the strict five-tier epistemic scale (`verified_fact`, `strongly_supported`, `reasonable_inference`, `uncertain`, `fictional_invention`).
  - Write period audit findings to `continuity/` (or report directly in `analysis`/`audit` mode) sorted by severity.
  - **NEVER silently alter `CANON.md`, `indexes/*.json`, or drafted chapters** when an anachronism conflicts with established canon — flag the tension for `$research-to-canon-integration` and user arbitration.

## Workflow

1. **Pin exact date, locality, and social class.** "The 1990s" or "the Middle Ages" is far too broad. Pin the exact year/month, city or rural region, and each character's income bracket, occupation, and institutional tier — a 1992 university lab, a municipal precinct, and a working-class kitchen lived in dramatically different technological realities.
2. **Check `CANON.md` and `research/` for deliberate exceptions.** Identify alternate-history divergence points, intentional stylistic anachronisms (e.g., modern voice in period satire), or previously approved `fictional_invention` entries before auditing so you never nag the author about intentional choices.
3. **Run the six-axis period audit.** Using `references/anachronism-audit-matrix.md`, inspect:
   1. **Technology & material culture** (applying the *Adoption-Lag Rule*, not just patent date).
   2. **Institutions, law, medicine & money** (exact procedures, purchasing power, wages, currency).
   3. **Built environment & geography** (what stood, what was demolished, street/country names in that exact year).
   4. **Speech, idiom & conceptual ceilings** (detecting post-period slang, therapy-speak, computing/corporate metaphors).
   5. **Social norms, privacy & everyday mentalities** (class deference, gendered spaces, religious/civic assumptions without anachronistic preaching).
   6. **Sensory & logistical baseline** (ambient sound, lighting quality, heating/smellscape, message latency, seasonal food).
4. **Separate consensus from scholarly dispute.** Where primary sources are sparse or historians actively debate an issue (e.g., medieval literacy rates, battlefield tactics, causes of an epidemic, prevalence of a social practice), state the consensus range and summarize competing historiographical views rather than presenting one school as settled gospel.
5. **Triage findings by narrative impact.** Classify every detected anachronism as `Plot-Breaking`, `Immersion-Breaking`, `Subtle / Specialist`, or `Tiffany-Problem Tension` (factually accurate detail that *feels* fake to modern readers, which may need brief contextual anchoring rather than removal).
6. **Persist period findings cleanly.** Store verified period anchors and `[VERIFY]` offline gaps in `research/res-<period-slug>.md`, then hand prose fixes or canon conflicts to `$research-to-canon-integration`.

## Craft principles and decision rules

- **Invention Date Is Not Adoption Date (The Adoption-Lag Rule):** Patents and prototypes tell you the *earliest possible ceiling*, almost never everyday reality. Check four distinct adoption strata before putting an object in a character's hand: (1) invention/patent, (2) military/elite/academic adoption, (3) affluent urban commercial adoption, (4) working-class or rural everyday presence (and remember *survival lag*: older gear like rotary phones, typewriters, or horse-drawn carts lingers decades after newer tech arrives).
- **Guard conceptual anachronisms, not just objects:** Characters rarely trip modern readers over a wrong button material alone; they break period immersion instantly when a 1924 dockworker or 1991 detective thinks in 2020s therapy, corporate, or computing metaphors ("processing trauma", "gaslighting", "bandwidth", "hardwired", "optics", "toxic dynamic").
- **Honor historical mentalities without caricature or apologetics:** People in earlier eras reasoned inside their own religious, medical, legal, and moral vocabularies — and those eras also contained dissenters, cynics, reformers, and marginalized voices. Avoid turning historical protagonists into either time-traveling 2026 commentators or flat cartoon villains.
- **Recognize the Tiffany Problem:** Sometimes a genuinely accurate historical name, word, or technology looks anachronistic to modern readers (e.g., medieval women named Tiffany, early 1900s electric taxis, 19th-century photographs of smiling people). Flag these explicitly so the author can either anchor them with one vivid contextual beat or swap them intentionally.
- **Calibrate period diction to `STYLE-GUIDE.md`:** True period authenticity does not require unreadable mock-archaic prose. Keep narration readable in the author's chosen register while enforcing hard *negative ceilings* (blocking concepts and idioms that did not exist yet).

## Gotchas

- **Patent-date fallacy** -> putting cell phones in every 1991 cop's pocket or penicillin in a 1936 clinic because the underlying discovery existed -> check mass-market, municipal-budget, and regional adoption curves, not invention year.
- **Decade compression ("the 90s" / "the Victorian era")** -> mixing 1991 details (pagers, payphones, early dial-up) with 1999 details (ubiquitous cell phones, web search, widespread DNA databases) -> lock checks to the exact story year and month in `indexes/timeline.json`.
- **Stealth therapy-speak and tech metaphors** -> spotting zero physical anachronisms while missing words like *feedback loop*, *compartmentalize*, *triggering*, *echo chamber*, or *default setting* in pre-computer/pre-popular-psychology eras -> run an explicit conceptual-metaphor pass using `references/anachronism-audit-matrix.md`.
- **Erasing lingering older technologies** -> assuming everyone upgraded instantly the moment a new device shipped -> model mixed-era clutter (a 1994 precinct still using carbon-copy forms alongside one noisy desktop terminal).
- **Pedantic harassment over deliberate license** -> flagging every intentional alternate-history or stylized choice as an error -> read `fictional_invention` records in `research/` and `CANON.md` before issuing audit flags.
- **Fabricating obscure period dates offline** -> guessing the exact opening year of a bridge, hospital wing, or statute without verification -> mark `[VERIFY]` (`uncertain`) and name the exact archival map, city directory, or statute index to check.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/timeline-check.py <novel-dir>` — confirm chapter dates, elapsed travel times, and seasonal alignment match the historical period being audited.
  - `python3 scripts/validate-project.py <novel-dir> --strict` — verify `research/res-*.md` updates preserve project validity.
- **Manual fallback checklist:**
  - Exact year, locality, and character socioeconomic tier were pinned before checking facts.
  - All six anachronism axes (tech/adoption lag, institutions/money, built environment, speech/conceptual ceilings, mentalities, daily logistics) were checked.
  - Settled historical consensus is explicitly distinguished from scholarly debate and `[VERIFY]` offline gaps.
  - Existing `fictional_invention` choices in `CANON.md` and `research/` were respected, and any newly found canon-vs-history clashes were escalated rather than silently overwritten.

## Resources

- Read `references/anachronism-audit-matrix.md` when running a six-axis period sweep, checking technology adoption-lag curves, hunting stealth modern conceptual/speech leaks, or triaging anachronism severity.

## Related skills

- `$domain-research-protocol`: governs primary-source hierarchy, cross-checking, and the five-tier epistemic standard across all specialist fields.
- `$research-to-canon-integration`: translates period findings into effortless scene texture and arbitrates history-vs-canon conflicts.
- `$dialect-multilingual-speech`: shapes authentic period speech rhythms and regional cadence without unreadable caricature.
- `$genre-historical-biographical`: aligns period immersion with historical and biographical fiction reader expectations.
- `$world-history-lore`: designs fictional timelines and collective memories for secondary worlds.
- `$timeline-chronology`: verifies exact dates, character ages, and elapsed time across manuscript chapters.
