"""Boundaries of the portable reader."""

from pathlib import Path
import json
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import build_reader as reader


class ReaderTests(unittest.TestCase):
    def test_zip_preserves_relative_links_without_neighboring_files(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            site = base / "site"
            (site / "files").mkdir(parents=True)
            (site / "files/study.pdf").write_bytes(b"paper")
            (site / "index.html").write_text("files/study.pdf", encoding="utf-8")
            (base / "private.txt").write_text("private", encoding="utf-8")
            archive = base / "reader.zip"
            reader.pack(site, archive)
            with ZipFile(archive) as bundle:
                self.assertEqual(bundle.namelist(), [
                    "Hidden-History/files/study.pdf", "Hidden-History/index.html"
                ])
                target = bundle.read("Hidden-History/index.html").decode()
                self.assertEqual(bundle.read("Hidden-History/" + target), b"paper")
            with self.assertRaises(FileExistsError):
                reader.pack(site, archive)

    def test_data_cannot_end_script(self):
        data = {"title": "</script>海"}
        encoded = reader.serialize(data)
        self.assertNotIn("<", encoded)
        self.assertEqual(data, json.loads(encoded))

    def test_render_only_approved_local_routes_and_no_embeds(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            paper = base / "paper.md"
            paper.write_text(
                "[source](sources.md) [other](../private.txt)\n"
                "<script>hello</script> ![map](https://example.org/map.png)",
                encoding="utf-8",
            )
            html = reader.article(paper, base, {base / "sources.md": "#study/sources"})
            self.assertIn('href="#study/sources"', html)
            self.assertNotIn("private.txt", html)
            self.assertNotIn("<script", html)
            self.assertNotIn("<img", html)

    def test_reject_linked_evidence_directory(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            study = base / "study"
            study.mkdir()
            private = base / "private"
            private.mkdir()
            (private / "log.md").touch()
            (study / "evidence").symlink_to(private, target_is_directory=True)
            with self.assertRaises(ValueError):
                reader.local_file(study, study / "evidence/log.md")
