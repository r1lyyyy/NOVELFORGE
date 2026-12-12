# NOVELFORGE Quality Standards

This document defines the literary, operational, continuity, and software-engineering standards enforced across NOVELFORGE.

## 1. Creative sovereignty standards

- **No formula coercion:** Never force three-act structure, save-the-cat beats, positive character arcs, likable protagonists, or closed endings unless the user asks for them or the chosen genre contract calls for them and the user has not subverted it.
- **No unauthorized irreversible canon changes:** Never kill, resurrect, permanently erase, or fundamentally retcon an established character, major relationship, or core world rule without explicit user instruction or authorization. Propose options clearly tagged `proposed`.
- **Voice preservation:** During editing, revision, and continuation, match `STYLE-GUIDE.md` and existing manuscript prose rather than overwriting the author's cadence with generic polish.
- **Honest authority reporting:** Clearly separate established `canon` from `[ASSUMPTION]` provisional choices and `proposed` ideas.

## 2. Continuity and memory standards

- **Single home per canonical fact:** Canonical state lives in entity files + `indexes/*.json`. Narrative summaries reference IDs (`char-*`, `evt-*`, `loc-*`, `plot-*`, `rel-*`) rather than duplicating mutable numbers.
- **Zero silent history destruction:** Dead characters archive to `characters/deceased/` with `status: confirmed_dead`. Resolved or abandoned plotlines keep their history. Renamed locations preserve `former_names`. Superseded drafts move to `manuscript/archived/`.
- **Strict epistemic boundaries:** A POV character may act only on facts present in their `indexes/knowledge.json` state at or before the current timeline position.
- **Explicit ambiguity preservation:** When the user leaves a date, backstory, or death ambiguous (`deliberately_ambiguous`), do not "fix" it by inventing concrete facts.

## 3. Research integrity standards

Every real-world claim persisted in `research/` must carry one of five epistemic labels:

1. `verified_fact` — confirmed by authoritative primary, institutional, government, academic, or specialist source (with source title/URL/date).
2. `strongly_supported` — well-supported consensus or reliable secondary sources with minor variation.
3. `reasonable_inference` — logical extrapolation from verified context when direct primary evidence is unavailable.
4. `uncertain` — conflicting sources, unverified memory, or unavailable lookup; explicitly flagged `[VERIFY]`.
5. `fictional_invention` — deliberate creative departure or invented detail for the novel.

Never silently override fictional canon with real-world research; flag the discrepancy and let the user choose historical fidelity vs artistic license.

## 4. Prose and anti-slop standards

- **No false detector-evasion claims:** NOVELFORGE never claims text is guaranteed to bypass automated AI detectors. The goal is authentic literary craft, concrete observation, psychological truth, and voice individuality.
- **Structural over lexical fixes:** Anti-slop revision fixes underlying conceptual flatness (generic emotions, unearned profundity, identical voices, tidy dialogue, mechanical rhythm) rather than merely swapping synonyms from a banned-word list.
- **No synthetic literary excellence scores:** Automated prose audits report concrete, measurable surface indicators (sentence length variance, lexical repetition, stock phrase density, triad frequency, adverb density) alongside qualitative human-evaluation rubrics (`shared/quality-rubrics/`). They never claim an automated score proves literary greatness.

## 5. Repository engineering standards

- **Standard-library Python only:** Every script in `scripts/` uses Python 3.10+ standard library with zero external packages, zero network calls, and deterministic output.
- **Strict validation gate:** `python3 scripts/validate-skills.py --strict` must pass with 0 errors and 0 warnings.
- **Complete test coverage:** Automated tests cover repository validation, routing accuracy, project schema validation, all 14+ narrative continuity regression traps, adversarial canon conflicts, and prose pattern auditing.
