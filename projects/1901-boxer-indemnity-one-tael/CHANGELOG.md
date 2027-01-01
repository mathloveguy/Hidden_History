# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2027-01-01 — Chinese `.tex`/`.pdf` structural cleanup

Removed leaked fullwidth claim tags (`C01`–`C04`) from §4.1–§4.4 subsection headings in `manuscripts/1901-boxer-indemnity-one-tael-zh.tex`, then rebuilt and visually inspected the Chinese PDF. Only localized `.tex`/`.pdf` structural/typesetting cleanups were applied; the audited English manuscript, sources, claims, and verification report remain unchanged.

## 2026-12-31 — Chinese and French translation review

Distinguished the dispatch from the telegram and clarified the difference between an amount expressed in gold and the currencies used for payment. An OpenAI Codex session compared the translations with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — AI translation correction

- Chinese (§4.1): restored the Hanyu Pinyin transcription of the diplomatic note quoted from P02, pp. 324–325, using the text in the English manuscript and French edition.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1901-boxer-indemnity-one-tael-en.tex` and `manuscripts/1901-boxer-indemnity-one-tael-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in 中文 (`zh`), Français (`fr`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from `workspace/1901-boxer-indemnity-one-tael/` after passing Stage 5 Independent Adversarial Review (`PASS`, Round 2).
- **Verification Scope:** Audited all entries in `sources.yaml` (`P01`–`P02`, `M01`), verbatim English, French, and Chinese quotations and translations, arithmetic conversions, counter-evidence, and copyright compliance.
- **Models:** Drafted by `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`; Round 1 verified by `Gemini Helium (XHigh), Google` (`PASS WITH MINOR REVISIONS`); Round 2 verified by `Gemini Helium (Medium), Google` (`PASS`).
- **Earlier Rounds:** 1 earlier non-final round (0 `FAIL` rounds): Round 1 (`2026-12-24`, `v0.1.0`, `PASS WITH MINOR REVISIONS`) flagged `M01` license metadata (`CC BY-SA 4.0`), `meta.yaml` `languages.secondary_sources`, an arithmetic wording defect in §6.2, calibration/source-criticism notes for `CORROBORATED-SYNTHESIS` and `P02` p. 325, and minor philological/bibliographic polish. All items were resolved in `v0.1.1`.
- **Known Limitations:** Relies on published diplomatic compilations (`P01`, `P02`) with no separate `S##` modern scholarly monograph entries inspected; unpublished internal delegation minutes and Chinese-language diplomatic archives remain uninspected.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
