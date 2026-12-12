# NOVELFORGE User Guide

You never need to memorize skill names or literary jargon to use NOVELFORGE. Speak in plain language about your story; the master router classifies your intent, reads the relevant project files, loads only the specialist skills needed, and updates your novel's persistent memory.

## Contents

- [Starting a new novel](#starting-a-new-novel)
- [Importing an existing manuscript](#importing-an-existing-manuscript)
- [Switching creative authority modes](#switching-creative-authority-modes)
- [Managing canon, decisions, and retcons](#managing-canon-decisions-and-retcons)
- [Working across long sessions](#working-across-long-sessions)
- [Unattended long-run writing](#unattended-long-run-writing)
- [Customizing style and anti-slop rules](#customizing-style-and-anti-slop-rules)
- [Running deterministic audits](#running-deterministic-audits)
- [Troubleshooting](#troubleshooting)

## Starting a new novel

Give NOVELFORGE as little or as much as you have:

- **One sentence:** *"I want to write a dark novel about a missing person in a coastal port town."*
- **A rough paragraph or voice memo transcript.**
- **A 50-page story bible and character list.**

The agent extracts everything you already decided, marks reasonable working fills as `[ASSUMPTION]` (never asking you to repeat yourself or fill out huge forms), initializes your novel folder (via `scripts/init-project.py` or direct file creation), and moves forward at your pace.

To initialize a project directory manually from the terminal:

```bash
python3 scripts/init-project.py ./my-novel \
  --title "The Salt Ledger" \
  --genre "crime-noir" \
  --concept "A harbour customs clerk discovers her missing brother's signature on a cargo manifest from a sunken freighter."
```

## Importing an existing manuscript

Already have 15 chapters, scattered character docs, or a complete rough draft? Place them in a folder and say:

> *"Import my existing chapters into NOVELFORGE and build a continuity baseline without rewriting my prose."*

`workflow-import-manuscript` leaves your prose untouched while populating `characters/`, `relationships/`, `events/`, `timelines/`, `indexes/*.json`, and a first `continuity/` diagnostic report flagging any existing inconsistencies for your review.

## Switching creative authority modes

Set default modes in `PROJECT.md` or switch anytime in natural language:

| Mode | Say something like... | Agent behavior |
|------|-----------------------|----------------|
| **Collaborative** | "Let's brainstorm options for the ending" | Proposes 2–4 distinct directions with tradeoffs; keeps ideas `proposed` |
| **Autonomous** | "Invent a plausible harbour detective and draft the interrogation" | Makes grounded decisions tagged `[ASSUMPTION]`; never silently kills/retcons established leads |
| **Director** | "Follow these exact five beats and keep her motive secret until p. 200" | Executes your specification faithfully; flags only genuine canon breaks |
| **Editor** | "Critique chapter 7 and tighten the exposition" | Separates objective errors, craft weaknesses, and subjective taste; preserves voice |
| **Researcher** | "Research how Chicago homicide detectives logged evidence in 1994" | Verifies against primary sources; writes tiered dossier to `research/` |
| **Continuity Supervisor** | "Audit everything I've written for timeline or secret leaks" | Runs deterministic + editorial checks across all indexes and chapters |
| **Ghostwriter** | "Write chapter 8 from Elena's POV" | Produces finished, anti-slop-checked manuscript prose matching `STYLE-GUIDE.md` |

Modes combine freely (for example, **Director + Ghostwriter + Continuity Supervisor**).

## Managing canon, decisions, and retcons

NOVELFORGE obeys a strict **7-level Canon Authority Hierarchy** (`shared/continuity-schema/canon-hierarchy.md`):

1. Your current instruction -> 2. Approved decisions (`decisions/dec-*.md`) -> 3. Established canon (`CANON.md`, `indexes/`) -> 4. Written manuscript -> 5. Approved outlines -> 6. Tentative proposals -> 7. Agent suggestions.

- **Characters never vanish silently:** A missing character moves to `characters/absent/` (`status: missing`). A confirmed death moves to `characters/deceased/` (`status: confirmed_dead`) with full historical preservation.
- **Deliberate ambiguity is protected:** Tell the agent *"Keep whether Marcus survived deliberately ambiguous"* and it tags `canon_status: deliberately_ambiguous` so future sessions never "resolve" it by accident.
- **Retcons are traceable:** Say *"Actually, make Elena and Marcus half-siblings from the start."* The agent logs `decisions/dec-NNN.md`, traces every affected relationship, age, flashback, and chapter via `change-impact-analysis`, archives superseded drafts in `manuscript/archived/`, and records `revisions/chg-NNN.md`.

## Working across long sessions

In any brand-new chat session, simply open your novel workspace and say:

> *"Continue writing from where we left off."*

`workflow-continue-writing` reads `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, your most recent chapter, active injuries, emotional carryover, active plotlines, and open setups — retrieving only what the next chapter needs so context stays crisp even on a 200,000-word manuscript.

## Unattended long-run writing

When you want the agent to keep going without a prompt per chapter, say:

> *"Keep writing until the novel is finished, chapter after chapter."*

`workflow-infinite-writing` locks a loop contract with you (stop target, safety cap of 50 iterations by default, pre-approved canon actions), derives the remaining arc plan, then runs the full write-chapter pipeline repeatedly — every chapter passes prose, continuity, timeline, and sync gates before the next begins, with deep audits every 5 chapters and reader pulses every 10 to catch voice drift and pacing flatline. The loop's state lives in `outlines/write-loop.json`, so you can interrupt it anytime, close the session, and resume later with *"continue the writing loop"* — or a plain *"continue writing from where we left off"*. It stops cleanly when the story is complete, your chapter/word target is reached, a gate cannot pass, or an unauthorized irreversible action (a death, a retcon) would be required.

## Customizing style and anti-slop rules

Edit `STYLE-GUIDE.md` in your novel directory to define:

- POV structure and psychic distance (spare Hemingway restraint vs lush interiority vs fragmented experimental collage).
- Tense rules and regional spelling conventions.
- Character voice anchors and project-specific overused-word bans.

Anti-slop skills adapt to your `STYLE-GUIDE.md` so an intentionally lyrical literary novel isn't flattened into clipped minimalism, and a sparse noir isn't inflated with metaphors.

## Running deterministic audits

Run any check from your terminal (all read-only, standard-library Python):

```bash
# Structural & schema health of the novel project
python3 scripts/validate-project.py ./my-novel

# Full continuity audit (deaths, ages, traits, injuries, knowledge leaks, plotlines, setups, world rules)
python3 scripts/continuity-audit.py ./my-novel

# Chronology & travel-time feasibility audit
python3 scripts/timeline-check.py ./my-novel

# Cross-reference & entity-ID check
python3 scripts/reference-check.py ./my-novel

# Anti-slop & AI-pattern surface diagnostic on manuscript prose
python3 scripts/prose-audit.py ./my-novel/manuscript/chapters

# Ask project memory questions directly (who knows what, unpaid setups, last seen)
python3 scripts/query-memory.py ./my-novel who-knows "the logbook deed"
python3 scripts/query-memory.py ./my-novel unresolved-setups

# Learn your novel's own prose fingerprint, then detect drift in new chapters
python3 scripts/prose-baseline.py ./my-novel learn
python3 scripts/prose-baseline.py ./my-novel check

# Report on an infinite writing loop's health (lost chapters, length inflation, slop regression)
python3 scripts/loop-report.py ./my-novel

# Export the assembled manuscript to EPUB or DOCX
python3 scripts/export-manuscript.py ./my-novel --format epub --output novel.epub
```

Append `--json` for machine-readable output or `--strict` to fail on warnings as well as errors. For a full-manuscript sweep at scale (20+ chapters), ask the agent for a parallel fan-out audit — it audits the chapters in chunks and consolidates one ranked report.

## Troubleshooting

- **Agent keeps drafting outlines instead of chapters:** State *"Switch to ghostwriter mode and write the actual prose for Chapter 3."*
- **Validator flags `file-index-contradiction`:** Two records at the same canon level disagree (e.g., a character profile says `active` while `indexes/characters.json` says `missing`). Decide which is true and have the agent sync both files and log `revisions/change-log.md`.
- **Validator flags `knowledge-omniscience`:** A character reacted to or referenced a secret (`sec-*`) before their `learned_at_order` in `indexes/knowledge.json`. Either remove the leak from the chapter or add an earlier discovery scene.
- **Too many skills loaded or listing truncated:** Install a focused subset of categories (see [`INSTALLATION.md`](INSTALLATION.md#installing-a-focused-subset-listing-budget-friendly)).
