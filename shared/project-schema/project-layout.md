# Novel Project Layout & Memory Contract

Every NOVELFORGE novel lives in a self-contained directory using plain Markdown for human-readable records and synchronized JSON files in `indexes/` for deterministic machine auditing.

## Directory layout

```text
<novel-slug>/
├── PROJECT.md                # Metadata, genre, active creative mode, current chapter pointer
├── CREATIVE-BRIEF.md         # Original user concept and intent (never silently overwritten)
├── CANON.md                  # High-level immutable canon facts and canon-hierarchy rules
├── STYLE-GUIDE.md            # POV, tense, voice fingerprint, diction boundaries, anti-slop rules
├── STORY-BIBLE.md            # Human-readable narrative index and high-level world/cast overview
├── manuscript/
│   ├── chapters/             # ch-001.md, ch-002.md ... (YAML header + prose)
│   ├── scenes/               # Optional scene-level drafts or cards (sc-001-01.md)
│   └── archived/             # Superseded drafts preserved with date/change ID
├── characters/
│   ├── active/               # planned, unintroduced, introduced, active, injured
│   ├── absent/               # missing, absent, captured, presumed_dead, retired, departed, unknown
│   ├── deceased/             # confirmed_dead (never deleted)
│   └── archive/              # Retconned-out or pre-merge historical records
├── relationships/            # rel-*.md (independent of character files)
├── plotlines/                # plot-*.md (with lifecycle status & dependencies)
├── events/                   # evt-*.md (canonical narrative events & consequence ledgers)
├── world/
│   ├── geography/            # loc-*.md (places, climate, terrain, transit)
│   ├── history/              # Historical periods, wars, founding events
│   ├── culture/              # Languages, religions, customs, everyday material life
│   ├── politics/             # Governments, laws, economies, institutions
│   ├── organisations/        # org-*.md (factions, guilds, agencies, secret societies)
│   └── rules/                # rule-*.md (magic, tech, supernatural constraints)
├── timelines/                # master-timeline.md + parallel/historical tracks
├── research/                 # res-*.md (with 5-tier epistemic ratings & sources)
├── continuity/               # Audit reports and manual review notes
├── outlines/                 # Optional structural roadmaps (never mandatory)
├── revisions/                # change-log.md, chg-*.md impact records, editorial memos
├── decisions/                # dec-*.md (user-approved creative & canon decisions)
└── indexes/
    ├── characters.json
    ├── relationships.json
    ├── plotlines.json
    ├── events.json
    ├── locations.json
    ├── timeline.json
    ├── knowledge.json
    ├── setups.json
    └── world-rules.json
```

## Stable identifier rules

| Prefix | Entity | Example |
|--------|--------|---------|
| `char-` | Character | `char-marcus-hale` |
| `rel-` | Relationship | `rel-elena-marcus` |
| `plot-` | Plotline / subplot | `plot-missing-ledger` |
| `evt-` | Narrative event | `evt-harbor-explosion` |
| `loc-` | Location | `loc-port-veridian` |
| `org-` | Organization / faction | `org-harbor-authority` |
| `rule-` | World rule / system | `rule-aether-exhaustion` |
| `sec-` | Secret / clue | `sec-forged-manifest` |
| `setup-` | Foreshadowing / setup | `setup-cracked-locket` |
| `ch-` | Chapter | `ch-001`, `ch-prologue` |
| `sc-` | Scene | `sc-001-01` |
| `res-` | Research dossier | `res-1990s-chicago-cpd` |
| `dec-` | User decision | `dec-001` |
| `chg-` | Change / retcon record | `chg-001` |

IDs must match `^[a-z]+-[a-z0-9]+(?:-[a-z0-9]+)*$` and **never change once assigned**. Name changes, aliases, titles, and status changes update fields inside the record while the ID stays constant.

## Context retrieval discipline

For large novels, **never bulk-load the entire project directory**. Read selectively:

1. Always check `PROJECT.md`, `CANON.md`, and `STYLE-GUIDE.md`.
2. Query only the relevant `indexes/*.json` entries for the target chapter, characters, or plotline.
3. Open only the specific Markdown records (`characters/*/char-*.md`, `relationships/rel-*.md`, neighboring `manuscript/chapters/ch-*.md`) needed for the active task.
