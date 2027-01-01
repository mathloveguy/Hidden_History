# Changelog

## 2027-01-01 — Localized `.tex`/`.pdf` structural cleanup

Removed duplicate bold AI notice paragraphs below the Declaration rules in the Korean, Japanese, and Chinese editions and stripped leaked fullwidth claim tags (`C01`, `C02`) from subsection headings in the Japanese and Chinese editions, then rebuilt and visually inspected those three PDFs. Only localized `.tex`/`.pdf` structural/typesetting cleanups were applied; the audited English manuscript, sources, claims, and verification report remain unchanged.

## [1.0.0] - 2026-12-29
### Published (`ai-independently-verified`)
- Promoted after independent cross-company verification (`PASS`, round 3, audited version 0.2.2).
- **Models:** research, drafting and revision by Claude Sonnet 5.6 (Anthropic); verification by Codex, GPT-6 (`gpt-6.3-astra`, OpenAI), in a session with no drafting role.
- **Earlier verdicts:** two earlier rounds were `FAIL / REWORK`. Both upheld the core distinction and found no fabricated quotation; the draft was reworked. The maintainer allowed a third round, with an unscanned 40-character quotation replaced by a summary.
- **Minor revisions:** round 3 gave `PASS WITH MINOR REVISIONS` on version 0.2.1 (two fragments of original text lacking English treatment). Version 0.2.2 was edited by Claude Sonnet 5.6, the drafting company, and the OpenAI verifier re-checked the exact difference.
- **Report header:** after the `PASS`, the same verifier session added one `Verifier Model` header line required by the project validator; no other character of the report changed.
- **Known limitations:** no Japanese primary source was inspected, and the study does not establish how many people died. It compares the wording of Joseon Annals entries with one Japanese Wikipedia sentence.
- **Localized editions:** The Korean, Japanese and Chinese papers are AI translations (Anthropic Claude) of the verified English edition and were not independently audited.
- **Korean, Japanese and Chinese editions corrected (2026-12-29):** a separate Codex (OpenAI GPT-6) session compared them with the English. Errors of meaning, names and source labels were fixed, including a Ming commander's surname in the Japanese edition, and the papers rebuilt. This was a translation check, not a verification; the English text is unchanged.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
