# Fan-Out Audit: Partitioning & Consolidation Reference

Operational rules for `$workflow-fanout-audit`.

## Chunk sizing

- Chapter count N: chunks = min(max(2, ceil(N / 5)), 8); chapter range per chunk 3–6.
- Chunks are contiguous, chapter-boundary, non-overlapping. Boundary readers may *read* one neighbor chapter each side for carryover checks, but only *report* findings whose primary location is inside their owned span (or straddles their boundary).
- Topic-based splits (characters, world, prose) are NOT chunks — they are single-worker passes and must not be merged as if they partitioned the manuscript.

## Worker Issue shape

Every finding returned by a chunk worker:

```json
{
  "worker": "chunk-3",
  "level": "ERROR | WARNING | NOTE",
  "code": "continuity:dead-character-reappears",
  "file": "manuscript/chapters/ch-23.md",
  "chapter": 23,
  "entities": ["char-tomas-vale", "char-elena-maris"],
  "message": "...",
  "fix": "..."
}
```

Levels follow the project's canon: ERROR = breaks reader-trust (omicron-scale contradictions); WARNING = craft/continuity decay; NOTE = stylistic flag.

## Dedupe & merge

1. **Key = (code, frozenset(entities), sorted(chapter pair)).** Two findings sharing a key merge: keep the highest level, union the files, concatenate fixes.
2. **Cross-chunk detection:** any finding whose entities/chapters span two different workers is logged as `cross-chunk:true` in the report — it is evidence the partition worked.
3. **Ranking:** severity level first, then by count of downstream citations, then by chapter order. Errors that gate submission (dead characters, leaked secrets, dual locations) sort to the top.

## Merge-only whole-manuscript checks

Only the consolidator runs these — no chunk can see them:

- Full `indexes/timeline.json` ordering: any character present at two primary locations within the same or overlapping travel windows.
- `indexes/setups.json` ledger: every payoff traced to a plant; every plant either paid or consciously deferred.
- `indexes/plotlines.json`: dormancy gaps longer than the whole middle act.
- `indexes/knowledge.json`: facts known by characters whose `learned_at_order` contradicts their chapter behavior anywhere in the book.
- Run-level drift (if `outlines/write-loop.json` exists): `loop-report.py` findings.

## Report template

```markdown
# Manuscript Audit Report — <project> (<date>)

Mode: fan-out (<k> chunks / <N> chapters) + whole-manuscript layer
Chunks: ch-01..05, ch-06..11, ...

## Summary
- ERROR: <n>   WARNING: <n>   NOTE: <n>
- Cross-chunk contradictions: <n>

## Critical findings (ERROR)
1. [code] file(s) — message — fix

## Findings by severity
...

## Repair routing
- <n> findings route to $workflow-revise-chapter on ch-NN..
- Global issues (setups, timeline) route to <owning skill>.
```