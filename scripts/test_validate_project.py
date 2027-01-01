#!/usr/bin/env python3
"""Unit tests for scripts/validate_project.py."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import io
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

from validate_project import main as cli_main
from validate_project import validate_project


def make_valid_package(root: Path, slug: str = "1800-sample-study", published: bool = False) -> Path:
    pkg = root / slug
    if not published:
        pkg = root / slug / "drafts"
    (pkg / "manuscripts").mkdir(parents=True, exist_ok=True)
    (pkg / "translations").mkdir(parents=True, exist_ok=True)
    (pkg / "evidence").mkdir(parents=True, exist_ok=True)

    status = "ai-independently-verified" if published else "author-claimed"
    meta = {
        "slug": slug,
        "title": "Sample Treaty Study",
        "subtitle": "Popular summary vs. bilingual treaty record",
        "finding_type": "Type C",
        "narrative_target": "popular_reference",
        "verification_status": status,
        "confidence_tier": "DIRECT-PRIMARY",
        "regions": ["South America"],
        "countries_modern": ["Suriname"],
        "time_period": {"start_year": 1800, "end_year": 1805, "label": "Early 19th Century"},
        "languages": {"manuscripts": ["en"], "primary_sources": ["nl"], "secondary_sources": ["en"]},
        "tags": ["treaty", "maroons"],
        "version": "1.0.0" if published else "0.1.0",
        "published_date": "2026-12-22" if published else None,
        "last_verified": "2026-12-22" if published else None,
        "verification_summary": "Verified all sources cleanly." if published else "Pending independent review.",
        "ai_provenance": {
            "drafting_models": ["Google Gemini 3 Pro"],
            "verifier_models": ["Anthropic Claude Sonnet 4"] if published else [],
        },
        "summary": "A concise summary of the sample study.",
    }
    (pkg / "meta.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")

    sources = {
        "sources": [
            {
                "id": "P01",
                "tier": "Tier 1",
                "type": "treaty",
                "title": "Treaty Text",
                "author_or_issuer": "Council",
                "date": "1800-01-01",
                "language": "nl",
                "repository": "National Archives",
                "call_number_or_locator": "Box 1, fol. 2",
                "canonical_url": "https://example.org/treaty",
                "persistent_id": "ark:/12345/abc",
                "snapshot_url": None,
                "accessed_date": "2026-12-22",
                "license_status": "Public Domain",
                "inspection_level": "full_text",
                "ocr_or_scan_checked": True,
                "notes": "Official treaty manuscript.",
            },
            {
                "id": "M01",
                "tier": "Tier 4",
                "type": "reference",
                "title": "Sample Encyclopedia Entry",
                "author_or_issuer": "Wikipedia",
                "date": "2026-12-22",
                "language": "en",
                "repository": "Wikipedia",
                "call_number_or_locator": "rev. 12345",
                "canonical_url": "https://en.wikipedia.org/wiki/Sample",
                "persistent_id": "oldid=12345",
                "snapshot_url": None,
                "accessed_date": "2026-12-22",
                "license_status": "CC BY-SA 4.0",
                "inspection_level": "full_text",
                "ocr_or_scan_checked": True,
                "notes": "Mainstream baseline.",
            },
        ]
    }
    (pkg / "sources.yaml").write_text(yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")

    claims = {
        "claims": [
            {
                "id": "C01",
                "core": True,
                "statement": "Article 1 of the 1800 text establishes specific terms.",
                "mainstream_contrast": "M01 omits Article 1.",
                "verification_status": status,
                "confidence_tier": "DIRECT-PRIMARY",
                "supporting_sources": [{"source_id": "P01", "locator": "Art. 1", "note": "Verified."}],
                "counter_or_nuance_sources": [],
                "verifier_notes": "Confirmed." if published else "Pending.",
            }
        ]
    }
    (pkg / "claims.yaml").write_text(yaml.safe_dump(claims, sort_keys=False), encoding="utf-8")

    (pkg / "README.md").write_text(
        f"""# Sample Treaty Study

| Field | Value |
| :--- | :--- |
| **Verification Status** | `{status}` |
| **Confidence Tier** | `DIRECT-PRIMARY` |
| **Finding Type** | `Type C` |
| **Narrative Being Corrected** | `popular_reference` |
| **Last Verified** | `2026-12-22` |

> **AI-Based Research Notice:** Researched by AI agents. It has **not** been verified by the repository author.

See `C01` citing [P01] and [M01].
""",
        encoding="utf-8",
    )

    (pkg / "manuscripts" / "en.md").write_text(
        f"""# Sample Treaty Study

- **Finding Type:** `Type C`
- **Verification Status:** `{status}`
- **Confidence Tier:** `DIRECT-PRIMARY`

## 1. Executive Summary
Compare [M01] against [P01] (`C01`).

## 6. Steelman, Counter-Arguments, Limits & Open Questions
Strongest mainstream argument and archival limits.
""",
        encoding="utf-8",
    )

    (pkg / "sources.md").write_text(
        """# Sources

### `[P01]` Treaty Text
### `[M01]` Sample Encyclopedia Entry
""",
        encoding="utf-8",
    )

    report_dir = pkg if published else pkg.parent
    (report_dir / "VERIFICATION_REPORT.md").write_text(
        f"# Report — `{slug}`\n\n- **Verifier Model:** Anthropic Claude Sonnet 4\n- **Final Verdict:** `PASS`\n",
        encoding="utf-8",
    )
    if published:
        (pkg / "manuscripts" / f"{slug}-en.tex").write_text(
            "\\documentclass{article}\n\\begin{document}\nSample\\hypertarget{src:P01}{[P01]}\n\\hypertarget{src:M01}{[M01]}\n\\end{document}\n",
            encoding="utf-8",
        )
        (pkg / "manuscripts" / f"{slug}-en.pdf").write_bytes(b"%PDF-1.4\n% minimal test pdf\n%%EOF\n")
        (pkg / "CHANGELOG.md").write_text(
            "# Changelog\n\n## [1.0.0] - 2026-12-22\n- Promoted from `workspace/1800-sample-study/`.\n",
            encoding="utf-8",
        )

    return pkg


def replace_in(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{old!r} occurs {text.count(old)} times in {path.name}"
    path.write_text(text.replace(old, new), encoding="utf-8")


def append_to(path: Path, text: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


class ValidateProjectTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir)

    def test_valid_draft_passes(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        res = validate_project(pkg, mode="draft")
        self.assertTrue(res.ok, res.errors)

    def test_valid_published_passes(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        res = validate_project(pkg, mode="published")
        self.assertTrue(res.ok, res.errors)

    def test_verified_edition_with_stale_draft_status_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        tex = next(iter(sorted((pkg / "manuscripts").glob("*.tex"))))
        tex.write_text(tex.read_text(encoding="utf-8") + "\n% author-claimed\n", encoding="utf-8")
        res = validate_project(pkg, mode="published")
        self.assertFalse(res.ok)
        self.assertTrue(any(".tex still contains draft wording" in e for e in res.errors), res.errors)

    def test_verified_edition_rejects_localized_draft_wording_but_allows_non_human_notice(self) -> None:
        for idx, bad in enumerate((
            "아직 독립 검증을 거치지 않았습니다.",
            "noch nicht verifiziert",
            "尚未审核",
        )):
            pkg = make_valid_package(self.tmpdir, slug=f"180{idx}-bad-draft", published=True)
            tex = next(iter(sorted((pkg / "manuscripts").glob("*.tex"))))
            tex.write_text(tex.read_text(encoding="utf-8") + "\n" + bad + "\n", encoding="utf-8")
            res = validate_project(pkg, mode="published")
            self.assertFalse(res.ok, bad)
            self.assertTrue(any(".tex still contains draft wording" in e for e in res.errors), res.errors)

        ok_pkg = make_valid_package(self.tmpdir, slug="1809-ok-notice", published=True)
        tex = next(iter(sorted((ok_pkg / "manuscripts").glob("*.tex"))))
        tex.write_text(tex.read_text(encoding="utf-8") + "\n인간 연구자의 검증은 거치지 않았으므로\n", encoding="utf-8")
        res_ok = validate_project(ok_pkg, mode="published")
        self.assertTrue(res_ok.ok, res_ok.errors)

    def test_published_tex_rejects_leaked_claim_tags_stub_links_and_localized_metadata(self) -> None:
        cases = (
            ("1810-claim-plain", "Body text (C01).", "internal claim tag"),
            ("1811-claim-fullwidth", "Body text（\\codetag{C01}）。", "internal claim tag"),
            ("1812-claim-multi", "Body text (C01, C02).", "internal claim tag"),
            ("1813-claim-range", "Body text (C01–C03).", "internal claim tag"),
            ("1814-claim-cjk-multi", "Body text（C01、C02）。", "internal claim tag"),
            ("1815-stub-md", "\\nolinkurl{../sources.md}", "internal repository reference"),
            ("1816-stub-yaml", "See \\nolinkurl{../sources.yaml}", "internal repository reference"),
            ("1817-meta-de", "\\textbf{Verifikationsstatus} \\codetag{ai-independently-verified}", "leaked preamble metadata"),
            ("1818-meta-ai-ko", "\\textbf{AI 기반 연구 고지} draft.", "leaked preamble metadata"),
            ("1819-meta-en-vs", "\\textbf{Verification Status} \\codetag{ai-independently-verified}", "leaked preamble metadata"),
            ("1820-meta-en-ct", "\\textbf{Confidence Tier} \\codetag{DIRECT-PRIMARY}", "leaked preamble metadata"),
            ("1821-meta-en-ft", "\\textbf{Finding Type} \\codetag{Type C}", "leaked preamble metadata"),
            ("1822-meta-en-slug", "\\textbf{Slug} \\codetag{1822-meta-en-slug}", "leaked preamble metadata"),
            ("1823-meta-en-lang", "\\textbf{Edition Language} English", "leaked preamble metadata"),
        )
        for slug, snippet, expected in cases:
            pkg = make_valid_package(self.tmpdir, slug=slug, published=True)
            tex = next(iter(sorted((pkg / "manuscripts").glob("*.tex"))))
            tex.write_text(tex.read_text(encoding="utf-8") + "\n" + snippet + "\n", encoding="utf-8")
            res = validate_project(pkg, mode="published")
            self.assertFalse(res.ok, f"{slug} unexpectedly passed")
            self.assertTrue(any(expected in e for e in res.errors), f"{slug}: {res.errors}")

        ok_pkg = make_valid_package(self.tmpdir, slug="1824-tex-comments-and-prose", published=True)
        tex = next(iter(sorted((ok_pkg / "manuscripts").glob("*.tex"))))
        tex.write_text(
            tex.read_text(encoding="utf-8")
            + "\n% comment with (C01, C02) and \\textbf{Slug}\n"
            + "Series (C01 compounds and C02 derivatives) or Model C1.\n",
            encoding="utf-8",
        )
        res_ok = validate_project(ok_pkg, mode="published")
        self.assertTrue(res_ok.ok, res_ok.errors)

    def test_missing_persistent_id_and_snapshot_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        s_path = pkg / "sources.yaml"
        data = yaml.safe_load(s_path.read_text(encoding="utf-8"))
        data["sources"][0]["persistent_id"] = None
        data["sources"][0]["snapshot_url"] = None
        s_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("persistent_id" in e for e in res.errors))

    def test_weakest_core_claim_mismatch_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        c_path = pkg / "claims.yaml"
        data = yaml.safe_load(c_path.read_text(encoding="utf-8"))
        data["claims"][0]["confidence_tier"] = "PROVISIONAL-HYPOTHESIS"
        c_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("Weakest-core-claim" in e for e in res.errors))

    def test_dangling_citation_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        ms = pkg / "manuscripts" / "en.md"
        ms.write_text(ms.read_text(encoding="utf-8") + "\nSee [P99].\n", encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("[P99]" in e for e in res.errors))

    def test_same_company_verifier_fails_published(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        m_path = pkg / "meta.yaml"
        meta = yaml.safe_load(m_path.read_text(encoding="utf-8"))
        meta["ai_provenance"]["verifier_models"] = ["Google Gemini 2.5 Pro"]
        m_path.write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
        res = validate_project(pkg, mode="published")
        self.assertFalse(res.ok)
        self.assertTrue(any("share company" in e for e in res.errors))

    def test_compare_draft_allows_only_status_changes(self) -> None:
        draft_root = self.tmpdir / "workspace"
        pub_root = self.tmpdir / "projects"
        draft_pkg = make_valid_package(draft_root, published=False)
        pub_pkg = make_valid_package(pub_root, published=True)
        res = validate_project(pub_pkg, mode="published", compare_draft=draft_pkg)
        self.assertTrue(res.ok, res.errors)

        # Introduce unauthorized substantive edit in published manuscript
        ms = pub_pkg / "manuscripts" / "en.md"
        ms.write_text(ms.read_text(encoding="utf-8") + "\nUnauthorized new thesis paragraph.\n", encoding="utf-8")
        res2 = validate_project(pub_pkg, mode="published", compare_draft=draft_pkg)
        self.assertFalse(res2.ok)
        self.assertTrue(any("Post-PASS disallowed edit" in e for e in res2.errors))

    def test_compare_draft_preserves_verifier_original(self) -> None:
        draft = make_valid_package(self.tmpdir / "workspace")
        pub = make_valid_package(self.tmpdir / "projects", published=True)
        original = draft.parent / "VERIFICATION_REPORT.md"
        published = pub / original.name
        for path in (original, published):
            append_to(path, "\nAudit notes.\n\n**Final Verdict:** `PASS`\n")
        result = validate_project(pub, mode="published", compare_draft=draft)
        self.assertTrue(result.ok, result.errors)
        replace_in(published, "Audit notes.", "Changed notes.")
        result = validate_project(pub, mode="published", compare_draft=draft)
        self.assertTrue(any("differs from the original" in e for e in result.errors), result.errors)
        original.unlink()
        result = validate_project(pub, mode="published", compare_draft=draft)
        self.assertTrue(any("Missing original" in e for e in result.errors), result.errors)
        # A public clone can still validate a release without private records.
        self.assertTrue(validate_project(pub, mode="published").ok)

    def test_edition_links_do_not_exempt_unreviewed_claims(self) -> None:
        draft = make_valid_package(self.tmpdir / "workspace", published=False)
        pub = make_valid_package(self.tmpdir / "projects", published=True)
        link = (
            "- **English (`en`):** [manuscripts/1800-sample-study-en.pdf](manuscripts/1800-sample-study-en.pdf) · "
            "[manuscripts/1800-sample-study-en.tex](manuscripts/1800-sample-study-en.tex) *(canonical verified edition)*"
        )
        readme = pub / "README.md"
        with readme.open("a", encoding="utf-8") as out:
            out.write(f"\n{link}\n")
        result = validate_project(pub, mode="published", compare_draft=draft)
        self.assertTrue(result.ok, result.errors)
        for filename, extra in [
            ("README.md", link + " New claim."),
            ("README.md", link.replace("-en.", "-it.").replace("`en`", "`it`")),
            ("manuscripts/en.md", "New claim [see paper](manuscripts/1800-sample-study-en.pdf)."),
            ("manuscripts/en.md", link),
        ]:
            with self.subTest(filename=filename, extra=extra):
                path = pub / filename
                before = path.read_text(encoding="utf-8")
                path.write_text(f"{before}\n{extra}\n", encoding="utf-8")
                result = validate_project(pub, mode="published", compare_draft=draft)
                path.write_text(before, encoding="utf-8")
                self.assertTrue(any("Post-PASS disallowed edit" in e for e in result.errors), result.errors)

    def test_local_path_leak_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        ms = pkg / "manuscripts" / "en.md"
        ms.write_text(ms.read_text(encoding="utf-8") + "\nFile at /Users/alice/secret.pdf\n", encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("leak" in e for e in res.errors))

    def test_pass_with_minor_revisions_rejected_for_published(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        (pkg / "VERIFICATION_REPORT.md").write_text(
            "# Report\n\n- **Final Verdict:** `PASS WITH MINOR REVISIONS`\n",
            encoding="utf-8",
        )
        res = validate_project(pkg, mode="published")
        self.assertFalse(res.ok)
        self.assertTrue(any("unambiguous 'PASS'" in e for e in res.errors))

    def test_evidence_attribution_enforced(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        (pkg / "evidence" / "comparison.csv").write_text("col1,col2\na,b\n", encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("ATTRIBUTION.md" in e for e in res.errors))

        (pkg / "evidence" / "ATTRIBUTION.md").write_text(
            "# Attribution\n\n| comparison.csv | Table | P01 | CC0 |\n",
            encoding="utf-8",
        )
        res2 = validate_project(pkg, mode="draft")
        self.assertTrue(res2.ok, res2.errors)

    def test_baseline_documents_the_contrast_only(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        path = pkg / "claims.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        claim = data["claims"][0]
        claim["baseline_sources"] = [{"source_id": "M01", "locator": "Revision 12345, lead"}]
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        result = validate_project(pkg, mode="draft")
        self.assertTrue(result.ok, result.errors)
        claim["supporting_sources"] = []
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        self.assertIn("supporting_sources", str(validate_project(pkg, mode="draft").errors))

    def test_baseline_locator_and_source_validation(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        path = pkg / "claims.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for refs in (None, "M01", [None], [{"source_id": "M01", "locator": " "}],
                     [{"source_id": "P01", "locator": "p. 1"}],
                     [{"source_id": "M99", "locator": "lead"}],
                     [{"source_id": ["M01"], "locator": "lead"}]):
            with self.subTest(refs=refs):
                data["claims"][0]["baseline_sources"] = refs
                path.write_text(yaml.safe_dump(data), encoding="utf-8")
                self.assertIn("baseline", str(validate_project(pkg, mode="draft").errors))

    def test_baseline_requires_inspection_of_the_whole_account(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        path = pkg / "claims.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        data["claims"][0]["baseline_sources"] = [{"source_id": "M01", "locator": "lead"}]
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        registry = pkg / "sources.yaml"
        sources = yaml.safe_load(registry.read_text(encoding="utf-8"))
        for level in ("excerpt", "metadata_only", "abstract_only"):
            with self.subTest(level=level):
                sources["sources"][1]["inspection_level"] = level
                registry.write_text(yaml.safe_dump(sources), encoding="utf-8")
                self.assertIn("requires full_text", str(validate_project(pkg, mode="draft").errors))

    def test_bad_claim_values_return_diagnostics(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        path = pkg / "claims.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        claim = data["claims"][0]
        claim["confidence_tier"] = []
        for key in ("supporting_sources", "counter_or_nuance_sources"):
            claim[key] = [{"source_id": {}, "locator": "p. 14"}]
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        errors = str(validate_project(pkg, mode="draft").errors)
        for message in ("invalid confidence_tier", "unknown supporting source", "unknown counter_or_nuance"):
            self.assertIn(message, errors)

    def test_tier4_mainstream_source_in_supporting_sources_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        c_path = pkg / "claims.yaml"
        data = yaml.safe_load(c_path.read_text(encoding="utf-8"))
        data["claims"][0]["supporting_sources"].append(
            {"source_id": "M01", "locator": "Section 1", "note": "Invalid Tier 4 support."}
        )
        c_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")

        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("Tier 4" in e and "M01" in e for e in res.errors), res.errors)

        # Moving M01 to counter_or_nuance_sources (baseline contrast) must pass cleanly
        data["claims"][0]["supporting_sources"].pop()
        data["claims"][0]["counter_or_nuance_sources"].append(
            {"source_id": "M01", "locator": "Section 1", "note": "Mainstream baseline contrast."}
        )
        c_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        res2 = validate_project(pkg, mode="draft")
        self.assertTrue(res2.ok, res2.errors)

    def test_category_mainstream_baseline_in_supporting_sources_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        s_path = pkg / "sources.yaml"
        s_data = yaml.safe_load(s_path.read_text(encoding="utf-8"))
        s_data["sources"][0]["category"] = "mainstream_baseline"
        s_path.write_text(yaml.safe_dump(s_data, sort_keys=False), encoding="utf-8")

        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("Tier 4" in e and "P01" in e for e in res.errors), res.errors)

    def test_readme_unresolved_citation_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        readme = pkg / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8") + "\nDangling refs: [P99] and `[S99]`.\n",
            encoding="utf-8",
        )
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("README.md" in e and "[P99]" in e for e in res.errors), res.errors)
        self.assertTrue(any("README.md" in e and "[S99]" in e for e in res.errors), res.errors)

    def test_translations_unresolved_citation_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        t_file = pkg / "translations" / "P01.md"
        t_file.write_text(
            "# Parallel Text — `[P01]`\n\nCompared against [M01] (baseline).\n",
            encoding="utf-8",
        )
        res_ok = validate_project(pkg, mode="draft")
        self.assertTrue(res_ok.ok, res_ok.errors)

        t_file.write_text(
            t_file.read_text(encoding="utf-8") + "\nSee also [P99] and `[M99]`.\n",
            encoding="utf-8",
        )
        res_bad = validate_project(pkg, mode="draft")
        self.assertFalse(res_bad.ok)
        self.assertTrue(any("translations/P01.md" in e and "[P99]" in e for e in res_bad.errors), res_bad.errors)
        self.assertTrue(any("translations/P01.md" in e and "[M99]" in e for e in res_bad.errors), res_bad.errors)

    def test_markdown_links_and_code_blocks_no_false_positives(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        tricky_md = """
```yaml
# Fenced backtick code block
example: "[P99] [S99] [M99]"
```

~~~text
Tilde fenced code block: [P98]
~~~

Inline link text: [P97](https://example.org/p97) and [see [S97]](https://example.org/wiki_(1800))
Inline link URL: [doc](https://example.org/items/[M97]) and ![P96](https://example.org/img.png)
Reference links: [label][P95], [S95][ext-ref], [M95][], and shortcut [P95]
Inline code snippet: `extract("[P94]")` and ``[S94]``
Valid citation with parenthetical: [P01] (fol. 1r) and `[M01]`.

[P95]: https://example.org/ref-p95
[ext-ref]: https://example.org/ext
"""
        for rel in (Path("README.md"), Path("manuscripts/en.md")):
            path = pkg / rel
            path.write_text(path.read_text(encoding="utf-8") + tricky_md, encoding="utf-8")
        (pkg / "translations" / "P01.md").write_text("# Parallel Text `[P01]`\n" + tricky_md, encoding="utf-8")

        res = validate_project(pkg, mode="draft")
        self.assertTrue(res.ok, res.errors)
        self.assertEqual(res.warnings, [])

        # Confirm backtick-wrapped standalone unknown citation IS still caught
        t_path = pkg / "translations" / "P01.md"
        t_path.write_text(t_path.read_text(encoding="utf-8") + "\nBroken standalone `[P88]`.\n", encoding="utf-8")
        res2 = validate_project(pkg, mode="draft")
        self.assertFalse(res2.ok)
        self.assertTrue(any("translations/P01.md" in e and "[P88]" in e for e in res2.errors), res2.errors)

    def test_evidence_attribution_mentions_every_file_strictly(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        (pkg / "evidence" / "data.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (pkg / "evidence" / "metadata.csv").write_text("k,v\nx,y\n", encoding="utf-8")
        (pkg / "evidence" / "ATTRIBUTION.md").write_text(
            "# Attribution\n\n| `metadata.csv` | Meta | P01 | CC0 |\n",
            encoding="utf-8",
        )
        # 'data.csv' must NOT be falsely satisfied by substring match inside 'metadata.csv'
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("evidence/data.csv" in e for e in res.errors), res.errors)

        (pkg / "evidence" / "ATTRIBUTION.md").write_text(
            "# Attribution\n\n| `metadata.csv` | Meta | `[P01]` | CC0 |\n| `data.csv` | Data | `[P01]` | CC0 |\n",
            encoding="utf-8",
        )
        res2 = validate_project(pkg, mode="draft")
        self.assertTrue(res2.ok, res2.errors)

        # Duplicate basenames in distinct subdirectories require explicit relative path documentation
        (pkg / "evidence" / "a").mkdir(parents=True, exist_ok=True)
        (pkg / "evidence" / "b").mkdir(parents=True, exist_ok=True)
        (pkg / "evidence" / "a" / "chart.csv").write_text("x\n1\n", encoding="utf-8")
        (pkg / "evidence" / "b" / "chart.csv").write_text("x\n2\n", encoding="utf-8")
        (pkg / "evidence" / "ATTRIBUTION.md").write_text(
            (pkg / "evidence" / "ATTRIBUTION.md").read_text(encoding="utf-8")
            + "| `a/chart.csv` | Chart A | `[P01]` | CC0 |\n",
            encoding="utf-8",
        )
        res3 = validate_project(pkg, mode="draft")
        self.assertFalse(res3.ok)
        self.assertTrue(any("evidence/b/chart.csv" in e for e in res3.errors), res3.errors)

        # Unresolved citation inside evidence/ATTRIBUTION.md is also rejected
        (pkg / "evidence" / "ATTRIBUTION.md").write_text(
            (pkg / "evidence" / "ATTRIBUTION.md").read_text(encoding="utf-8")
            + "| `b/chart.csv` | Chart B | `[P99]` | CC0 |\n",
            encoding="utf-8",
        )
        res4 = validate_project(pkg, mode="draft")
        self.assertFalse(res4.ok)
        self.assertTrue(any("evidence/ATTRIBUTION.md" in e and "[P99]" in e for e in res4.errors), res4.errors)

    def test_bare_root_url_warns_for_primary_and_secondary(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        s_path = pkg / "sources.yaml"
        s_data = yaml.safe_load(s_path.read_text(encoding="utf-8"))
        # Primary with trailing-slash root URL
        s_data["sources"][0]["canonical_url"] = "https://example.org/"
        # Add secondary with empty-path root URL
        s_data["sources"].append(
            {
                "id": "S01",
                "tier": "Tier 3",
                "type": "journal_article",
                "title": "Scholarly Study",
                "author_or_issuer": "Historian",
                "date": "2020",
                "language": "en",
                "repository": "Author Site",
                "call_number_or_locator": "pp. 1-10",
                "canonical_url": "https://scholar.example.org",
                "persistent_id": "doi:10.1234/example",
                "snapshot_url": None,
                "accessed_date": "2026-12-22",
                "license_status": "Copyrighted (citation/fair-use only)",
                "inspection_level": "excerpt",
                "ocr_or_scan_checked": True,
                "notes": "Secondary analysis.",
            }
        )
        s_path.write_text(yaml.safe_dump(s_data, sort_keys=False), encoding="utf-8")
        (pkg / "sources.md").write_text(
            (pkg / "sources.md").read_text(encoding="utf-8") + "### `[S01]` Scholarly Study\n",
            encoding="utf-8",
        )
        (pkg / "README.md").write_text(
            (pkg / "README.md").read_text(encoding="utf-8") + "Also see [S01].\n",
            encoding="utf-8",
        )

        res = validate_project(pkg, mode="draft")
        self.assertTrue(res.ok, res.errors)
        self.assertTrue(any("[P01]" in w and "bare root" in w for w in res.warnings), res.warnings)
        self.assertTrue(any("[S01]" in w and "bare root" in w for w in res.warnings), res.warnings)

    def test_root_url_with_query_fragment_or_tier4_does_not_warn(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        s_path = pkg / "sources.yaml"
        s_data = yaml.safe_load(s_path.read_text(encoding="utf-8"))
        # Primary with query parameter on root path -> specific item, no warning
        s_data["sources"][0]["canonical_url"] = "https://example.org/?doc=1762"
        # Tier 4 mainstream source with bare root URL -> exempt from warning
        s_data["sources"][1]["canonical_url"] = "https://en.wikipedia.org/"
        # Secondary with fragment on root path -> no warning
        s_data["sources"].append(
            {
                "id": "S01",
                "tier": "Tier 3",
                "type": "journal_article",
                "title": "Scholarly Note",
                "author_or_issuer": "Historian",
                "date": "2020",
                "language": "en",
                "repository": "Journal",
                "call_number_or_locator": "sec. 2",
                "canonical_url": "https://journal.example.org/#article-2",
                "persistent_id": "doi:10.1234/example2",
                "snapshot_url": None,
                "accessed_date": "2026-12-22",
                "license_status": "Copyrighted (citation/fair-use only)",
                "inspection_level": "excerpt",
                "ocr_or_scan_checked": True,
                "notes": "Secondary note.",
            }
        )
        s_path.write_text(yaml.safe_dump(s_data, sort_keys=False), encoding="utf-8")
        (pkg / "sources.md").write_text(
            (pkg / "sources.md").read_text(encoding="utf-8") + "### `[S01]` Scholarly Note\n",
            encoding="utf-8",
        )
        (pkg / "README.md").write_text(
            (pkg / "README.md").read_text(encoding="utf-8") + "Also see [S01].\n",
            encoding="utf-8",
        )

        res = validate_project(pkg, mode="draft")
        self.assertTrue(res.ok, res.errors)
        self.assertEqual(res.warnings, [])

    def test_verdict_line_must_be_exactly_pass(self) -> None:
        reports = {
            "unfilled template": "- **Final Verdict:** `PASS` | `PASS WITH MINOR REVISIONS` | `FAIL / REWORK`",
            "text after verdict": "- **Final Verdict:** `PASS` WITH MINOR REVISIONS",
            "two verdicts": "- **Final Verdict:** `PASS`\n- **Final Verdict:** `FAIL / REWORK`",
            "conflicting footer": "- **Final Verdict:** `PASS`\n\n**Final Verdict:** `FAIL / REWORK`",
            "duplicate header": "- **Final Verdict:** `PASS`\n- **Final Verdict:** `PASS`",
            "duplicate failure": "- **Final Verdict:** `FAIL`\n\n**Final Verdict:** `FAIL`",
            "quoted": "> **Final Verdict:** PASS",
            "indented": "    **Final Verdict:** PASS",
            "fenced": "~~~md\n- **Final Verdict:** PASS\n~~~",
            "inline example": "Example **Final Verdict:** PASS",
            "comment": "<!--\n- **Final Verdict:** PASS\n-->",
            "unbalanced": "- **Final Verdict:** `PASS",
            "other failure": "- **Final Verdict:** PASS\n**Verdict:** `FAIL / REWORK`",
            "other conditional": "- **Verdict:** PASS WITH MINOR REVISIONS\n**Final Verdict:** PASS",
            "plain conflicting line": "**Final Verdict:** PASS\nFinal verdict: FAIL",
            "conflicting list entry": "**Final Verdict:** PASS\n* **Final verdict**: `REWORK`",
            "conditional heading": "**Final Verdict:** PASS\n## Verdict: **PASS** WITH MINOR REVISIONS",
        }
        for name, text in reports.items():
            with self.subTest(name):
                pkg = make_valid_package(self.tmpdir / name.replace(" ", "-"), published=True)
                replace_in(pkg / "VERIFICATION_REPORT.md", "- **Final Verdict:** `PASS`", text)
                res = validate_project(pkg, mode="published")
                self.assertEqual(len(res.errors), 1, res.errors)
                self.assertIn("VERIFICATION_REPORT.md", res.errors[0])

    def test_verdict_formatting_variants_pass(self) -> None:
        for idx, verdict in enumerate(("PASS", "`PASS`", "**PASS**", "**`PASS`**")):
            with self.subTest(verdict):
                pkg = make_valid_package(self.tmpdir / str(idx), published=True)
                replace_in(pkg / "VERIFICATION_REPORT.md", "`PASS`", verdict)
                res = validate_project(pkg, mode="published")
                self.assertTrue(res.ok, res.errors)

    def test_verdict_ignores_fenced_example_and_header_pointer(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        report = pkg / "VERIFICATION_REPORT.md"
        replace_in(report, "- **Final Verdict:** `PASS`",
                   "- **Verdict:** given on the last line.\n~~~\n**Final Verdict:** FAIL\n~~~")
        append_to(report, "\n**Final Verdict:** PASS\n")
        res = validate_project(pkg, mode="published")
        self.assertTrue(res.ok, res.errors)

    def test_grouped_unknown_citation_fails(self) -> None:
        for idx, cite in enumerate(("[P01, P98]", "[P01; S97]", "[P01, Art. 3; P96]", "`[P98, p. 3]`", "`[P01, P98]`", "`[P01, p. 2; S97, p. 4]`")):
            with self.subTest(cite):
                pkg = make_valid_package(self.tmpdir / str(idx), published=False)
                ms = pkg / "manuscripts" / "en.md"
                ms.write_text(ms.read_text(encoding="utf-8") + f"\nClaim {cite}.\n", encoding="utf-8")
                res = validate_project(pkg, mode="draft")
                self.assertTrue(any("cites unknown source" in e for e in res.errors), res.errors)

    def test_grouped_unknown_claim_fails(self) -> None:
        for idx, cite in enumerate(("(C01, C99)", "`C01, C99`", "`C01–C99`")):
            with self.subTest(cite):
                pkg = make_valid_package(self.tmpdir / str(idx), published=False)
                append_to(pkg / "README.md", f"\nSee {cite}.\n")
                res = validate_project(pkg, mode="draft")
                self.assertEqual(res.errors, ["README.md references unknown claim 'C99'"])

    def test_unknown_citation_in_evidence_markdown_fails(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        (pkg / "evidence" / "ATTRIBUTION.md").write_text("| `passages.md` | CC0 |\n", encoding="utf-8")
        (pkg / "evidence" / "passages.md").write_text("Quote `[P98, p. 2]`\n", encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertEqual(res.errors, ["evidence/passages.md cites unknown source '[P98]'"])

    def test_draft_wording_in_published_text_fails(self) -> None:
        for idx, text in enumerate(
            (
                "Verification status: `author-claimed`.",
                "It has **not** yet been audited by an independent AI verifier.",
                "| **Last Verified** | Not yet verified |",
            )
        ):
            for rel in ("README.md", "manuscripts/en.md"):
                with self.subTest(text=text, file=rel):
                    pkg = make_valid_package(self.tmpdir / f"{idx}-{rel[:3]}", published=True)
                    append_to(pkg / rel, f"\n{text}\n")
                    res = validate_project(pkg, mode="published")
                    self.assertEqual(len(res.errors), 1, res.errors)
                    self.assertIn("still contains draft wording", res.errors[0])

    def test_placeholder_metadata_in_published_package_fails(self) -> None:
        cases = {
            "verification_summary": "Pending independent AI adversarial review.",
            "version": "0.1.0",
            "last_verified": "2099-01-01",
        }
        for key, value in cases.items():
            with self.subTest(key):
                pkg = make_valid_package(self.tmpdir / key, published=True)
                meta = yaml.safe_load((pkg / "meta.yaml").read_text(encoding="utf-8"))
                meta[key] = value
                (pkg / "meta.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
                res = validate_project(pkg, mode="published")
                self.assertEqual(len(res.errors), 1, res.errors)
                self.assertIn(key, res.errors[0])
        pkg = make_valid_package(self.tmpdir / "notes", published=True)
        replace_in(pkg / "claims.yaml", "Confirmed.", "Populated during Stage 5 independent adversarial audit.")
        res = validate_project(pkg, mode="published")
        self.assertTrue(any("placeholder" in e for e in res.errors), res.errors)

    def test_report_must_belong_to_project_and_verifier(self) -> None:
        cases = {
            "other project": ("1800-sample-study", "1700-other-study", "slug"),
            "longer slug": ("1800-sample-study", "1800-sample-study-two", "slug"),
            "other company": ("Anthropic Claude Sonnet 4", "Google Gemini 3 Pro", "different verifier company"),
            "no model line": ("**Verifier Model:** Anthropic Claude Sonnet 4", "Verified", "Verifier Model"),
            "failed row": ("`PASS`", "`PASS`\n\n| C01 | `FAIL` | not found |", "FAIL"),
        }
        for name, (old, new, expected) in cases.items():
            with self.subTest(name):
                pkg = make_valid_package(self.tmpdir / name.replace(" ", "-"), published=True)
                replace_in(pkg / "VERIFICATION_REPORT.md", old, new)
                res = validate_project(pkg, mode="published")
                self.assertEqual(len(res.errors), 1, res.errors)
                self.assertIn(expected, res.errors[0])

    def test_claim_resting_on_abstracts_warns(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=False)
        sources = yaml.safe_load((pkg / "sources.yaml").read_text(encoding="utf-8"))
        sources["sources"][0]["inspection_level"] = "abstract_only"
        (pkg / "sources.yaml").write_text(yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertTrue(res.ok, res.errors)
        self.assertTrue(any("abstracts" in w for w in res.warnings), res.warnings)

    def test_metadata_only_inspection_level_and_warnings(self) -> None:
        # Pure metadata_only source is accepted (no error) and warns in both draft and published modes
        for mode, published in (("draft", False), ("published", True)):
            with self.subTest(mode=mode):
                pkg = make_valid_package(self.tmpdir / f"meta-{mode}", published=published)
                sources = yaml.safe_load((pkg / "sources.yaml").read_text(encoding="utf-8"))
                sources["sources"][0]["inspection_level"] = "metadata_only"
                (pkg / "sources.yaml").write_text(yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")
                res = validate_project(pkg, mode=mode)
                self.assertTrue(res.ok, res.errors)
                self.assertTrue(any("metadata_only" in w for w in res.warnings), res.warnings)

        # Mixed abstract_only + metadata_only supporting sources still warn
        pkg_mix = make_valid_package(self.tmpdir / "meta-abs-mix", published=False)
        s_path = pkg_mix / "sources.yaml"
        sources = yaml.safe_load(s_path.read_text(encoding="utf-8"))
        sources["sources"][0]["inspection_level"] = "metadata_only"
        s2 = dict(sources["sources"][0])
        s2["id"] = "S01"
        s2["tier"] = "Tier 3"
        s2["inspection_level"] = "abstract_only"
        sources["sources"].append(s2)
        s_path.write_text(yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")
        c_path = pkg_mix / "claims.yaml"
        claims = yaml.safe_load(c_path.read_text(encoding="utf-8"))
        claims["claims"][0]["supporting_sources"].append(
            {"source_id": "S01", "locator": "Abstract", "note": "Abstract check."}
        )
        c_path.write_text(yaml.safe_dump(claims, sort_keys=False), encoding="utf-8")
        append_to(pkg_mix / "sources.md", "### `[S01]` Secondary Source\n")
        append_to(pkg_mix / "README.md", "\nSee [S01].\n")
        res_mix = validate_project(pkg_mix, mode="draft")
        self.assertTrue(res_mix.ok, res_mix.errors)
        self.assertTrue(
            any("abstract_only/metadata_only" in w for w in res_mix.warnings), res_mix.warnings
        )

        # Adding a full_text supporting source clears the metadata_only warning
        s3 = dict(sources["sources"][0])
        s3["id"] = "P02"
        s3["tier"] = "Tier 1"
        s3["inspection_level"] = "full_text"
        sources["sources"].append(s3)
        s_path.write_text(yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")
        claims["claims"][0]["supporting_sources"].append(
            {"source_id": "P02", "locator": "p. 1", "note": "Full text check."}
        )
        c_path.write_text(yaml.safe_dump(claims, sort_keys=False), encoding="utf-8")
        append_to(pkg_mix / "sources.md", "### `[P02]` Full Primary\n")
        append_to(pkg_mix / "README.md", "\nSee [P02].\n")
        res_full = validate_project(pkg_mix, mode="draft")
        self.assertTrue(res_full.ok, res_full.errors)
        self.assertEqual(res_full.warnings, [], res_full.warnings)

    def test_compare_draft_rejects_new_claim_mentioning_verified(self) -> None:
        draft_pkg = make_valid_package(self.tmpdir / "workspace", published=False)
        pub_pkg = make_valid_package(self.tmpdir / "projects", published=True)
        ms = pub_pkg / "manuscripts" / "en.md"
        ms.write_text(ms.read_text(encoding="utf-8") + "\nThe court verified 300 deaths.\n", encoding="utf-8")
        res = validate_project(pub_pkg, mode="published", compare_draft=draft_pkg)
        self.assertTrue(any("Post-PASS disallowed edit" in e for e in res.errors), res.errors)

    def test_unexpected_file_in_published_package_fails(self) -> None:
        for idx, rel in enumerate(("raw/paper.pdf", "notes.txt", "translations/paper.pdf")):
            with self.subTest(rel):
                pkg = make_valid_package(self.tmpdir / str(idx), published=True)
                (pkg / rel).parent.mkdir(parents=True, exist_ok=True)
                (pkg / rel).write_bytes(b"x")
                res = validate_project(pkg, mode="published")
                self.assertTrue(any("Unexpected file" in e for e in res.errors), res.errors)

    def test_unknown_model_company_fails_published(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        m_path = pkg / "meta.yaml"
        meta = yaml.safe_load(m_path.read_text(encoding="utf-8"))
        meta["ai_provenance"] = {"drafting_models": ["Agent X"], "verifier_models": ["Agent X"]}
        m_path.write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
        res = validate_project(pkg, mode="published")
        self.assertTrue(any("different companies" in e for e in res.errors), res.errors)

    def test_git_check_catches_non_ascii_private_path(self) -> None:
        repo = self.tmpdir / "repo"
        pkg = make_valid_package(repo / "projects", published=True)
        private = repo / "workspace" / "guaraní.txt"
        private.parent.mkdir(parents=True)
        private.write_text("x", encoding="utf-8")
        git = ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.org"]
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        subprocess.run([*git, "add", "-f", "workspace"], check=True)
        for state in ("staged", "committed"):
            with self.subTest(state):
                if state == "committed":
                    subprocess.run([*git, "commit", "-qm", "x"], check=True)
                res = validate_project(pkg, mode="published", check_git=True)
                self.assertTrue(any("Git isolation violation" in e for e in res.errors), res.errors)

    def test_cli_multi_path_support(self) -> None:
        pkg1 = make_valid_package(self.tmpdir / "a", slug="1800-study-one", published=False)
        pkg2 = make_valid_package(self.tmpdir / "b", slug="1810-study-two", published=False)

        # Single directory with --slug still works (backward compatible)
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc_single = cli_main([str(pkg1), "--mode", "draft", "--slug", "1800-study-one"])
        self.assertEqual(rc_single, 0, err.getvalue())
        self.assertIn("OK:", out.getvalue())

        # Multiple valid directories -> exit 0
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc_multi_ok = cli_main([str(pkg1), str(pkg2), "--mode", "draft"])
        self.assertEqual(rc_multi_ok, 0, err.getvalue())
        self.assertEqual(out.getvalue().count("OK:"), 2)

        # One valid, one failing -> validates both and returns non-zero (1)
        ms2 = pkg2 / "manuscripts" / "en.md"
        ms2.write_text(ms2.read_text(encoding="utf-8") + "\nSee [P99].\n", encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc_multi_fail = cli_main([str(pkg1), str(pkg2), "--mode", "draft"])
        self.assertEqual(rc_multi_fail, 1)
        self.assertIn("OK:", out.getvalue())
        self.assertIn("FAILED:", err.getvalue())
        self.assertIn("[P99]", err.getvalue())

    def test_compare_draft_allows_exact_status_disclaimer_transition(self) -> None:
        draft_pkg = make_valid_package(self.tmpdir / "workspace", published=False)
        pub_pkg = make_valid_package(self.tmpdir / "projects", published=True)
        append_to(draft_pkg / "manuscripts" / "en.md", "\nAI-based research, not yet independently verified.\n")
        append_to(
            pub_pkg / "manuscripts" / "en.md",
            "\nAI-based research; independently verified by an AI verifier, not by a human author.\n",
        )
        res = validate_project(pub_pkg, mode="published", compare_draft=draft_pkg)
        self.assertTrue(res.ok, res.errors)

        # Extra substantive prose on the same line must still be rejected
        replace_in(
            pub_pkg / "manuscripts" / "en.md",
            "AI-based research; independently verified by an AI verifier, not by a human author.",
            "AI-based research; independently verified by an AI verifier, not by a human author. Also 300 died.",
        )
        res2 = validate_project(pub_pkg, mode="published", compare_draft=draft_pkg)
        self.assertFalse(res2.ok)
        self.assertTrue(any("Post-PASS disallowed edit" in e for e in res2.errors), res2.errors)

    def test_placeholder_persistent_id_rejected(self) -> None:
        for idx, bad_pid in enumerate(
            ("TBD", "TODO", "pending", "none", "n/a", "placeholder", "<insert-doi>", "   ")
        ):
            with self.subTest(persistent_id=bad_pid):
                pkg = make_valid_package(self.tmpdir / f"pid-{idx}", published=False)
                s_path = pkg / "sources.yaml"
                data = yaml.safe_load(s_path.read_text(encoding="utf-8"))
                data["sources"][0]["persistent_id"] = bad_pid
                data["sources"][0]["snapshot_url"] = None
                s_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
                res = validate_project(pkg, mode="draft")
                self.assertFalse(res.ok)
                self.assertTrue(any("persistent_id" in e for e in res.errors), res.errors)

    def test_placeholder_persistent_id_rejected_even_with_snapshot_url(self) -> None:
        pkg = make_valid_package(self.tmpdir / "pid-snap", published=False)
        s_path = pkg / "sources.yaml"
        data = yaml.safe_load(s_path.read_text(encoding="utf-8"))
        data["sources"][0]["persistent_id"] = "TBD"
        data["sources"][0]["snapshot_url"] = "https://web.archive.org/web/20261222/https://example.org/treaty"
        s_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        res = validate_project(pkg, mode="draft")
        self.assertFalse(res.ok)
        self.assertTrue(any("placeholder" in e and "persistent_id" in e for e in res.errors), res.errors)

    def test_cli_multi_path_rejects_single_dir_only_flags(self) -> None:
        pkg1 = make_valid_package(self.tmpdir / "a", slug="1800-study-one", published=False)
        pkg2 = make_valid_package(self.tmpdir / "b", slug="1810-study-two", published=False)

        for flag_args, expected_flag in (
            (["--slug", "1800-study-one"], "--slug"),
            (["--compare-draft", str(pkg1)], "--compare-draft"),
        ):
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc = cli_main([str(pkg1), str(pkg2), "--mode", "draft", *flag_args])
            self.assertNotEqual(rc, 0)
            self.assertIn(expected_flag, err.getvalue())
            self.assertIn("single project_dir", err.getvalue())


    def test_published_paper_requires_complete_registry(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        tex = pkg / "manuscripts" / "1800-sample-study-en.tex"
        original = tex.read_text(encoding="utf-8")
        entry = r"\hypertarget{src:M01}{[M01]}"
        for replacement, message in [
            ("", "missing bibliography entries"),
            ("%" + entry, "missing bibliography entries"),
            (entry + entry, "duplicate bibliography destinations"),
            (entry + r"\hyperlink{src:P99}{unknown}", "unknown sources"),
            (entry + r"\hypertarget{src:P99}{unknown}", "unknown sources"),
        ]:
            with self.subTest(message=message):
                tex.write_text(original.replace(entry, replacement), encoding="utf-8")
                result = validate_project(pkg, mode="published")
                self.assertTrue(any(message in e for e in result.errors), result.errors)

        tex.write_text(original.replace(entry, r"50\% " + entry + " %" + entry), encoding="utf-8")
        result = validate_project(pkg, mode="published")
        self.assertTrue(result.ok, result.errors)

    def test_published_paper_rejects_unfinished_pdf(self) -> None:
        pkg = make_valid_package(self.tmpdir, published=True)
        pdf = pkg / "manuscripts" / "1800-sample-study-en.pdf"
        pdf.write_bytes(b"%PDF-1.7\npartial")
        result = validate_project(pkg, mode="published")
        self.assertTrue(any("end marker" in e for e in result.errors), result.errors)

    def test_published_requires_tex_and_pdf_and_accepts_localized_pairs(self) -> None:
        # Missing <slug>-en.pdf fails
        pkg = make_valid_package(self.tmpdir / "no-pdf", published=True)
        (pkg / "manuscripts" / "1800-sample-study-en.pdf").unlink()
        res = validate_project(pkg, mode="published")
        self.assertFalse(res.ok)
        self.assertTrue(any("1800-sample-study-en.pdf" in e for e in res.errors), res.errors)

        # Localized <slug>-fr.tex + <slug>-fr.pdf (without fr.md) declared in meta.yaml passes
        pkg2 = make_valid_package(self.tmpdir / "loc-ok", published=True)
        meta = yaml.safe_load((pkg2 / "meta.yaml").read_text(encoding="utf-8"))
        meta["languages"]["manuscripts"] = ["en", "fr"]
        (pkg2 / "meta.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
        (pkg2 / "manuscripts" / "1800-sample-study-fr.tex").write_text(
            "\\documentclass{article}\n\\begin{document}\n\\hypertarget{src:P01}{[P01]}\n\\hypertarget{src:M01}{[M01]}\n\\end{document}\n",
            encoding="utf-8",
        )
        (pkg2 / "manuscripts" / "1800-sample-study-fr.pdf").write_bytes(b"%PDF-1.4\n%%EOF\n")
        res2 = validate_project(pkg2, mode="published")
        self.assertTrue(res2.ok, res2.errors)

        # Bare 'fr.tex' without slug prefix fails
        (pkg2 / "manuscripts" / "fr.tex").write_text(
            "\\documentclass{article}\n\\begin{document}\n\\hypertarget{src:P01}{[P01]}\n\\hypertarget{src:M01}{[M01]}\n\\end{document}\n",
            encoding="utf-8",
        )
        res_bad_name = validate_project(pkg2, mode="published")
        self.assertFalse(res_bad_name.ok)
        self.assertTrue(any("<slug>-<lang>.tex" in e for e in res_bad_name.errors), res_bad_name.errors)
        (pkg2 / "manuscripts" / "fr.tex").unlink()

        # Unmatched localized .tex without .pdf fails
        (pkg2 / "manuscripts" / "1800-sample-study-fr.pdf").unlink()
        res3 = validate_project(pkg2, mode="published")
        self.assertFalse(res3.ok)
        self.assertTrue(any("1800-sample-study-fr.pdf" in e for e in res3.errors), res3.errors)

        # Stray LaTeX auxiliary file fails
        pkg3 = make_valid_package(self.tmpdir / "aux-fail", published=True)
        (pkg3 / "manuscripts" / "1800-sample-study-en.aux").write_text("aux", encoding="utf-8")
        res4 = validate_project(pkg3, mode="published")
        self.assertFalse(res4.ok)
        self.assertTrue(any("Unexpected file" in e for e in res4.errors), res4.errors)

    def test_invalid_yaml_field_types_return_diagnostics(self) -> None:
        for filename, keys, value in (
            ("meta.yaml", ("narrative_target",), ["popular_reference"]),
            ("meta.yaml", ("time_period", "start_year"), True),
            ("meta.yaml", ("languages", "primary_sources"), [None]),
            ("meta.yaml", ("languages", "manuscripts"), ["en", False]),
            ("meta.yaml", ("ai_provenance", "verifier_models"), [{"name": "Claude"}]),
            ("meta.yaml", ("ai_provenance", "minor_revision_models"), "Claude"),
            ("meta.yaml", ("ai_provenance", "minor_revision_models"), ["Unnamed editor"]),
            ("sources.yaml", ("sources",), 1),
            ("sources.yaml", ("sources", 0, "tier"), {"tier": 1}),
            ("sources.yaml", ("sources", 0, "canonical_url"), ["https://example.org/treaty"]),
            ("claims.yaml", ("claims", 0, "verifier_notes"), []),
            ("claims.yaml", ("claims", 0, "verifier_notes"), None),
        ):
            with self.subTest(field=keys):
                pkg = make_valid_package(self.tmpdir, published=True)
                path = pkg / filename
                data = yaml.safe_load(path.read_text(encoding="utf-8"))
                parent = data
                for key in keys[:-1]:
                    parent = parent[key]
                parent[keys[-1]] = value
                path.write_text(yaml.safe_dump(data), encoding="utf-8")
                result = validate_project(pkg, mode="published")
                self.assertTrue(any(keys[-1] in e for e in result.errors), result.errors)

    @staticmethod
    def _set_raw_yaml_value(path: Path, key: str, value: str) -> None:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        del data[key]
        path.write_text(yaml.safe_dump(data) + f"{key}: {value}\n", encoding="utf-8")

    def test_invalid_yaml_dates_return_diagnostics(self) -> None:
        # Leave the value unquoted to exercise YAML's implicit timestamp conversion.
        for value in ("2025-02-29", "2024-02-29 12:00:00"):
            with self.subTest(value=value):
                pkg = make_valid_package(self.tmpdir, published=True)
                self._set_raw_yaml_value(pkg / "meta.yaml", "published_date", value)
                result = validate_project(pkg, mode="published")
                self.assertTrue(any("meta.yaml" in e for e in result.errors), result.errors)

    def test_compare_draft_reports_malformed_yaml_on_either_side(self) -> None:
        for side in ("published", "draft"):
            for filename, key, value in (
                ("meta.yaml", "languages", "["),
                ("meta.yaml", "languages", "[en]"),
                ("claims.yaml", "claims", "["),
                ("claims.yaml", "claims", "[null]"),
                ("claims.yaml", "claims", "[{id: C01, 2025: text}]"),
            ):
                with self.subTest(side=side, key=key, value=value):
                    draft = make_valid_package(self.tmpdir / "workspace")
                    pub = make_valid_package(self.tmpdir / "projects", published=True)
                    target = pub if side == "published" else draft
                    self._set_raw_yaml_value(target / filename, key, value)
                    err = io.StringIO()
                    with redirect_stderr(err), redirect_stdout(io.StringIO()):
                        rc = cli_main([str(pub), "--mode", "published", "--compare-draft", str(draft)])
                    self.assertEqual(rc, 1, err.getvalue())
                    self.assertIn(filename, err.getvalue())


if __name__ == "__main__":
    unittest.main()
