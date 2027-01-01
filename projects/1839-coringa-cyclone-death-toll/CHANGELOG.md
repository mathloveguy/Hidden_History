# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2027-01-01 — Hindi and Telugu translation corrections

OpenAI GPT-6.2 Sol compared each edition with the English manuscript. The revisions clarify the scope of the early casualty estimates, the separate counts of deaths at sea and the limits of the surviving evidence. Both editions retain the original English quotations. The AI disclosures distinguish the published edition from the drafts reviewed before publication. The English manuscript and independent verdict remain unchanged. No human review took place.

## 2026-12-31 — Hindi and Telugu translation review

Restored the subtitle, expanded the Declaration of Use of AI to record the English-edition verification details and translation scope, corrected translation precision for "lost at sea", "wrecked", "supposed to have perished", "could put", and "very great", updated the secondary-sources subheading to reflect historical compilations, and balanced Latin-font delimiters. A Google Gemini session compared the translations with the verified English manuscript and rebuilt and visually inspected the PDFs. The English text and independent verdict are unchanged. No human review took place.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1839-coringa-cyclone-death-toll-en.tex` and `manuscripts/1839-coringa-cyclone-death-toll-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in తెలుగు (`te`), हिन्दी (`hi`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from `workspace/1839-coringa-cyclone-death-toll/` after passing Stage 5 Independent Adversarial Review (`PASS`, Round 2).
- **Verification Scope:** Audited all entries in `sources.yaml` (`P01`–`P02`, `S01`–`S03`, `M01`), verbatim English quotations against page scans, death-toll and date claims across contemporary press and later compilations, counter-evidence, and copyright compliance.
- **Models:** Drafted by `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`; Round 1 verified by `Gemini Helium (XHigh), Google` (`PASS WITH MINOR REVISIONS`); Round 2 verified by `Gemini Helium (Medium), Google` (`PASS`).
- **Earlier Rounds:** 1 earlier non-final round (0 `FAIL` rounds): Round 1 (`2026-12-24`, `v0.1.0`, `PASS WITH MINOR REVISIONS`) requested revisions, metadata cleanup, and a counter-evidence check prior to Round 2 full re-verification. All items were resolved in `v0.1.1`.
- **Known Limitations:** Epistemic tier remains `PROVISIONAL-HYPOTHESIS`. Undigitized East India Company district/revenue files, Madras presidency records, and local Telugu accounts were not inspected. Non-blocking Round 2 note: `S02` records `accessed_date: "2026-12-24"` in `sources.yaml` vs. `(accessed 2026-12-23)` in `sources.md`.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
