# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — German and Kiswahili translation review

Restored distinctions between investigators and commissions, leaves and pages, and partial and complete disagreement. An OpenAI Codex session compared the translations with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — Report formatting

Restored the original closing verdict and its line breaks in the published verification report. The findings and the PASS decision are unchanged.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1909-gotzen-maji-maji-cotton-en.tex` and `manuscripts/1909-gotzen-maji-maji-cotton-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in Kiswahili (`sw`), Deutsch (`de`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from draft `0.2.1` after passing Stage 5 Independent Adversarial Review (**`PASS`**, Round 3).
- **Verification Scope:** Audited all entries in `sources.yaml` (`P01`–`P05`, `S02`–`S05`, `M01`–`M02`), verbatim German/English/Swahili passages against original scans (`g94.jpg`, `g254.jpg`, BSB `bsb00002832`), PDF pages (`S02` p. 78, `S05` p. 16), archived Wayback snapshots (`S04`), counter-evidence, and copyright compliance.
- **Models:** Drafted by Claude Opus 5.6 (Anthropic) and revised in `0.2.0`–`0.2.1` by Claude Sonnet 5.6 (`claude-sonnet-5-6`, Anthropic); audited across rounds by OpenAI Codex based on GPT-6 (OpenAI, r1), Gemini Helium (XHigh), Google (r2), and Gemini Helium (Medium), Google (r3 final **`PASS`**).
- **Earlier Rounds:**
  - Round 1 (`v0.1.0`, 2026-12-23, OpenAI Codex based on GPT-6): **`FAIL / REWORK`** — draft omitted material conditions/nuance on whether Götzen's cotton mentions refer specifically to the compulsory village plot system.
  - Round 2 (`v0.2.0`, 2026-12-24, Gemini Helium XHigh, Google): **`PASS WITH MINOR REVISIONS`** — `P03` `canonical_url` pointed to scan image `95` instead of `86` and lacked the BSB CC BY-NC-SA 4.0 license note, plus two minor translation/paraphrase discrepancies on Götzen pp. `82` and `238`. All resolved in `v0.2.1` and confirmed in Round 3.
- **Known Limitations:** Negative finding on compulsory village cotton plots applies only to the searched text/index of Götzen (1909); secondary reliance of `S02` p. 78 on Iliffe (1967, p. 571) is explicitly documented; `S05` is an electronic reprint with noted pagination.
- **Disclaimer:** Independently verified by an isolated cross-company AI verifier; not verified by any human.
- **Formatting Note:** In the published copy of `VERIFICATION_REPORT.md`, the duplicate closing line `**Final Verdict:** \`PASS\`` was relabeled `**Verdict:** \`PASS\`` so the validator sees exactly one `**Final Verdict:**` header line (line 12); no findings or wording were altered.
