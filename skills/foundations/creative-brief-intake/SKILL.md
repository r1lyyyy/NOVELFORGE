---
name: creative-brief-intake
description: >
  Interprets novel inputs of any size, from a one-sentence spark to a 200-page
  story bible, stray notes, or existing drafts, separating binding canon from
  provisional assumptions and setting combinable creative authority modes
  without making users repeat supplied details. Use when onboarding messy
  creative briefs, clarifying fixed constraints versus open decisions, or
  setting collaborative, autonomous, director, editor, researcher, continuity,
  or ghostwriter stances. Not for premise testing (use novel-concept-premise),
  importing full manuscripts (use workflow-import-manuscript), or retcon
  arbitration (use canon-management).
---

# Creative Brief Intake

Ingests whatever creative material the user brings — a single sentence, voice-memo fragments, character sketches, contradictory brainstorms, or a 200-page story bible — extracts every established constraint into structured project memory, separates hard canon from `[ASSUMPTION]` working choices, and configures combinable creative authority modes so the user never has to repeat themselves.

## When to use

- Onboarding a new or messy creative brief, scattered notes, character list, world lore dump, or partial outline (`creation` / `development`).
- Starting a project where the user provides very little (1 sentence) or very much (multiple files) and needs clean separation of fixed facts, deliberate ambiguities, and open questions.
- Establishing or switching combinable creative authority modes (`collaborative`, `autonomous`, `director`, `editor`, `researcher`, `continuity_supervisor`, `ghostwriter`).
- Re-anchoring mid-project after the user supplies a large batch of new notes or changes how much creative initiative they want the agent to take.

**When not to use:** When the user only has a thin idea that needs dramatic stress-testing and originality development, lead with `$novel-concept-premise`. When importing an already-written multi-chapter manuscript into NOVELFORGE indexes, use `$workflow-import-manuscript`. When altering or overriding previously established canon, use `$canon-management` and `$change-impact-analysis`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STYLE-GUIDE.md`, and any user-supplied files, folders, or pasted notes.
- **Write / update (only after intake extraction in `creation`/`development`/`modification`, never overwriting user intent silently):**
  - `CREATIVE-BRIEF.md` — preserved user intent, core concept, tone/ambition, non-negotiable constraints, and story promises.
  - `PROJECT.md` — `creative_modes`, `primary_genre`, `subgenres`, `pov_structure`, `tense`, `chronology_mode`, and open provisional assumptions.
  - `CANON.md` — immutable user-established anchors (`canon`) and explicitly protected unknowns (`deliberately_ambiguous`).
  - `decisions/dec-NNN.md` — formal decision records whenever intake resolves a conflict or updates active authority mode.

## Workflow

1. **Digest everything supplied before asking a single question.** Read all pasted notes, attached files, or referenced documents end to end. Catalog names, ages, relationships, rules, tone preferences, negative constraints ("do not make this YA", "no tidy ending"), and existing prose excerpts.
2. **Sort extracted material into four strict buckets:**
   - **Binding canon (`canon`):** Concrete facts, cast, settings, and non-negotiable rules the user stated definitively.
   - **Deliberate ambiguities (`deliberately_ambiguous`):** Details the user intentionally left unspecified or mysterious (e.g., "never reveal whether the brother died," "keep the exact year unstated"). Protect these from accidental completion.
   - **Provisional assumptions (`tentative_canon` / `[ASSUMPTION]`):** Reasonable working fills for minor gaps that do not block momentum (e.g., season, tense, secondary setting texture).
   - **Material forks & contradictions:** Internal contradictions inside the user's own notes, or genuinely major creative forks where guessing wrong would waste substantial work.
3. **Detect and set combinable creative authority modes.** Infer active modes from explicit instructions and cues (read `references/authority-modes.md` when combining multiple modes or resolving authority boundaries), and record them in `PROJECT.md` (`creative_modes`).
4. **Adapt depth to input scale:**
   - **Micro input (1 sentence – 1 paragraph):** Extract every constraint present, state 2–5 crisp `[ASSUMPTION]` fills or options, and immediately advance to useful creative work rather than stalling behind an intake form.
   - **Medium brief (1–5 pages):** Produce a structured canon/constraint digest, flag only genuine contradictions or load-bearing open choices, and populate `CREATIVE-BRIEF.md` + `PROJECT.md`.
   - **Large bible / multi-file dump (10–200+ pages):** Extract incrementally by domain (premise/constraints -> cast -> relationships -> world/rules -> timeline/plotlines -> voice/style), preserving source references, flagging contradictions between older and newer notes without silently picking a winner, and delegating entity population to specialist skills (`$character-creation`, `$relationship-architecture`, `$world-geography-places`, etc.).
5. **Confirm via concise mirror, not repetitive interrogation.** Present a tight summary of locked canon, active modes, and `[ASSUMPTION]` items so the user only has to correct misses. Ask at most 1–3 high-leverage questions — and zero questions if the brief already answers them or the user is in `autonomous` mode.
6. **Persist clean memory anchors.** Write `CREATIVE-BRIEF.md`, update `PROJECT.md` and `CANON.md`, and hand off cleanly to the next active skill (`$novel-concept-premise`, `$genre-identity-blending`, `$novel-roadmap-scope`, or `$workflow-start-novel`).

## Craft principles and decision rules

- **Zero-repetition law:** Never ask the user for any fact already stated in the prompt, attachments, `CREATIVE-BRIEF.md`, `CANON.md`, or earlier messages. If a detail is implied strongly, treat it as `[ASSUMPTION]` and state it transparently instead of quizzing the user.
- **Preserve raw creative voice and weirdness:** When summarizing a messy brief into `CREATIVE-BRIEF.md`, keep the author's distinctive phrasing, odd obsessions, and taboo/negative constraints intact. Sanitized corporate summaries strip the soul out of a novel before Chapter 1 is written.
- **Internal note contradictions require arbitration, not silent averaging:** Large creative briefs almost always contain earlier brainstorms that contradict later ones (e.g., two different ages or endings for the same character). Never pick one quietly; list both excerpts with locations and ask which governs (Level 1 canon authority).
- **Modes are combinable and dynamic:** A user can simultaneously ask for `director` (strict adherence to plot beats) + `ghostwriter` (finished prose) + `continuity_supervisor` (guard timeline), or `collaborative` + `researcher`. Never lock a project into one rigid mode forever.
- **Autonomous mode still obeys hard canon boundaries:** Even in `autonomous` + `ghostwriter` mode, the agent never kills, deletes, or retcons an established character, relationship, or core world rule without explicit user authorization.

## Gotchas

- **Treating an intake step as a mandatory 15-question onboarding survey** -> stalling a user who just wants to start exploring their idea -> accept partial inputs immediately, log provisional `[ASSUMPTION]` choices, and ask only truly blocking questions.
- **Silently flattening contradictions inside a 50-page story bible** -> picking whichever version appeared last without checking -> record every same-level contradiction explicitly and present them in a short arbitration list before marking either `canon`.
- **Upgrading tentative guesses into `CANON.md` without markers** -> later sessions treat an agent guess as immutable author intent -> keep inferred items strictly in `PROJECT.md` ("Open provisional assumptions") or tagged `tentative_canon` / `[ASSUMPTION]` until user-confirmed.
- **Missing negative constraints buried in casual prose** -> overlooking lines like "I hate chosen-one tropes" or "don't make them get back together" -> give negative constraints their own explicit bullet block in `CREATIVE-BRIEF.md`.
- **Accidentally overwriting `CREATIVE-BRIEF.md` during later iterations** -> losing the author's original spark and rationale -> treat `CREATIVE-BRIEF.md` as an append/annotated intent anchor and log intentional direction changes in `decisions/dec-NNN.md`.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/validate-project.py <project-dir>` to verify `PROJECT.md` frontmatter (`creative_modes` enum values, schema fields) and required anchor files.
- **Manual fallback checklist:**
  1. Every concrete fact supplied by the user is captured without asking them to repeat it.
  2. Binding `canon`, `deliberately_ambiguous` items, and `[ASSUMPTION]` choices are visually and structurally separated.
  3. All internal contradictions in user notes are surfaced with exact references rather than silently resolved.
  4. Active `creative_modes` match the user's requested level of initiative and are recorded in `PROJECT.md`.
  5. Original negative constraints and tone boundaries remain verbatim or faithfully preserved in `CREATIVE-BRIEF.md`.

## Resources

- Read `references/authority-modes.md` when configuring combinable creative authority modes, switching modes mid-project, or verifying what initiative each mode authorizes.

## Related skills

- `$novel-concept-premise`: stress-tests and deepens a thin or rough concept after intake.
- `$canon-management`: enforces the 7-level canon hierarchy and formalizes approved retcons.
- `$workflow-start-novel`: runs full project initialization and guides a new novel into drafting.
- `$workflow-import-manuscript`: ingests an already-written unindexed manuscript into NOVELFORGE indexes without altering prose.
