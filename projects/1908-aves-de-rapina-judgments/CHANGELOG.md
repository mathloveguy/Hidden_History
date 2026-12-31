# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — Additional translation corrections

OpenAI GPT-6.2 Sol compared both editions with the verified English manuscript. Both editions now specify joint and several civil liability. The Spanish text clarifies the scope of Watson’s testimony. The Tagalog text distinguishes the civil complaint from the criminal charge and clarifies what Kalaw attempted to prove. The English text and its independent verdict are unchanged. No human review took place.

## 2026-12-31 — Spanish and Filipino (Tagalog) translation review

Restored the subtitle and expanded the Declaration of Use of AI in both editions to record English-edition verification details and translation scope; added the missing Section 10 provenance summary, unified Table 4/5 peso separators, and refined legal terms (`acusación`, `exonerado`) in Spanish; fixed a truncated Table 1 gloss, non-standard `asesór` accents, and minor phrasing in Filipino (Tagalog). A Google Gemini session compared both translations with the verified English manuscript and rebuilt and visually inspected the PDFs. The English text and independent verdict are unchanged. No human review took place.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1908-aves-de-rapina-judgments-en.tex` and `manuscripts/1908-aves-de-rapina-judgments-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in Filipino (Tagalog) (`tl`), Español (`es`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from draft `0.2.4` after passing Stage 5 Independent Adversarial Review (**`PASS`**, Round 4).
- **Verification Scope:** Audited all entries in `sources.yaml` (including `P01`–`P08`, `S01`–`S02`, `M01`–`M09`), verbatim court judgment quotations, scanned title/copyright pages, Wayback Machine snapshots (including newly archived `M09`), counter-evidence, and copyright compliance.
- **Models:** Drafted by Claude Opus 5.6 (Anthropic) and revised in `0.2.0`–`0.2.4` by Claude Sonnet 5.6 (`claude-sonnet-5-6`, Anthropic); audited across rounds by OpenAI Codex based on GPT-6 (OpenAI, r1), Gemini Helium (XHigh), Google (r2), and Gemini Helium (Medium), Google (r3, r4 final **`PASS`**).
- **Earlier Rounds:**
  - Round 1 (`v0.1.0`, 2026-12-23, OpenAI Codex based on GPT-6): **`FAIL / REWORK`** — Taylor OCR currency-sign wording and two silent omissions in quotations of Worcester/judgment text.
  - Round 2 (`v0.2.2`, 2026-12-24, Gemini Helium XHigh, Google): **`PASS WITH MINOR REVISIONS`** — eight minor precision, provenance, and completeness defects (`M04` peso sign, `P01` ChanRobles/LawPhil division discrepancy, `P04` imprint, `P07` copyright verso, Lichauco blog disambiguation, Santos release ground, LawPhil months claim, `P02` https snapshot).
  - Round 3 (`v0.2.3`, 2026-12-24, Gemini Helium Medium, Google): **`PASS WITH MINOR REVISIONS`** — one minor provenance defect remaining (Sandy Lichauco blog post cited inline without a `sources.yaml` entry or snapshot). Archived and registered as `M09` in `v0.2.4` and confirmed in Round 4.
- **Known Limitations:** Relies on published online reproductions of Philippine Supreme Court decisions (noting the ChanRobles `FIRST DIVISION` vs. LawPhil `EN BANC` header difference); Torres article seen at abstract level; secondary/popular reference accounts may evolve after the archived dates.
- **Disclaimer:** Independently verified by an isolated cross-company AI verifier; not verified by any human.
