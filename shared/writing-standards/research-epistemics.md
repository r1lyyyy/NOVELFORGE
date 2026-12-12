# Research Epistemics & Source Verification Standard

## Five-tier epistemic classification

Every factual claim stored in `research/res-*.md` must declare its tier:

| Tier | Code | Definition | Usage rule |
|-----:|------|------------|------------|
| 1 | `verified_fact` | Confirmed against authoritative primary source (government/archival record, peer-reviewed scholarship, technical manual, reputable institutional reference) with citation & date | Safe to cite as historical/technical baseline |
| 2 | `strongly_supported` | Supported by credible specialist secondary sources or strong consensus | Safe baseline; note minor scholarly variance if relevant |
| 3 | `reasonable_inference` | Logical extrapolation from verified context when exact record is unavailable | Mark `[INFERENCE]`; do not present as documented historical certainty |
| 4 | `uncertain` | Unverified memory, conflicting sources, or unavailable lookup (e.g., offline environment) | Mark `[VERIFY]` prominently; never fabricate citations |
| 5 | `fictional_invention` | Deliberate creative departure or invented detail chosen for the story | Note where it diverges from reality so later continuity audits respect the choice |

## Source priority order

1. Primary historical documents, statutes, official manuals, archival transcripts, census/map data.
2. Peer-reviewed academic research, university press books, museum/institutional publications.
3. Specialist practitioner guides (e.g., retired detectives, surgeons, naval historians).
4. Reputable encyclopedic/journalistic summaries (always cross-check critical plot-bearing details).

## Canon vs reality rule

Research informs the author; it never silently edits established fictional canon. If a newly researched fact contradicts an existing chapter or `CANON.md`, log the tension in `research/` and let the user decide whether to revise canon or mark the story detail as an intentional `fictional_invention`.
