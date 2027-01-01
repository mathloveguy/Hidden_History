# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2027-01-01 — English `.tex`/`.pdf` structural cleanup

Rebuilt `manuscripts/1904-general-slocum-casualty-mismatch-en.tex` and `.pdf` via `scripts/build_manuscripts.py --lang en` so the leaked `Verification Status` and `Confidence Tier · Finding Type` preamble lines (previously L78–80) are stripped below the Declaration rules without altering prose, citations, bibliography, or the AI Notice. Only `en.tex`, `en.pdf`, and this changelog entry were updated; `manuscripts/en.md`, `meta.yaml`, `claims.yaml`, `sources.yaml`, `README.md`, and `VERIFICATION_REPORT.md` remain unchanged.

## 2027-01-01 — German `.tex`/`.pdf` structural cleanup

Removed leaked `Verifikationsstatus`, `Konfidenzstufe`, and `Befundtyp` metadata lines below the Declaration rules in `manuscripts/1904-general-slocum-casualty-mismatch-de.tex`, then rebuilt and visually inspected the German PDF. Only localized `.tex`/`.pdf` structural/typesetting cleanups were applied; the audited English manuscript, sources, claims, and verification report remain unchanged.

## 2026-12-31 — English PDF typesetting fix

Decoded the HTML non-breaking space entity (`&nbsp;`) in ordinary prose inside `scripts/build_manuscripts.py` so the English PDF renders “There were 431 survivors.” without a literal `\&nbsp;` escape (preserving code spans unchanged). Rebuilt and visually inspected the English PDF. The verified English Markdown (`manuscripts/en.md`), citations, and independent verdict are unchanged. No human review took place.

## 2026-12-31 — German translation review

Clarified the casualty figures and removed a visible HTML space entity from the quotation. An OpenAI Codex session compared the translation with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## Typesetting update · 2026-12-27

Adjusted the five-column comparison table in the English and German editions to fit the column headings. Rebuilt the PDFs and checked the printed numbers. The manuscript, citations and verdict are unchanged.

## [1.0.0] - 2026-12-27
### Published (`ai-independently-verified`)
- Promoted after Stage 5 Independent Adversarial Review (`PASS`, round 2, audited version 0.2.2).
- **Models:** Drafted and revised by Google Gemini Helium (XHigh) and OpenAI GPT-6 (Codex). Verified in round 1 by OpenAI GPT-6 (Codex) on version 0.1.0, then in round 2 by Anthropic Claude Sonnet 5.6. An Anthropic model also ran a pre-flight internal review of version 0.2.0 that proposed wording for some fixes, which the OpenAI model applied.
- **Earlier Rounds:** Round 1 (0.1.0, verifier OpenAI GPT-6): `FAIL / REWORK` with 14 items; the study was narrowed and rewritten. Round 2 (0.2.1): `PASS WITH MINOR REVISIONS` (two missing source excerpts, one unsupported identifier, the undisclosed citation behind 1,342, and the date of a library receipt stamp). The exact difference to 0.2.2 was re-checked and passed.
- **Known Limitations:** The printed 1904 Commission report, the city Charities report, Sante's book and the municipal originals were not inspected. The study does not establish the final death toll.
- **Localized edition:** The German paper is an AI translation (Anthropic Claude) of the verified English edition and was not independently audited.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
