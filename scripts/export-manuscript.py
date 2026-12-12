#!/usr/bin/env python3
"""Submission-grade manuscript exporter for NOVELFORGE novels.

Assembles manuscript/chapters/ch-*.md into a distributable document following
the project's own formatting discipline:
  - chapters ordered by frontmatter sequence_index (filename fallback)
  - YAML frontmatter stripped (never leaked into the export)
  - title page from PROJECT.md metadata (title, author, language)
  - scene-break markers (---, * * *) preserved as typographic separators
  - minimal Markdown rendering (headings, paragraphs, emphasis)

Formats:
  epub   EPUB 3 (mimetype/META-INF/container.xml/content.opf/nav.xhtml/chapters)
  docx   WordprocessingML OOXML (valid .docx zip with styles)

Read-only over the novel directory except the single output file. Python 3.10+
standard library only, no network calls.
Exit codes: 0 exported, 2 invalid project/usage, 1 write failure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import uuid
import zipfile
from pathlib import Path

WORD_RE = re.compile(r"[a-z0-9']+")
SCENE_BREAK_RE = re.compile(r"^\s*(#{0,3}\s*)?(\*\s*\*\s*\*|-{3,}|·\s*·\s*·)\s*$")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def _strip_frontmatter(text: str) -> tuple[str, dict[str, str]]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
        if end is not None:
            for line in lines[1:end]:
                m = re.match(r'^([A-Za-z0-9_-]+):\s*"?(.*?)"?\s*$', line)
                if m:
                    meta[m.group(1)] = m.group(2).strip().strip('"')
            return "\n".join(lines[end + 1 :]), meta
    return text, meta


def _escape(text: str) -> str:
    return text.replace("&", "&").replace("<", "<").replace(">", ">")


def load_chapters(project: Path) -> list[dict[str, object]]:
    """Ordered chapters: sequence_index (frontmatter) then natural filename."""
    ch_dir = project / "manuscript" / "chapters"
    files = sorted(ch_dir.glob("*.md")) if ch_dir.is_dir() else []
    if not files:
        print(f"ERROR: no manuscript/chapters/*.md found under {project}", file=sys.stderr)
        sys.exit(2)
    chapters: list[dict[str, object]] = []
    for path in files:
        raw = path.read_text(encoding="utf-8", errors="replace")
        body, meta = _strip_frontmatter(raw)
        try:
            seq = int(str(meta.get("sequence_index", "")))
        except ValueError:
            m = re.search(r"(\d+)", path.stem)
            seq = int(m.group(1)) if m else 9999
        heading = next((l.lstrip("# ").strip() for l in body.splitlines() if l.startswith("# ")), path.stem)
        chapters.append(
            {
                "file": path.name,
                "sequence_index": seq,
                "sequence_label": meta.get("sequence_index", path.stem),
                "title": meta.get("title") or heading,
                "body": body,
                "pov_character": meta.get("pov_character"),
                "canon_status": meta.get("canon_status"),
                "is_flashback": meta.get("is_flashback"),
            }
        )
    chapters.sort(key=lambda c: (int(str(c["sequence_index"])), str(c["file"])))  # type: ignore[arg-type]
    return chapters


def load_project_meta(project: Path) -> dict[str, str]:
    title = project.name
    for candidate in (project / "PROJECT.md",):
        if candidate.is_file():
            text, meta = _strip_frontmatter(candidate.read_text(encoding="utf-8", errors="replace"))
            if meta.get("title"):
                title = meta["title"]
            if not meta.get("author"):
                m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
                if m:
                    title = meta.get("title", m.group(1).strip())
    return {"title": title}


def render_chapter_xhtml(chapter: dict[str, object], css_href: str) -> str:
    """Minimal Markdown -> XHTML body for one chapter."""
    blocks: list[str] = []
    heading_re = re.compile(r"^(#{1,6})\s+(.*)$")
    for line in str(chapter["body"]).splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        h = heading_re.match(stripped)
        if h:
            level = len(h.group(1))
            text = h.group(2)
            if level == 1:
                continue  # chapter title already rendered in <h1 class="chapter-title">
            blocks.append(f"<h{level}>{_escape(text)}</h{level}>")
            continue
        if SCENE_BREAK_RE.match(stripped):
            blocks.append('<p class="scene-break">* * *</p>')
            continue
        text = _escape(stripped)
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", text)
        blocks.append(f"<p>{text}</p>")
    body_html = "\n    ".join(blocks)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
  <head>
    <title>{_escape(str(chapter["title"]))}</title>
    <link rel="stylesheet" type="text/css" href="{css_href}"/>
  </head>
  <body>
    <section epub:type="chapter" epub:label="{_escape(str(chapter["sequence_label"]))}">
      <h1 class="chapter-title">{_escape(str(chapter["title"]))}</h1>
    </section>
    <div class="prose">
    {body_html}
    </div>
  </body>
</html>
"""


NAV_TEMPLATE = """<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
  <head><title>Contents</title><link rel="stylesheet" type="text/css" href="style.css"/></head>
  <body>
    <nav epub:type="toc" id="toc">
      <h1>Contents</h1>
      <ol>
{items}
      </ol>
    </nav>
  </body>
</html>
"""

CONTAINER_XML = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""


def build_opf(meta: dict[str, str], chapters: list[dict[str, object]]) -> str:
    book_id = f"urn:uuid:{uuid.uuid4()}"
    manifest = ['    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '    <item id="css" href="style.css" media-type="text/css"/>']
    spine = ['    <itemref idref="nav"/>']
    for i, ch in enumerate(chapters, 1):
        href = f"text/{ch['file'].replace('.md', '.xhtml')}"
        manifest.append(f'    <item id="chap{i}" href="{href}" media-type="application/xhtml+xml"/>')
        spine.append(f'    <itemref idref="chap{i}"/>')
    return f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="book-id">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="book-id">{book_id}</dc:identifier>
    <dc:title>{_escape(meta["title"])}</dc:title>
    <dc:language>en</dc:language>
    <dc:creator>{_escape(meta.get("author", "Unknown"))}</dc:creator>
    <meta property="dcterms:modified">{meta.get("modified", "2026-01-01T00:00:00Z")}</meta>
  </metadata>
  <manifest>
{chr(10).join(manifest)}
  </manifest>
  <spine>
{chr(10).join(spine)}
  </spine>
</package>
"""


STYLE_CSS = """body { font-family: serif; line-height: 1.5; margin: 1em; }
h1.chapter-title { font-size: 1.6em; margin: 1.5em 0 1em; font-weight: normal; page-break-before: always; }
section.chapter-title-page h1 { page-break-before: avoid; }
p { text-indent: 1.5em; margin: 0; text-align: justify; }
p.scene-break { text-indent: 0; text-align: center; margin: 1.2em 0; }
"""


def export_epub(project: Path, out_path: Path, meta: dict[str, str], chapters: list[dict[str, object]]) -> None:
    items = "\n".join(
        f'        <li><a href="text/{ch["file"].replace(".md", ".xhtml")}">{_escape(str(ch["sequence_label"]))}. {_escape(str(ch["title"]))}</a></li>'
        for ch in chapters
    )
    with zipfile.ZipFile(out_path, "w") as zf:
        # mimetype must be the first entry and stored uncompressed
        zf.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", CONTAINER_XML, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", build_opf(meta, chapters))
        zf.writestr("OEBPS/nav.xhtml", NAV_TEMPLATE.replace("{items}", items))
        zf.writestr("OEBPS/style.css", STYLE_CSS)
        for ch in chapters:
            zf.writestr(f"OEBPS/text/{ch['file'].replace('.md', '.xhtml')}", render_chapter_xhtml(ch, "../style.css"))


DOCX_CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>
"""

DOCX_ROOT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
</Relationships>
"""

DOCX_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>
"""

DOCX_CORE = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
  xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>{title}</dc:title>
  <dc:creator>{author}</dc:creator>
</cp:coreProperties>
"""

DOCX_STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:pPr><w:jc w:val="center"/><w:spacing w:before="240" w:after="240"/></w:pPr><w:rPr><w:b/><w:sz w:val="56"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="ChapterHeading"><w:name w:val="Chapter Heading"/><w:pPr><w:spacing w:before="360" w:after="240"/><w:pageBreakBefore/></w:pPr><w:rPr><w:b/><w:sz w:val="32"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="SceneBreak"><w:name w:val="Scene Break"/><w:pPr><w:jc w:val="center"/><w:spacing w:before="240" w:after="240"/></w:pPr></w:style>
  <w:style w:type="paragraph" w:styleId="BodyProse"><w:name w:val="Body Prose"/><w:pPr><w:ind w:firstLine="720"/></w:pPr></w:style>
</w:styles>
"""


def _docx_para(text: str, style: str | None = None) -> str:
    ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    return f'<w:p>{ppr}<w:r><w:t xml:space="preserve">{text}</w:t></w:r></w:p>'


def build_document_xml(meta: dict[str, str], chapters: list[dict[str, object]]) -> str:
    paras: list[str] = [
        _docx_para(_escape(meta["title"]), "Title"),
        _docx_para(_escape(meta.get("author", "")), "Title"),
    ]
    for ch in chapters:
        paras.append(_docx_para(_escape(str(ch["title"])), "ChapterHeading"))
        for line in str(ch["body"]).splitlines():
            stripped = line.strip()
            if not stripped or re.match(r"^#{1,6}\s", stripped):
                continue
            if SCENE_BREAK_RE.match(stripped):
                paras.append(_docx_para("* * *", "SceneBreak"))
                continue
            text = re.sub(r"\*\*(.+?)\*\*", r"\1", stripped)
            text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"\1", text)
            paras.append(_docx_para(_escape(text), "BodyProse"))
    body = "\n".join(paras)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
{body}
    <w:sectPr><w:pgSz w:w="12240" w:h="15840"/></w:sectPr>
  </w:body>
</w:document>
"""


def export_docx(project: Path, out_path: Path, meta: dict[str, str], chapters: list[dict[str, object]]) -> None:
    with zipfile.ZipFile(out_path, "w") as zf:
        zf.writestr("[Content_Types].xml", DOCX_CONTENT_TYPES)
        zf.writestr("_rels/.rels", DOCX_ROOT_RELS)
        zf.writestr("word/document.xml", build_document_xml(meta, chapters))
        zf.writestr("word/_rels/document.xml.rels", DOCX_RELS)
        zf.writestr("word/styles.xml", DOCX_STYLES)
        zf.writestr("docProps/core.xml", DOCX_CORE.replace("{title}", _escape(meta["title"])).replace("{author}", _escape(meta.get("author", "Unknown"))))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="export-manuscript",
        description="Export a NOVELFORGE novel to submission-grade EPUB or DOCX.",
    )
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    parser.add_argument("--output", type=Path, default=None, help="Output file path (default: <title>.<format> in cwd)")
    parser.add_argument("--format", choices=("epub", "docx"), default="epub", help="Output format (default: epub)")
    parser.add_argument("--title", default=None, help="Override book title")
    parser.add_argument("--author", default=None, help="Override author name")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON summary")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    chapters = load_chapters(root)
    meta = load_project_meta(root)
    if args.title:
        meta["title"] = args.title
    if args.author:
        meta["author"] = args.author
    meta.setdefault("author", "Unknown")

    out_path = (args.output or Path.cwd() / f"{re.sub(r'[^A-Za-z0-9 _-]+', '', meta['title']).strip().replace(' ', '_')}.{args.format}").resolve()

    try:
        if args.format == "epub":
            export_epub(root, out_path, meta, chapters)
        else:
            export_docx(root, out_path, meta, chapters)
    except OSError as exc:
        print(f"ERROR: could not write {out_path}: {exc}", file=sys.stderr)
        return 1

    word_total = sum(len(WORD_RE.findall(str(ch["body"]))) for ch in chapters)
    if args.json:
        print(json.dumps(
            {
                "tool": "export-manuscript",
                "schema": 1,
                "project": str(root),
                "format": args.format,
                "output": str(out_path),
                "title": meta["title"],
                "author": meta["author"],
                "chapters": [c["file"] for c in chapters],
                "chapter_count": len(chapters),
                "word_count": word_total,
            },
            indent=2,
        ))
    else:
        print(f"Exported {len(chapters)} chapter(s) ({word_total} words) to {out_path} ({args.format})")
    return 0


if __name__ == "__main__":
    sys.exit(main())