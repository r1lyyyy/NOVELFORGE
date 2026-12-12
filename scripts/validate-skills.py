#!/usr/bin/env python3
"""Validate NOVELFORGE skills, resources, routing, catalogs, and plugin manifests.

Standard library only (Python 3.10+). Runs offline locally and in CI.
Exit codes: 0 passed, 1 errors (or warnings with --strict).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CODE_PATH_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
HTML_SRC_RE = re.compile(r"\bsrc=[\"']([^\"']+)[\"']")
YAML_VALUE_RE = re.compile(r'^\s{2}([a-z_]+):\s*["\'](.*)["\']\s*$')
NOT_FOR_RE = re.compile(r"\bnot for\b", re.IGNORECASE)
GOTCHAS_RE = re.compile(r"^##\s+Gotchas\s*$", re.MULTILINE)
CONTENTS_HEADING_RE = re.compile(
    r"^(?:#{1,6}\s*(?:table of )?contents\s*$|\*\*(?:table of )?contents:?\*\*|(?:table of )?contents:)",
    re.IGNORECASE,
)
ANCHOR_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+\[[^\]]+\]\(#[^)]+\)")

MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_LINES = 500
LONG_REFERENCE_LINES = 100
CONTENTS_WINDOW = 30
ALLOWED_FRONTMATTER = frozenset({"name", "description"})
ALLOWED_SKILL_ENTRIES = frozenset({"SKILL.md", "agents", "assets", "references", "scripts"})
REPO_ROOT = Path(__file__).resolve().parent.parent

SKILL_CATEGORIES = (
    "foundations",
    "characters",
    "relationships",
    "plot",
    "structure",
    "worldbuilding",
    "prose",
    "dialogue",
    "research",
    "continuity",
    "literary-techniques",
    "editing",
    "genre",
    "publishing",
    "workflows",
)

EXCLUDED_DIRS = frozenset(
    {
        ".git",
        ".cache",
        ".tmp",
        ".venv",
        "venv",
        "__pycache__",
        "node_modules",
        "dist",
        "build",
        "scratch",
    }
)


def find_skill_files(root: Path = REPO_ROOT) -> list[Path]:
    files = sorted((root / "skills").rglob("SKILL.md")) if (root / "skills").is_dir() else []
    router = root / "router" / "SKILL.md"
    if router.is_file():
        files.append(router)
    return files


def split_frontmatter(text: str) -> tuple[dict[str, str] | None, int]:
    """Parse flat fields and folded/block scalars from YAML frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0

    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), None)
    if end is None:
        return None, 0

    fields: dict[str, str] = {}
    key_re = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
    i = 1
    while i < end:
        raw = lines[i]
        if not raw.strip() or raw.lstrip().startswith("#") or raw[:1] in (" ", "\t"):
            i += 1
            continue
        match = key_re.match(raw)
        if not match:
            i += 1
            continue
        key, inline = match.group(1), match.group(2).strip()
        if key in fields:
            fields[f"__duplicate__{key}"] = ""
        if inline in {">", "|", ">-", "|-", ">+", "|+"}:
            block: list[str] = []
            i += 1
            while i < end and (not lines[i].strip() or lines[i][:1] in (" ", "\t")):
                if lines[i].strip():
                    block.append(lines[i].strip())
                i += 1
            fields[key] = " ".join(block).strip()
            continue
        fields[key] = inline.strip("\"'")
        i += 1
    return fields, end + 1


def _display(path: Path, root: Path = REPO_ROOT) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _without_fenced_code(text: str) -> str:
    kept: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        stripped = line.lstrip()
        marker = "```" if stripped.startswith("```") else "~~~" if stripped.startswith("~~~") else None
        if marker:
            fence = None if fence == marker else marker if fence is None else fence
            continue
        if fence is None:
            kept.append(line)
    return "\n".join(kept)


def _local_link_target(target: str) -> str | None:
    link = target.strip().strip("<>").split("#", 1)[0].split("?", 1)[0]
    if not link or link.startswith(("http://", "https://", "mailto:", "#")):
        return None
    if "/" not in link and not link.startswith(".") and Path(link).suffix == "":
        return None
    return link


def _has_contents_list(text: str) -> bool:
    head = text.splitlines()[:CONTENTS_WINDOW]
    if any(CONTENTS_HEADING_RE.match(line.strip()) for line in head):
        return True
    return sum(1 for line in head if ANCHOR_ITEM_RE.match(line)) >= 3


def validate_openai_yaml(skill_dir: Path, skill_name: str, root: Path = REPO_ROOT) -> list[str]:
    path = skill_dir / "agents" / "openai.yaml"
    if not path.exists():
        return []
    rel = _display(path, root)
    text = path.read_text(encoding="utf-8")
    if not text.startswith("interface:\n"):
        return [f"{rel}: must start with 'interface:'"]

    values = {m.group(1): m.group(2) for m in map(YAML_VALUE_RE.match, text.splitlines()) if m}
    errors: list[str] = []
    required = {"display_name", "short_description", "default_prompt"}
    missing = sorted(required - values.keys())
    if missing:
        errors.append(f"missing interface field(s): {', '.join(missing)}")
    short = values.get("short_description", "")
    if short and not 25 <= len(short) <= 64:
        errors.append(f"short_description is {len(short)} chars (must be 25-64)")
    prompt = values.get("default_prompt", "")
    if prompt and f"${skill_name}" not in prompt:
        errors.append(f"default_prompt must mention ${skill_name}")
    return [f"{rel}: {err}" for err in errors]


def skill_warnings(path: Path, text: str, description: str, root: Path = REPO_ROOT) -> list[str]:
    rel = _display(path, root)
    warnings: list[str] = []
    is_router = path.resolve() == (root / "router" / "SKILL.md").resolve()
    if description and not is_router and not NOT_FOR_RE.search(description):
        warnings.append(f"{rel}: description has no 'Not for ...' clause naming the neighbouring skill")
    if not GOTCHAS_RE.search(_without_fenced_code(text)):
        warnings.append(f"{rel}: no '## Gotchas' heading")

    references = path.parent / "references"
    if not references.is_dir():
        return warnings
    for ref in sorted(references.rglob("*.md")):
        ref_rel = _display(ref, root)
        ref_text = ref.read_text(encoding="utf-8")
        line_count = len(ref_text.splitlines())
        if line_count > LONG_REFERENCE_LINES and not _has_contents_list(ref_text):
            warnings.append(
                f"{ref_rel}: {line_count} lines but no contents list in the first {CONTENTS_WINDOW} lines"
            )
        linked: set[str] = set()
        for target in MD_LINK_RE.findall(_without_fenced_code(ref_text)):
            link = _local_link_target(target)
            if link is None:
                continue
            resolved = (ref.parent / link).resolve()
            if resolved == ref.resolve() or resolved.suffix != ".md" or not resolved.exists():
                continue
            if resolved.is_relative_to(references.resolve()):
                linked.add(_display(resolved, root))
        for other in sorted(linked):
            warnings.append(f"{ref_rel}: links to another reference ({other}); link both from SKILL.md instead")
    return warnings


def validate_file(path: Path, root: Path = REPO_ROOT) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    rel = _display(path, root)
    text = path.read_text(encoding="utf-8")

    line_count = len(text.splitlines())
    if line_count >= MAX_LINES:
        errors.append(f"file is {line_count} lines (must be < {MAX_LINES})")

    fields, _ = split_frontmatter(text)
    if fields is None:
        return [f"{rel}: missing or malformed YAML frontmatter"], []

    for key in sorted(k.removeprefix("__duplicate__") for k in fields if k.startswith("__duplicate__")):
        errors.append(f"duplicate frontmatter key: {key!r}")
    actual_keys = {k for k in fields if not k.startswith("__duplicate__")}
    extra = sorted(actual_keys - ALLOWED_FRONTMATTER)
    missing = sorted(ALLOWED_FRONTMATTER - actual_keys)
    if extra:
        errors.append(f"non-portable frontmatter field(s): {', '.join(extra)}")
    if missing:
        errors.append(f"missing frontmatter field(s): {', '.join(missing)}")

    name = fields.get("name", "")
    if name:
        if len(name) > MAX_NAME:
            errors.append(f"'name' is {len(name)} chars (max {MAX_NAME})")
        if not NAME_RE.fullmatch(name):
            errors.append("'name' must use lowercase letters, digits, and single hyphens")
        if name != path.parent.name:
            errors.append(f"'name' = {name!r} must equal folder name {path.parent.name!r}")

    description = fields.get("description", "")
    if not description:
        errors.append("'description' is missing or empty")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"'description' is {len(description)} chars (max {MAX_DESCRIPTION})")
    elif "<" in description or ">" in description:
        errors.append("'description' must not contain angle brackets")

    unexpected = sorted(
        entry.name
        for entry in path.parent.iterdir()
        if entry.name not in ALLOWED_SKILL_ENTRIES and not entry.name.startswith(".")
    )
    if unexpected:
        errors.append(f"unexpected skill-root entry/entries: {', '.join(unexpected)}")

    body_no_code = _without_fenced_code(text)
    targets = set(MD_LINK_RE.findall(body_no_code)) | set(CODE_PATH_RE.findall(body_no_code))
    for target in sorted(targets):
        link = _local_link_target(target)
        if link is None:
            continue
        # Allow backticked repo-root script paths like scripts/continuity-audit.py if not inside skill
        if target.startswith("scripts/") and (root / target).exists():
            continue
        resolved = (path.parent / link).resolve()
        if not resolved.exists():
            errors.append(f"local resource link does not resolve: {target!r}")
        elif not resolved.is_relative_to(path.parent.resolve()):
            errors.append(f"local link escapes skill directory (breaks standalone install): {target!r}")

    # Check category placement
    is_router = path.resolve() == (root / "router" / "SKILL.md").resolve()
    if not is_router:
        rel_parts = path.relative_to(root).parts
        if len(rel_parts) != 4 or rel_parts[0] != "skills" or rel_parts[1] not in SKILL_CATEGORIES:
            errors.append(f"skill must live at skills/<valid-category>/<name>/SKILL.md (found {rel})")

    errors.extend(err.removeprefix(f"{rel}: ") for err in validate_openai_yaml(path.parent, name, root))
    warnings = skill_warnings(path, text, description, root)
    return [f"{rel}: {err}" for err in errors], warnings


def validate_unique_names(files: list[Path], root: Path = REPO_ROOT) -> list[str]:
    paths_by_name: dict[str, list[Path]] = {}
    for path in files:
        fields, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if fields and fields.get("name"):
            paths_by_name.setdefault(fields["name"], []).append(path)
    errors: list[str] = []
    for name, paths in sorted(paths_by_name.items()):
        if len(paths) > 1:
            locs = ", ".join(_display(p, root) for p in paths)
            errors.append(f"duplicate skill name {name!r}: {locs}")
    return errors


def validate_json_files(root: Path = REPO_ROOT) -> list[str]:
    errors: list[str] = []
    for folder in ("skills", "shared", "templates"):
        base = root / folder
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.json")):
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"{_display(path, root)}: invalid JSON: {exc}")
    return errors


def validate_markdown_links(root: Path = REPO_ROOT) -> list[str]:
    errors: list[str] = []
    for path in sorted(root.rglob("*.md")):
        rel_parts = path.relative_to(root).parts
        if any(part in EXCLUDED_DIRS for part in rel_parts):
            continue
        if rel_parts[0] in ("templates", "tests"):
            continue  # template placeholders and test fixtures may link to synthetic novel paths
        text = _without_fenced_code(path.read_text(encoding="utf-8"))
        text = re.sub(r"`[^`]*`", "", text)
        targets = set(MD_LINK_RE.findall(text)) | set(HTML_SRC_RE.findall(text))
        for target in sorted(targets):
            link = _local_link_target(target)
            if link is None:
                continue
            resolved = (path.parent / link).resolve()
            if not resolved.exists():
                errors.append(f"{_display(path, root)}: local link does not resolve: {target!r}")
    return errors


def validate_marketplace(files: list[Path], root: Path = REPO_ROOT) -> list[str]:
    path = root / ".claude-plugin" / "marketplace.json"
    if not path.is_file():
        return [f"{_display(path, root)}: missing plugin marketplace manifest"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{_display(path, root)}: cannot load manifest: {exc}"]

    errors: list[str] = []
    plugins = data.get("plugins")
    if not isinstance(plugins, list):
        return [f"{_display(path, root)}: 'plugins' must be a list"]

    by_name: dict[str, set[str]] = {}
    for plugin in plugins:
        plugin_name = plugin.get("name", "<unnamed>")
        if plugin.get("source") == "./" and plugin.get("strict") is not False:
            errors.append(f"{_display(path, root)}: plugin {plugin_name!r} must set strict=false")
        skill_paths = plugin.get("skills", [])
        if len(skill_paths) != len(set(skill_paths)):
            errors.append(f"{_display(path, root)}: plugin {plugin_name!r} has duplicate skill paths")
        by_name[plugin_name] = set(skill_paths)
        for sp in skill_paths:
            target = (root / sp).resolve()
            if not (target / "SKILL.md").is_file():
                errors.append(f"{_display(path, root)}: plugin {plugin_name!r} points to missing skill {sp!r}")

    expected_all = {f"./{p.parent.relative_to(root).as_posix()}" for p in files}
    if by_name.get("novelforge") != expected_all:
        missing = sorted(expected_all - by_name.get("novelforge", set()))
        extra = sorted(by_name.get("novelforge", set()) - expected_all)
        errors.append(f"{_display(path, root)}: 'novelforge' bundle mismatch; missing={missing}, extra={extra}")

    if by_name.get("router") != {"./router"}:
        errors.append(f"{_display(path, root)}: 'router' bundle must contain only ./router")

    for category in SKILL_CATEGORIES:
        expected = {
            f"./{p.parent.relative_to(root).as_posix()}"
            for p in files
            if p.parent.parent.relative_to(root).as_posix() == f"skills/{category}"
        }
        if by_name.get(category) != expected:
            errors.append(f"{_display(path, root)}: bundle {category!r} does not exactly match skills/{category}")
    return errors


def validate_router_and_catalog(files: list[Path], root: Path = REPO_ROOT) -> list[str]:
    errors: list[str] = []
    catalog_path = root / "router" / "references" / "skill-catalog.md"
    if not catalog_path.is_file():
        errors.append(f"{_display(catalog_path, root)}: missing router skill catalog")
        return errors

    catalog_text = catalog_path.read_text(encoding="utf-8")
    all_names = {p.parent.name for p in files if p.parent.name != "router"}
    for name in sorted(all_names):
        if f"`{name}`" not in catalog_text:
            errors.append(f"{_display(catalog_path, root)}: missing routed skill `{name}`")

    # Also ensure router catalog does not list nonexistent skills
    catalog_listed = set(re.findall(r"^\|\s*`([a-z0-9-]+)`\s*\|", catalog_text, re.MULTILINE))
    for phantom in sorted(catalog_listed - all_names):
        errors.append(f"{_display(catalog_path, root)}: references nonexistent skill `{phantom}`")

    # Verify $skill-name references inside SKILL.md files point to real skills
    valid_refs = all_names | {"router"}
    for path in files:
        body = _without_fenced_code(path.read_text(encoding="utf-8"))
        for ref in sorted(set(re.findall(r"`\$([a-z0-9-]+)`", body))):
            if ref not in valid_refs:
                errors.append(f"{_display(path, root)}: references unknown skill `${ref}`")

    count = len(all_names)
    readme_path = root / "README.md"
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        if f"{count} specialist skills" not in readme and f"{count} skills" not in readme:
            errors.append(f"{_display(readme_path, root)}: must state current count ({count} specialist skills)")
    else:
        errors.append("README.md: missing repository README")

    docs_catalog = root / "docs" / "SKILL-CATALOG.md"
    if docs_catalog.is_file():
        dc_text = docs_catalog.read_text(encoding="utf-8")
        for name in sorted(all_names):
            if f"`{name}`" not in dc_text:
                errors.append(f"{_display(docs_catalog, root)}: missing skill `{name}`")
    else:
        errors.append("docs/SKILL-CATALOG.md: missing generated skill catalog")
    return errors


def run_validation(root: Path = REPO_ROOT) -> dict[str, object]:
    files = find_skill_files(root)
    errors: list[str] = []
    warnings: list[str] = []
    if not files:
        errors.append("No SKILL.md files found.")
    else:
        for path in files:
            fe, fw = validate_file(path, root)
            errors.extend(fe)
            warnings.extend(fw)
        errors.extend(validate_unique_names(files, root))
        errors.extend(validate_json_files(root))
        errors.extend(validate_markdown_links(root))
        errors.extend(validate_marketplace(files, root))
        errors.extend(validate_router_and_catalog(files, root))
    return {
        "tool": "validate-skills",
        "schema": 1,
        "root": str(root),
        "skills_checked": len(files),
        "specialist_skills": max(0, len(files) - (1 if (root / "router" / "SKILL.md").is_file() else 0)),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate NOVELFORGE skills, resources, routing, catalogs, and manifests.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root to validate")
    parser.add_argument("--strict", action="store_true", help="Fail when warnings are present")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args(argv)

    result = run_validation(args.root.resolve())
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"Validated {result['skills_checked']} skill file(s) "
            f"({result['specialist_skills']} specialist + router) and repository wiring."
        )
        if result["warnings"]:
            print()
            for w in result["warnings"]:
                print(f"WARNING: {w}")
            print(f"{result['warning_count']} warning(s)." + ("" if args.strict else " Run with --strict to fail on them."))
        if result["errors"]:
            print(f"\nFAILED - {result['error_count']} problem(s):")
            for err in result["errors"]:
                print(f"  - {err}")
        elif result["warnings"] and args.strict:
            print("\nFAILED - warnings are errors under --strict.")
        else:
            print("All checks passed.")

    if result["error_count"] > 0 or (args.strict and result["warning_count"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
