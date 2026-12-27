#!/usr/bin/env python3
"""Unit tests for scripts/build_manuscripts.py."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from build_manuscripts import (
    build_latex_document,
    compile_tex_to_pdf,
    main,
    md_inline_to_latex,
    render_table_latex,
    strip_internal_claim_tags,
    wrap_scripts_in_plain,
)


SAMPLE_META = {
    "slug": "1880-sample-treaty",
    "title": "Sample Treaty Study",
    "subtitle": "Primary texts vs. summary accounts",
    "finding_type": "Type C",
    "verification_status": "ai-independently-verified",
    "confidence_tier": "DIRECT-PRIMARY",
    "published_date": "2026-12-26",
    "last_verified": "2026-12-26",
}

SAMPLE_SOURCES = [
    {
        "id": "P01",
        "tier": "Tier 1",
        "title": "Official Treaty Text",
        "author_or_issuer": "Ministry of Colonies",
        "date": "1884",
        "repository": "National Archives",
        "call_number_or_locator": "pp. 405-414",
        "canonical_url": "https://example.org/treaty",
        "persistent_id": "ark:/12345/abc",
        "snapshot_url": None,
        "accessed_date": "2026-12-22",
    },
    {
        "id": "M01",
        "tier": "Tier 4",
        "title": "Encyclopedia Entry",
        "author_or_issuer": "Wikipedia contributors",
        "date": "2026-12-01",
        "repository": "English Wikipedia",
        "call_number_or_locator": "rev. 12345",
        "canonical_url": "https://en.wikipedia.org/wiki/Sample",
        "persistent_id": "enwiki:oldid=12345",
        "snapshot_url": None,
        "accessed_date": "2026-12-22",
    },
]

SAMPLE_MD = """# Sample Treaty Study

- **Slug:** `1880-sample-treaty`
- **Finding Type:** `Type C`
- **Verification Status:** `ai-independently-verified`
- **Confidence Tier:** `DIRECT-PRIMARY`
- **Edition Language:** English (`en`)

## 1. Executive Summary

The summary states one thing [M01], while the printed text states another [P01, p. 409] (`C01`).

## 2. Findings (`C01`)

> "Quoted text" [P01, p. 410]

## 3. AI Provenance & Verification Statement

Internal model history details that should not appear in the paper.

## 4. References

See [../sources.md](../sources.md) and [../sources.yaml](../sources.yaml).
"""


class BuildManuscriptsTests(unittest.TestCase):
    def test_wide_tables_reserve_space_for_column_gaps(self) -> None:
        for ncols in (4, 5, 6, 8):
            with self.subTest(ncols=ncols):
                headers = ["Printing", "Miscellaneous"] + ["Sum"] * (ncols - 2)
                rows = [["Long citation " * 6] + ["12"] * (ncols - 1)]
                tex = render_table_latex(headers, ["l"] * ncols, rows, "en", set())
                if ncols == 4:
                    self.assertNotIn(r"\tabcolsep", tex)
                    continue
                widths = [float(w) for w in re.findall(r"p\{([0-9.]+)\\textwidth\}", tex)]
                self.assertEqual(len(widths), ncols)
                gap = float(re.search(r"\\tabcolsep\}\{([0-9.]+)\\textwidth", tex)[1])
                self.assertLessEqual(sum(widths) + 2 * (ncols - 1) * gap, 1)
                self.assertGreaterEqual(min(widths), 0.45 / ncols)
                self.assertLess(tex.index(r"\begin{small}"), tex.index(r"\tabcolsep"))

    def test_strip_internal_claim_tags(self) -> None:
        self.assertEqual(strip_internal_claim_tags("Finding (`C01`)"), "Finding")
        self.assertEqual(strip_internal_claim_tags("Text (C01, C02)."), "Text.")
        self.assertEqual(strip_internal_claim_tags("Text (`C01`, `C02`) [P01]."), "Text [P01].")

    def test_citation_hyperlinks_and_smart_quotes(self) -> None:
        tex = md_inline_to_latex('He wrote "exact words" [P01, p. 409].', "en", {"P01"})
        self.assertIn(r"\hyperlink{src:P01}{P01}", tex)
        self.assertIn("“exact words”", tex)

    def test_arabic_ltr_phrase_stays_grouped(self) -> None:
        out = wrap_scripts_in_plain("قال: Lord Cromer left Egypt اليوم.", "ar")
        self.assertIn(r"\textenglish{Lord Cromer left Egypt}", out)

    def test_pure_academic_paper_excludes_internal_metadata_and_includes_full_bibliography(self) -> None:
        tex = build_latex_document(SAMPLE_MD, SAMPLE_META, SAMPLE_SOURCES, "en")
        # Concise Declaration of Use of AI present
        self.assertIn("Declaration of Use of AI.", tex)
        self.assertIn("without intervention by a human author", tex)
        # Internal repo metadata & provenance appendix excluded from paper
        self.assertNotIn("Verification Status", tex)
        self.assertNotIn("Confidence Tier", tex)
        self.assertNotIn("Finding Type", tex)
        self.assertNotIn("Edition Language", tex)
        self.assertNotIn("C01", tex)
        self.assertNotIn("Internal model history details", tex)
        self.assertNotIn("sources.md", tex)
        # Self-contained hyperlinked bibliography present
        self.assertIn(r"\hypertarget{src:P01}", tex)
        self.assertIn(r"\hypertarget{src:M01}", tex)
        self.assertIn("Primary Sources", tex)
        self.assertIn("Reference Accounts Examined", tex)

    def test_localized_edition_includes_translation_clause_in_declaration(self) -> None:
        tex_fr = build_latex_document(SAMPLE_MD, SAMPLE_META, SAMPLE_SOURCES, "fr")
        self.assertIn("Déclaration relative à l'usage de l'IA.", tex_fr)
        self.assertIn("Cette édition française est une traduction réalisée par IA", tex_fr)
        self.assertIn("Références bibliographiques", tex_fr)


class RecompileTeXTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.make_project("1880-sample")
        self.stderr = StringIO()
        self.enterContext(redirect_stderr(self.stderr))
        self.enterContext(redirect_stdout(StringIO()))
        self.compile = self.enterContext(patch("build_manuscripts.compile_tex_to_pdf", return_value=(True, [])))

    def make_project(self, slug: str) -> Path:
        project = self.root / slug
        ms = project / "manuscripts"
        ms.mkdir(parents=True)
        (project / "meta.yaml").write_text(f"slug: {slug}\n")
        for lang in ("en", "fr", "ar"):
            (ms / f"{slug}-{lang}.tex").write_text(f"Existing {lang} edition")
        return project

    def test_all_existing_editions_without_markdown_or_sources(self) -> None:
        ms = self.project / "manuscripts"
        (ms / "other-en.tex").write_text("Other study")
        before = {path: path.read_bytes() for path in ms.glob("*.tex")}
        self.assertEqual(main([str(self.project), "--from-tex"]), 0)
        self.assertEqual(self.compile.call_count, 3)
        for path, original in before.items():
            self.assertEqual(path.read_bytes(), original)
            if path.name.startswith(self.project.name):
                self.compile.assert_any_call(path, path.with_suffix(".pdf"))

    def test_language_selection_across_parallel_projects(self) -> None:
        other = self.make_project("1901-second")
        args = [str(self.project), str(other), "--from-tex", "--jobs", "2", "--lang", "fr", "--lang", "ar"]
        self.assertEqual(main(args), 0)
        self.assertEqual(self.compile.call_count, 4)
        for project in (self.project, other):
            for lang in ("fr", "ar"):
                tex = project / "manuscripts" / f"{project.name}-{lang}.tex"
                self.compile.assert_any_call(tex, tex.with_suffix(".pdf"))

    def test_missing_edition_fails_before_compilation(self) -> None:
        args = [str(self.project), "--from-tex", "--lang", "en", "--lang", "zh"]
        self.assertEqual(main(args), 1)
        self.assertIn("1880-sample-zh.tex", self.stderr.getvalue())
        self.compile.assert_not_called()

    def test_parallel_build_deduplicates_paths_and_aliases(self) -> None:
        other = self.make_project("1901-second")
        alias = self.root / "alias"
        alias.symlink_to(self.project, target_is_directory=True)
        args = [str(self.project), str(alias), str(other), str(self.project), "--from-tex", "--jobs", "2"]
        self.assertEqual(main(args + ["--lang", "fr"]), 0)
        self.assertEqual(self.compile.call_count, 2)
        for project in (self.project, other):
            tex = project / "manuscripts" / f"{project.name}-fr.tex"
            self.compile.assert_any_call(tex, tex.with_suffix(".pdf"))

    def test_external_markdown_requires_consistent_language_filter(self) -> None:
        (self.project / "sources.yaml").write_text("sources: []\n")
        source = self.root / "en.md"
        source.write_text(SAMPLE_MD)
        tex = self.project / "manuscripts/1880-sample-en.tex"
        args = [str(self.project), "--source-md", str(source), "--tex-only"]
        for options in (["--lang", "fr"], ["--source-lang", "en", "--lang", "en", "--lang", "fr"]):
            with self.subTest(options=options):
                self.assertEqual(main(args + options), 1)
                self.assertIn("--lang must match", self.stderr.getvalue())
                self.assertEqual(tex.read_text(), "Existing en edition")
        self.assertEqual(main(args + ["--lang", "en"]), 0)
        self.assertIn("Declaration of Use of AI", tex.read_text())
        self.assertEqual(main(args + ["--source-lang", "fr", "--lang", "fr"]), 0)
        self.assertIn("Déclaration", tex.with_name("1880-sample-fr.tex").read_text())

    def test_rejects_invalid_external_source_options(self) -> None:
        source = self.root / "fr.md"
        source.write_text(SAMPLE_MD)
        for options in (["--source-lang", "fr"], ["--source-md", str(self.root / "missing.md")],
                        ["--source-md", str(source), "--source-lang", ""]):
            with self.subTest(options=options), self.assertRaises(SystemExit) as error:
                main([str(self.project), *options])
            self.assertEqual(error.exception.code, 2)
        self.compile.assert_not_called()

    def test_empty_selection_and_incompatible_flags(self) -> None:
        for path in (self.project / "manuscripts").glob("*.tex"):
            path.unlink()
        args = [str(self.project), "--from-tex"]
        self.assertEqual(main(args), 1)
        for option in (["--tex-only"], ["--source-md", "fr.md"], ["--source-lang", "fr"]):
            with self.subTest(option=option), self.assertRaises(SystemExit) as error:
                main(args + option)
            self.assertEqual(error.exception.code, 2)
        self.compile.assert_not_called()

    def test_rejects_unsafe_names_and_linked_files(self) -> None:
        args = [str(self.project), "--from-tex"]
        self.assertEqual(main(args + ["--lang", "../en"]), 1)
        ms = self.project / "manuscripts"
        tex = ms / "1880-sample-en.tex"
        outside = self.root / "outside"
        outside.write_text("Preserve")
        pdf = tex.with_suffix(".pdf")
        pdf.symlink_to(outside)
        self.assertEqual(main(args), 1)
        pdf.unlink()
        tex.unlink()
        tex.symlink_to(outside)
        self.assertEqual(main(args), 1)
        (self.project / "meta.yaml").write_text("slug: ../outside\n")
        self.assertEqual(main(args), 1)
        self.assertIn("invalid slug", self.stderr.getvalue())
        self.assertEqual(outside.read_text(), "Preserve")
        self.compile.assert_not_called()

    def test_malformed_inputs_leave_existing_editions_untouched(self) -> None:
        ms = self.project / "manuscripts"
        (ms / "en.md").write_text(SAMPLE_MD)
        for bad in ("sources: [", "sources: [null]", "sources: 1", "sources: [{date: 2023-02-29}]"):
            with self.subTest(sources=bad):
                (self.project / "sources.yaml").write_text(bad)
                self.assertEqual(main([str(self.project)]), 1)
                self.assertIn("sources.yaml", self.stderr.getvalue())
                self.assertEqual((ms / "1880-sample-en.tex").read_text(), "Existing en edition")
        (self.project / "meta.yaml").write_text("slug: 1880-sample\nlast_verified: 2023-02-29\n")
        self.assertEqual(main([str(self.project), "--from-tex"]), 1)
        self.assertIn("meta.yaml", self.stderr.getvalue())
        self.compile.assert_not_called()

    def test_default_still_generates_tex_from_markdown(self) -> None:
        (self.project / "sources.yaml").write_text("sources: []\n")
        ms = self.project / "manuscripts"
        (ms / "en.md").write_text(SAMPLE_MD)
        self.assertEqual(main([str(self.project), "--tex-only"]), 0)
        self.assertIn("Declaration of Use of AI", (ms / "1880-sample-en.tex").read_text())
        self.assertEqual((ms / "1880-sample-fr.tex").read_text(), "Existing fr edition")
        self.compile.assert_not_called()

    def test_xelatex_disables_shell_escape_on_both_passes(self) -> None:
        tex = self.project / "manuscripts/1880-sample-en.tex"
        pdf = tex.with_suffix(".pdf")

        def run(command, *, cwd, **kwargs):
            self.assertIn("-no-shell-escape", command)
            (cwd / pdf.name).write_bytes(b"%PDF-")
            return subprocess.CompletedProcess(command, 0)

        with patch("build_manuscripts.subprocess.run", side_effect=run) as compiler:
            self.assertEqual(compile_tex_to_pdf(tex, pdf), (True, []))
        self.assertEqual(compiler.call_count, 2)
        self.assertEqual(pdf.read_bytes(), b"%PDF-")


if __name__ == "__main__":
    unittest.main()
