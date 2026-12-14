#!/usr/bin/env python3
"""Initialize a persistent NOVELFORGE multi-book series directory and register volumes.

Standard library only (Python 3.10+). Non-destructive: refuses to overwrite an existing
non-empty target directory unless --force is explicitly provided.
Exit codes: 0 success, 2 invalid usage / existing non-empty target.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_ROOT = REPO_ROOT / "templates" / "series-project"

SERIES_DIRS = (
    "books",
    "indexes",
    "world-shared",
    "continuity",
    "decisions",
    "outlines",
)


def _load_init_project():
    spec = importlib.util.spec_from_file_location("init_project", REPO_ROOT / "scripts" / "init-project.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.init_project


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled-series"


def register_book(
    series_dir: Path,
    book_path: Path,
    volume: int,
    title: str,
    chronology_mode: str = "sequential",
    status: str = "planning",
) -> dict[str, object]:
    manifest_path = series_dir / "indexes" / "series-manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Missing series manifest: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    books = manifest.setdefault("books", [])
    rel_path = book_path.resolve().relative_to(series_dir.resolve()).as_posix()
    book_id = f"book-{volume:02d}"
    entry = {
        "id": book_id,
        "volume": volume,
        "title": title,
        "path": rel_path,
        "status": status,
        "chronology_mode": chronology_mode,
    }
    books = [b for b in books if b.get("id") != book_id and b.get("path") != rel_path]
    books.append(entry)
    books.sort(key=lambda b: (int(b.get("volume", 999)), str(b.get("id", ""))))
    manifest["books"] = books
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return entry


def init_series(
    target_dir: Path,
    title: str,
    genre: str = "unspecified",
    concept: str = "(Series premise pending.)",
    planned_books: int = 3,
    scaffold_books: int = 0,
    force: bool = False,
) -> Path:
    target = target_dir.resolve()
    if target.exists() and any(target.iterdir()) and not force:
        raise FileExistsError(f"Target directory is not empty: {target} (pass --force to overwrite)")

    target.mkdir(parents=True, exist_ok=True)
    for rel in SERIES_DIRS:
        (target / rel).mkdir(parents=True, exist_ok=True)

    slug = slugify(title)
    replacements = {
        "{{SERIES_SLUG}}": slug,
        "{{SERIES_TITLE}}": title,
        "{{PRIMARY_GENRE}}": genre,
        "{{CONCEPT}}": concept,
        "{{PLANNED_BOOKS}}": str(max(1, planned_books)),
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

    if scaffold_books > 0:
        init_project_fn = _load_init_project()
        for vol in range(1, scaffold_books + 1):
            book_title = f"{title} — Book {vol}"
            book_dir = target / "books" / f"book-{vol:02d}"
            init_project_fn(book_dir, book_title, genre=genre, concept=concept, force=force)
            register_book(target, book_dir, volume=vol, title=book_title)

    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold a NOVELFORGE multi-book series workspace.")
    parser.add_argument("target", type=Path, help="Destination directory for the series")
    parser.add_argument("--title", required=True, help="Working title of the series")
    parser.add_argument("--genre", default="unspecified", help="Primary genre")
    parser.add_argument("--concept", default="(Series premise pending.)", help="Series premise")
    parser.add_argument("--planned-books", type=int, default=3, help="Total planned volumes (default: 3)")
    parser.add_argument(
        "--scaffold-books",
        type=int,
        default=0,
        help="Immediately initialize N volume directories under books/book-XX",
    )
    parser.add_argument("--force", action="store_true", help="Allow initializing into a non-empty directory")
    args = parser.parse_args(argv)

    try:
        out = init_series(
            args.target,
            title=args.title,
            genre=args.genre,
            concept=args.concept,
            planned_books=args.planned_books,
            scaffold_books=args.scaffold_books,
            force=args.force,
        )
    except FileExistsError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(f"Initialized NOVELFORGE series '{args.title}' at {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
