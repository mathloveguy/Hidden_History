#!/usr/bin/env python3
"""Unit tests for scripts/build_manuscripts.py."""

from __future__ import annotations

import unittest

from build_manuscripts import (
    build_latex_document,
    md_inline_to_latex,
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


if __name__ == "__main__":
    unittest.main()
