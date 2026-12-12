---
name: research-to-canon-integration
description: >
  Translates verified research dossiers from research/res-*.md into lived scene
  texture, character competence, and procedural friction without exposition dumps,
  while strictly enforcing the rule that research never silently overwrites
  fictional canon. Flags every canon-vs-fact discrepancy with explicit user options
  (align canon, log intentional fictional_invention, or reframe mechanism). Use when
  turning research notes into prose or reconciling factual findings against existing
  chapters. Not for conducting primary research (use domain-research-protocol),
  period anachronism sweeps (use historical-period-accuracy), secondary-world lore
  integration (use world-consistency-integration), or executing canon retcons (use
  canon-management and change-impact-analysis).
---

# Research-to-Canon Integration

Bridges factual dossiers (`research/res-*.md`) and live storytelling so accurate real-world knowledge reads like lived human competence rather than a bibliography dump — and enforces NOVELFORGE's non-negotiable boundary that real-world research informs the author and **never silently overwrites established fictional canon**.

## When to use

- Translating a completed `research/res-*.md` dossier into concrete scene beats, sensory details, occupational habits, and dialogue shorthand before or during drafting (`development` / `execution`).
- Pruning "look what I researched" exposition dumps out of draft chapters while retaining genuine authenticity (`modification` / `execution`).
- Reconciling a newly researched fact against an existing chapter, `CANON.md`, or `indexes/*.json` when reality and story canon disagree (`analysis` / `modification`).
- Auditing whether any `uncertain` (`[VERIFY]`) dossier claim is accidentally carrying a load-bearing plot clue in the manuscript (`audit`).

**When not to use:** Hand off primary-source verification and dossier creation to `$domain-research-protocol`, historical anachronism detection to `$historical-period-accuracy`, purely fictional worldbuilding integration to `$world-consistency-integration`, and approved canon retcons or dependency tracing to `$canon-management` and `$change-impact-analysis`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, `STORY-BIBLE.md`, the relevant `research/res-*.md` dossier(s), target `manuscript/chapters/ch-*.md`, and affected `indexes/*.json` entries (`timeline.json`, `locations.json`, `events.json`, `characters.json`).
- **Write / update:**
  - Update `research/res-*.md` (`Integration notes for the manuscript` and `Deliberate fictional departures (fictional_invention)` once the user decides).
  - Edit `manuscript/chapters/ch-*.md` ONLY in `execution` / `editor` / `ghostwriter` mode, and NEVER to silently overwrite established canon.
  - Only after explicit user authorization (`decisions/dec-NNN.md`), hand off canon revisions to `$canon-management` and `$change-impact-analysis` to update `CANON.md`, `indexes/*.json`, `revisions/chg-NNN.md`, and `revisions/change-log.md`.

## Workflow

1. **Inspect epistemic tiers before touching prose.** Read `research/res-*.md` and separate `verified_fact` / `strongly_supported` anchors from `[INFERENCE]` and `[VERIFY]` items. Never allow an unverified `[VERIFY]` claim to become a silent load-bearing clue, medical outcome, or legal hinge — warn the user immediately so they can verify or redesign around it.
2. **Check research against existing project canon.** Compare the dossier's findings against `CANON.md`, `indexes/*.json`, and already-written chapters (`manuscript/chapters/ch-*.md`).
3. **Halt and arbitrate every canon-vs-fact discrepancy.** Whenever real-world research contradicts established canon, **STOP** — never silently "correct" the story. Present the user with a concise three-option decision brief:
   - **Option A — Align canon to real-world fact:** Log `decisions/dec-NNN.md`, invoke `$change-impact-analysis` + `$canon-management` to trace affected chapters and indexes, then revise cleanly.
   - **Option B — Preserve fictional canon (artistic license):** Keep the manuscript/canon intact, record the exact divergence under `fictional_invention` in `research/res-*.md` (and note in `CANON.md` if major) so later continuity and period audits respect the choice permanently.
   - **Option C — Reframe the mechanism while keeping the story outcome:** Preserve the dramatic beat and plot consequence while swapping the inaccurate technical mechanism for an authentic one (e.g., keeping the character's delayed arrest or fatal symptom while changing the specific lab test or drug).
4. **Select the 10–15% that belongs on the page.** Keep 85–90% of the dossier *off the page* as structural confidence shaping timing, stakes, and character assumptions. Extract only the handful of concrete tactile details, procedural bottlenecks, and behavioral habits that sharpen the active scene.
5. **Embed facts through action, competence, and friction.** Translate dossier takeaways into lived beats filtered through the POV character's expertise, blind spots, and immediate goal, matching `STYLE-GUIDE.md`.
6. **Sync integration and decision memory.** Update `research/res-*.md` with which findings are live in which `ch-*`, log any chosen `fictional_invention` exemptions, and record approved canon updates through `decisions/dec-*.md` and `revisions/change-log.md`.

## Craft principles and decision rules

- **The 90/10 Research Iceberg:** Readers trust a writer whose research sits *under* the scene — visible in what a detective doesn't bother asking, how long a nurse lets a silence hang before checking a monitor, or why a sailor checks wind shift before tide. Showing everything you learned destroys narrative momentum and exposes the research seam.
- **Five high-craft integration moves (vs exposition dumps):**

| Research-dump symptom | High-craft integration move |
|-----------------------|-----------------------------|
| Explaining how a procedure works in three paragraphs | **Material friction:** Show the procedure snagging the character's urgent goal (waiting on a judge's signature, smudged carbon copy, missing chain-of-custody initials) |
| Two professionals lecturing each other on basics of their own job | **Competence by shorthand:** Let insiders speak in clipped working assumptions and argue only over the *anomaly* or stakes |
| Naming ten period objects like an antique catalog | **Sensory precision:** Choose one dead-accurate tactile, auditory, or olfactory marker (the ozone bite of a Xerox drum, damp plaster dust, brass rail chill) |
| Pausing prose to define technical jargon in parentheses | **Context-earned jargon:** Use scarce specialist terms only where physical action makes the meaning unmistakable — or let a non-specialist POV misread them realistically |
| Presenting a researched fact as neutral textbook truth | **Character-filtered lens:** Let two characters interpret the same procedural or historical reality through opposing biases, shame, or self-interest |

- **Respect the Canon Authority Hierarchy:** Established `CANON.md` and written chapters sit at Levels 3–4; new research is an advisory input until the user elevates a change to Level 1–2 (`decisions/dec-*.md`). Accuracy serves the novel; the novel is not a slave to pedantry.
- **Preserve voice over technical stiffness:** Never let clinical, legal, or archival jargon hijack `STYLE-GUIDE.md`. A lyrical literary novel and a terse police procedural absorb the *same* dossier at completely different densities and cadences.

## Gotchas

- **Silently "fixing" canon to match newly verified facts** -> finding that a Chapter 2 street name, statute, or medical timeline is historically inaccurate and quietly rewriting it -> ALWAYS stop, show both file references, and let the user pick Option A (update canon), Option B (`fictional_invention`), or Option C (reframe mechanism).
- **Research-trophy bloat ("look how hard I worked")** -> forcing every fascinating fact from `research/res-*.md` into the chapter even when it stalls tension -> cut 85% of dossier material from the page and keep only details that create friction, mood, or character revelation.
- **Textbook-voice contamination** -> drafting a gripping thriller scene that suddenly shifts into neutral Wikipedia tone whenever a medical or legal detail appears -> rewrite factual beats inside the POV's active stress, diction, and priorities.
- **Building a mystery twist on a `[VERIFY]` guess** -> letting an `uncertain` offline note carry a decisive alibi or forensic contradiction -> flag every load-bearing `[VERIFY]` dependency explicitly before locking the scene.
- **Forgetting to record `fictional_invention` waivers** -> deciding to keep an intentional artistic departure in conversation without logging it in `research/res-*.md` -> record the waiver immediately so `$historical-period-accuracy` and `$continuity-auditing` do not re-flag the same choice five chapters later.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/continuity-audit.py <novel-dir>` — verify integrated factual changes did not break canon, timelines, or character knowledge.
  - `python3 scripts/prose-audit.py <novel-dir>/manuscript/chapters/<ch>.md` — verify research integration did not introduce flat explanatory cadence or repetitive phrasing.
  - `python3 scripts/reference-check.py <novel-dir>` — verify chapter and dossier cross-links resolve cleanly.
- **Manual fallback checklist:**
  - Zero established canon facts (`CANON.md`, `indexes/*.json`, prior `manuscript/chapters/`) were silently overwritten by research findings.
  - Every canon-vs-fact discrepancy was either resolved via explicit user decision (`decisions/dec-*.md`) or logged as `fictional_invention` in `research/res-*.md`.
  - No `uncertain` (`[VERIFY]`) claim carries an unflagged load-bearing plot hinge.
  - Integrated details enter scenes through character habit, sensory specificity, or active procedural friction — not static lectures.

## Related skills

- `$domain-research-protocol`: produces the five-tier epistemic dossiers in `research/res-*.md` that this skill integrates.
- `$historical-period-accuracy`: detects era-specific anachronisms and adoption-lag mismatches across manuscripts.
- `$canon-management`: records user-approved canon updates (`decisions/dec-*.md`) when the author chooses factual alignment over existing canon.
- `$change-impact-analysis`: traces downstream chapter, timeline, and setup ripples before executing an approved canon correction.
- `$world-consistency-integration`: handles the parallel prose-integration and ripple-audit task for purely fictional worldbuilding.
- `$prose-craft-composition` & `$natural-dialogue-craft`: keep integrated technical/historical beats alive inside natural voice and spoken rhythm.
- `$targeted-scene-chapter-revision`: executes neighbor-aware surgical rewrites when updating an already-drafted chapter after a canon decision.
