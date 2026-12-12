#!/usr/bin/env python3
"""Deterministic anti-slop and stylistic pattern auditor for NOVELFORGE prose.

Inspects Markdown or plain-text prose files for common generic AI-writing patterns:
  - High-frequency AI-slop stock phrases and cliché bodily tells
  - Antithesis template overuse ("It wasn't X; it was Y", "Not X, but Y")
  - Formulaic profound-summary endings ("in that moment", "everything had changed")
  - Balanced three-part list (triad) overuse
  - Consecutive identical sentence openings
  - Unnaturally uniform sentence-length cadence (low variance)
  - Heavy weak-intensifier / qualifier density

NOTE: This script detects measurable surface patterns to aid literary revision.
It does NOT measure objective literary greatness and does NOT claim or guarantee
evasion of automated AI detectors.

Read-only, Python 3.10+ standard library only.
Exit codes: 0 clean, 1 issues found (or warnings under --strict), 2 invalid path.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SLOP_PHRASES = (
    "a tapestry of",
    "symphony of",
    "palpable tension",
    "unspoken weight",
    "weight of the world",
    "testament to",
    "quiet devastation",
    "a flicker of",
    "sent shivers down",
    "shiver down her spine",
    "shiver down his spine",
    "barely above a whisper",
    "breath she didn't know she was holding",
    "breath he didn't know he was holding",
    "let out a breath",
    "eyes widened",
    "jaw clenched",
    "knuckles turned white",
    "heart hammered",
    "heart pounded in",
    "silence stretched",
    "thick with unspoken",
    "pierced the silence",
    "shattered the silence",
    "etched into",
    "a stark reminder",
    "couldn't shake the feeling",
    "little did she know",
    "little did he know",
    "seemed to echo",
)

ANTITHESIS_RE = re.compile(
    r"\b(?:it wasn't|it was not|not just|not merely|not because)\b[^.!?\n]{3,90}(?:;|—|--|,)\s*(?:it was|but|only)\b",
    re.IGNORECASE,
)

PROFOUND_WRAPUP_RE = re.compile(
    r"\b(?:and in that moment|everything had changed|nothing would ever be the same|would never be the same|only time would tell|some truths are|the real battle had only just begun)\b",
    re.IGNORECASE,
)

TRIAD_RE = re.compile(
    r"\b(?:the\s+[a-z]+\s*,\s*the\s+[a-z]+\s*,\s*and\s+the\s+[a-z]+|[a-z]+ed\s*,\s*[a-z]+ed\s*,\s*and\s+[a-z]+ed)\b",
    re.IGNORECASE,
)

WEAK_INTENSIFIERS = frozenset(
    {"very", "really", "just", "suddenly", "quietly", "softly", "slightly", "seemingly", "literally", "simply", "utterly", "completely"}
)

SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'\u201c])")
WORD_RE = re.compile(r"[A-Za-z']+")


@dataclass
class Finding:
    level: str
    code: str
    file: str
    line: int | None
    message: str
    fix: str

    def as_dict(self) -> dict[str, object]:
        return {
            "code": self.code,
            "file": self.file,
            "line": self.line,
            "message": self.message,
            "fix": self.fix,
        }


def _strip_frontmatter(text: str) -> tuple[str, int]:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
        if end is not None:
            return "\n".join(lines[end + 1 :]), end + 1
    return text, 0


def audit_prose_file(path: Path, rel_name: str) -> tuple[list[Finding], dict[str, object]]:
    raw = path.read_text(encoding="utf-8")
    body, offset = _strip_frontmatter(raw)
    findings: list[Finding] = []

    lines = body.splitlines()
    prose_lines = [l for l in lines if l.strip() and not l.lstrip().startswith(("#", "<!--", ">", "|", "---"))]
    prose_text = "\n".join(prose_lines)
    words = WORD_RE.findall(prose_text.lower())
    word_count = len(words)

    if word_count < 30:
        return findings, {"file": rel_name, "word_count": word_count, "sentence_count": 0}

    # 1. Stock AI-slop phrase scan
    slop_hits = 0
    for idx, line in enumerate(lines, offset + 1):
        low = line.lower()
        for phrase in SLOP_PHRASES:
            if phrase in low:
                slop_hits += 1
                findings.append(
                    Finding(
                        "WARNING",
                        "slop-phrase",
                        rel_name,
                        idx,
                        f"Stock AI/cliché phrasing detected: {phrase!r}",
                        "Replace with a concrete sensory or behavioral observation specific to this POV character.",
                    )
                )

    # 2. Antithesis tic density
    antithesis_hits = 0
    for idx, line in enumerate(lines, offset + 1):
        for m in ANTITHESIS_RE.finditer(line):
            antithesis_hits += 1
            findings.append(
                Finding(
                    "WARNING",
                    "antithesis-tic",
                    rel_name,
                    idx,
                    f"Repeated antithesis template ('not X, but Y'): {m.group(0)[:70]!r}",
                    "State what the thing concretely IS rather than negating a foil first.",
                )
            )

    # 3. Formulaic profound wrap-up lines
    for idx, line in enumerate(lines, offset + 1):
        m = PROFOUND_WRAPUP_RE.search(line)
        if m:
            findings.append(
                Finding(
                    "WARNING",
                    "profound-wrapup",
                    rel_name,
                    idx,
                    f"Formulaic thematic summary phrase: {m.group(0)!r}",
                    "Cut the summary and end on concrete physical action, image, or unsettled dialogue.",
                )
            )

    # 4. Symmetrical triad overuse
    triads = TRIAD_RE.findall(prose_text)
    if len(triads) >= 2 and (len(triads) / max(1, word_count / 300.0)) >= 1.5:
        findings.append(
            Finding(
                "WARNING",
                "triad-overuse",
                rel_name,
                None,
                f"Detected {len(triads)} symmetrical three-part list(s) in {word_count} words (examples: {triads[:3]})",
                "Break rhythmic threes into asymmetric single specifics or pairs.",
            )
        )

    # 5. Sentence cadence & repetitive openings
    sentences = [s.strip() for s in SENT_SPLIT_RE.split(re.sub(r"\s+", " ", prose_text)) if len(WORD_RE.findall(s)) >= 2]
    lengths = [len(WORD_RE.findall(s)) for s in sentences]
    cv = 0.0
    if len(lengths) >= 8:
        mean = sum(lengths) / len(lengths)
        std = math.sqrt(sum((x - mean) ** 2 for x in lengths) / len(lengths))
        cv = std / mean if mean > 0 else 0.0
        if cv < 0.25:
            findings.append(
                Finding(
                    "WARNING",
                    "uniform-sentence-cadence",
                    rel_name,
                    None,
                    f"Unusually uniform sentence lengths across {len(lengths)} sentences (mean={mean:.1f}, CV={cv:.2f} < 0.25)",
                    "Vary sentence structures organically with short blunt beats and longer subordinate clauses where mood warrants.",
                )
            )

    # Consecutive identical first-word runs (>= 3 in a row)
    run_word = ""
    run_count = 0
    for s in sentences:
        firsts = WORD_RE.findall(s.lower())
        if not firsts:
            continue
        w0 = firsts[0]
        if w0 == run_word:
            run_count += 1
            if run_count == 3:
                findings.append(
                    Finding(
                        "WARNING",
                        "repetitive-openings",
                        rel_name,
                        None,
                        f"3+ consecutive sentences begin with {w0!r}",
                        "Vary syntactic entry points unless intentional rhetorical anaphora.",
                    )
                )
        else:
            run_word = w0
            run_count = 1

    # 6. Weak intensifier density
    weak_count = sum(1 for w in words if w in WEAK_INTENSIFIERS)
    weak_ratio = weak_count / word_count
    if word_count >= 100 and weak_ratio > 0.03:
        findings.append(
            Finding(
                "WARNING",
                "intensifier-density",
                rel_name,
                None,
                f"High weak-intensifier/qualifier rate: {weak_count}/{word_count} words ({weak_ratio:.1%})",
                "Replace qualified weak verbs/adjectives ('quietly walked', 'very angry') with precise concrete verbs and behavior.",
            )
        )

    # Escalate to ERROR only if extreme slop saturation (> 4 slop/antithesis hits per 250 words)
    saturation = (slop_hits + antithesis_hits) / max(1.0, word_count / 250.0)
    if saturation >= 4.0:
        findings.insert(
            0,
            Finding(
                "ERROR",
                "high-slop-saturation",
                rel_name,
                None,
                f"High density of stock AI-writing patterns ({slop_hits} slop phrases + {antithesis_hits} antithesis tics in {word_count} words)",
                "Perform a structural craft rewrite using anti-slop-craft and anti-ai-pattern-revision rather than word-swapping.",
            ),
        )

    metrics = {
        "file": rel_name,
        "word_count": word_count,
        "sentence_count": len(lengths),
        "sentence_length_cv": round(cv, 3),
        "slop_phrase_hits": slop_hits,
        "antithesis_hits": antithesis_hits,
        "triad_hits": len(triads),
        "weak_intensifier_rate": round(weak_ratio, 4),
    }
    return findings, metrics


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit prose files for anti-slop and uniform AI-writing patterns.")
    parser.add_argument("target", type=Path, help="Prose file (.md/.txt) or directory (e.g. manuscript/chapters)")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings too")
    parser.add_argument("--max-issues", type=int, default=0, help="Cap reported issues")
    args = parser.parse_args(argv)

    target = args.target.resolve()
    if not target.exists():
        print(f"ERROR: path does not exist: {target}", file=sys.stderr)
        return 2

    if target.is_file():
        files = [target]
        base = target.parent
    else:
        files = sorted(p for p in target.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".txt"))
        base = target

    if not files:
        print(f"ERROR: no .md or .txt files found in {target}", file=sys.stderr)
        return 2

    all_findings: list[Finding] = []
    all_metrics: list[dict[str, object]] = []
    for f in files:
        rel = f.relative_to(base).as_posix() if target.is_dir() else f.name
        ff, m = audit_prose_file(f, rel)
        all_findings.extend(ff)
        all_metrics.append(m)

    errors = [f for f in all_findings if f.level == "ERROR"]
    warnings = [f for f in all_findings if f.level == "WARNING"]
    ordered = errors + warnings
    limit = args.max_issues if args.max_issues > 0 else len(ordered)
    shown = ordered[:limit]

    note = "Surface pattern diagnostic only; combine with human literary evaluation (shared/quality-rubrics/prose-evaluation-rubric.md). No tool guarantees AI-detector evasion."
    if args.json:
        print(
            json.dumps(
                {
                    "tool": "prose-audit",
                    "schema": 1,
                    "root": str(target),
                    "files_checked": len(files),
                    "error_count": len(errors),
                    "warning_count": len(warnings),
                    "metrics": all_metrics,
                    "errors": [f.as_dict() for f in shown if f.level == "ERROR"],
                    "warnings": [f.as_dict() for f in shown if f.level == "WARNING"],
                    "truncated": len(ordered) > limit,
                    "note": note,
                },
                indent=2,
            )
        )
    else:
        for f in shown:
            loc = f"{f.file}:{f.line}" if f.line else f.file
            print(f"{f.level} {loc}: [{f.code}] {f.message}")
            print(f"  fix: {f.fix}")
        print(f"Summary: {len(files)} file(s) audited, {len(errors)} error(s), {len(warnings)} warning(s).")
        print(f"Note: {note}")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
