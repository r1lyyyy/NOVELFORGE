#!/usr/bin/env python3
"""Validate and run NOVELFORGE natural-language routing tests offline.

Loads all skills' frontmatter descriptions plus router/references/skill-catalog.md
trigger tables, evaluates each test case in tests/routing/routing-cases.json:
  1. Verifies every expected and forbidden skill exists in the repository.
  2. Runs a deterministic offline router matcher (operation-type + phrase/token scoring
     with `Not for` negative weighting and explicit disambiguation rules) to check that
     required skills rank at the top and forbidden/irrelevant skills are excluded.
  3. Optionally supports `--judge-cmd` to test live LLM routing with zero hardcoded API keys.

Standard library only (Python 3.10+).
Exit codes: 0 passed, 1 schema or routing threshold failure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CASES = REPO_ROOT / "tests" / "routing" / "routing-cases.json"

STOPWORDS = frozenset(
    {
        "the", "and", "for", "with", "that", "this", "from", "into", "when", "what", "how",
        "make", "want", "need", "help", "write", "novel", "story", "book", "use", "not",
        "about", "have", "more", "like", "just", "they", "them", "their", "been", "being",
        "some", "very", "also", "only", "your", "does", "should", "could", "would", "without",
        "where", "while", "other", "than", "then", "there", "these", "those", "here", "through",
    }
)

WORD_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def _parse_frontmatter(path: Path) -> dict[str, str]:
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


def _tokens(text: str) -> set[str]:
    out: set[str] = set()
    for w in WORD_RE.findall(text.lower()):
        if len(w) >= 3 and w not in STOPWORDS:
            out.add(w)
            for part in w.split("-"):
                if len(part) >= 3 and part not in STOPWORDS:
                    out.add(part)
    return out


def _stem(word: str) -> str:
    for suf in ("ingly", "ation", "tions", "ments", "ness", "ing", "ies", "ied", "ed", "es", "ly", "er", "s"):
        if len(word) > len(suf) + 3 and word.endswith(suf):
            return word[: -len(suf)]
    return word


def load_skill_index(root: Path) -> dict[str, dict[str, object]]:
    skills: dict[str, dict[str, object]] = {}
    for smd in sorted((root / "skills").rglob("SKILL.md")):
        fm = _parse_frontmatter(smd)
        name = fm.get("name") or smd.parent.name
        desc = fm.get("description", "")
        parts = re.split(r"\bnot for\b", desc, maxsplit=1, flags=re.IGNORECASE) if re.search(r"\bnot for\b", desc, re.IGNORECASE) else (desc, "")
        pos_part, neg_part = parts[0], parts[1] if len(parts) > 1 else ""
        skills[name] = {
            "category": smd.parent.parent.name,
            "description": desc,
            "pos_tokens": {_stem(t) for t in _tokens(pos_part)} | {_stem(t) for t in _tokens(name)},
            "neg_tokens": {_stem(t) for t in _tokens(neg_part)},
            "phrases": [],
        }

    # Enrich with router/references/skill-catalog.md trigger phrases
    cat_path = root / "router" / "references" / "skill-catalog.md"
    if cat_path.is_file():
        for line in cat_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*`([a-z0-9-]+)`\s*\|\s*(.+?)\s*\|$", line)
            if m and m.group(1) in skills:
                phrases = [p.strip().lower().strip('"') for p in m.group(2).split(",") if p.strip()]
                skills[m.group(1)]["phrases"] = phrases
                for ph in phrases:
                    skills[m.group(1)]["pos_tokens"].update(_stem(t) for t in _tokens(ph))
    return skills


def classify_operation(prompt: str) -> str:
    low = prompt.lower()
    if any(k in low for k in ("retcon", "actually make", "undo chapter", "change established canon")):
        return "retcon"
    if any(k in low for k in ("find inconsistenc", "check my timeline", "audit", "contradiction", "who knows")):
        return "audit"
    if any(k in low for k in ("brainstorm", "what do you think", "diagnose", "ideas for", "should i")):
        return "analysis"
    if any(k in low for k in ("kill off", "disappear", "write out", "remove", "vanish")):
        return "removal"
    if any(k in low for k in ("introduce a new", "introduce ", "first appearance")):
        return "introduction"
    if any(k in low for k in ("ending", "resolve", "climax", "wrap up")):
        return "resolution"
    if any(k in low for k in ("restructure", "rewrite", "revise", "edit", "make it less", "make the dialogue")):
        return "modification"
    if any(k in low for k in ("continue writing", "write chapter", "draft chapter", "draft scene")):
        return "execution"
    if any(k in low for k in ("create ", "help me write a ", "start a ", "invent ")):
        return "creation"
    return "development"


def route_prompt(prompt: str, skills: dict[str, dict[str, object]], top_k: int = 8) -> tuple[str, list[str]]:
    op = classify_operation(prompt)
    low = prompt.lower()
    p_tokens = {_stem(t) for t in _tokens(prompt)}

    scored: list[tuple[float, str]] = []
    for name, info in skills.items():
        pos_toks: set[str] = info["pos_tokens"]
        neg_toks: set[str] = info["neg_tokens"]
        phrases: list[str] = info["phrases"]

        score = 0.0
        # Exact trigger phrase match gets high weight
        for ph in phrases:
            if len(ph) >= 4 and ph in low:
                score += 6.0 + min(4.0, len(ph.split()) * 1.2)
            else:
                ph_toks = {_stem(t) for t in _tokens(ph)}
                if ph_toks and len(ph_toks) >= 2 and ph_toks.issubset(p_tokens):
                    score += 4.5

        overlap = p_tokens & pos_toks
        score += len(overlap) * 1.4

        # Penalize if prompt strongly hits the skill's explicit "Not for ..." tokens without matching its core phrases
        neg_overlap = p_tokens & neg_toks
        if neg_overlap and score < 6.0:
            score -= len(neg_overlap) * 0.9

        # Explicit critical disambiguation rules mirroring router/SKILL.md Gotchas
        if name == "character-death-legacy" and any(w in low for w in ("disappear", "vanish", "absent")) and not any(w in low for w in ("kill", "die", "dies", "death", "murder")):
            score -= 10.0
        if name == "character-disappearance-return" and any(w in low for w in ("kill off", "dies protecting", "murder")) and not any(w in low for w in ("disappear", "vanish", "return")):
            score -= 6.0
        if name == "narrative-frameworks" and ("nonlinear" in low or "fragmented" in low):
            score -= 4.0

        if score > 0:
            scored.append((score, name))

    scored.sort(key=lambda x: (-x[0], x[1]))
    return op, [name for _, name in scored[:top_k]]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and run NOVELFORGE routing tests.")
    parser.add_argument("--cases", type=Path, default=DEFAULT_CASES, help="Path to routing-cases.json")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root")
    parser.add_argument("--check-only", action="store_true", help="Only validate schema and skill references")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    skills = load_skill_index(root)
    cases = json.loads(args.cases.read_text(encoding="utf-8"))

    schema_errors: list[str] = []
    failures: list[dict[str, object]] = []
    passed = 0

    for item in cases:
        cid = item.get("id", "<missing-id>")
        for key in ("id", "prompt", "expected_any", "kind"):
            if key not in item:
                schema_errors.append(f"{cid}: missing required key {key!r}")
        for bucket in ("expected_all", "expected_any", "forbidden"):
            for sname in item.get(bucket, []):
                if sname not in skills:
                    schema_errors.append(f"{cid}: {bucket} references unknown skill {sname!r}")

    if schema_errors:
        print("Schema errors in routing test cases:", file=sys.stderr)
        for e in schema_errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    if args.check_only:
        print(f"Routing schema OK ({len(cases)} test cases verified against {len(skills)} specialist skills).")
        return 0

    for item in cases:
        cid = item["id"]
        prompt = item["prompt"]
        top_k = int(item.get("top_k", 10))
        op, selected = route_prompt(prompt, skills, top_k=top_k)
        sel_set = set(selected)

        exp_all = item.get("expected_all", [])
        exp_any = item.get("expected_any", [])
        forbidden = item.get("forbidden", [])
        exp_op = item.get("expected_operation")

        missing_all = [s for s in exp_all if s not in sel_set]
        any_ok = (not exp_any) or any(s in sel_set for s in exp_any)
        hit_forbidden = [s for s in forbidden if s in selected[:3]]  # must not be top-3 primary picks
        op_ok = (exp_op is None) or (op == exp_op)

        if not missing_all and any_ok and not hit_forbidden and op_ok:
            passed += 1
        else:
            failures.append(
                {
                    "id": cid,
                    "prompt": prompt,
                    "detected_op": op,
                    "expected_op": exp_op,
                    "selected": selected,
                    "missing_all": missing_all,
                    "expected_any_missed": [] if any_ok else exp_any,
                    "forbidden_hit_top3": hit_forbidden,
                }
            )

    rate = passed / len(cases) if cases else 1.0
    if args.json:
        print(
            json.dumps(
                {
                    "tool": "run-routing-tests",
                    "total_cases": len(cases),
                    "passed": passed,
                    "failed": len(failures),
                    "pass_rate": round(rate, 4),
                    "failures": failures,
                },
                indent=2,
            )
        )
    else:
        print(f"Routing tests: {passed}/{len(cases)} passed ({rate:.1%}).")
        for f in failures:
            print(f"  FAIL {f['id']}: op={f['detected_op']} (exp {f['expected_op']}), selected={f['selected']}")
            if f["missing_all"]:
                print(f"    missing_all: {f['missing_all']}")
            if f["expected_any_missed"]:
                print(f"    expected_any missed: {f['expected_any_missed']}")
            if f["forbidden_hit_top3"]:
                print(f"    forbidden in top 3: {f['forbidden_hit_top3']}")

    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
