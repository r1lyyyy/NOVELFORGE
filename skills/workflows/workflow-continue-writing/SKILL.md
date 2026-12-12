---
name: workflow-continue-writing
description: >
  End-to-end workflow for "continue writing from where we left off": reconstructing
  full context from project memory across sessions — where the manuscript stands,
  what was last decided, what is mid-flight — then resuming drafting seamlessly at
  the exact point of interruption, with all continuity, knowledge, and emotional
  states carried forward. Use when a user returns to a novel after a break and asks
  to pick up where they left off, or when starting a session on an in-progress
  project. Not for importing unindexed manuscripts (use workflow-import-manuscript),
  or for a fresh chapter with new direction (use workflow-write-chapter).
---

# Workflow: Continue Writing

Owns seamless resumption. Novels are written across weeks, sessions, and context windows; the enemy is the soft reset — a continuation that forgets a decision, repeats a scene, or shifts register. This workflow reconstructs the working state from project memory (not from guesswork), identifies the exact resume point and everything mid-flight, and drafts forward with every established state carried — then syncs memory so the *next* resumption is equally seamless.

## When to use

- When a user returns to an in-progress novel: "continue from where we left off", "pick it up from chapter 14" (`execution`).
- When starting any session on an existing NOVELFORGE project mid-draft (`execution`).
- When the user resumes after their own break and the project's records have drifted from reality (reconcile first, then continue).

**When not to use:** Hand off initial ingestion of an outside manuscript to `$workflow-import-manuscript`, brand-new chapters with fresh direction to `$workflow-write-chapter`, and audits of the whole to `$manuscript-audit-diagnostics`.

## Inputs and project memory

- **Read (the reconstruction set):** `PROJECT.md` + `CANON.md` (decisions and gates), `revisions/change-log.md` and `decisions/` (the latest recorded state), `revisions/plan-*.md` (any live plan), the last 2–3 chapters' records *and prose* (voice, register, momentum), `indexes/characters.json` + relevant `char-*.md` (who's on stage, their states), `indexes/knowledge.json` (who knows what at this point), `indexes/timeline.json` (time of day, elapsed span, season), `indexes/plotlines.json` + `setups.json` (what's mid-flight), `STYLE-GUIDE.md` (voice contract), and any session notes.
- **Write / update:** new prose (under the chapter record protocol); chapter records; indexes updated for everything the new text changes; a session note recording where things stand at stop-time.

## Workflow

1. **Reconstruct the working state.** Read the reconstruction set in order: project decisions → change log tail → live plan (if any) → last chapters. Build a one-screen "state of the novel" summary: where we are (chapter/scene), what just happened, what's mid-flight (open loop at the seam), who's on stage (and their emotional/knowledge states), what was last decided. Verify the summary against the actual last chapter's prose — records drift; prose doesn't.
2. **Reconcile any drift.** If records and text disagree (the user wrote outside NOVELFORGE, or a decision was made verbally last session): surface the difference, ask one precise question if it materially affects the continuation, otherwise reconcile to the text and log the reconciliation. Never silently prefer either source.
3. **Identify the resume point precisely.** The exact scene/beat where drafting stopped (or the chapter boundary the user names), what the scene owes: its objective, its entry state (time, place, bodies, emotional carry-in), and the open loop it must honour or advance. If the last chapter ended mid-scene, resume inside the scene, not at a new chapter.
4. **Re-enter the voice.** Read the last chapter's prose specifically for register, rhythm, and the POV's fingerprint; match the narrator's current distance and emotional temperature. The first paragraphs of a continuation are read against the last ones — voice-break is the resumption giveaway.
5. **Draft forward with states carried.** Write the continuation honouring: knowledge states (no character knows what they haven't learned), emotional baselines (states from recent scenes carried and decaying plausibly), physical states (injuries, possessions, location), timeline arithmetic (time of day, elapsed span), and the open-loop ledger (advance or consciously delay the mid-flight threads). Compose fresh prose per `$prose-craft-composition`/`$anti-slop-craft` discipline — never template-match the previous text's sentences.
6. **Close the session's loop and sync memory.** Finish at a deliberate stopping point (scene end, chapter end, or a clean mid-scene bookmark); write the session note: what was written, what's now mid-flight, next recommended beat, any decisions needed. Update chapter records and all affected indexes. The stop-time note is the *next* session's resume fuel — write it for a stranger.
7. **Report the seam.** Deliver: the continuation, a one-paragraph "state of the novel" after this session, and any flags (decisions needed, continuity risks noticed, open questions). The user should always know where they stand.

## Craft principles and decision rules

- **Memory over memory-impression.** The reconstruction set is read, not remembered; every continuation session starts from records and verifies against prose. Confidence without the reconstruction set is how soft resets happen.
- **The prose is the ground truth of voice.** Records describe; the text *is*. When re-entering voice, the last chapter's actual sentences are the model — its rhythm, its distance, its temperature.
- **Resume inside the obligation.** The exact point of interruption carries a debt (the mid-scene beat, the open loop); honour it before anything new. A continuation that starts fresh while a scene hangs open compounds the debt.
- **States decay plausibly, never vanish.** Emotional, physical, and knowledge states carry forward with plausible evolution — the grief of three chapters ago may have settled, but it left marks; check the records before assuming.
- **Mid-flight threads stay in motion.** The setups and plotlines that were moving when the session stopped must keep moving (or be consciously, logged-ly delayed); resumption amnesia is continuity damage.
- **Write the stop-time note for a stranger.** Every session ends with a note a cold reader (including future-you) can resume from: state, mid-flight, next beat, decisions needed. This note is the workflow's compounding asset.
- **One question, not an interview.** If resumption needs user input, ask the single most load-bearing question; infer the rest and mark inferences. Returning users want momentum.

## Gotchas

- **The soft reset** -> continuing from remembered gist: wrong weather, forgotten injury, repeated scene -> always run the reconstruction set; verify the summary against the last chapter's prose before drafting.
- **Record drift** -> the text changed outside NOVELFORGE (or a verbal decision) and records lag -> reconcile: surface the difference, prefer the text, log the reconciliation, update records.
- **Seam voice-break** -> the continuation reads in a different register than the preceding pages -> re-read the last chapter for voice before drafting; match distance, rhythm, temperature.
- **Open-loop abandonment** -> the mid-flight thread from last session quietly dropped -> check `indexes/setups.json`/`plotlines.json` at resume; advance or log a conscious delay.
- **State amnesia** -> characters' injuries/emotions/knowledge reset at the seam -> read the state records for everyone on stage; carry forward.
- **Timeline hiccups** -> resuming at "the next morning" when the last chapter was an evening and travel intervened -> check `indexes/timeline.json`; honour elapsed time.
- **The silent stop** -> session ends without a stop-time note -> always write it; the next resumption depends on it.

## Verification

- **Automated (after the session's drafting):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/validate-project.py <project-dir>
  ```
  Zero new violations; indexes synced with the new text; chapter records current.
- **Manual fallback checklist:**
  - Reconstruction set read; state-of-the-novel summary built and verified against prose.
  - Drift reconciled (or the one load-bearing question asked).
  - Resume point precise; the scene's obligations identified and honoured.
  - Voice re-entered from the last chapter's actual prose; seam reads continuously.
  - All states carried: knowledge, emotional, physical, temporal.
  - Mid-flight threads advanced or consciously delayed with logging.
  - Session closed at a deliberate stopping point; stop-time note written; indexes synced; seam report delivered.

## Resources

- Read [references/resumption-brief-template.md](references/resumption-brief-template.md) when structuring the state-of-the-novel summary, the stop-time note, or the reconciliation of record drift.

## Related skills

- `$workflow-write-chapter`: Owns fresh full-chapter drafting (this workflow handles mid-flight resumption).
- `$workflow-import-manuscript`: Owns ingesting outside manuscripts that lack project memory.
- `$continuity-auditing` / `$knowledge-state-tracking`: Own the state records resumption depends on.
- `$prose-craft-composition` / `$anti-slop-craft`: Own the fresh-prose discipline of the continuation.
- `$pacing-and-tension`: Owns the momentum the continuation must re-enter.
- `$canon-management`: Owns logging reconciled decisions.
