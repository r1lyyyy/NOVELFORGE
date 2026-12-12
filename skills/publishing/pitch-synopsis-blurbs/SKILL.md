---
name: pitch-synopsis-blurbs
description: >
  Writes the pitch family: titles and title options, loglines, one-page and full
  synopses (spoilers included, ending disclosed), book descriptions and back-cover
  blurbs (spoiler-free hooks), and comp-title framing — each tuned to its audience
  (agent, publisher, reader). Use when a user asks for a synopsis, blurb, book
  description, logline, or title help. Not for query letters (use
  query-submission-packages), market strategy (use publishing-paths-strategy), or
  the manuscript text itself.
---

# Pitch, Synopsis & Blurbs

Owns the four documents that sell a finished novel without lying about it: the logline (one sentence, the engine), the synopsis (the whole plot including the ending, for industry readers), the blurb/description (the hook without spoilers, for readers), and titles. Each has different rules, different audiences, and different failure modes — the craft is precision about which contract each document serves, and compression that keeps the story's actual flavour.

## When to use

- When a user asks for any pitch-family document: logline, synopsis (any length), book description, back-cover blurb, title options (`creation`).
- When revising existing pitch documents that fail (vague, spoiled, flavourless) (`modification`).
- When preparing comp-title framing for a pitch (`creation` — with research via `$publishing-paths-strategy` when current market data is needed).

**When not to use:** Hand off query letters and submission strategy to `$query-submission-packages`, market/comp research to `$publishing-paths-strategy`, and manuscript prose to the writing skills.

## Inputs and project memory

- **Read first:** the complete manuscript or its structural map (synopses must be accurate to the actual book — including the ending), `PROJECT.md`/`CREATIVE-BRIEF.md` (genre, audience, ambition), `indexes/plotlines.json` (the spine's causal chain), `indexes/characters.json` (who matters to the pitch), and any existing pitch documents.
- **Write / update:** pitch documents under `manuscript/` or a dedicated folder per project schema; decisions about title/byline in `PROJECT.md`.

## Workflow

1. **Identify the document and its contract.** Logline: one sentence, engine + stakes, for anyone. Synopsis: full plot *including ending*, cause-and-effect, for agents/editors who must know the whole. Blurb/description: hook, spoiler-free, voice-matched, for readers. Title: memorable, fitting, searchable. Confirm length expectations (agents commonly want 1–2 pages; back-cover 100–250 words) — research the specific target's requirements when known.
2. **Extract the spine before writing.** From the structural map: protagonist, want, obstacle, escalation's major turns, climax, resolution. A synopsis is the spine narrated with causes visible — every beat answers "therefore". A blurb is the spine's *question*, withheld at the hinge.
3. **Write the synopsis: complete and causal.** Include the ending — omitting it is the classic rejection cause. Chain beats with therefore/but (not "and then"); name who and why at each turn; subplots only when they feed the spine. Voice: clean, present tense, professional — the synopsis demonstrates clarity, not style.
4. **Write the blurb: hook without betrayal.** Open on the character and their normal; break it with the story's engine; raise the stakes; end on the question or the threat — never on the resolution. Spoiler discipline: reveal the premise, conceal the turns. Voice: match the book's register (literary vs commercial is audible in a blurb) and keep claims honest — no comparisons the book can't cash.
5. **Generate title options with fit logic.** Offer 5–8 options across strategies: evocative-image, phrase-from-text, concept-pair, series-consistent; note fit (genre signals, searchability, existing-title collisions — research when web available) and let the user choose.
6. **Frame comps honestly (when requested).** Comparable titles position the book for industry readers; choose real, reasonably recent, correctly-genred comps — research current market via `$publishing-paths-strategy` when web is available; without research, mark comps as placeholders to verify.
7. **Pressure-test every document.** Read each against its audience's question: Does the logline make the engine obvious? Does the synopsis show causality and land the ending? Does the blurb make a reader want the book without lying? Does the title survive saying aloud? Revise until each passes.

## Craft principles and decision rules

- **The synopsis spoils on purpose.** Industry synopsis readers need the whole architecture; withholding the ending signals distrust of one's own book. Spoilers belong here; nowhere else.
- **Therefore, not and-then.** Both synopses and loglines live on causality: beats must compel each other. A synopsis of episodes is a plot summary, not a pitch.
- **The blurb sells the question.** Readers buy the open loop, not the resolution; the blurb's last line should ache, not resolve.
- **Voice-match the audience.** A literary novel's blurb that reads like a thriller blurb mis-sells; each document speaks in its audience's dialect while keeping the book's flavour.
- **Honesty is strategy.** No blurb claim, comp, or logline hook the manuscript cannot cash — overselling creates the failure it fears.
- **Compression reveals structure.** If the story won't compress to a logline, the engine may be muddled — flag the finding back to the manuscript work rather than papering over it with vagueness.

## Gotchas

- **The spoiler-free synopsis** -> hiding the ending from agents -> disclose the full arc; the synopsis is a professional document, not marketing.
- **The episodic synopsis** -> "and then... and then..." -> re-chain with therefore/but; cut beats that don't cause the next.
- **The vague logline** -> "a story of love and loss" -> name protagonist, want, obstacle, stakes in one specific sentence; specificity is the hook.
- **The lying blurb** -> promising turns/tone the book doesn't deliver -> audit claims against the manuscript; revise to honest hooks.
- **The tone-deaf blurb** -> literary book sold as slam-bang (or vice versa) -> match the manuscript's actual register; check the opening paragraph's voice.
- **Comp inflation** -> "for fans of [mega-bestseller]" as flattery -> choose true structural comps; verify recency/genre via research or mark as placeholder.
- **Title by committee** -> twenty undifferentiated options -> present options with fit logic and a recommendation; the user decides.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  ```
  Pitch documents linked from project records.
- **Manual checklist:**
  - Each document matches its contract (audience, length, spoiler policy).
  - Synopsis: full arc, causal chaining, ending disclosed, subplot discipline.
  - Blurb: hook, no spoilers, voice-matched, honest claims.
  - Logline: one sentence, engine obvious.
  - Titles: options with fit logic; user choice recorded.
  - Comps: real and verified, or marked placeholders.
  - Accuracy check: every claim against the actual manuscript.

## Related skills

- `$query-submission-packages`: Owns the letter that carries these documents.
- `$publishing-paths-strategy`: Owns market research and comp verification.
- `$manuscript-formatting-prep`: Owns the formatted manuscript they accompany.
- `$series-bible-production`: Owns series-level pitch apparatus.
- `$plot-architecture` / `$climaxes-and-resolutions`: Own the spine the documents compress.
- `$reader-experience-diagnostics`: Owns the promise ledger the blurb must honour.
