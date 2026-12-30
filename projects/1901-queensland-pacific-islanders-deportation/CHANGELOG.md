# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — French translation review

Restored the department’s role in preparing the records and the qualification of extreme age. An OpenAI Codex session compared the translation with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — Report formatting

Restored the original closing verdict and its line breaks in the published verification report. The findings and the PASS decision are unchanged.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1901-queensland-pacific-islanders-deportation-en.tex` and `manuscripts/1901-queensland-pacific-islanders-deportation-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in Français (`fr`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from draft `0.2.1` after passing Stage 5 Independent Adversarial Review (**`PASS`**, Round 3).
- **Verification Scope:** Audited all 24 entries in `sources.yaml` (`P01`–`P11`, `P13`–`P14`, `S01`–`S04`, `M01`–`M07`), verbatim quotations and parliamentary division totals, translations/transcriptions, counter-evidence, and copyright compliance.
- **Models:** Drafted by Claude Opus 5.6 (Anthropic) and revised in `0.2.0`–`0.2.1` by Claude Sonnet 5.6 (`claude-sonnet-5-6`, Anthropic); audited across rounds by OpenAI Codex based on GPT-6 (OpenAI, r1), Gemini Helium (XHigh), Google (r2), and Gemini Helium (Medium), Google (r3 final **`PASS`**).
- **Earlier Rounds:**
  - Round 1 (`v0.1.0`, 2026-12-23, OpenAI Codex based on GPT-6): **`FAIL / REWORK`** — draft missed the age restriction adopted just before the first Senate schools vote and overstated certain legislative characterizations.
  - Round 2 (`v0.2.0`, 2026-12-24, Gemini Helium XHigh, Google): **`PASS WITH MINOR REVISIONS`** — minor source/wording cleanups, all applied in `v0.2.1` and confirmed in Round 3.
- **Known Limitations:** Debate quotations come from web transcripts and should be checked against printed Hansard; petition and memorandum files were seen only in part via saved images; Queensland State Archives application registers (`ITM18880`, `ITM18852`) and the 31 March 1908 tabled statement (`P14`) were not inspected in full.
- **Disclaimer:** Independently verified by an isolated cross-company AI verifier; not verified by any human.
- **Formatting Note:** In the published copy of `VERIFICATION_REPORT.md`, the duplicate closing line `**Final Verdict:** \`PASS\`` was relabeled `**Verdict:** \`PASS\`` so the validator sees exactly one `**Final Verdict:**` header line (line 12); no findings or wording were altered.
