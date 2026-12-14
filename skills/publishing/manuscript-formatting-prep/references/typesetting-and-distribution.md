# Typesetting, Print Preparation & Digital Distribution

## 1. Format & Profile Matrix

| Target | Command (`scripts/export-manuscript.py`) | Key specifications |
|--------|------------------------------------------|--------------------|
| Agent / publisher submission | `--format docx --profile submission` | 12pt Courier New, double-spaced, 1" margins, `#` scene breaks |
| Trade reading DOCX | `--format docx --profile trade` | Clean headings, 0.5" first-line indents, `* * *` breaks |
| Ebook (KDP, Apple, Kobo, D2D) | `--format epub --strict-preflight` | EPUB 3 (`mimetype` uncompressed first, `nav.xhtml`, valid XHTML) |
| Print-on-Demand (KDP / IngramSpark) | `--format html --trim-size 6x9 --strict-preflight` | CSS Paged Media `@page` (`5x8`, `5.5x8.5`, `6x9`), widow/orphan=2 |
| Interactive digital edition | `--format interactive-html` | Self-contained HTML: TOC, light/sepia/dark themes, font-size controls, progress bar |
| Single-file clean Markdown | `--format markdown` | Frontmatter stripped, sequence-ordered chapters + front/back matter |

## 2. Front & Back Matter Assembly

Place optional `.md` files in:
- `manuscript/front-matter/` (e.g., `01-dedication.md`, `02-epigraph.md`, `03-content-warnings.md`)
- `manuscript/back-matter/` (e.g., `01-author-note.md`, `02-acknowledgements.md`, `03-series-order.md`)

`scripts/export-manuscript.py` automatically includes them in filename order around `manuscript/chapters/`.

## 3. Pre-Release Checklist

1. Run `python3 scripts/verify-workflow.py <project> --stage publish --strict`.
2. Export with `--strict-preflight` so zero `[VERIFY]`, `[TODO]`, or `[ASSUMPTION]` markers leak.
3. For EPUB, validate with `epubcheck` when installed locally; for print HTML, print-to-PDF via Chromium/WeasyPrint and inspect gutter margins, page numbers, and chapter openers.
4. Confirm metadata (`title`, `author`, `language`, ISBN/imprint in copyright page) before uploading to KDP, IngramSpark, or Draft2Digital.
