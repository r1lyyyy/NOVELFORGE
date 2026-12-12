# Resumption Brief Templates

## Contents

- State-of-the-novel summary (session start)
- Stop-time note (session end)
- Drift reconciliation protocol
- Seam report (delivered to the user)

## State-of-the-novel summary (session start)

Build after reading the reconstruction set; verify against the last chapter's prose before drafting:

```markdown
## State of the Novel — <date>

**Position:** ch-14, scene 3, mid-scene (break at <exact beat>)
**Just happened:** <2–3 sentences>
**Mid-flight:** <the open loop / hanging beat — from setups+plotlines>
**On stage:** <chars + their knowledge/emotional/physical states>
**Time/place:** <story time of day, elapsed span, season, location>
**Last decisions:** <from change-log/decisions — anything binding>
**Open questions:** <any user decisions pending>
```

Verification rule: every claim must trace to a record *or* the prose itself; if the two disagree, run the drift protocol before drafting.

## Stop-time note (session end)

Written for a cold reader (including future sessions):

```markdown
## Session Note — <date>

**Wrote:** ch-14 scene 3 → ch-14 scene 5 (words: n)
**Stopped at:** <exact beat — e.g., "she picks up the letter; has not read it">
**Now mid-flight:** <threads in motion: loop A advancing, loop B delayed (logged)>
**States to carry:** <emotional/physical/knowledge deltas this session created>
**Next recommended beat:** <one line>
**Decisions needed:** <user questions, if any>
```

Rules: the note is written even for short sessions; "stopped at" must be precise enough to resume inside the scene; deltas cite the chapters where they occurred.

## Drift reconciliation protocol

When records and prose disagree:

1. **Identify the divergence** (what the record claims vs what the text shows).
2. **Check dates:** which was recorded later? A record updated after the text usually reflects a decision; a stale record usually reflects missed sync.
3. **Prefer the prose** for established facts (voice, events, states) — the text is canon for what happened.
4. **Prefer newer decisions** for *intent* (an explicitly logged decision may redirect future writing even if prose hasn't caught up).
5. **If genuinely ambiguous and load-bearing:** ask the user one precise question ("Chapter 14 shows rain; records say clear — which stands for the next scene?").
6. **Log the reconciliation** in the change log; update the stale records; proceed.

## Seam report (delivered to the user)

Close every continuation session with:

```markdown
**Continuation delivered:** ch-14 scenes 3–5 (<n> words)

**Where you are now:** <one paragraph — the post-session state>

**Threads in motion:** <loop A: ...; loop B: ...>
**Carried states:** <what changed emotionally/physically for whom>
**Flags:** <continuity risks noticed; decisions needed; recommended next beat>
```

The seam report keeps the user oriented without requiring them to reread; it is the human-facing twin of the stop-time note.
