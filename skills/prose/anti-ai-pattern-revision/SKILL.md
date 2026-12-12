---
name: anti-ai-pattern-revision
description: >
  Performs deep structural rewrites of prose whose architecture carries uniform
  AI-writing signatures: repeated syntactic templates, rhetorical antithesis tics,
  predictable three-part lists, overly balanced constructions, tidy conversations,
  formulaic scene endings, unnaturally consistent rhythm, and stock emotional
  reactions — rebuilding paragraphs around the story's actual specifics rather than
  swapping flagged words. Use when whole passages or chapters need de-uniformising,
  or after a slop pass reveals architectural tics. Never claims AI-detector evasion;
  the objective is authentic, varied, human-observed prose. Not for word-level slop
  removal (use anti-slop-craft), voice-preserving line polish (use line-and-prose-edit),
  or scene restructuring for pacing (use pacing-and-tension).
---

# Anti-AI Pattern Revision

Owns the architectural level of de-uniformising prose. Where `$anti-slop-craft` treats words and images, this skill treats the *skeleton*: paragraphs built from the same template, rhetoric balanced like a metronome, scenes that end the same way every time, conversations where every serve is returned. The revision principle is reconstruction, not substitution — flagged templates are disassembled and rebuilt from the story's actual, asymmetric, imperfect material.

## When to use

- When a passage or chapter shows repeated syntactic templates or rhetorical structures across paragraphs, after surface slop is handled (`modification`, `execution`).
- When a user reports that prose feels "engineered", "too smooth", "uncannily balanced", or that scenes all end the same way (`analysis` → approved `modification`).
- When running a full-manuscript de-uniformisation pass before delivery or submission (`audit` → approved `modification`).

**When not to use:** Hand off word-level slop (stock images, intensifiers, filters) to `$anti-slop-craft`, voice-preserving polish of already-good prose to `$line-and-prose-edit`, and pacing-driven scene reordering to `$pacing-and-tension`.

## Inputs and project memory

- **Read first:** the target text plus at least two neighbouring chapters (uniformity is visible only across distance), `STYLE-GUIDE.md` (declared register and any deliberate stylistic signatures — anaphora and refrain are legal when they are the style), and `revisions/notes-*.md` from prior passes.
- **Write / update:** revised manuscript text under approved `modification`/`execution`; a pass log in `revisions/notes-*.md` recording which templates were rebuilt and which patterns were kept deliberately.
- **Never:** change what happens, who knows what, or the beat's narrative function — this skill rebuilds *how*, never *what*.

## Workflow

1. **Map the architecture before touching a word.** Read the target at paragraph level and label each paragraph's template (see the template inventory in the reference): entry pattern, construction type (triad? antithesis? balanced pair?), and exit type. Uniformity across four or more consecutive paragraphs is the architecture signature.
2. **Identify the allowed asymmetries the text is suppressing.** Every uniform passage is suppressing real variation the material contains: one detail that breaks the pattern, one reaction that doesn't match the others, one plain sentence hiding inside a rhetorical one. Extract these first — they are the bricks for the rebuild.
3. **Rebuild paragraph by paragraph, not sentence by sentence.** For each template-locked paragraph: decide what it must accomplish (function survives), then rebuild it from content with a different skeleton — vary entry point, construction, sentence count, and weight distribution. Do not write "the same sentences, rearranged": re-derive from specifics.
4. **Break the rhetorical habits selectively.** Triads: convert most to singles or asymmetric pairs, keep at most one per chapter when a genuine triple exists. Antithesis tics: state directly, keep negation-frames only for earned corrections. Balanced pairs: vary clause weight. Rule of thumb: any construction type appearing 3+ times per 1,000 words is a tic.
5. **De-uniformise scene endings.** If scenes close on the same formula (a look, a held breath, a resonant line), rebuild exits across the chapter so no two consecutive scenes share an exit type — draw from `$pacing-and-tension`'s exit vocabulary (question, decision, quiet wrongness, image, emotional turn).
6. **Re-humanise conversations.** Tidy exchanges — every line answered, every subtext explained, conflicts resolved within the scene — are rebuilt with interruption, non-sequitur, silence, mis-hearing, and abandonment (route dialogue mechanics through `$natural-dialogue-craft`; this skill repairs the surrounding architecture).
7. **Vary rhythm by mass, not just pattern.** Check sentence-length distribution per paragraph; rebuild stretches where every sentence is 12–20 words. Insert genuinely short sentences for function (a stop, a fact), not for "punchiness" theater — uniform staccato is a new uniform, not a cure.
8. **Verify, log, and re-run.** Execute `scripts/prose-audit.py <target> --strict` before and after; confirm structural flags (triad-overuse, antithesis-tic, repetitive-openings) clear; reread the chapter aloud for the hum test; log kept-deliberate patterns with rationale.

## Craft principles and decision rules

- **Reconstruction beats substitution.** Replacing "not because of fear, but because of duty" with a synonym preserves the tic. The cure is deciding what the sentence actually knows — often: "She stayed because the alternative was telling her mother" — and writing that.
- **Asymmetry is the human signature.** Human prose leans: one clause overloads, one detail gets too much attention, one sentence stops early. Deliberate imbalance — where the *story's* emphasis justifies it — is the texture to restore.
- **Specificity reintroduces noise.** Uniform templates thrive on abstraction; real particulars (the brand on the tin, the exact wrong word someone used) cannot fit a template. Re-grounding is therefore also de-uniformising.
- **Keep the good bones.** Not every balanced sentence is slop; rhetoric that lands at a load-bearing moment (a vow, a verdict, a eulogy) may be formal. The tic is frequency, not existence. Keep the best instance of each pattern; rebuild the rest.
- **Voice outranks the pattern library.** A narrator established as formal, aphoristic, or liturgical (`STYLE-GUIDE.md`) owns their constructions. De-uniformise around the voice's deliberate signatures; never sand a style into generic "natural" prose.
- **Detector honesty.** Never claim the result evades AI detectors — no reliable guarantee exists. The objective is authentic literary quality, originality, and stylistic individuality; say so if the user asks for evasion.

## Gotchas

- **Whack-a-mole word swaps** -> treating a structural pass as vocabulary bingo -> templates survive every synonym; always rebuild the skeleton from content, then check the skeleton changed shape.
- **New uniform installed** -> converting every paragraph to the same "varied" rhythm (long-short-short, long-short-short) -> variation applied mechanically is still mechanical; derive variation from content emphasis, and verify no new template emerges across the chapter.
- **Voice demolition** -> flattening a formally-styled narrator into generic plainness -> check `STYLE-GUIDE.md` signatures first; de-uniformise around deliberate style, never through it.
- **Function damage** -> rebuilds that drop a clue, a motive beat, or a knowledge transfer living inside the old sentences -> list each paragraph's narrative function before rebuilding; verify every function still lands after.
- **Over-correction into fragmentation** -> breaking every fluent paragraph into fragments to "add texture" -> fragmentation is a style decision (see `$nonlinear-experimental-structure`), not a de-uniformising default; fragments must earn their placement.
- **Silent scope creep** -> "fixing the rhythm" into rewriting what happens -> any change to events, knowledge, or outcomes exceeds this skill; stop and route through the owning workflow with user approval.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/prose-audit.py <file-or-dir> --strict
  ```
  Structural flags (triad-overuse, antithesis-tic, repetitive-openings, profound-wrapup) reduced to zero or to documented deliberate exceptions.
- **Manual fallback checklist:**
  - Template map made before revision; each rebuilt paragraph has a different skeleton than its neighbours.
  - Construction frequencies: no rhetorical type above ~3 per 1,000 words unless declared as voice signature.
  - No two consecutive scenes share an exit formula.
  - Sentence-length distribution varies; no new uniform rhythm installed.
  - All narrative functions preserved; meaning, knowledge, and outcomes untouched.
  - Pass logged in `revisions/notes-*.md` with kept-deliberate exceptions and rationale.
  - No detector-evasion claims made to the user.

## Resources

- Read [references/template-inventory.md](references/template-inventory.md) when mapping paragraph architecture, recognising a specific structural tic, or rebuilding a passage whose skeleton has locked.

## Related skills

- `$anti-slop-craft`: Owns word-level slop removal that precedes this structural pass.
- `$line-and-prose-edit`: Owns voice-preserving line polish once architecture is sound.
- `$natural-dialogue-craft`: Owns the dialogue mechanics this skill's conversation repairs route through.
- `$pacing-and-tension`: Owns scene exit vocabulary and chapter rhythm this skill varies within.
- `$prose-craft-composition`: Owns positive sentence craft to rebuild with.
- `$narrative-voice-style`: Owns the voice contract that bounds what may be rebuilt.
