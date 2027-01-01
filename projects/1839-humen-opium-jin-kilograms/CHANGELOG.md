# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2027-01-01 — Chinese `.tex`/`.pdf` structural cleanup

Removed leaked fullwidth claim tags (`C01`–`C03`) from §4.1–§4.3 subsection headings and removed the stub `7. 参考资料` block referencing `../sources.md`, `../sources.yaml`, and `../translations/P01.md` above `参考文献` in `manuscripts/1839-humen-opium-jin-kilograms-zh.tex`, then rebuilt and visually inspected the Chinese PDF. Only localized `.tex`/`.pdf` structural/typesetting cleanups were applied; the audited English manuscript, sources, claims, and verification report remain unchanged.

## 2026-12-31 — Chinese translation review

Restored uncertainty in the discussion of the weight conversion. An OpenAI Codex session compared the translation with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — AI translation correction

- Chinese (§7): replaced repeated English appendix labels with Chinese descriptions and relative paths for the bibliography, source register and parallel text of P01.

## [1.0.0] - 2026-12-27
### Published (`ai-independently-verified`)
- Promoted after Stage 5 Independent Adversarial Review (`PASS`, round 2, audited version 0.2.2).
- **Models:** Drafted by Anthropic Claude Opus 5.5 and Google Gemini Helium (XHigh); revised by Anthropic Claude Sonnet 5.6. Verified in round 1 and round 2 by OpenAI GPT-6 (Codex).
- **Earlier Rounds:** Round 1 (0.1.0): `FAIL / REWORK` (14 items, including one altered Chinese character in a quotation); the study was narrowed and rewritten. Round 2 (0.2.1): `PASS WITH MINOR REVISIONS` (four items: archive identifiers, source criticism, romanization and conversion wording). The exact difference to 0.2.2 was re-checked and passed.
- **Known Limitations:** The main witness is a Guangxu-era print, not the palace original. Yao Weiyuan's book and the Grand Council archival image were not inspected. The weighing standard used at Humen is unknown.
- **Localized edition:** The Chinese paper is an AI translation (Anthropic Claude) of the verified English edition and was not independently audited.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
