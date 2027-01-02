# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## [1.0.0] - 2027-01-02
### Published (`ai-independently-verified`)
- Promoted after Stage 5 independent adversarial review: round 1 gave `PASS WITH MINOR REVISIONS` (four bounded items), and the same verifier issued `PASS` after re-checking the exact difference. There was no `FAIL` round.
- **Models:** drafted and revised before verification by Google Gemini Neon (XHigh), Gemini Helium (High) and Gemini Neon (High); verified by Claude Sonnet 5.6 (Anthropic) in a session with no drafting role.
- **Minor revisions:** applied by the coordinating session, Claude Sonnet 5.6, the same company as the verifier. These fixes did not get a cross-company check. They corrected a reading of the Turkish Wikipedia article, added that the Straits exemption covered British trade only, stopped characterizing a book that was not inspected, and removed an unconfirmed shelfmark.
- **Internal review before verification:** repeated read-only rounds by Claude Sonnet 5.6, with the fixes written by Gemini.
- **Known limitations:** the Ottoman-Turkish printed text (*Muahedat Mecmuasi*) was not inspected, which caps the confidence tier at `CORROBORATED-SYNTHESIS`; see `VERIFICATION_REPORT.md`.
- **Localized editions:** the French and Turkish papers are AI translations (Google Gemini Neon, checked against the English by Claude Sonnet 5.6) and were not examined by the independent verifier.
- **Disclaimer:** independently verified by an isolated AI verifier; not verified by any human.
