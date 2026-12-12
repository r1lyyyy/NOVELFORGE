---
name: line-and-prose-edit
description: >
  Line edits prose at sentence and paragraph level — tightening exposition, cutting
  bloat, fixing rhythm and cadence, sharpening diction, repairing dialogue tags and
  beats, and improving clarity — while explicitly preserving the author's meaning,
  voice, and intended imperfections. Use when a chapter or scene needs professional
  polish after structure is sound, or when a user asks to tighten, smooth, or elevate
  the prose without changing what happens. Not for fixing story architecture (use
  developmental-structural-edit), removing AI-pattern tics (use anti-slop-craft and
  anti-ai-pattern-revision), or mechanical consistency and proofreading (use
  copyedit-and-proofread).
---

# Line & Prose Edit

Owns the sentence-level professional pass: the edit that makes good pages read effortlessly without making them read like someone else wrote them. Its constitution has two clauses in tension and holds both: every sentence can be better, and the author's voice is not the editor's to replace. Meaning, tone, and deliberate roughness are preserved; bloat, blur, and friction are not.

## When to use

- When a chapter or scene needs polish after structural work is done (`modification`).
- When a user asks to tighten, trim, sharpen, smooth, or "make the prose better" without changing events (`modification`).
- When preparing a manuscript for submission where line quality is the remaining gap (`modification`).

**When not to use:** Hand off story-level rewrites to `$developmental-structural-edit`, AI-pattern de-uniformising to `$anti-slop-craft`/`$anti-ai-pattern-revision`, mechanical errors and consistency to `$copyedit-and-proofread`, and single-chapter surgical continuity-safe revisions to `$targeted-scene-chapter-revision`.

## Inputs and project memory

- **Read first:** the target text plus neighbouring chapters (line edits must not introduce repetition or register drift against adjacent material), `STYLE-GUIDE.md` (the voice contract — what is signature vs slop), and prior revision notes (what the author has already chosen to keep — deliberate roughness is recorded or inferable).
- **Write / update:** the prose itself under approved `modification`; a change report in `revisions/notes-*.md` (or delivered inline) with categories: cuts, compressions, clarity fixes, rhythm changes — each traceable.
- **Never:** change what happens, who knows what, dialogue's content, or a voice signature while mistaking it for an error.

## Workflow

1. **Read the target twice: once whole, once slow.** Whole: the passage's purpose and voice register — you cannot line-edit what you haven't understood. Slow: mark friction (where you re-read, stumble, or skim) without fixing; the marks are the worklist.
2. **Cut the bloat classes.** Filter phrases ("she realised that", "it seemed to"), throat-clearing openings ("There were", "It was ... that"), doubled constructions ("each and every", "completely destroyed"), hedging stacks ("somewhat rather"), and redundant beats (action + restatement of the action's emotion). Cutting comes before rewriting: most line edits are subtractions.
3. **Compress exposition into scene.** Blocks of summary that repeat what scenes show get cut; blocks that bridge time get compressed to their load-bearing facts. Never cut information that exists nowhere else (check neighbouring chapters before deleting any fact).
4. **Fix the rhythm mechanically, gently.** Read for the ear: run-on pileups, uniform sentence lengths, participial chains, dialogue with uniform beat placement. Adjust by re-deriving from content — a shorter sentence where the beat wants a stop, a longer where the thought breathes. The test is the ear, not a rule count.
5. **Sharpen diction without exoticising.** Replace the vague and the propped (weak verb + adverb, "walked quickly") with the precise; replace the foggy noun ("things", "stuff", "issues") with the actual item. Do *not* upgrade plain correct words to fancy ones — lexical decoration is the opposite of this pass.
6. **Repair dialogue mechanics.** Tags: prefer "said" and structural attribution over creative tags ("she exhorted"); place tags for rhythm, not monotony; cut beats that pad every line. Keep each speaker's fingerprint intact (`$voice-differentiation`); line edits must not homogenise voices.
7. **Check the paragraph joints.** Transitions between paragraphs: does each open where the last closed? Cut the summary sentences that restate the paragraph just ended; let the new paragraph's first line do the turning.
8. **Deliver the change report and spot-verify.** Report cuts/compressions by category (never silently), flag anything the user should confirm (a deleted sentence whose status is ambiguous), and re-read the edited text once aloud. Verify no meaning drift: the edited passage must answer, point for point, what the original said.

## Craft principles and decision rules

- **The author's voice outranks the editor's taste.** A awkward-but-signed sentence stays; a smooth anonymous one goes. When in doubt whether a roughness is signature: check `STYLE-GUIDE.md`, prior revision notes, or leave it and flag in the report. Editors remove the accidental; they keep the chosen.
- **Cut before you polish.** The best line edit of a bad sentence is often its deletion. Polish only what survives the cuts — never render bloat more beautiful.
- **Clarity is the floor, not the ceiling.** First make the sentence say exactly one thing; only then consider making it say it beautifully. Beautiful-and-ambiguous loses to plain-and-clear except where ambiguity is the design (`$irony-ambiguity-restraint`).
- **Rhythm is content-shaped.** Sentence length should follow the thought's weight, not a metronome. A stop-short sentence lands a fact; a long sentence carries a mind in motion. Imposing uniform rhythm — however "elegant" — flattens meaning.
- **Every edit must survive the question: what does this sentence do?** Function (info, beat, turn, tone) identified before editing; function verified after. Line edits that quietly drop a function (a clue softened, a motive blurred) are continuity bugs in disguise.
- **Dialogue is untouched territory except for mechanics.** Content, subtext, and dialect are other skills' jurisdiction; the line edit touches tags, placement, and only outright friction.
- **Preserve intended imperfection.** Deliberately flat sentences, awkward-naive narrators, stylised repetition — the author's chosen roughness is texture. When a roughness is load-bearing, note it in the report as kept-deliberate.

## Gotchas

- **Voice laundering** -> polishing until every chapter reads in the editor's register instead of the author's -> check the change report's voice-drift: sample the before/after of any paragraph you "improved" heavily; if the rhythm personality changed, restore the signature and cut less.
- **The elegant rewrite that changes the claim** -> "saying it better" that shifts emphasis, certainty, or attribution -> verify each rewrite preserves the proposition (who did what, how certain, who said); report any that didn't.
- **Repetition laundering** -> cutting a "redundant" sentence that was a callback or plant -> check the setups ledger and neighbouring chapters before cutting anything that mentions established material.
- **Rhythm monoculture** -> applying one preferred cadence everywhere -> vary treatments per paragraph's function; the report should show heterogeneous edit types, not one tic repeated.
- **Silent surgery** -> edits delivered without a change report -> line edits are reports-with-prose; the author must be able to audit every removal; deliver category-summarised changes and flag ambiguous calls.
- **Continuity bleed** -> line edits that alter tense, distance, or knowledge mid-scene -> after editing, run `scripts/continuity-audit.py` and re-verify POV/tense per scene.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/prose-audit.py <target>
  ```
  Zero new continuity violations; slop flags reduced without new uniformity flags appearing.
- **Manual fallback checklist:**
  - Two-read protocol done (whole then slow) before editing.
  - Cuts before polish; bloat classes swept; no fact deleted that exists nowhere else.
  - Voice contract respected: signatures kept, accidental friction removed; kept-deliberate items logged.
  - Each edit survives the function test (info/beat/turn/tone preserved).
  - Dialogue mechanics only; fingerprints intact.
  - Change report delivered by category with ambiguous calls flagged.
  - Read-aloud final pass; meaning verified point for point.

## Resources

- Read [references/line-edit-sweep-order.md](references/line-edit-sweep-order.md) when running a full-chapter line edit, repairing a specific friction class (bloat, rhythm, dialogue tags, paragraph joints), or training judgment on keep-vs-cut calls.

## Related skills

- `$developmental-structural-edit`: Owns the architecture pass that precedes this one.
- `$copyedit-and-proofread`: Owns the mechanical/consistency pass that follows it.
- `$anti-slop-craft` / `$anti-ai-pattern-revision`: Own the generic-pattern and uniformity repairs this pass must not duplicate.
- `$targeted-scene-chapter-revision`: Owns continuity-safe single-chapter revisions with neighbour reads.
- `$voice-differentiation`: Owns the fingerprints this pass must preserve.
- `$narrative-voice-style`: Owns the voice contract defining signature vs error.
