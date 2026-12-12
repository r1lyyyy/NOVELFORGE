#!/usr/bin/env python3
"""Initialize a new persistent NOVELFORGE novel project directory from templates/novel-project/.

Standard library only (Python 3.10+). Non-destructive: refuses to overwrite an existing
non-empty target directory unless --force is explicitly provided.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_ROOT = REPO_ROOT / "templates" / "novel-project"

PROJECT_DIRS = (
    "manuscript/chapters",
    "manuscript/scenes",
    "manuscript/archived",
    "characters/active",
    "characters/absent",
    "characters/deceased",
    "characters/archive",
    "relationships",
    "plotlines",
    "events",
    "world/geography",
    "world/history",
    "world/culture",
    "world/politics",
    "world/organisations",
    "world/rules",
    "timelines",
    "research",
    "continuity",
    "outlines",
    "revisions",
    "decisions",
    "indexes",
)


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled-novel"


def init_project(
    target_dir: Path,
    title: str,
    genre: str = "unspecified",
    concept: str = "(To be developed with the user.)",
    force: bool = False,
) -> Path:
    target = target_dir.resolve()
    if target.exists() and any(target.iterdir()) and not force:
        raise FileExistsError(f"Target directory is not empty: {target} (pass --force to overwrite)")

    target.mkdir(parents=True, exist_ok=True)
    for rel in PROJECT_DIRS:
        (target / rel).mkdir(parents=True, exist_ok=True)

    slug = slugify(title)
    replacements = {
        "{{PROJECT_SLUG}}": slug,
        "{{PROJECT_TITLE}}": title,
        "{{PRIMARY_GENRE}}": genre,
        "{{CONCEPT}}": concept,
    }

    for src in sorted(TEMPLATE_ROOT.rglob("*")):
        rel = src.relative_to(TEMPLATE_ROOT)
        dst = target / rel
        if src.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix in (".md", ".json"):
            content = src.read_text(encoding="utf-8")
            for k, v in replacements.items():
                content = content.replace(k, v)
            dst.write_text(content, encoding="utf-8")
        else:
            shutil.copy2(src, dst)

    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold a persistent NOVELFORGE novel project directory.")
    parser.add_argument("target", type=Path, help="Destination directory for the novel project")
    parser.add_argument("--title", required=True, help="Working title of the novel")
    parser.add_argument("--genre", default="unspecified", help="Primary genre (or 'unspecified')")
    parser.add_argument("--concept", default="(Initial creative brief pending.)", help="One-line or paragraph concept")
    parser.add_argument("--force", action="store_true", help="Allow initializing into a non-empty directory")
    args = parser.parse_args(argv)

    try:
        out = init_project(args.target, args.title, args.genre, args.concept, force=args.force)
    except FileExistsError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(f"Initialized NOVELFORGE project '{args.title}' at {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
