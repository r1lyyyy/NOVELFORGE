---
name: literary-style-dna
description: >
  Defines, calibrates, and enforces a novel's Style DNA: its distinctive blend of
  literary movements (modernism, postmodernism, realism, naturalism, surrealism,
  minimalism, romanticism, existentialism), sentence architecture, atmospheric register,
  and restraint — paired with scripts/prose-baseline.py statistical fingerprinting. Use
  when crafting an original authorial voice, working in a specific literary tradition,
  or preventing voice flattening across a long manuscript. Not for generic slop removal
  (use anti-slop-craft), character-vs-character speech contrast (use voice-differentiation),
  or basic grammar copyediting (use copyedit-and-proofread).
---

# Literary Style DNA

Builds a bespoke, non-derivative literary identity for each novel — combining traditions, syntactic architecture, atmospheric texture, and deliberate restraint into a verifiable `STYLE-GUIDE.md` + `continuity/prose-baseline.json` contract.

## When to use

- When starting a novel that needs a distinctive literary voice rather than neutral commercial prose.
- When the user invokes a literary movement or aesthetic (*"minimalist realism"*, *"surrealist dread"*, *"modernist interiority"*, *"baroque gothic cadence"*).
- When auditing whether later chapters have drifted away from the novel's opening voice.

**When not to use:** Use `$anti-slop-craft` for removing generic AI clichés, `$voice-differentiation` for separating character speech patterns, and `$prose-craft-composition` for general scene drafting mechanics.

## Inputs and project memory

- **Read first:** `STYLE-GUIDE.md`, `PROJECT.md`, `continuity/prose-baseline.json` (if learned), and the first 1–2 chapters of `manuscript/chapters/`.
- **Write / update:** Update `STYLE-GUIDE.md` with the project's Style DNA profile and learn/refresh `continuity/prose-baseline.json` via `scripts/prose-baseline.py`.

## Workflow

1. **Synthesize the Style DNA profile.** Define 5 concrete dimensions in `STYLE-GUIDE.md` without imitating any single author mechanically:
   - *Tradition & lens* (e.g., naturalist observation + minimalist understatement, or modernist free indirect + gothic claustrophobia).
   - *Sentence architecture* (paratactic vs hypotactic balance, target rhythm variation, fragment tolerance).
   - *Lexical register* (concrete Anglo-Saxon vs Latinate abstraction, domain vocabulary, metaphor source domains).
   - *Atmospheric signature* (dread, melancholy, intimacy, alienation, absurdity, claustrophobia — rendered through physical selection, never labels).
   - *Restraint & negative space* (what the narrator refuses to explain, where scenes cut early).
2. **Establish a quantitative baseline.** Once 1–3 representative chapters exist, run `python3 scripts/prose-baseline.py <project> learn` to lock the novel's statistical fingerprint.
3. **Draft and audit against the DNA.** Before finalizing new chapters, run `python3 scripts/prose-baseline.py <project> check` to catch accidental cadence flattening or dialogue-ratio drift.

## Craft principles and decision rules

- **Technique over pastiche:** Extract *structural principles* from literary movements (e.g., modernist associative leaps, naturalist environmental determinism, surrealist deadpan juxtaposition) rather than mimicking famous authors' catchphrases.
- **Consistent deviation:** Intentional stylistic quirks (e.g., sparse dialogue, long periodic sentences, unquoted speech) are features of the Style DNA and must be protected from generic "tightening" edits.
- **Atmosphere is perceptual:** Dread, intimacy, or alienation must emerge from what the viewpoint notices and ignores, not adjective-heavy mood statements.

## Gotchas

- **Generic polish destroying intentional voice** -> running blind line-edits flattens minimalist or baroque rhythms -> always check `STYLE-GUIDE.md` and `prose-baseline.json` before editing.
- **Confusing purple prose with literary style** -> piling adjectives onto neutral sentences reads ornate and hollow -> anchor style in syntax, selection of detail, and omission.
- **Learning a baseline from an unedited rough draft** -> locks slop habits into the target fingerprint -> learn `prose-baseline.json` only from chapters that passed `$anti-slop-craft`.

## Verification

- Automated: `python3 scripts/prose-baseline.py <project> check --strict` and `python3 scripts/prose-audit.py <project>/manuscript/chapters`.
- Manual: Compare a 200-word sample from the latest chapter side-by-side against Chapter 1 and `STYLE-GUIDE.md` across all 5 DNA dimensions.

## Related skills

- `$narrative-voice-style`: Maintains POV distance and general style-guide hygiene.
- `$interiority-free-indirect`: Executes deep modernist/psychological consciousness rendering.
- `$irony-ambiguity-restraint`: Governs understatement, negative space, and deliberate omission.
