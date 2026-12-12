---
name: targeted-scene-chapter-revision
description: >
  Surgically revises one specific scene or chapter without touching unrelated
  material: neighbour-aware reading, dependency tracing, minimal-diff rewriting that
  preserves established facts and voice, targeted quality checks, and a precise
  change report. Use when a user asks to change, fix, or rewrite one identified
  chapter, scene, or passage — not a whole-manuscript pass. Guards against scope
  creep into other chapters and against breaking what surrounds the target. Not for
  whole-manuscript structural work (use developmental-structural-edit), craft polish
  of larger spans (use line-and-prose-edit), or canon changes needing formal
  retcon procedure (use change-impact-analysis with canon-management).
---

# Targeted Scene & Chapter Revision

Owns the surgical strike: the user names one scene or chapter and asks for a change, and the result is that scene changed — well — with everything around it intact. Its enemies are two: under-delivery (the timid edit that doesn't accomplish what was asked) and over-delivery (the enthusiastic rewrite that remakes three neighbouring chapters nobody asked about). The discipline is minimal diff with maximal effect inside the target's boundaries.

## When to use

- When a user identifies a specific chapter/scene/passage and asks for a change: rewrite it, make it scarier, fix the argument, deepen the interiority, change the ending beat (`modification`, `execution`).
- When implementing one local piece of a larger approved plan (a structural-edit step, a reader-audit repair) (`modification`).
- When a continuity bug is localised to one scene and needs repair (`modification`).

**When not to use:** Hand off whole-manuscript passes to `$developmental-structural-edit` (structure) or `$line-and-prose-edit` (craft), canon-level changes with downstream ripples to `$change-impact-analysis` + `$canon-management`, and fresh drafting of new chapters to `$workflow-write-chapter`.

## Inputs and project memory

- **Read first:** the target text in full; the chapters immediately before and after (the neighbours define the seams); `indexes/knowledge.json` for every character present (what they know *at this point*); `indexes/timeline.json` and `indexes/characters.json` (states: injuries, location, season); `STYLE-GUIDE.md` (voice contract); relevant relationship and plotline records.
- **Write / update:** the target text (and only the target — plus seam sentences in neighbours *only if* the user approves a flagged exception); chapter record updates (word count, events, states); `revisions/change-log.md` entry; knowledge/relationship/timeline indexes if the revision moved information.
- **Never:** expand scope past the named target without explicit user approval; never let the revision contradict established canon — conflicts surface as flags, not silent fixes.

## Workflow

1. **Define the change contract.** Restate, in one sentence, what the user wants changed and what they want preserved ("the argument stays; make her crueler"; "rewrite the ending beat; the reveal stands"). Ambiguity at this step is the root of over-delivery — confirm the contract before writing if it is not explicit.
2. **Read the target plus both neighbours.** The target in full; neighbours for entry/exit conditions — what state the scene must open in (emotional carry-in, knowledge, time of day) and what state the next chapter assumes (anything the scene must still deliver). List the scene's *fixed obligations*: facts delivered, states changed, information transferred that neighbours depend on.
3. **Trace dependencies into the target.** Via `indexes/` records: which setups/plants live here (unpayable if damaged), which knowledge transfers occur, which relationship deltas register. Mark each as preserved, relocated, or (with user approval) removed. A revision that silently breaks a plant is a canon violation even if the prose got better.
4. **Revise inside the seams.** Execute the change at the smallest scope that fulfils the contract: rewrite the passage, deepen the beat, repair the argument — preserving the fixed obligations and the voice. Where the change alters a boundary (new ending beat), re-write the seam transition (the first lines of the next chapter may need a word, not a rewrite — flag any neighbour touch for approval).
5. **Re-run targeted quality checks.** Within the revised material: prose-quality pass (`$anti-slop-craft` lens + `scripts/prose-audit.py <target>`), voice fidelity check (read against the fingerprint), continuity spot-check (states, knowledge, timeline at the new text), and the contract test: does the text now do what the user asked, at the size they asked?
6. **Sync records and report.** Update chapter record and affected indexes; log the change in `revisions/change-log.md`; deliver a precise change report — what changed, what was preserved and why, what was flagged (neighbour touches, canon tensions, downstream effects), and what the user should reread.

## Craft principles and decision rules

- **The contract is the boundary.** Under-delivery fails the user quietly; over-delivery fails them loudly. When the request implies more than the target ("make this chapter land" often means an upstream plant is missing), diagnose it, tell the user, and let them expand scope — never expand silently.
- **Fixed obligations are sacred.** Every scene is load-bearing for its neighbours (information transferred, states changed, promises planted). Enumerate them before revising; verify them after. The revision may change *how* obligations are met, rarely *whether*.
- **Minimal diff, maximal effect.** Prefer sharpening existing material over replacing it: the author's sentences carry accumulated voice and callbacks; keep what works, change what the contract names. A revision readable as "the same scene, aimed" beats "a new scene, implanted".
- **Voice continuity across the seam.** The revised passage must read as the same book: same register, same fingerprints, same emotional temperature as its neighbours. Read the seam block (target + both neighbours) as one continuous experience before finishing.
- **Canon conflicts are flags, not fixes.** If fulfilling the request requires contradicting established canon (the reveal, the timeline, the knowledge state), stop at the conflict, present options (change the target to fit canon; change canon via retcon procedure), and wait. Silent reconciliation in either direction is prohibited.
- **Reports make revisions auditable.** Every targeted revision ends with a change report precise enough that the author can accept/reject individual changes — categories: rewritten, added, cut, preserved-and-why, flagged.

## Gotchas

- **Scope creep** -> "fix this scene" becoming a rewritten chapter plus retouched neighbours -> hard boundary at the named target; any neighbour touch is flagged and approved first; log temptation as a diagnosis note instead of an edit.
- **Broken plant** -> revising the scene that carried a setup the payoff depends on -> check `indexes/setups.json` for plants living in the target; preserve or relocate with approval; verify the payoff still lands.
- **Knowledge regression** -> the revision changes who learns what, but the next chapter still assumes the old state -> after revising, re-check neighbour opening assumptions against `indexes/knowledge.json`; fix transfers within the target or flag.
- **Voice seam mismatch** -> the revised passage reads in a different register than its neighbours -> read the seam block continuously; align register, rhythm, and temperature before delivering.
- **Silent canon change** -> "improving" the scene by changing a fact the rest of the book depends on -> any conflict with established canon stops the edit; present options; retcon procedure is separate (`$change-impact-analysis`).
- **Under-revision** -> timid edits that technically touch the target but don't deliver the request -> verify the contract test explicitly: state what the user asked, quote the text that now delivers it; if it doesn't, revise again rather than report failure.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/prose-audit.py <target-file>
  ```
  Zero new continuity/timeline violations; slop flags in the target reduced; only the target (plus approved seams) modified.
- **Manual fallback checklist:**
  - Change contract stated and confirmed; fixed obligations enumerated before revising.
  - Target + both neighbours read; obligations verified after revision.
  - Plants, knowledge transfers, and states in the target preserved or relocated with approval.
  - Seam block reads continuously; voice fingerprint intact.
  - Scope: only the named target touched; neighbour touches flagged and approved.
  - Records synced; change report delivered (rewritten/added/cut/preserved/flagged).

## Resources

- Read [references/surgical-revision-checklist.md](references/surgical-revision-checklist.md) when revising under tricky conditions — scene carries a major plant, neighbours are draft-unstable, the request implies upstream problems — or when structuring the change report.

## Related skills

- `$developmental-structural-edit`: Owns whole-manuscript reorganisation; this skill implements local steps.
- `$line-and-prose-edit`: Owns craft passes over larger spans without a single change contract.
- `$change-impact-analysis`: Owns dependency tracing when the target's changes ripple.
- `$canon-management`: Owns the authorization procedure when the request requires canon changes.
- `$workflow-write-chapter`: Owns fresh chapter drafting (different from revising existing).
- `$workflow-revise-chapter`: Owns the orchestrated end-to-end chapter revision pipeline this skill operates inside.
