# Skill Conflict & Ownership Resolution

## Contents

- [Authority tie-breaking rules](#authority-tie-breaking-rules)
- [Skill ownership matrix on shared requests](#skill-ownership-matrix-on-shared-requests)
- [Genre vs user subversion](#genre-vs-user-subversion)
- [Research vs fictional canon](#research-vs-fictional-canon)
- [Editing vs author voice](#editing-vs-author-voice)

## Authority tie-breaking rules

When guidance from multiple loaded skills pulls in different directions, resolve in this strict priority order:

1. **Explicit user creative intent & constraints** (`CREATIVE-BRIEF.md` + current instruction).
2. **Established canon & continuity integrity** (`CANON.md`, `indexes/`, `canon-management`).
3. **Authorial voice & style guide** (`STYLE-GUIDE.md`, `narrative-voice-style`).
4. **Psychological & human plausibility** (`human-emotional-realism`, `character-psychology`).
5. **Genre conventions & structural frameworks** (`skills/genre/*`, `narrative-frameworks`).

## Skill ownership matrix on shared requests

When two or more skills could claim a request, the **Lead Owner** drives execution and the **Supporting Skill** contributes strictly its narrower domain:

| Overlapping request | Lead Owner | Supporting Skill's exact boundary |
|---------------------|------------|-----------------------------------|
| "Kill off a character" vs "write them out" | `character-death-legacy` (only if dead/presumed dead) | `character-disappearance-return` owns absences, captures, retirements, departures, returns |
| "Character reveals a secret" | `character-secrets-knowledge` (psychology & scene mechanics) | `knowledge-state-tracking` owns the epistemic ledger (`indexes/knowledge.json`) and omniscience audit |
| "Two characters have a bitter argument" | `dialogue-subtext-conflict` (argument architecture & subtext) | `natural-dialogue-craft` owns cadence/beats; `relationship-evolution` records the relational fallout |
| "Rewrite this so it sounds less like AI" | `anti-slop-craft` (craft diagnosis & voice grounding) | `anti-ai-pattern-revision` owns structural/syntactic de-patterning and script audit; `line-and-prose-edit` preserves author voice |
| "Make all characters sound distinct" | `voice-differentiation` (cross-cast contrast audit) | `character-voice-mannerisms` owns individual character speech profiles; `natural-dialogue-craft` owns spoken rhythm |
| "Restructure the third act" | `developmental-structural-edit` (macro diagnosis & rebuild) | `pacing-and-tension` owns tension curve; `climaxes-and-resolutions` owns endgame payoff; `change-impact-analysis` traces ripples |
| "Plan a three-act outline" vs "write a fragmented nonlinear novel" | `narrative-frameworks` (conventional/named models) | `nonlinear-experimental-structure` owns non-chronological, frame, nested, and experimental forms |
| "Check if this chapter contradicts earlier chapters" | `continuity-auditing` (overall contradiction check) | `timeline-chronology` owns dates/travel/order; `knowledge-state-tracking` owns secret leaks |
| "Research 1990s policing for my crime novel" | `domain-research-protocol` + `historical-period-accuracy` | `genre-crime-noir` / `genre-mystery-detective` own genre pacing; `research-to-canon-integration` protects canon |
| "Build a magic system and a city around it" | `fictional-systems-rules` (magic rules/costs) + `world-geography-places` (city) | `world-politics-economy` & `world-society-culture` model societal consequences; `world-consistency-integration` prevents infodumps |
| "Draft Chapter 4" | `workflow-write-chapter` (pipeline orchestration) | `prose-craft-composition` owns prose; `anti-slop-craft` audits style; `continuity-auditing` verifies sync |
| "Edit this one scene" vs "edit the whole manuscript" | `targeted-scene-chapter-revision` (localized edit) | `manuscript-audit-diagnostics` + `revision-planning` own full-manuscript passes |
| "Genre blending" (e.g., noir sci-fi romance) | `genre-identity-blending` (contract arbitration) | Load at most 2–3 matching `genre-*` skills; designate one **primary** reader contract so tones don't cancel out |

## Genre vs user subversion

Every `skills/genre/*` skill documents reader expectations so the author can make informed choices. If the user deliberately breaks a genre rule (e.g., a mystery with an ambiguous culprit, a romance without an HEA, a fantasy with no chosen-one quest), **honor the user's subversion** and focus on making the subversion land intentionally rather than feeling accidental.

## Research vs fictional canon

If `domain-research-protocol` discovers that real-world history/science contradicts an existing chapter or `CANON.md`, do NOT silently edit canon. Flag the divergence explicitly:
- Option A: Update canon via `canon-management` + `change-impact-analysis`.
- Option B: Keep the fictional detail and tag it `fictional_invention` in `research/` so future audits stop flagging it.

## Editing vs author voice

During `line-and-prose-edit`, `anti-slop-craft`, and `copyedit-and-proofread`, distinguish three categories in editorial notes:
1. **Objective errors** (continuity breaks, typos, accidental POV slips) — fix directly in `execution`/`editor` mode.
2. **Craft weaknesses** (flat dialogue, AI clichés, saggy pacing, unearned beats) — revise while matching `STYLE-GUIDE.md`.
3. **Subjective stylistic preferences** (sentence length taste, spare vs lush register) — never override the author's intentional style.
