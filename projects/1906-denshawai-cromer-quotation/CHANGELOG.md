# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — Arabic translation review

Corrected the descriptions of penal servitude, press reports and self-protection. Bibliographic records now run left to right, keeping dates and links in order. An OpenAI Codex session compared the translation with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — Arabic edition corrections

- Corrected title italics and page breaks, and adjusted table and line spacing to remove overflow in the Arabic paper.
- Restored four romanizations of the Arabic primary-source excerpts from the English manuscript.
- Matched citation and link colors to the body text to prevent color bleed in the Arabic edition.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1906-denshawai-cromer-quotation-en.tex` and `manuscripts/1906-denshawai-cromer-quotation-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in العربية (`ar`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from draft `0.2.2` after passing Stage 5 Independent Adversarial Review (**`PASS`**, Round 4).
- **Verification Scope:** Audited all 18 entries in `sources.yaml` (`P01`–`P12`, `S01`–`S03`, `M01`–`M03`), verbatim English/Arabic/French extracts against blue-book and *al-Manār* scans, Internet Archive metadata, Wayback Machine snapshots, counter-evidence, and copyright compliance.
- **Models:** Drafted by Claude Opus 5.6 (Anthropic) and revised in `0.2.0`–`0.2.2` by Claude Sonnet 5.6 (`claude-sonnet-5-6`, Anthropic); audited across rounds by OpenAI Codex based on GPT-6 (OpenAI, r1), Gemini Helium (XHigh), Google (r2), and Gemini Helium (Medium), Google (r3, r4 final **`PASS`**).
- **Earlier Rounds:**
  - Round 1 (`v0.1.0`, 2026-12-23, OpenAI Codex based on GPT-6): **`FAIL / REWORK`** — scope and sourcing refinements required.
  - Round 2 (`v0.2.0`, 2026-12-24, Gemini Helium XHigh, Google): **`PASS WITH MINOR REVISIONS`** — minor metadata/compliance fixes including `P12` archival persistence.
  - Round 3 (`v0.2.1`, 2026-12-24, Gemini Helium Medium, Google): **`PASS WITH MINOR REVISIONS`** — two `r2` metadata items remained unresolved (`P12` `persistent_id`/`snapshot_url` and associated note); both resolved in `v0.2.2` and confirmed in Round 4.
- **Known Limitations:** Negative finding covers only the searched printings of *Modern Egypt* (OCR contains errors); other editions, translations, the 2000 reprint, Cromer's private letters, Foreign Office files, Owen (2004), and Inowlocki's 2023 thesis full text (HAL bot protection) were not inspected; only three Wikipedia revisions were compared.
- **Disclaimer:** Independently verified by an isolated cross-company AI verifier; not verified by any human.
