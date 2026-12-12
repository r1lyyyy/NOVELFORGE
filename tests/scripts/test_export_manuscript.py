"""Tests for export-manuscript: EPUB/DOCX assembly from manuscript chapters."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.dom import minidom

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO_ROOT / "scripts" / "export-manuscript.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"


def run(project: Path, *args: str) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, str(SCRIPT), str(project), *args], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


class ExportManuscript(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.project = self.tmp / "novel"
        shutil.copytree(FIXTURE, self.project)
        (self.project / "manuscript" / "chapters").mkdir(parents=True, exist_ok=True)
        for old in (self.project / "manuscript" / "chapters").glob("*.md"):
            old.unlink()

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _chapter(self, name: str, seq: int, text: str, scene_break: bool = False) -> None:
        sep = "\n\n---\n\n" if scene_break else "\n\n"
        (self.project / "manuscript" / "chapters" / f"{name}.md").write_text(
            f'---\nid: "{name}"\nsequence_index: {seq}\ntitle: "Chapter {seq}"\npov_character: "char-tomas-vale"\n---\n\n# Heading\n\n{sep.join(text.split("___"))}\n',
            encoding="utf-8",
        )

    def test_epub_structure_is_valid(self) -> None:
        self._chapter("ch-01", 1, "Elena climbed down. Salt and rust.")
        self._chapter("ch-02", 2, "Tomas walked the seawall.___The tide changed.", scene_break=True)
        out = self.tmp / "book.epub"
        code, _ = run(self.project, "--format", "epub", "--output", str(out))
        self.assertEqual(code, 0)
        with zipfile.ZipFile(out) as zf:
            names = zf.namelist()
            self.assertEqual(names[0], "mimetype")
            self.assertEqual(zf.getinfo("mimetype").compress_type, zipfile.ZIP_STORED)
            self.assertEqual(zf.read("mimetype"), b"application/epub+zip")
            for required in ("META-INF/container.xml", "OEBPS/content.opf", "OEBPS/nav.xhtml", "OEBPS/style.css"):
                self.assertIn(required, names)
            container = minidom.parseString(zf.read("META-INF/container.xml"))
            self.assertEqual(container.getElementsByTagName("rootfile")[0].getAttribute("full-path"), "OEBPS/content.opf")
            opf = zf.read("OEBPS/content.opf").decode()
            self.assertIn('href="text/ch-01.xhtml"', opf)
            self.assertIn('href="text/ch-02.xhtml"', opf)
            body1 = zf.read("OEBPS/text/ch-01.xhtml").decode()
            body2 = zf.read("OEBPS/text/ch-02.xhtml").decode()
            self.assertIn("Salt and rust.", body1)
            self.assertIn('<p class="scene-break">* * *</p>', body2)
            # frontmatter must never leak into the export
            self.assertNotIn("pov_character", body1)
            self.assertNotIn("sequence_index", body1)

    def test_chapters_ordered_by_sequence_index(self) -> None:
        self._chapter("ch-09", 9, "Ninth chapter.")
        self._chapter("ch-02", 2, "Second chapter.")
        out = self.tmp / "book.epub"
        run(self.project, "--format", "epub", "--output", str(out))
        with zipfile.ZipFile(out) as zf:
            opf = zf.read("OEBPS/content.opf").decode()
        self.assertLess(opf.index("ch-02.xhtml"), opf.index("ch-09.xhtml"))

    def test_docx_structure_is_valid(self) -> None:
        self._chapter("ch-01", 1, "Elena climbed down. Salt and rust.")
        out = self.tmp / "book.docx"
        code, _ = run(self.project, "--format", "docx", "--output", str(out), "--author", "R. Testson")
        self.assertEqual(code, 0)
        with zipfile.ZipFile(out) as zf:
            names = zf.namelist()
            self.assertIn("[Content_Types].xml", names)
            self.assertIn("_rels/.rels", names)
            self.assertIn("word/document.xml", names)
            for n in names:
                if n.endswith(".xml") or n.endswith(".rels"):
                    minidom.parseString(zf.read(n))
            doc = zf.read("word/document.xml").decode()
            self.assertIn("Elena climbed down.", doc)
            self.assertIn("R. Testson", zf.read("docProps/core.xml").decode())

    def test_json_summary_shape(self) -> None:
        self._chapter("ch-01", 1, "One two three four five.")
        out = self.tmp / "book.epub"
        code, raw = run(self.project, "--format", "epub", "--output", str(out), "--json")
        self.assertEqual(code, 0)
        payload = json.loads(raw[raw.index("{"):])
        self.assertEqual(payload["tool"], "export-manuscript")
        self.assertEqual(payload["chapter_count"], 1)
        self.assertEqual(payload["chapters"], ["ch-01.md"])
        self.assertGreaterEqual(payload["word_count"], 5)

    def test_project_without_chapters_exits_2(self) -> None:
        out = self.tmp / "book.epub"
        code, _ = run(self.project, "--output", str(out))
        self.assertEqual(code, 2)
        self.assertFalse(out.exists())

    def test_invalid_project_exits_2(self) -> None:
        code, out = run(self.tmp / "not-a-project", "--output", str(self.tmp / "x.epub"))
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()