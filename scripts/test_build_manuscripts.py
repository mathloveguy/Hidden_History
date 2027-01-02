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
    def test_double_backtick_code_span_keeps_later_spans_paired(self) -> None:
        from build_manuscripts import md_inline_to_latex

        tex = md_inline_to_latex('``a (b [[c]])`` then `d` and "e"', "en", set())

        self.assertEqual(tex.count(r"\codetag{"), 2)
        self.assertIn(r"\codetag{d}", tex)
        self.assertNotIn("`", tex.split("then")[1].split("and")[0])

    def test_arabic_code_span_is_one_right_to_left_run_in_latin_papers(self) -> None:
        from build_manuscripts import md_inline_to_latex

        tex = md_inline_to_latex("`\u062a\u0645 5 % \u0639\u0644\u0649`", "en", set())

        self.assertIn(r"\codetag{\RLArabic{", tex)
        self.assertIn(r"\beginL 5\endL{}", tex)
        self.assertEqual(tex.count(r"\RLArabic"), 1)

    def test_escape_latex_typesets_thirds_missing_from_text_fonts(self) -> None:
        from build_manuscripts import escape_latex

        self.assertEqual(escape_latex("1.66\u2154"), r"1.66\ensuremath{\frac{2}{3}}")
        self.assertEqual(escape_latex("\u2153"), r"\ensuremath{\frac{1}{3}}")
        self.assertEqual(escape_latex("\u2248"), r"\ensuremath{\approx}")
        self.assertEqual(escape_latex("\u25a0"), r"\rule{0.8ex}{0.8ex}")
        self.assertEqual(escape_latex("\u2264\u2265"), r"\ensuremath{\leq}\ensuremath{\geq}")

    def test_proofs_cannot_inherit_release_declaration(self) -> None:
        for status in ("author-claimed", "contested", "retracted", None):
            meta = dict(SAMPLE_META, verification_status=status)
            tex = build_latex_document(SAMPLE_MD, meta, SAMPLE_SOURCES, "en")
            self.assertIn(status or "unclassified", tex)
            self.assertNotIn("it passed an independent", tex)
            self.assertIn("No human researcher has verified it", tex)
        translated = build_latex_document(SAMPLE_MD, meta, SAMPLE_SOURCES, "und")
        self.assertIn("AI translation", translated)
        self.assertNotIn("Independent AI review covered", translated)

    def test_short_tables_reserve_room_for_every_row(self) -> None:
        def reserved(count: int) -> int:
            tex = render_table_latex(["Place", "Deaths"], ["l", "r"], [["Midnapore", "33,012"]] * count, "en", set())
            return int(re.search(r"needspace\{(\d+)\\baselineskip", tex)[1])

        self.assertEqual(reserved(2), 8)
        self.assertGreaterEqual(reserved(9), 14)
        self.assertEqual(reserved(40), 8)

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
        self.assertEqual(strip_internal_claim_tags("Finding（C01）"), "Finding")
        self.assertEqual(strip_internal_claim_tags("Finding（`C01`）"), "Finding")
        self.assertEqual(strip_internal_claim_tags("Text [P01] [C01] [C02]."), "Text [P01].")
        self.assertEqual(strip_internal_claim_tags("See [C01](claims.yaml)"), "See [C01](claims.yaml)")
        self.assertEqual(strip_internal_claim_tags("“Code [C01]”"), "“Code [C01]”")
        self.assertEqual(strip_internal_claim_tags("Text (C01, C02)."), "Text.")
        self.assertEqual(strip_internal_claim_tags("Text（C01、C02）。"), "Text。")
        self.assertEqual(strip_internal_claim_tags("Text (`C01`, `C02`) [P01]."), "Text [P01].")

    def test_citation_hyperlinks_and_smart_quotes(self) -> None:
        tex = md_inline_to_latex('He wrote "exact words" [P01, p. 409].', "en", {"P01"})
        self.assertIn(r"\hyperlink{src:P01}{P01}", tex)
        self.assertIn("“exact words”", tex)

    def test_html_nbsp_decoded_in_prose_but_preserved_in_code(self) -> None:
        tex = md_inline_to_latex(
            "There were 431&nbsp;survivors, 1&#160;note, 2&#xA0;rows, 3&#xa0;cols, and `&nbsp;`.",
            "en",
            set(),
        )
        self.assertIn("431\u00A0survivors", tex)
        self.assertIn("1\u00A0note", tex)
        self.assertIn("2\u00A0rows", tex)
        self.assertIn("3\u00A0cols", tex)
        self.assertNotIn(r"431\&nbsp;", tex)
        self.assertIn(r"\codetag{\&nbsp;}", tex)

    def test_relative_files_keep_distinct_labels_in_translation(self) -> None:
        tex = md_inline_to_latex(
            "[../sources.md](../sources.md) 和 [../sources.yaml](../sources.yaml) [表格](data.csv)",
            "zh", set(),
        )
        self.assertEqual(tex, r"\nolinkurl{../sources.md} 和 \nolinkurl{../sources.yaml} 表格")
        label = "[data_file.csv](../data_file.csv)"
        self.assertEqual(md_inline_to_latex(label, "hi", set()), r"{\latinfont\nolinkurl{data_file.csv}}")
        self.assertEqual(md_inline_to_latex(label, "ar", set()), r"\textenglish{\nolinkurl{data_file.csv}}")

    def test_remote_file_label_keeps_link_and_undecoded_target(self) -> None:
        tex = md_inline_to_latex("[a.md](https://example.org/a.md?x=1&nbsp;)", "en", set())
        self.assertEqual(tex, r"\href{https://example.org/a.md?x=1&nbsp;}{a.md}")

    def test_fullwidth_references_preserve_brackets_and_locators(self) -> None:
        tex = md_inline_to_latex("資料［P01, S02, p. 15］［注］", "ja", {"P01", "S02"})
        self.assertIn(r"［\hyperlink{src:P01}{P01}, \hyperlink{src:S02}{S02}, p. 15］", tex)
        self.assertIn("［注］", tex)

    def test_arabic_ltr_phrase_stays_grouped(self) -> None:
        out = wrap_scripts_in_plain("قال: Lord Cromer left Egypt اليوم.", "ar")
        self.assertIn(r"\textenglish{Lord Cromer left Egypt}", out)

    def test_arabic_references_keep_registry_and_links_in_reading_order(self) -> None:
        source = dict(SAMPLE_SOURCES[0], title="Treaty نص", snapshot_url="https://example.org/copy")
        tex = build_latex_document(SAMPLE_MD, SAMPLE_META, [source, *SAMPLE_SOURCES[1:]], "ar")
        lists = re.findall(r"\\begin\{english\}\s*\\begin\{reflist\}(.*?)"
                           r"\\end\{reflist\}\s*\\end\{english\}", tex, re.S)
        self.assertEqual(len(lists), 2)
        self.assertIn(r"\textarabic{الموضع}: pp. 405-414", lists[0])
        self.assertIn(r"\RLArabic{نص}", lists[0])
        self.assertIn(r"\newcommand{\RLArabic}[1]{\textarabic{#1}}", tex)
        self.assertIn(r"\url{https://example.org/treaty}", lists[0])
        self.assertIn(r"\textarabic{نسخة مؤرشفة}: \url{https://example.org/copy}", lists[0])
        self.assertNotIn(r"\textenglish{", lists[0])
        self.assertIn(r"\fancyhead[L]{\footnotesize\itshape\color{muted}\textarabic{", tex)
        self.assertIn(r"\fancyfoot[C]{\footnotesize\color{muted}\textarabic{\thepage}}", tex)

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

    def test_revision_notice_uses_editor_and_verifier_companies(self) -> None:
        def render(*editors):
            meta = dict(SAMPLE_META, ai_provenance={
                "minor_revision_models": list(editors),
                "verifier_models": ["Anthropic Claude"],
            })
            return build_latex_document(SAMPLE_MD, meta, SAMPLE_SOURCES, "en")

        self.assertIn("own company", render("Claude"))
        self.assertNotIn("own company", render("OpenAI GPT"))
        self.assertIn("individual corrections", render("Claude", "Google Gemini"))
        with self.assertRaisesRegex(ValueError, "company names"):
            render("Unknown editor")

    def test_korean_and_dutch_editions_and_mixed_script_bibliography(self) -> None:
        meta = dict(SAMPLE_META, slug="sample", ai_provenance={
            "minor_revision_models": ["Claude"], "verifier_models": ["Anthropic Claude"]
        })
        title = "가상 기록 漢字 かな・カナ⑴ ─"
        sources = [{"id": "P01", "title": title}]
        for lang, heading, translation, revision in (
            ("ko", "참고문헌", "영어 원고를 AI가 번역", "경미한 수정"),
            ("nl", "Literatuurlijst", "AI-vertaling van het Engelse manuscript", "kleine correcties"),
        ):
            with self.subTest(lang=lang):
                md = f"# Sample\n\n한글 문장 [P01]\n\n## {heading}\n\nPlaceholder"
                tex = build_latex_document(md, meta, sources, lang)
                self.assertIn(translation, tex)
                self.assertIn(revision, tex)
                self.assertIn("한글 문장", tex)
                self.assertIn(title, tex)
                self.assertNotIn("Placeholder", tex)
                self.assertIn("AppleMyungjo", tex)
                self.assertIn("CJKspace=true", tex)
                self.assertIn("Hiragino Mincho ProN W3", tex)
        english = build_latex_document("# Sample\n\nText [P01]", meta, sources, "en")
        self.assertIn("AppleMyungjo", english)
        self.assertIn(r'\xeCJKDeclareCharClass{CJK}{"2474 -> "2487, "2500}', english)
        self.assertIn(title, english)
        self.assertNotIn("AppleMyungjo", build_latex_document("# Sample", meta, [], "en"))

    def test_bengali_passages_get_a_bengali_font_in_any_edition(self) -> None:
        for lang in ("en", "bn"):
            tex = build_latex_document('# Sample\n\n> "সরকারি মতে।"', SAMPLE_META, SAMPLE_SOURCES, lang)
            self.assertIn(r"\newfontfamily\bengalifont", tex)
        self.assertNotIn("bengalifont", build_latex_document(SAMPLE_MD, SAMPLE_META, SAMPLE_SOURCES, "en"))

    def test_fractions_in_indic_editions_use_the_latin_font(self) -> None:
        for lang in ("bn", "hi", "te"):
            out = wrap_scripts_in_plain("at 60½ lakhs", lang)
            self.assertIn(r"{\latinfont at 60½ lakhs}", out)

    def test_localized_edition_includes_translation_clause_in_declaration(self) -> None:
        tex_fr = build_latex_document(SAMPLE_MD, SAMPLE_META, SAMPLE_SOURCES, "fr")
        self.assertIn("Déclaration relative à l'usage de l'IA.", tex_fr)
        self.assertIn("Cette édition française est une traduction réalisée par IA", tex_fr)
        self.assertIn("Références bibliographiques", tex_fr)

    def test_italian_and_fallback_disclose_the_scope_of_review(self) -> None:
        meta = dict(SAMPLE_META, ai_provenance={
            "minor_revision_models": ["Claude"], "verifier_models": ["Anthropic Claude"]
        })
        italian = build_latex_document(SAMPLE_MD, meta, SAMPLE_SOURCES, "it")
        self.assertIn("Fonti e bibliografia", italian)
        self.assertIn("La verifica indipendente ha riguardato il testo inglese", italian)
        self.assertIn("Solo il revisore", italian)
        maori = build_latex_document(SAMPLE_MD, meta, SAMPLE_SOURCES, "mi")
        self.assertIn("Ngā tohutoro", maori)
        self.assertIn("Nā te AI te tuhinga reo Pākehā i whakamāori", maori)
        fallback = build_latex_document(SAMPLE_MD, SAMPLE_META, SAMPLE_SOURCES, "und")
        self.assertIn("This edition is an AI translation", fallback)
        english = build_latex_document(SAMPLE_MD, SAMPLE_META, SAMPLE_SOURCES, "en")
        self.assertNotIn("This edition is an AI translation", english)

    def test_minor_and_mixed_revision_notes_cover_all_languages(self) -> None:
        import build_manuscripts as bm

        for lang in bm.LANG_META:
            self.assertIn(lang, bm.MINOR_REVISION_NOTES)
            self.assertIn(lang, bm.MIXED_REVISION_NOTES)
            meta_same = dict(
                SAMPLE_META,
                ai_provenance={
                    "drafting_models": ["OpenAI GPT-5"],
                    "minor_revision_models": ["Anthropic Claude Sonnet 4"],
                    "verifier_models": ["Anthropic Claude Sonnet 4"],
                },
            )
            tex_same = build_latex_document(SAMPLE_MD, meta_same, SAMPLE_SOURCES, lang)
            self.assertIn(r"\section*{", tex_same)
            meta_mixed = dict(
                SAMPLE_META,
                ai_provenance={
                    "drafting_models": ["OpenAI GPT-5"],
                    "minor_revision_models": ["Google Gemini 2.5 Pro", "Anthropic Claude Sonnet 4"],
                    "verifier_models": ["Anthropic Claude Sonnet 4"],
                },
            )
            tex_mixed = build_latex_document(SAMPLE_MD, meta_mixed, SAMPLE_SOURCES, lang)
            self.assertIn(r"\section*{", tex_mixed)
            self.assertNotEqual(tex_same, tex_mixed)

    def test_localized_ref_stubs_and_bold_preamble_notices_stripped(self) -> None:
        for heading in ("参考资料", "參考資料", "Literatur und Quellen", "Quellen und Literatur"):
            md = SAMPLE_MD + f"\n\n## {heading}\n\nSee [sources](../sources.md).\n"
            tex = build_latex_document(md, SAMPLE_META, SAMPLE_SOURCES, "de")
            self.assertNotIn("../sources.md", tex)
            self.assertNotIn(heading, tex)

        preamble_md = SAMPLE_MD.replace(
            "# Sample Treaty Study\n",
            "# Sample Treaty Study\n\n"
            "**Orthographic Note:** Retained 1864 spelling.\n"
            "**Verification Status:** ai-independently-verified\n"
            "**Confidence Tier:** DIRECT-PRIMARY\n"
            "**Verifikationsstatus:** ai-independently-verified\n"
            "**AI-Based Research Notice:** AI agents drafted this study\n"
            "across **multiple** wrapped lines without a blank line before the next note.\n"
            "**Another Editorial Note:** Also retained.\n"
            "**AI 기반 연구 고지:** draft notice.\n"
            "**AIによる研究である旨の告知:** draft notice.\n"
            "**人工智能研究声明：** draft notice.\n"
            "**এআই-ভিত্তিক গবেষণার ঘোষণা:** draft notice.\n",
            1,
        )
        tex = build_latex_document(preamble_md, SAMPLE_META, SAMPLE_SOURCES, "en")
        for leaked in (
            "Verification Status",
            "Confidence Tier",
            "Verifikationsstatus",
            "wrapped lines",
            "AI 기반 연구 고지",
            "AIによる研究である旨の告知",
            "人工智能研究声明",
            "এআই-ভিত্তিক গবেষণার ঘোষণা",
        ):
            self.assertNotIn(leaked, tex)
        self.assertIn("Orthographic Note", tex)
        self.assertIn("Another Editorial Note", tex)

    def test_indic_wrap_scripts_moves_unmatched_delimiters_outside(self) -> None:
        bn = wrap_scripts_in_plain('পাঠ (বাংলা “was estimated at 60,000”), পাঠে Smith (1900) ও Messrs.’ দেখা যায়।', "bn")
        self.assertIn(r'{\latinfont was estimated at 60,000}”),', bn)
        self.assertIn(r'{\latinfont Smith (1900)}', bn)
        self.assertIn(r'{\latinfont Messrs.’}', bn)
        hi = wrap_scripts_in_plain('पाठ (हिन्दी “AI”), आगे (Smith 1900) व Soldiers.’ देखें।', "hi")
        self.assertIn(r'{\latinfont AI}”),', hi)
        self.assertIn(r'({\latinfont Smith 1900})', hi)
        self.assertIn(r'{\latinfont Soldiers.’}', hi)
        te = wrap_scripts_in_plain('పాఠం (తెలుగు “quote”)] తర్వాత', "te")
        self.assertIn(r'{\latinfont quote}”)]', te)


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

    def compile_with_logs(self, *logs: str | None, generated_tex=None) -> tuple[bool, list[str]]:
        tex = self.project / "manuscripts/1880-sample-en.tex"
        pdf = tex.with_suffix(".pdf")
        passes = iter(logs)

        def run(command, *, cwd, **kwargs):
            self.assertIn("-no-shell-escape", command)
            log = next(passes)
            if log is not None:
                (cwd / tex.with_suffix(".log").name).write_text(log, encoding="utf-8")
            (cwd / pdf.name).write_bytes(b"%PDF-")
            return subprocess.CompletedProcess(command, 0)

        with patch("build_manuscripts.subprocess.run", side_effect=run) as compiler:
            result = compile_tex_to_pdf(tex, pdf, generated_tex=generated_tex)
        self.assertEqual(compiler.call_count, 2)
        return result

    def test_xelatex_disables_shell_escape_on_both_passes(self) -> None:
        pdf = self.project / "manuscripts/1880-sample-en.pdf"
        self.assertEqual(self.compile_with_logs("", ""), (True, []))
        self.assertEqual(pdf.read_bytes(), b"%PDF-")

    def test_only_final_pass_glyphs_block_pdf_and_overfull_boxes_warn(self) -> None:
        warning = r"Overfull \hbox (16.0pt too wide) in paragraph"
        first = "Missing character: There is no あ (U+3042) in font Sample!"
        self.assertEqual(self.compile_with_logs(first, warning), (True, [warning]))

    def test_missing_glyphs_preserve_existing_pdf_and_report_distinct_characters(self) -> None:
        pdf = self.project / "manuscripts/1880-sample-en.pdf"
        pdf.write_bytes(b"existing PDF")
        log = "Missing character: There is no က (U+1000) in font Sample!\n" * 9
        log += "Missing character: There is no あ (U+3042) in font Sample!"
        ok, messages = self.compile_with_logs("", log, generated_tex="New edition")
        self.assertFalse(ok)
        self.assertEqual(pdf.with_suffix(".tex").read_text(), "Existing en edition")
        self.assertIn("10 missing glyph", messages[0])
        self.assertEqual(messages[0].count("U+1000"), 1)
        self.assertIn("U+3042", messages[0])
        self.assertEqual(pdf.read_bytes(), b"existing PDF")

    def test_missing_final_log_preserves_existing_pdf(self) -> None:
        pdf = self.project / "manuscripts/1880-sample-en.pdf"
        pdf.write_bytes(b"existing PDF")
        ok, messages = self.compile_with_logs("First pass complete", None)
        self.assertFalse(ok)
        self.assertIn("final XeLaTeX log unavailable", messages[0])
        self.assertEqual(pdf.read_bytes(), b"existing PDF")


if __name__ == "__main__":
    unittest.main()
