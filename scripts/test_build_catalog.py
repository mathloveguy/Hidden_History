"""Catalog sync tests using a temporary collection."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

import build_catalog


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.catalog = self.root / "PROJECTS.md"
        (self.root / "reader").mkdir()
        (self.root / "reader/geography.json").write_text(
            '{"countries": {"Modern Country Name": [0, 0]}}', encoding="utf-8"
        )
        self.project = self.root / "projects/1900-example"
        (self.project / "manuscripts").mkdir(parents=True)
        template = build_catalog.ROOT / "templates/project/meta.yaml"
        self.meta = yaml.safe_load(template.read_text(encoding="utf-8"))
        self.meta.update(
            slug=self.project.name,
            title="The Example",
            version="1.0.0",
            published_date="2020-01-01",
            last_verified="2020-01-01",
            verification_status="ai-independently-verified",
            verification_summary="Review complete.",
            ai_provenance={"drafting_models": ["Google Gemini"], "verifier_models": ["Anthropic Claude"]},
        )
        self.meta["languages"]["manuscripts"] = ["en", "fr"]
        self.write_meta()
        for target in build_catalog.NAVIGATION.values():
            (self.project / target).touch()
        links = []
        for code in ("en", "fr"):
            for ext in ("pdf", "tex"):
                path = f"manuscripts/1900-example-{code}.{ext}"
                (self.project / path).touch()
                links.append(f"[{path}]({path})")
        (self.project / "README.md").write_text("\n".join(links), encoding="utf-8")
        self.prose = "First paragraph.  \nAnother line.\n\nSecond paragraph."
        self.original = (
            "## Project Index\n\n"
            "| Slug | Title | Region & Era | Papers (PDF) | Type | Verification Status | Confidence Tier | Published |\n"
            + build_catalog.TABLE_SEPARATOR
            + "\n---\n\n## Project Summaries\n\n"
            "### [1900-example](projects/1900-example/) — The *Example*\n\n"
            + self.prose + "\n"
        )
        self.catalog.write_text(self.original, encoding="utf-8")

    def write_meta(self):
        (self.project / "meta.yaml").write_text(yaml.safe_dump(self.meta), encoding="utf-8")

    def run_catalog(self, option):
        with patch.object(build_catalog, "ROOT", self.root), redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            return build_catalog.main([option])

    def test_add_row_and_links_then_check_without_writing(self):
        self.assertEqual(self.run_catalog("--check"), 1)
        self.assertEqual(self.catalog.read_text(), self.original)
        self.assertEqual(self.run_catalog("--write"), 0)
        updated = self.catalog.read_text()
        self.assertIn("The *Example* | Region Name (1800–1900)", updated)
        self.assertIn("[fr](projects/1900-example/manuscripts/1900-example-fr.pdf)", updated)
        self.assertIn(self.prose, updated)
        for target in build_catalog.NAVIGATION.values():
            self.assertIn(f"(projects/1900-example/{target})", updated)
        self.assertEqual(self.run_catalog("--check"), 0)

    def test_keep_curated_cell_and_correct_stale_metadata(self):
        generated = build_catalog.render(self.root, self.original)
        edited = generated.replace("Region Name (1800–1900)", "Curated place (1900)").replace("Type A", "Type B")
        updated = build_catalog.render(self.root, edited)
        self.assertEqual(updated, generated.replace("Region Name (1800–1900)", "Curated place (1900)"))

    def test_reject_missing_or_duplicate_summaries_without_overwriting(self):
        for bad in (self.original.replace(self.prose, ""), self.original + self.original.split("## Project Summaries\n")[1]):
            with self.subTest(bad=bad):
                self.catalog.write_text(bad, encoding="utf-8")
                self.assertEqual(self.run_catalog("--write"), 1)
                self.assertEqual(self.catalog.read_text(), bad)

    def test_missing_country_label_blocks_both_modes_and_preserves_catalog(self):
        self.assertEqual(self.run_catalog("--write"), 0)
        before = self.catalog.read_text()
        self.meta["countries_modern"].append("New location")
        self.write_meta()
        for option in ("--check", "--write"):
            self.assertEqual(self.run_catalog(option), 1)
            self.assertEqual(self.catalog.read_text(), before)
        with self.assertRaisesRegex(ValueError, "New location.*GEOGRAPHY"):
            build_catalog.render(self.root, before)

    def test_reject_missing_edition_and_unpublished_metadata(self):
        tex = self.project / "manuscripts/1900-example-fr.tex"
        tex.unlink()
        self.assertEqual(self.run_catalog("--write"), 1)
        tex.touch()
        self.meta["verification_status"] = "author-claimed"
        self.write_meta()
        self.assertEqual(self.run_catalog("--write"), 1)
        self.assertEqual(self.catalog.read_text(), self.original)


if __name__ == "__main__":
    unittest.main()
