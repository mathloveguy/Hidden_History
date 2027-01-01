#!/usr/bin/env python3
"""Unit tests for scripts/check_quotes.py."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import yaml

from check_quotes import check_draft_dir, main as cli_main


def make_fixture(root: Path) -> tuple[Path, Path]:
    draft_dir = root / "sample-study" / "drafts"
    raw_dir = root / "sample-study" / "raw"
    (draft_dir / "manuscripts").mkdir(parents=True, exist_ok=True)
    (draft_dir / "translations").mkdir(parents=True, exist_ok=True)
    (draft_dir / "evidence").mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)
    return draft_dir, raw_dir


class CheckQuotesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp())
        self.draft_dir, self.raw_dir = make_fixture(self.tmpdir)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir)

    def test_other_files_preserve_their_own_context_and_status(self) -> None:
        quote = "Le traité signé ce matin"
        for name, body in [
            ("a.txt", "A. Le traite signe ce matin, sauf avis."),
            ("b.txt", f"B. {quote}."),
            ("c.txt", f"C. {quote}. {quote}."),
            ("d.txt", "D. Le traité  signé ce matin, selon les cas."),
            ("e.txt", "E. Le traité signé hier matin."),
        ]:
            (self.raw_dir / name).write_text(body, encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(f'"{quote}"', encoding="utf-8")
        out = io.StringIO()
        path = self.tmpdir / "review.json"
        with redirect_stdout(out):
            rc = cli_main([str(self.draft_dir), "--context", "16", "--other-files",
                           "--strict", "--json", str(path)])
        self.assertEqual(rc, 0)
        report = json.loads(path.read_text(encoding="utf-8"))["reports"][0]
        self.assertEqual(report["counts"]["EXACT"], 1)
        item, = report["quotes"]
        self.assertEqual(item["matched_file"], "b.txt")
        others = item["other_files"]
        self.assertEqual([(h["matched_file"], h["status"]) for h in others],
                         [("c.txt", "EXACT"), ("d.txt", "NORMALIZED"), ("a.txt", "FOLDED")])
        self.assertEqual(others[-1]["context"][0]["after"], ", sauf avis.")
        self.assertIn("also [FOLDED] a.txt", out.getvalue())
        self.assertIn("selon les cas", out.getvalue())

    def test_late_repeat_does_not_hide_an_earlier_complete_sequence(self) -> None:
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"The notice applies [...] until revoked."', encoding="utf-8")
        (self.raw_dir / "a.txt").write_text(
            "The  notice applies except on appeal until revoked. Later: The notice applies.",
            encoding="utf-8")
        (self.raw_dir / "b.txt").write_text(
            "The notice applies unless withdrawn until revoked.", encoding="utf-8")
        report = check_draft_dir(self.draft_dir, self.raw_dir, context=20, other_files=True)
        item, = report["quotes"]
        self.assertEqual((item["matched_file"], item["status"]), ("b.txt", "EXACT"))
        alt, = item["other_files"]
        self.assertEqual(alt["status"], "NORMALIZED")
        first, last = alt["context"]
        self.assertEqual(first["start"], 0)
        self.assertIn("except on appeal", last["before"])
        self.assertIn("ellipsis-separated", alt["note"])

    def test_context_reports_each_omission_boundary(self) -> None:
        raw = "§1. The rule applies, except on appeal, until revoked. §2"
        (self.raw_dir / "doc.txt").write_text(raw, encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"The rule applies […] until revoked." [P01]', encoding="utf-8"
        )
        out = io.StringIO()
        report_path = self.tmpdir / "review.json"
        with redirect_stdout(out):
            rc = cli_main([str(self.draft_dir), "--context", "19", "--json", str(report_path)])
        self.assertEqual(rc, 0)
        self.assertIn("except on appeal", out.getvalue())
        payload = json.loads(report_path.read_text(encoding="utf-8"))
        first, last = payload["reports"][0]["quotes"][0]["context"]
        self.assertEqual(first["before"], "§1. ")
        self.assertEqual(first["after"], ", except on appeal,")
        self.assertEqual(last["after"], " §2")
        for hit in (first, last):
            self.assertEqual(raw[hit["start"]:hit["end"]], hit["match"])

    def test_nested_quote_suppression_is_local_to_each_markdown_file(self) -> None:
        matched = 'The clerk wrote "A confirmed passage in the archive" in the ledger.'
        missing = "Another passage that requires visual inspection"
        (self.raw_dir / "doc.txt").write_text(matched, encoding="utf-8")
        (self.draft_dir / "manuscripts/en.md").write_text(f"> {matched}\n", encoding="utf-8")
        (self.draft_dir / "translations/excerpts.md").write_text(
            f'> The translation includes "{missing}" here.\n', encoding="utf-8"
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        results = {q["quote"]: q for q in report["quotes"]}
        self.assertEqual(results[matched]["status"], "EXACT")
        self.assertNotIn("A confirmed passage in the archive", results)
        self.assertIn(missing, results)
        self.assertEqual(results[missing]["locations"], ["translations/excerpts.md:1"])

    def test_distinct_dash_variants_keep_their_own_status(self) -> None:
        literal = "The payment — for one season only."
        variant = literal.replace("—", "-")
        (self.raw_dir / "doc.txt").write_text("A " + literal + " B", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            f'"{literal}"\n\n"{variant}"\n\n"{literal}"', encoding="utf-8"
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir, context=2)
        exact, normalized = report["quotes"]
        self.assertEqual([exact["status"], normalized["status"]], ["EXACT", "NORMALIZED"])
        self.assertEqual(len(exact["locations"]), 2)
        self.assertEqual(normalized["context"][0]["match"], literal)
        self.assertEqual(normalized["context"][0]["after"], " B")

    def test_context_keeps_diacritics_and_matches_winning_source(self) -> None:
        (self.raw_dir / "a.txt").write_text("Le traité signé ce matin", encoding="utf-8")
        (self.raw_dir / "b.txt").write_text("Le traite signe ce matin, sauf avis.", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"Le traite signe ce matin"\n\n"LE TRAITE SIGNE CE MATIN"', encoding="utf-8"
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir, context=10)
        exact, folded = report["quotes"]
        self.assertEqual(exact["matched_file"], "b.txt")
        self.assertEqual(exact["context"][0]["after"], ", sauf avi")
        self.assertEqual(folded["status"], "FOLDED")
        self.assertEqual(folded["context"][0]["match"], "Le traité signé ce matin")

    def test_exact_match_and_sibling_raw_default(self) -> None:
        (self.raw_dir / "doc.txt").write_text(
            "Article 1 states that peace and free passage are guaranteed.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            'The treaty reads "peace and free passage are guaranteed." [P01]\n',
            encoding="utf-8",
        )
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = cli_main([str(self.draft_dir)])
        self.assertEqual(rc, 0, err.getvalue())
        self.assertIn("[EXACT", out.getvalue())
        self.assertIn("EXACT=1", out.getvalue())

    def test_normalized_whitespace_hyphen_and_quote_style(self) -> None:
        (self.raw_dir / "de.txt").write_text(
            "Die Verwal-\ntung sprach von \u201eOrdnung\u201c \u2013 mit\u00adunter streng.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            'Quote: \u201cDie Verwaltung sprach von "Ordnung" - mitunter streng.\u201d\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["counts"]["NORMALIZED"], 1, report["quotes"])

    def test_folded_long_s_ligatures_and_diacritics(self) -> None:
        (self.raw_dir / "fraktur.txt").write_text(
            "Der Be\u017fchluss \u00fcber \ufb01nanzi\ufb02iche Ma\u00dfnahmen in \u0153uvre und \u00e6ther.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "translations" / "P01.md").write_text(
            "> der beschluss uber finanzifliche massnahmen in oeuvre und aether\n",
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["counts"]["FOLDED"], 1, report["quotes"])

    def test_single_letter_slip_manohitra_vs_mifanohitra(self) -> None:
        (self.raw_dir / "treaty.txt").write_text(
            "Ny lalana mifanohitra amin ny fanekena dia foana.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "translations" / "P01.md").write_text(
            "> Ny lalana manohitra amin ny fanekena dia foana.\n",
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["counts"]["FUZZY"], 1, report["quotes"])
        item = report["quotes"][0]
        self.assertGreaterEqual(item["similarity"], 0.90)
        self.assertIn("if", item["diff_hint"])
        self.assertIn("missing in quote", item["diff_hint"])

    def test_single_letter_slip_usado_vs_usudo(self) -> None:
        (self.raw_dir / "short.txt").write_text("texto usado hoy\n", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text('Word "usudo" here.\n', encoding="utf-8")
        report = check_draft_dir(self.draft_dir, self.raw_dir, min_len=5, threshold=0.80)
        self.assertEqual(report["counts"]["FUZZY"], 1, report["quotes"])
        item = report["quotes"][0]
        self.assertAlmostEqual(item["similarity"], 0.8, places=3)
        self.assertIn("raw 'a' vs quote 'u'", item["diff_hint"])

    def test_html_xml_stripping_and_json_indexing(self) -> None:
        (self.raw_dir / "page.html").write_text(
            "<html><head><style>.x{color:red}</style><script>var secret='ignore this code';</script></head>"
            "<body><p>Treaty <em>re</em>port &amp; final archive text confirmed.</p></body></html>",
            encoding="utf-8",
        )
        (self.raw_dir / "ocr.json").write_text(
            json.dumps({"lines": ["Council ledger confirms forty-two sacks delivered."]}),
            encoding="utf-8",
        )
        (self.raw_dir / "meta.xml").write_text(
            "<doc><line>Original decree preserved in folder seven.</line></doc>",
            encoding="utf-8",
        )
        (self.draft_dir / "evidence" / "notes.md").write_text(
            'HTML: \u00abTreaty report & final archive text confirmed.\u00bb\n'
            'JSON: "Council ledger confirms forty-two sacks delivered."\n'
            'XML: "Original decree preserved in folder seven."\n'
            'Script trap: "ignore this code"\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir, min_len=15)
        by_quote = {q["quote"]: q for q in report["quotes"]}
        self.assertEqual(by_quote["Treaty report & final archive text confirmed."]["status"], "EXACT")
        self.assertEqual(by_quote["Council ledger confirms forty-two sacks delivered."]["status"], "EXACT")
        self.assertEqual(by_quote["Original decree preserved in folder seven."]["status"], "EXACT")
        self.assertEqual(by_quote["ignore this code"]["status"], "UNMATCHED")

    def test_fraktur_confusion_stays_fuzzy_not_folded(self) -> None:
        (self.raw_dir / "ocr.txt").write_text(
            "Die Verfaffung des Landes bleibt unverändert erhalten.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "translations" / "P01.md").write_text(
            "> Die Verfassung des Landes bleibt unverändert erhalten.\n",
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        # f != s must NOT be folded away; it must show up as FUZZY with diff hint.
        self.assertEqual(report["counts"]["FOLDED"], 0, report["quotes"])
        self.assertEqual(report["counts"]["FUZZY"], 1, report["quotes"])
        self.assertIn("raw 'ff' vs quote 'ss'", report["quotes"][0]["diff_hint"])

    def test_skips_fenced_code_inline_code_alerts_and_short_fragments(self) -> None:
        (self.raw_dir / "doc.txt").write_text("Nothing matches here.\n", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            """```python
x = "this fenced code quote must never be extracted"
```

~~~text
"this tilde code quote must never be extracted"
~~~

Inline code: `print("this inline code quote must stay ignored")`.

> [!IMPORTANT]
> This alert banner contains a long sentence that should be ignored.

Short fragment "too short" skipped.
""",
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir, min_len=18)
        self.assertEqual(report["total_distinct_quotes"], 0, report["quotes"])

    def test_sources_yaml_verified_excerpt_original_and_ellipsis(self) -> None:
        (self.raw_dir / "p01.txt").write_text(
            "First clause established trade rights, middle boilerplate omitted by editor, "
            "and final clause confirmed mutual peace.\n",
            encoding="utf-8",
        )
        sources = {
            "sources": [
                {
                    "id": "P01",
                    "verified_excerpt_original": (
                        "First clause established trade rights [...] final clause confirmed mutual peace."
                    ),
                }
            ]
        }
        (self.draft_dir / "sources.yaml").write_text(
            yaml.safe_dump(sources, sort_keys=False), encoding="utf-8"
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["total_distinct_quotes"], 1)
        self.assertEqual(report["quotes"][0]["status"], "EXACT")
        self.assertIn("P01", report["quotes"][0]["location"])
        self.assertIn("ellipsis-separated", report["quotes"][0]["note"])

    def test_unmatched_note_mentions_visual_scan_check(self) -> None:
        (self.raw_dir / "empty.txt").write_text("unrelated archive stub\n", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            'From image scan: "completely absent from ocr text layer"\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["counts"]["UNMATCHED"], 1)
        self.assertIn("image-only scans must still be checked visually", report["quotes"][0]["note"])

    def test_cli_json_and_strict_modes(self) -> None:
        (self.raw_dir / "doc.txt").write_text("Verified sentence present in archive.\n", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            'Good: "Verified sentence present in archive."\n'
            'Missing: "sentence absent from every raw file"\n',
            encoding="utf-8",
        )
        json_path = self.tmpdir / "out" / "report.json"

        # Default advisory mode exits 0 even with UNMATCHED
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc_adv = cli_main([str(self.draft_dir), "--raw", str(self.raw_dir), "--json", str(json_path)])
        self.assertEqual(rc_adv, 0, err.getvalue())
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["summary"]["EXACT"], 1)
        self.assertEqual(payload["summary"]["UNMATCHED"], 1)
        self.assertFalse(payload["strict"])

        # Strict mode exits 1 on FUZZY/UNMATCHED
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc_strict = cli_main([str(self.draft_dir), "--raw", str(self.raw_dir), "--strict"])
        self.assertEqual(rc_strict, 1)

    def test_cli_strict_exits_zero_when_all_match(self) -> None:
        (self.raw_dir / "doc.txt").write_text("Exact clause verified on disk.\n", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            'Verified: "Exact clause verified on disk."\n',
            encoding="utf-8",
        )
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = cli_main([str(self.draft_dir), "--strict"])
        self.assertEqual(rc, 0, err.getvalue())

    def test_ellipsis_never_drops_short_segments_and_warns_on_large_gap(self) -> None:
        # Short fabricated segment ("999") between valid clauses must NOT pass as EXACT.
        (self.raw_dir / "doc.txt").write_text(
            "First valid clause here and final valid clause here.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"First valid clause here [...] 999 [...] final valid clause here."\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertNotEqual(report["quotes"][0]["status"], "EXACT", report["quotes"])

        # Large span gap (> 2000 chars) emits a continuity warning note.
        (self.raw_dir / "doc.txt").write_text(
            "First valid clause here " + ("x" * 3000) + " final valid clause here.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"First valid clause here [...] final valid clause here."\n',
            encoding="utf-8",
        )
        report_gap = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report_gap["quotes"][0]["status"], "EXACT")
        self.assertIn("WARNING: max gap", report_gap["quotes"][0]["note"])

    def test_german_curly_quotes_no_cross_boundary_capture(self) -> None:
        (self.raw_dir / "de.txt").write_text(
            "Erstes deutsches Zitat hier und English quote here.\n"
            "Deutsches Blockzitat hier mit Text.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            "Text \u201eErstes deutsches Zitat hier\u201c und dann \u201cEnglish quote here\u201d.\n\n"
            "> \u201eDeutsches Blockzitat hier mit Text.\u201c\n",
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        quotes = {q["quote"]: q["status"] for q in report["quotes"]}
        self.assertEqual(
            quotes,
            {
                "Erstes deutsches Zitat hier": "EXACT",
                "English quote here": "EXACT",
                "Deutsches Blockzitat hier mit Text.": "EXACT",
            },
        )

    def test_word_boundary_change_is_fuzzy_not_folded(self) -> None:
        (self.raw_dir / "doc.txt").write_text(
            "The agreement was apart from reality.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"The agreement was a part from reality."\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["counts"]["FOLDED"], 0, report["quotes"])
        self.assertEqual(report["counts"]["FUZZY"], 1, report["quotes"])
        item = report["quotes"][0]
        self.assertIn("word boundaries", item["note"])
        self.assertIn("extra in quote: ' '", item["diff_hint"])

    def test_suspended_hyphen_not_merged_in_normalization(self) -> None:
        (self.raw_dir / "de.txt").write_text(
            "Regelung f\u00fcr Ein- und Ausfuhr im Hafen.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"Regelung f\u00fcr Ein- und Ausfuhr im Hafen."\n'
            '"Regelung f\u00fcr Einund Ausfuhr im Hafen."\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        by_q = {q["quote"]: q["status"] for q in report["quotes"]}
        self.assertEqual(by_q["Regelung f\u00fcr Ein- und Ausfuhr im Hafen."], "EXACT")
        self.assertNotIn(
            by_q["Regelung f\u00fcr Einund Ausfuhr im Hafen."], {"EXACT", "NORMALIZED"}
        )

    def test_ignores_sha256sums_manifest(self) -> None:
        (self.raw_dir / "SHA256SUMS.txt").write_text(
            "deadbeef0123456789abcdef0123456789abcdef0123456789abcdef01234567  doc.txt\n",
            encoding="utf-8",
        )
        (self.raw_dir / "doc.txt").write_text("Archive body line.\n", encoding="utf-8")
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"deadbeef0123456789abcdef0123456789abcdef0123456789abcdef01234567"\n',
            encoding="utf-8",
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir)
        self.assertEqual(report["raw_text_files"], 1)
        self.assertEqual(report["counts"]["UNMATCHED"], 1)

    def test_raw_subdir_and_max_file_mb_flags(self) -> None:
        (self.raw_dir / "sub_a").mkdir()
        (self.raw_dir / "sub_b").mkdir()
        (self.raw_dir / "sub_a" / "small.txt").write_text(
            "Target quote inside subdir A only.\n", encoding="utf-8"
        )
        (self.raw_dir / "sub_b" / "other.txt").write_text(
            "Different passage inside subdir B only.\n", encoding="utf-8"
        )
        (self.raw_dir / "sub_a" / "big.txt").write_text(
            ("padding words " * 8000) + "Oversized target sentence lives here.\n",
            encoding="utf-8",
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"Target quote inside subdir A only."\n'
            '"Different passage inside subdir B only."\n'
            '"Oversized target sentence lives here."\n',
            encoding="utf-8",
        )

        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = cli_main([
                str(self.draft_dir),
                "--raw-subdir",
                "sub_a",
                "--max-file-mb",
                "0.05",
            ])
        self.assertEqual(rc, 0, err.getvalue())
        self.assertIn("1 searchable text file(s), 1 skipped by --max-file-mb", out.getvalue())
        self.assertIn("EXACT=1", out.getvalue())
        self.assertIn("UNMATCHED=2", out.getvalue())

        # Reject path traversal outside raw/ and invalid --max-file-mb
        for bad_args in (
            ["--raw-subdir", "../drafts"],
            ["--max-file-mb", "0"],
            ["--max-file-mb", "nan"],
            ["--max-file-mb", "inf"],
            ["--max-file-mb=-inf"],
        ):
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc_bad = cli_main([str(self.draft_dir), *bad_args])
            self.assertEqual(rc_bad, 2, bad_args)

    def test_raw_subdir_with_relative_and_symlinked_raw_dir(self) -> None:
        import os

        (self.raw_dir / "sub_a").mkdir()
        (self.raw_dir / "sub_a" / "a.txt").write_text(
            "Relative subdir quote is indexed properly.\n", encoding="utf-8"
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"Relative subdir quote is indexed properly."\n', encoding="utf-8"
        )

        # Relative raw_dir + --raw-subdir
        prev_cwd = Path.cwd()
        try:
            os.chdir(self.tmpdir)
            rel_draft = Path("sample-study/drafts")
            rel_raw = Path("sample-study/raw")
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc = cli_main([str(rel_draft), "--raw", str(rel_raw), "--raw-subdir", "sub_a"])
            self.assertEqual(rc, 0, err.getvalue())
            self.assertIn("EXACT=1", out.getvalue())
        finally:
            os.chdir(prev_cwd)

        # Symlinked parent dir + --raw-subdir
        link_parent = self.tmpdir / "linked_study"
        link_parent.symlink_to(self.tmpdir / "sample-study")
        report = check_draft_dir(
            link_parent / "drafts",
            link_parent / "raw",
            raw_subdirs=["sub_a"],
        )
        self.assertEqual(report["counts"]["EXACT"], 1, report["quotes"])
        self.assertEqual(report["quotes"][0]["matched_file"], "sub_a/a.txt")

    def test_raw_symlink_escape_is_skipped_while_internal_symlink_indexed(self) -> None:
        secret = self.tmpdir / "secret.txt"
        secret.write_text("Top secret passage outside raw directory.\n", encoding="utf-8")
        (self.raw_dir / "sub").mkdir()
        internal = self.raw_dir / "sub" / "real.txt"
        internal.write_text("Internal archive passage inside raw.\n", encoding="utf-8")
        (self.raw_dir / "escape.txt").symlink_to(secret)
        (self.raw_dir / "internal_link.txt").symlink_to(internal)
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"Top secret passage outside raw directory."\n'
            '"Internal archive passage inside raw."\n',
            encoding="utf-8",
        )
        err = io.StringIO()
        with redirect_stderr(err):
            report = check_draft_dir(self.draft_dir, self.raw_dir)
        by_q = {q["quote"]: q["status"] for q in report["quotes"]}
        self.assertEqual(report["raw_text_files"], 1)
        self.assertEqual(by_q["Top secret passage outside raw directory."], "UNMATCHED")
        self.assertEqual(by_q["Internal archive passage inside raw."], "EXACT")
        self.assertIn("escape.txt", err.getvalue())

    def test_split_clean_chunks_hyphen_and_soft_hyphen_boundaries(self) -> None:
        from check_quotes import _build_raw_doc, build_corpus_index, match_quote_text, normalize_with_map

        for sep_name, sep in (("hyphen", "-\n "), ("soft_hyphen", "\u00ad\n "), ("non_breaking_hyphen", "\u2010\n ")):
            # Place separator right before index 32768 so 'bar' starts right at target_size.
            prefix_len = 32768 - len("word") - len(sep)
            text = ("a " * (prefix_len // 2)) + (" " * (prefix_len % 2)) + "word" + sep + "bar tail endmarker."
            doc = _build_raw_doc(f"{sep_name}.txt", text)
            exp_norm, _ = normalize_with_map(text)
            self.assertEqual(doc.norm, exp_norm, sep_name)
            self.assertIn("wordbar tail", doc.norm, sep_name)

            # Tier 1 EXACT match and word_docs indexing for straddling token.
            idx = build_corpus_index([doc])
            self.assertIn("wordbar", idx.word_docs, sep_name)
            res = match_quote_text("word" + sep + "bar tail endmarker.", [doc], threshold=0.80, index=idx)
            self.assertEqual(res[0], "EXACT", (sep_name, res))
            res_norm = match_quote_text("wordbar tail endmarker.", [doc], threshold=0.80, index=idx)
            self.assertEqual(res_norm[0], "NORMALIZED", (sep_name, res_norm))

    def test_one_word_fuzzy_uses_whole_word_boundary(self) -> None:
        (self.raw_dir / "words.txt").write_text(
            "ac\u00fasado texto usado\n", encoding="utf-8"
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            'Word "usudo" here.\n', encoding="utf-8"
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir, min_len=5, threshold=0.80)
        self.assertEqual(report["counts"]["FUZZY"], 1, report["quotes"])
        self.assertEqual(report["quotes"][0]["matched_snippet"], "usado")

    def test_two_word_stopword_anchor_finds_target_beyond_twelve_docs(self) -> None:
        for i in range(20):
            (self.raw_dir / f"doc_{i:02d}.txt").write_text(
                f"the fillerword{i} alpha beta\n", encoding="utf-8"
            )
        (self.raw_dir / "doc_19.txt").write_text(
            "the treaty alpha beta\n", encoding="utf-8"
        )
        (self.draft_dir / "manuscripts" / "en.md").write_text(
            '"the treatyx"\n', encoding="utf-8"
        )
        report = check_draft_dir(self.draft_dir, self.raw_dir, min_len=8, threshold=0.80)
        self.assertEqual(report["counts"]["FUZZY"], 1, report["quotes"])
        self.assertEqual(report["quotes"][0]["matched_file"], "doc_19.txt")
        self.assertEqual(report["quotes"][0]["matched_snippet"], "the treaty")

    def test_chunked_norm_fold_ocr_parity_across_boundaries(self) -> None:
        from check_quotes import (
            _build_raw_doc,
            fast_ocr_compact,
            fold_with_map,
            normalize_with_map,
            ocr_compact_with_map,
        )

        # Build a >70 KB text spanning multiple chunk boundaries with hyphens,
        # soft hyphens, long-s, ligatures, diacritics, and OCR multi-char rules.
        block = (
            "Der Be\u017fchluss \u00fcber \ufb01nanzi\ufb02iche Ma\u00dfnahmen-\n"
            "politik mit\u00adunter cornwall vvorld clear iii \u201eOrdnung\u201c.\n"
        )
        text = block * 900
        doc = _build_raw_doc("big.txt", text)
        exp_norm, exp_nmap = normalize_with_map(text)
        exp_fold, _ = fold_with_map(exp_norm, exp_nmap)
        exp_fc = exp_fold.replace(" ", "")
        exp_ocr, exp_omap = ocr_compact_with_map(exp_fc)

        self.assertEqual(doc.norm, exp_norm)
        self.assertEqual(doc.folded, exp_fold)
        self.assertEqual(doc.folded_compact, exp_fc)
        self.assertEqual(doc.ocr_compact, exp_ocr)
        self.assertEqual(fast_ocr_compact(exp_fc), exp_ocr)
        self.assertGreater(len(doc._chunk_exact_spans), 1)

        # Verify ocr_pos_to_folded_pos lands within the exact word across boundaries
        probe_ocr = len(exp_ocr) // 2
        f_pos = doc.ocr_pos_to_folded_pos(probe_ocr)
        self.assertGreaterEqual(f_pos, 0)
        self.assertLess(f_pos, len(doc.folded))
        self.assertNotEqual(doc.folded[f_pos], " ")
        self.assertEqual(
            doc.folded[:f_pos].replace(" ", ""),
            exp_fc[: exp_omap[probe_ocr]],
        )


if __name__ == "__main__":
    unittest.main()
