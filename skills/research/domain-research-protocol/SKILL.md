---
name: domain-research-protocol
description: >
  Conducts source-verified real-world research across law, policing, criminal justice,
  medicine, psychology, science, technology, military affairs, economics, politics,
  architecture, geography, transportation, occupations, languages, religion, culture,
  material culture, and history. Enforces the five-tier epistemic scale, prioritizes
  authoritative primary sources, cross-checks plot-bearing facts, persists reusable
  dossiers in research/res-*.md, and degrades honestly offline with [VERIFY] markers.
  Not for historical anachronism sweeps (use historical-period-accuracy), weaving
  research into prose or resolving canon conflicts (use research-to-canon-integration),
  or secondary-world invention (use world-politics-economy or fictional-systems-rules).
---

# Domain Research Protocol

Executes disciplined, source-verified factual research for novelists across twenty real-world specialist domains — from criminal procedure and emergency medicine to architecture, maritime transport, and religious law — persisting reusable dossiers in `research/res-*.md`. Every claim carries a strict epistemic tier so authors know exactly what is verified, what is inferred, and what still requires primary confirmation.

## When to use

- Answering concrete factual or procedural questions across history, geography, architecture, culture, religion, politics, economics, science, medicine, psychology, law, criminal justice, police procedure, military affairs, technology, transportation, occupations, material culture, languages, or social history (`analysis` / `researcher`).
- Verifying whether a plot-critical clue, alibi, medical timeline, statutory procedure, forensic capability, or occupational workflow works in reality (`audit` / `researcher`).
- Creating or updating a reusable project dossier in `research/res-<slug>.md` before drafting or revising scenes (`creation` / `development`).
- Operating offline or without web lookup while honestly demarcating uncertain details with `[VERIFY]` instead of hallucinating citations (`researcher`).

**When not to use:** Hand off era-specific anachronism auditing, adoption-lag checks, and idiom ceilings to `$historical-period-accuracy`; prose integration and canon-vs-fact arbitration to `$research-to-canon-integration`; and purely fictional secondary-world institutions or magic/tech systems to `$world-politics-economy` and `$fictional-systems-rules`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, and any existing `research/res-*.md` dossiers (to reuse verified answers and catch cross-dossier contradictions). Check `timelines/master-timeline.md` or `indexes/timeline.json` when jurisdiction and date materially alter procedures.
- **Write / update:**
  - Create or update `research/res-<slug>.md` (immutable `res-*` ID, `topic`, `period_or_domain`, `last_verified`, focused research questions, findings grouped by all five epistemic tiers, full source metadata, and integration/tension notes).
  - **NEVER silently edit `CANON.md`, `indexes/*.json`, or `manuscript/chapters/*.md`.** If verified research contradicts established story canon, log the discrepancy under `Integration notes for the manuscript` in `research/res-*.md` and hand arbitration to `$research-to-canon-integration`.

## Workflow

1. **Scope sharp, plot-bearing questions.** Translate broad requests ("research police investigations") into 3–7 concrete operational questions anchored in exact **jurisdiction, year/era, institution, and character role** (e.g., *Who had authority to sign a search warrant in Cook County, Illinois in 1994, how long did a lab DNA match take, and what forms documented chain of custody?*).
2. **Check existing dossiers first.** Read relevant `research/res-*.md` files so you build on already-verified facts rather than duplicating effort or silently introducing conflicting numbers.
3. **Prioritize authoritative primary sources.** Consult `references/source-tiers-and-domains.md` for domain-specific primary source targets and TV/fiction myths. Follow strict source precedence:
   1. Primary records (statutes, official field manuals, clinical protocols, archival maps, census tables, contemporary court/agency records).
   2. Peer-reviewed scholarship, university presses, museum and national institutional references.
   3. Specialist practitioner guides written by verifiable field veterans (surgeons, trial lawyers, homicide detectives, military historians).
   4. Reputable encyclopedic or journalistic syntheses (never sole support for a load-bearing mystery clue or technical hinge).
4. **Cross-check load-bearing claims.** Any fact that determines guilt, survivability, timing, legality, or physical feasibility must be verified across at least two independent credible sources. Record exact source author/institution, title, publication/access date, and URL or archival reference when online.
5. **Classify every claim on the five-tier epistemic scale:**
   - `verified_fact` — Confirmed against an authoritative primary or peer-reviewed institutional source with citation and date.
   - `strongly_supported` — Solid specialist secondary consensus; note minor methodological or regional variance.
   - `reasonable_inference` — Logical extrapolation from verified context when direct documentation is unavailable; prefix `[INFERENCE]`.
   - `uncertain` — Conflicting authorities, unverified model memory, or unavailable live lookup; prefix `[VERIFY]` prominently and state *what exact primary source* to check.
   - `fictional_invention` — Deliberate creative divergence chosen for the novel so future audits do not flag it as an error.
6. **Degrade gracefully offline (zero fabrication rule).** If web search or primary documents are unavailable in the current environment, state that explicitly at the top of the dossier. Never invent URLs, DOIs, statute numbers, case citations, book page numbers, or exact dates from memory — classify unverified specifics as `uncertain` (`[VERIFY]`).
7. **Flag TV myths and canon tensions.** Call out common fictional misconceptions in the domain (e.g., defibrillating flatlines, instant toxicology panels, "wait 24 hours to report a missing person") and list any clash with `CANON.md` or existing chapters without altering canon.
8. **Persist the dossier.** Write `research/res-<slug>.md` with a clean summary of verified anchors, `[VERIFY]` follow-ups, and scene-ready observations for `$research-to-canon-integration`.

## Craft principles and decision rules

- **Specificity beats encyclopedia essays:** A novelist rarely needs a 2,000-word textbook overview of cardiology or contract law. Deliver the exact procedural chain, vocabulary, wait times, paperwork bottlenecks, sensory markers, and failure modes a real practitioner encounters in the scene at hand.
- **Separate jurisdiction and date on every procedural claim:** Law, policing, medical standards of care, building codes, and military doctrine vary sharply across countries, states/municipalities, and decades. Never answer a legal or medical question as if US federal 2020s norms apply universally.
- **Debunk high-frequency fiction myths proactively:** Explicitly highlight where pop-culture defaults diverge from reality so the author chooses deliberately rather than inheriting accidental clichés (see domain trap tables in `references/source-tiers-and-domains.md`).
- **Maintain responsible safety framing:** When a story touches hazardous real-world domains (explosives, poisons, weapons manufacture, self-harm methods, cyber intrusion), provide accurate narrative, forensic, symptomatic, and investigative detail (what doctors see, what investigators trace, realistic timelines and risks) without supplying actionable real-world harm instructions.
- **Research serves the story, never enslaves it:** Record accurate reality clearly while respecting the author's right to choose deliberate artistic departure (`fictional_invention`).

## Gotchas

- **Hallucinated precision when offline** -> filling in plausible-sounding statute numbers (`720 ILCS 5/9-1(a)`), archival call numbers, or academic citations from fuzzy memory -> mark every unverified specific `uncertain` + `[VERIFY]` and list the exact document to check when live tools are available.
- **Pop-culture procedural contamination** -> repeating TV myths ("mirandizing immediately at arrest before any questioning", "instant phone trace", "forensic swab results before sunset", "chloroform knocking someone out in two seconds") -> cross-check against official procedural manuals and clinical references.
- **Over-promoting memory to `verified_fact`** -> tagging general model knowledge as `verified_fact` without consulting a primary source -> reserve `verified_fact` strictly for claims confirmed against an inspected authoritative source; use `strongly_supported` or `uncertain` otherwise.
- **Jurisdiction flattening** -> answering UK, Canadian, French, or 1970s municipal questions with modern American federal procedure -> lock country, locality, and year before gathering sources.
- **Silently editing canon to match research** -> discovering a chapter's medical timeline or street layout is inaccurate and quietly rewriting `CANON.md` or `manuscript/chapters/` -> log the mismatch in `research/res-*.md` and let `$research-to-canon-integration` put the choice to the user.
- **Unbounded research rabbit holes** -> writing ten pages of tangential trivia while failing to answer the one procedural hinge the chapter actually turns on -> lead every dossier with numbered plot-bearing research questions and answer them first.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/validate-project.py <novel-dir> --strict` — verify project directory health and valid `res-*` naming.
  - `python3 scripts/reference-check.py <novel-dir>` — verify any `ch-*`, `loc-*`, or `evt-*` cross-references inside `research/res-*.md` resolve cleanly.
- **Manual fallback checklist:**
  - Every factual claim in `research/res-*.md` is placed under one of the five exact epistemic tiers (`verified_fact`, `strongly_supported`, `reasonable_inference`, `uncertain`, `fictional_invention`).
  - Every `verified_fact` carries an inspected authoritative source (author/institution, title, date/URL) — zero fabricated citations.
  - Every offline or unverified detail carries `[VERIFY]` and a concrete verification target.
  - Jurisdiction and time period are explicit on every procedural, legal, medical, or institutional finding.
  - Zero unauthorized edits were made to `CANON.md`, `indexes/*.json`, or `manuscript/chapters/`.

## Resources

- Read `references/source-tiers-and-domains.md` when assigning borderline epistemic tiers, evaluating primary vs secondary source reliability, selecting domain-specific primary sources across the 20 research domains, checking common fiction/TV myths, or building an offline `[VERIFY]` checklist.

## Related skills

- `$historical-period-accuracy`: specializes in era-specific material culture, adoption curves, idiom ceilings, scholarly disputes, and anachronism auditing.
- `$research-to-canon-integration`: weaves verified dossier findings into lived scene texture and arbitrates research-vs-canon conflicts.
- `$world-politics-economy`: designs fictional governments, courts, and economies (can ground them using dossiers built here).
- `$genre-mystery-detective`, `$genre-crime-noir`, `$genre-legal-medical-thriller`, `$genre-espionage`, `$genre-historical-biographical`: shape how researched procedures serve genre tension and reader contracts.
- `$canon-management`: governs explicit canon updates when the user chooses to revise established story facts to match research.
