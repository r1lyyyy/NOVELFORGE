#!/usr/bin/env python3
"""Submission- and publication-grade manuscript exporter for NOVELFORGE novels.

Assembles manuscript/chapters/*.md (plus optional manuscript/front-matter/*.md and
manuscript/back-matter/*.md) into distributable formats:
  epub              EPUB 3 (mimetype, META-INF/container.xml, content.opf, nav.xhtml, chapters)
  docx              WordprocessingML OOXML (.docx) with trade or Standard Manuscript Format (--profile submission)
  html              Print-ready HTML with CSS Paged Media (@page trim sizes, widow/orphan control, running headers)
  interactive-html  Self-contained responsive digital edition (chapter nav, light/sepia/dark themes, font controls)
  markdown          Clean assembled single-file Markdown manuscript with frontmatter stripped

Read-only over the novel directory except the single output file. Python 3.10+
standard library only, no network calls.
Exit codes: 0 exported, 1 write failure or --strict-preflight violation, 2 invalid project/usage.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import uuid
import zipfile
from pathlib import Path

WORD_RE = re.compile(r"[a-z0-9']+")
SCENE_BREAK_RE = re.compile(r"^\s*(#{0,3}\s*)?(\*\s*\*\s*\*|-{3,}|·\s*·\s*·)\s*$")
DRAFT_MARKER_RE = re.compile(r"\[(VERIFY|TODO|ASSUMPTION)(?::[^\]]*)?\]", re.IGNORECASE)

TRIM_SIZES: dict[str, tuple[str, str]] = {
    "5x8": ("5in", "8in"),
    "5.5x8.5": ("5.5in", "8.5in"),
    "6x9": ("6in", "9in"),
    "letter": ("8.5in", "11in"),
}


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
    return html.escape(text, quote=False)


def _inline_md_to_html(text: str) -> str:
    escaped = _escape(text)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def _load_matter(directory: Path, kind: str) -> list[dict[str, object]]:
    if not directory.is_dir():
        return []
    sections: list[dict[str, object]] = []
    for idx, path in enumerate(sorted(directory.glob("*.md")), 1):
        raw = path.read_text(encoding="utf-8", errors="replace")
        body, meta = _strip_frontmatter(raw)
        heading = next((l.lstrip("# ").strip() for l in body.splitlines() if l.startswith("# ")), path.stem.replace("-", " ").title())
        sections.append(
            {
                "file": path.name,
                "kind": kind,
                "sequence_index": idx,
                "sequence_label": kind,
                "title": meta.get("title") or heading,
                "body": body,
            }
        )
    return sections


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
                "kind": "chapter",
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
    author = "Unknown"
    language = "en"
    candidate = project / "PROJECT.md"
    if candidate.is_file():
        text, meta = _strip_frontmatter(candidate.read_text(encoding="utf-8", errors="replace"))
        if meta.get("title"):
            title = meta["title"]
        else:
            m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
            if m:
                title = m.group(1).strip()
        if meta.get("author"):
            author = meta["author"]
        if meta.get("language"):
            language = meta["language"]
    return {"title": title, "author": author, "language": language}


def run_preflight(sections: list[dict[str, object]]) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for sec in sections:
        for idx, line in enumerate(str(sec["body"]).splitlines(), 1):
            for match in DRAFT_MARKER_RE.finditer(line):
                findings.append(
                    {
                        "file": sec["file"],
                        "line": idx,
                        "marker": match.group(0),
                    }
                )
    return findings


def _render_blocks_html(body: str) -> str:
    blocks: list[str] = []
    heading_re = re.compile(r"^(#{1,6})\s+(.*)$")
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        h = heading_re.match(stripped)
        if h:
            level = len(h.group(1))
            if level == 1:
                continue
            blocks.append(f"<h{level}>{_inline_md_to_html(h.group(2))}</h{level}>")
            continue
        if SCENE_BREAK_RE.match(stripped):
            blocks.append('<p class="scene-break">* * *</p>')
            continue
        blocks.append(f"<p>{_inline_md_to_html(stripped)}</p>")
    return "\n    ".join(blocks)


def render_chapter_xhtml(chapter: dict[str, object], css_href: str, lang: str = "en") -> str:
    body_html = _render_blocks_html(str(chapter["body"]))
    epub_type = "chapter" if chapter.get("kind") == "chapter" else "frontmatter" if chapter.get("kind") == "front-matter" else "backmatter"
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{_escape(lang)}">
  <head>
    <title>{_escape(str(chapter["title"]))}</title>
    <link rel="stylesheet" type="text/css" href="{css_href}"/>
  </head>
  <body>
    <section epub:type="{epub_type}" epub:label="{_escape(str(chapter["sequence_label"]))}">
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
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{lang}">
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


def _section_href(sec: dict[str, object]) -> str:
    stem = Path(str(sec["file"])).stem
    kind = sec.get("kind", "chapter")
    if kind == "front-matter":
        return f"text/front-{stem}.xhtml"
    if kind == "back-matter":
        return f"text/back-{stem}.xhtml"
    return f"text/{stem}.xhtml"


def build_opf(meta: dict[str, str], sections: list[dict[str, object]]) -> str:
    book_id = f"urn:uuid:{uuid.uuid4()}"
    manifest = [
        '    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '    <item id="css" href="style.css" media-type="text/css"/>',
    ]
    spine = ['    <itemref idref="nav"/>']
    for i, sec in enumerate(sections, 1):
        href = _section_href(sec)
        manifest.append(f'    <item id="sec{i}" href="{href}" media-type="application/xhtml+xml"/>')
        spine.append(f'    <itemref idref="sec{i}"/>')
    return f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="book-id">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="book-id">{book_id}</dc:identifier>
    <dc:title>{_escape(meta["title"])}</dc:title>
    <dc:language>{_escape(meta.get("language", "en"))}</dc:language>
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


STYLE_CSS = """body { font-family: Georgia, serif; line-height: 1.55; margin: 1.2em; orphans: 2; widows: 2; }
h1.chapter-title { font-size: 1.6em; margin: 2em 0 1em; font-weight: normal; page-break-before: always; break-before: page; }
p { text-indent: 1.5em; margin: 0; text-align: justify; }
div.prose > p:first-of-type { text-indent: 0; }
p.scene-break { text-indent: 0; text-align: center; margin: 1.4em 0; letter-spacing: 0.3em; }
"""


def export_epub(project: Path, out_path: Path, meta: dict[str, str], sections: list[dict[str, object]]) -> None:
    lang = meta.get("language", "en")
    nav_items = []
    for sec in sections:
        href = _section_href(sec)
        label = f"{sec['sequence_label']}. {sec['title']}" if sec.get("kind") == "chapter" else str(sec["title"])
        nav_items.append(f'        <li><a href="{href}">{_escape(label)}</a></li>')
    with zipfile.ZipFile(out_path, "w") as zf:
        zf.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", CONTAINER_XML, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", build_opf(meta, sections))
        zf.writestr("OEBPS/nav.xhtml", NAV_TEMPLATE.replace("{lang}", _escape(lang)).replace("{items}", "\n".join(nav_items)))
        zf.writestr("OEBPS/style.css", STYLE_CSS)
        for sec in sections:
            href = f"OEBPS/{_section_href(sec)}"
            zf.writestr(href, render_chapter_xhtml(sec, "../style.css", lang=lang))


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


def _docx_styles(profile: str) -> str:
    if profile == "submission":
        # Standard Manuscript Format: 12pt Courier New, double-spaced (480 twips), 0.5in first-line indent
        return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:pPr><w:jc w:val="center"/><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="24"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="ChapterHeading"><w:name w:val="Chapter Heading"/><w:pPr><w:jc w:val="center"/><w:spacing w:before="2880" w:after="480" w:line="480" w:lineRule="auto"/><w:pageBreakBefore/></w:pPr><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="24"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="SceneBreak"><w:name w:val="Scene Break"/><w:pPr><w:jc w:val="center"/><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="24"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="BodyProse"><w:name w:val="Body Prose"/><w:pPr><w:ind w:firstLine="720"/><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="24"/></w:rPr></w:style>
</w:styles>
"""
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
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


def build_document_xml(meta: dict[str, str], sections: list[dict[str, object]], profile: str = "trade") -> str:
    paras: list[str] = [
        _docx_para(_escape(meta["title"]), "Title"),
        _docx_para(_escape(meta.get("author", "")), "Title"),
    ]
    for sec in sections:
        paras.append(_docx_para(_escape(str(sec["title"])), "ChapterHeading"))
        for line in str(sec["body"]).splitlines():
            stripped = line.strip()
            if not stripped or re.match(r"^#{1,6}\s", stripped):
                continue
            if SCENE_BREAK_RE.match(stripped):
                paras.append(_docx_para("#" if profile == "submission" else "* * *", "SceneBreak"))
                continue
            text = re.sub(r"\*\*(.+?)\*\*", r"\1", stripped)
            text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"\1", text)
            paras.append(_docx_para(_escape(text), "BodyProse"))
    body = "\n".join(paras)
    margins = '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/>'
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
{body}
    <w:sectPr><w:pgSz w:w="12240" w:h="15840"/>{margins}</w:sectPr>
  </w:body>
</w:document>
"""


def export_docx(
    project: Path,
    out_path: Path,
    meta: dict[str, str],
    sections: list[dict[str, object]],
    profile: str = "trade",
) -> None:
    with zipfile.ZipFile(out_path, "w") as zf:
        zf.writestr("[Content_Types].xml", DOCX_CONTENT_TYPES)
        zf.writestr("_rels/.rels", DOCX_ROOT_RELS)
        zf.writestr("word/document.xml", build_document_xml(meta, sections, profile=profile))
        zf.writestr("word/_rels/document.xml.rels", DOCX_RELS)
        zf.writestr("word/styles.xml", _docx_styles(profile))
        zf.writestr(
            "docProps/core.xml",
            DOCX_CORE.replace("{title}", _escape(meta["title"])).replace("{author}", _escape(meta.get("author", "Unknown"))),
        )


def export_print_html(
    out_path: Path,
    meta: dict[str, str],
    sections: list[dict[str, object]],
    trim_size: str = "6x9",
) -> None:
    w, h = TRIM_SIZES.get(trim_size, TRIM_SIZES["6x9"])
    sec_html = []
    for sec in sections:
        sec_html.append(
            f'<section class="book-section">\n'
            f'  <h1 class="chapter-title">{_escape(str(sec["title"]))}</h1>\n'
            f'  <div class="prose">\n    {_render_blocks_html(str(sec["body"]))}\n  </div>\n'
            f"</section>"
        )
    doc = f"""<!DOCTYPE html>
<html lang="{_escape(meta.get('language', 'en'))}">
<head>
  <meta charset="utf-8"/>
  <title>{_escape(meta['title'])}</title>
  <style>
    @page {{
      size: {w} {h};
      margin: 0.85in 0.75in 0.85in 0.85in;
      @bottom-center {{ content: counter(page); font-family: Georgia, serif; font-size: 9pt; }}
    }}
    @page :first {{ @bottom-center {{ content: none; }} }}
    body {{ font-family: Georgia, "Times New Roman", serif; font-size: 11pt; line-height: 1.5; color: #111; margin: 0; }}
    .title-page {{ page-break-after: always; text-align: center; padding-top: 2.2in; }}
    .title-page h1 {{ font-size: 24pt; font-weight: normal; margin-bottom: 0.4in; }}
    .title-page .author {{ font-size: 13pt; letter-spacing: 0.08em; }}
    .book-section {{ page-break-before: always; break-before: page; }}
    h1.chapter-title {{ font-size: 16pt; font-weight: normal; text-align: center; margin: 1.1in 0 0.45in; }}
    p {{ text-indent: 1.4em; margin: 0; text-align: justify; orphans: 2; widows: 2; }}
    .prose > p:first-of-type {{ text-indent: 0; }}
    p.scene-break {{ text-indent: 0; text-align: center; margin: 1em 0; letter-spacing: 0.3em; }}
  </style>
</head>
<body>
  <section class="title-page">
    <h1>{_escape(meta['title'])}</h1>
    <div class="author">{_escape(meta.get('author', 'Unknown'))}</div>
  </section>
  {chr(10).join(sec_html)}
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")


def export_interactive_html(out_path: Path, meta: dict[str, str], sections: list[dict[str, object]]) -> None:
    toc_links = []
    sec_html = []
    for i, sec in enumerate(sections, 1):
        sid = f"sec-{i}"
        toc_links.append(f'<li><a href="#{sid}">{_escape(str(sec["title"]))}</a></li>')
        sec_html.append(
            f'<article id="{sid}" class="chapter">\n'
            f'  <h1>{_escape(str(sec["title"]))}</h1>\n'
            f'  <div class="prose">\n    {_render_blocks_html(str(sec["body"]))}\n  </div>\n'
            f"</article>"
        )
    doc = f"""<!DOCTYPE html>
<html lang="{_escape(meta.get('language', 'en'))}" data-theme="light">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>{_escape(meta['title'])}</title>
  <style>
    :root {{ --bg: #faf8f4; --fg: #1f1d1a; --muted: #6b655c; --panel: #f1ede4; --border: #ded8cc; --fs: 19px; }}
    [data-theme="sepia"] {{ --bg: #f4ecd8; --fg: #2b2419; --muted: #6e5f47; --panel: #e9dec4; --border: #d5c5a3; }}
    [data-theme="dark"] {{ --bg: #15171c; --fg: #e5e2dc; --muted: #9a968e; --panel: #1e2128; --border: #2e323c; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: var(--bg); color: var(--fg); font-family: Georgia, serif; font-size: var(--fs); line-height: 1.7; }}
    #progress {{ position: fixed; top: 0; left: 0; height: 3px; width: 0; background: #c58b2a; z-index: 20; }}
    header {{ position: sticky; top: 0; display: flex; justify-content: space-between; align-items: center; gap: 1rem; padding: 0.7rem 1.2rem; background: var(--panel); border-bottom: 1px solid var(--border); font-family: system-ui, sans-serif; font-size: 14px; z-index: 10; }}
    .controls {{ display: flex; gap: 0.4rem; align-items: center; }}
    button {{ background: var(--bg); color: var(--fg); border: 1px solid var(--border); border-radius: 6px; padding: 0.3rem 0.6rem; cursor: pointer; font-size: 13px; }}
    .layout {{ display: grid; grid-template-columns: 240px 1fr; max-width: 1080px; margin: 0 auto; }}
    nav {{ padding: 1.5rem 1rem; border-right: 1px solid var(--border); font-family: system-ui, sans-serif; font-size: 14px; }}
    nav ol {{ padding-left: 1.1rem; }}
    nav a {{ color: var(--fg); text-decoration: none; }}
    main {{ max-width: 68ch; margin: 0 auto; padding: 2.5rem 1.5rem 5rem; }}
    article.chapter {{ margin-bottom: 4rem; }}
    article.chapter h1 {{ font-size: 1.7em; font-weight: normal; margin-bottom: 1.2rem; }}
    .prose p {{ text-indent: 1.4em; margin: 0 0 0.2em; }}
    .prose > p:first-of-type {{ text-indent: 0; }}
    p.scene-break {{ text-indent: 0; text-align: center; margin: 1.5em 0; color: var(--muted); letter-spacing: 0.3em; }}
    @media (max-width: 800px) {{ .layout {{ grid-template-columns: 1fr; }} nav {{ border-right: 0; border-bottom: 1px solid var(--border); }} }}
  </style>
</head>
<body>
  <div id="progress"></div>
  <header>
    <div><strong>{_escape(meta['title'])}</strong> — <span>{_escape(meta.get('author', 'Unknown'))}</span></div>
    <div class="controls">
      <button onclick="setTheme('light')">Light</button>
      <button onclick="setTheme('sepia')">Sepia</button>
      <button onclick="setTheme('dark')">Dark</button>
      <button onclick="resize(-1)">A-</button>
      <button onclick="resize(1)">A+</button>
    </div>
  </header>
  <div class="layout">
    <nav aria-label="Table of Contents"><strong>Contents</strong><ol>{''.join(toc_links)}</ol></nav>
    <main>{''.join(sec_html)}</main>
  </div>
  <script>
    let fs = 19;
    function setTheme(t) {{ document.documentElement.setAttribute('data-theme', t); }}
    function resize(d) {{ fs = Math.max(14, Math.min(28, fs + d)); document.documentElement.style.setProperty('--fs', fs + 'px'); }}
    window.addEventListener('scroll', () => {{
      const h = document.documentElement.scrollHeight - window.innerHeight;
      document.getElementById('progress').style.width = (h > 0 ? (window.scrollY / h) * 100 : 0) + '%';
    }});
  </script>
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")


def export_markdown(out_path: Path, meta: dict[str, str], sections: list[dict[str, object]]) -> None:
    parts = [f"# {meta['title']}\n\n*By {meta.get('author', 'Unknown')}*\n"]
    for sec in sections:
        body = str(sec["body"]).strip()
        if not body.startswith("# "):
            parts.append(f"\n---\n\n# {sec['title']}\n\n{body}\n")
        else:
            parts.append(f"\n---\n\n{body}\n")
    out_path.write_text("\n".join(parts).strip() + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="export-manuscript",
        description="Export a NOVELFORGE novel to EPUB 3, DOCX, print HTML, interactive HTML, or Markdown.",
    )
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    parser.add_argument("--output", type=Path, default=None, help="Output file path")
    parser.add_argument(
        "--format",
        choices=("epub", "docx", "html", "interactive-html", "markdown"),
        default="epub",
        help="Output format (default: epub)",
    )
    parser.add_argument(
        "--profile",
        choices=("trade", "submission"),
        default="trade",
        help="DOCX formatting profile: trade (default) or submission (Standard Manuscript Format)",
    )
    parser.add_argument(
        "--trim-size",
        choices=tuple(TRIM_SIZES.keys()),
        default="6x9",
        help="Print HTML @page trim size preset (default: 6x9)",
    )
    parser.add_argument("--title", default=None, help="Override book title")
    parser.add_argument("--author", default=None, help="Override author name")
    parser.add_argument("--language", default=None, help="Override ISO language code (default: en)")
    parser.add_argument(
        "--strict-preflight",
        action="store_true",
        help="Abort with exit code 1 if unresolved [VERIFY]/[TODO]/[ASSUMPTION] markers exist",
    )
    parser.add_argument("--json", action="store_true", help="Emit structured JSON summary")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    front = _load_matter(root / "manuscript" / "front-matter", "front-matter")
    chapters = load_chapters(root)
    back = _load_matter(root / "manuscript" / "back-matter", "back-matter")
    all_sections = [*front, *chapters, *back]

    preflight = run_preflight(all_sections)
    if args.strict_preflight and preflight:
        if args.json:
            print(json.dumps({"tool": "export-manuscript", "schema": 1, "preflight_failed": True, "findings": preflight}, indent=2))
        else:
            print(f"ERROR: export blocked by {len(preflight)} unresolved draft marker(s):", file=sys.stderr)
            for f in preflight:
                print(f"  - {f['file']}:{f['line']} {f['marker']}", file=sys.stderr)
        return 1

    meta = load_project_meta(root)
    if args.title:
        meta["title"] = args.title
    if args.author:
        meta["author"] = args.author
    if args.language:
        meta["language"] = args.language

    ext = {"epub": "epub", "docx": "docx", "html": "html", "interactive-html": "html", "markdown": "md"}[args.format]
    safe_name = re.sub(r"[^A-Za-z0-9 _-]+", "", meta["title"]).strip().replace(" ", "_") or "manuscript"
    out_path = (args.output or Path.cwd() / f"{safe_name}.{ext}").resolve()

    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if args.format == "epub":
            export_epub(root, out_path, meta, all_sections)
        elif args.format == "docx":
            export_docx(root, out_path, meta, all_sections, profile=args.profile)
        elif args.format == "html":
            export_print_html(out_path, meta, all_sections, trim_size=args.trim_size)
        elif args.format == "interactive-html":
            export_interactive_html(out_path, meta, all_sections)
        else:
            export_markdown(out_path, meta, all_sections)
    except OSError as exc:
        print(f"ERROR: could not write {out_path}: {exc}", file=sys.stderr)
        return 1

    word_total = sum(len(WORD_RE.findall(str(ch["body"]))) for ch in chapters)
    if args.json:
        print(
            json.dumps(
                {
                    "tool": "export-manuscript",
                    "schema": 1,
                    "project": str(root),
                    "format": args.format,
                    "profile": args.profile,
                    "trim_size": args.trim_size,
                    "output": str(out_path),
                    "title": meta["title"],
                    "author": meta["author"],
                    "front_matter_count": len(front),
                    "chapter_count": len(chapters),
                    "back_matter_count": len(back),
                    "chapters": [c["file"] for c in chapters],
                    "word_count": word_total,
                    "preflight_warnings": len(preflight),
                },
                indent=2,
            )
        )
    else:
        print(
            f"Exported {len(chapters)} chapter(s) (+{len(front)} front, +{len(back)} back; "
            f"{word_total} words) to {out_path} ({args.format})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
