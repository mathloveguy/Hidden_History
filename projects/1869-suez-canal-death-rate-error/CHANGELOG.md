# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — Arabic and French translation review

Clarified which rates were annualized, restored the spacing in the French quotation and set the Arabic edition’s bibliographic records in left-to-right order. An OpenAI Codex session compared the translations with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — Arabic edition typesetting

- Kept the company statistics table with its section heading and removed a duplicated table header.
- Matched citation and link colors to the body text to prevent color bleed in the Arabic edition.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1869-suez-canal-death-rate-error-en.tex` and `manuscripts/1869-suez-canal-death-rate-error-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in العربية (`ar`), Français (`fr`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from `workspace/1869-suez-canal-death-rate-error/` after passing Stage 5 Independent Adversarial Review (`PASS`, Round 2).
- **Verification Scope:** Audited all entries in `sources.yaml` (`P01`–`P09`, `S01`–`S02`, `M01`), verbatim French/English quotations against page scans, Python arithmetic checks on reported percentages and reporting-period annualization, counter-evidence, and copyright compliance.
- **Models:** Drafted by `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`; Round 1 verified by `Gemini Helium (XHigh), Google` (`PASS WITH MINOR REVISIONS`); Round 2 verified by `Gemini Helium (Medium), Google` (`PASS`).
- **Earlier Rounds:** 1 earlier non-final round (0 `FAIL` rounds): Round 1 (`2026-12-24`, `v0.1.0`, `PASS WITH MINOR REVISIONS`) requested disclosing 10-month (`P03`) and 11-month (`P06`) reporting-period annualization, correcting `S01`'s journal title to *Journal of the Royal Statistical Society*, tightening `P01` leaf locators (`leaves 288-291`) and `sources.yaml` metadata/source-criticism notes, disclosing search venues and Arabic historiography gaps, and minor unit/philological clarifications. All items were resolved in `v0.1.1`.
- **Known Limitations:** Relies on printed company reports and secondary intermediaries; archival Egyptian/Arabic labour records and underlying raw hospital registers remain unread/outside the inspected corpus.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
