#!/usr/bin/env python3
"""Generate docs/SKILL-CATALOG.md and .claude-plugin/marketplace.json from skills/ and router/.

Standard library only (Python 3.10+). Supports --check mode for CI drift detection.
Exit codes: 0 up-to-date/generated, 1 drift detected under --check.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

CATEGORY_META = [
    ("foundations", "Foundations", "Concept development, brief intake, genre blending, themes, roadmaps, and series planning."),
    ("characters", "Characters", "Creation, psychology, introductions, arcs, voice, secrets, physical state, absence/return, death/legacy, POV reliability, and emotional realism."),
    ("relationships", "Relationships", "Independent relationship records, organic evolution, betrayals, power imbalances, and group/triangle dynamics."),
    ("plot", "Plot & Narrative Events", "Plot architecture, multi-strand braiding, mystery/suspense, twists, setups/payoffs, narrative consequences, climaxes/endings, and scene intelligence."),
    ("structure", "Structure & Pacing", "Optional frameworks, nonlinear/experimental forms, multi-POV design, pacing/tension, and reader experience diagnostics."),
    ("worldbuilding", "Worldbuilding", "Geography/places, history/lore, society/culture, politics/economy, fictional systems/rules, and world consistency."),
    ("prose", "Prose & Anti-Slop", "Prose composition, narrative voice, atmosphere/tone, anti-slop craft, anti-AI-pattern revision, and voice differentiation."),
    ("dialogue", "Dialogue", "Natural spoken dialogue, subtext/arguments/confrontations, group staging, and dialect/multilingual speech."),
    ("research", "Research & Accuracy", "Source-verified domain research, historical period accuracy, and canon-safe integration."),
    ("continuity", "Continuity & Canon", "Canon hierarchy governance, continuity auditing, character knowledge tracking, timeline chronology, and change-impact analysis."),
    ("literary-techniques", "Literary Techniques", "Imagery/metaphor/symbolism, irony/ambiguity/restraint, interiority/free indirect discourse, and narrative framing/intertext."),
    ("editing", "Editing & Revision", "Developmental/structural edit, line/prose edit, copyedit/proofread, targeted scene/chapter revision, manuscript audits, and revision planning."),
    ("genre", "Genre Specialists", "Dedicated craft, reader promises, and pitfalls across 37+ genres and subgenres."),
    ("publishing", "Publishing & Preparation", "Manuscript formatting/ebook/print prep, pitch/synopsis/blurbs, query packages, publishing strategy, and series bible production."),
    ("workflows", "End-to-End Workflows", "Orchestrated pipelines for starting, continuing, drafting chapters, character lifecycles, revising chapters, importing manuscripts, and completing novels."),
]


def parse_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
    if end is None:
        return {}
    fields: dict[str, str] = {}
    i = 1
    while i < end:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        k, val = m.group(1), m.group(2).strip()
        if val in {">", "|", ">-", "|-", ">+", "|+"}:
            block = []
            i += 1
            while i < end and (not lines[i].strip() or lines[i][:1] in (" ", "\t")):
                if lines[i].strip():
                    block.append(lines[i].strip())
                i += 1
            fields[k] = " ".join(block).strip()
            continue
        fields[k] = val.strip("\"'")
        i += 1
    return fields


def collect_skills(root: Path) -> tuple[dict[str, str], dict[str, list[dict[str, str]]]]:
    router_fm = parse_frontmatter(root / "router" / "SKILL.md")
    by_cat: dict[str, list[dict[str, str]]] = {slug: [] for slug, _, _ in CATEGORY_META}
    for slug, _, _ in CATEGORY_META:
        cat_dir = root / "skills" / slug
        if not cat_dir.is_dir():
            continue
        for skill_md in sorted(cat_dir.glob("*/SKILL.md")):
            fm = parse_frontmatter(skill_md)
            name = fm.get("name") or skill_md.parent.name
            desc = fm.get("description", "")
            by_cat[slug].append(
                {
                    "name": name,
                    "description": desc,
                    "path": skill_md.parent.relative_to(root).as_posix(),
                }
            )
    return router_fm, by_cat


def render_catalog_md(router_fm: dict[str, str], by_cat: dict[str, list[dict[str, str]]]) -> str:
    total_spec = sum(len(v) for v in by_cat.values())
    lines = [
        "# NOVELFORGE Skill Catalog",
        "",
        f"Auto-generated catalog of the **Master Router** plus all **{total_spec} specialist skills** ({total_spec + 1} skills total) across {len(CATEGORY_META)} categories.",
        "",
        "## Summary by category",
        "",
        "| Category | Directory | Count | Scope |",
        "|----------|-----------|------:|-------|",
    ]
    for slug, title, summary in CATEGORY_META:
        anchor = re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")
        lines.append(f"| [{title}](#{anchor}) | `skills/{slug}/` | {len(by_cat[slug])} | {summary} |")

    lines.extend(
        [
            "",
            "## Master Router",
            "",
            "| Skill | Path | Description |",
            "|-------|------|-------------|",
            f"| `router` | [`router/SKILL.md`](../router/SKILL.md) | {router_fm.get('description', '')} |",
            "",
        ]
    )

    for slug, title, summary in CATEGORY_META:
        lines.append(f"## {title}")
        lines.append("")
        lines.append(summary)
        lines.append("")
        lines.append("| Skill | Path | Description |")
        lines.append("|-------|------|-------------|")
        for item in by_cat[slug]:
            rel_link = f"../{item['path']}/SKILL.md"
            desc = item["description"].replace("|", "\\|")
            lines.append(f"| `{item['name']}` | [`{item['path']}/`]({rel_link}) | {desc} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_marketplace_json(by_cat: dict[str, list[dict[str, str]]]) -> str:
    all_paths = ["./router"]
    for slug, _, _ in CATEGORY_META:
        for item in by_cat[slug]:
            all_paths.append(f"./{item['path']}")
    total_spec = len(all_paths) - 1

    plugins = [
        {
            "name": "novelforge",
            "source": "./",
            "description": f"Complete NOVELFORGE novel-writing ecosystem: master router plus all {total_spec} specialist skills across {len(CATEGORY_META)} categories.",
            "strict": False,
            "skills": all_paths,
        },
        {
            "name": "router",
            "source": "./",
            "description": "NOVELFORGE Master Router: detects project state, operation type, creative mode, and dispatches the minimal set of novel-writing skills.",
            "strict": False,
            "skills": ["./router"],
        },
    ]
    for slug, title, summary in CATEGORY_META:
        plugins.append(
            {
                "name": slug,
                "source": "./",
                "description": f"NOVELFORGE {title}: {summary}",
                "strict": False,
                "skills": [f"./{item['path']}" for item in by_cat[slug]],
            }
        )

    manifest = {
        "name": "novelforge",
        "owner": {"name": "novelforge"},
        "metadata": {
            "description": "Modular novel-writing Agent Skills ecosystem covering concept development, characters, relationships, plotting, structure, worldbuilding, prose, anti-slop, dialogue, research, continuity, editing, genre, publishing, and workflows."
        },
        "plugins": plugins,
    }
    return json.dumps(manifest, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate docs/SKILL-CATALOG.md and .claude-plugin/marketplace.json.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root")
    parser.add_argument("--check", action="store_true", help="Verify generated files match disk without writing")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    router_fm, by_cat = collect_skills(root)
    catalog_md = render_catalog_md(router_fm, by_cat)
    marketplace_json = render_marketplace_json(by_cat)

    catalog_path = root / "docs" / "SKILL-CATALOG.md"
    mp_path = root / ".claude-plugin" / "marketplace.json"

    if args.check:
        drift = []
        if not catalog_path.is_file() or catalog_path.read_text(encoding="utf-8") != catalog_md:
            drift.append("docs/SKILL-CATALOG.md")
        if not mp_path.is_file() or mp_path.read_text(encoding="utf-8") != marketplace_json:
            drift.append(".claude-plugin/marketplace.json")
        if drift:
            print(f"DRIFT detected in: {', '.join(drift)}. Run python3 scripts/generate-catalog.py to regenerate.")
            return 1
        print("Catalog and marketplace manifest are up to date.")
        return 0

    catalog_path.parent.mkdir(parents=True, exist_ok=True)
    mp_path.parent.mkdir(parents=True, exist_ok=True)
    catalog_path.write_text(catalog_md, encoding="utf-8")
    mp_path.write_text(marketplace_json, encoding="utf-8")
    total_spec = sum(len(v) for v in by_cat.values())
    print(f"Generated docs/SKILL-CATALOG.md and .claude-plugin/marketplace.json ({total_spec} specialist skills + router).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
