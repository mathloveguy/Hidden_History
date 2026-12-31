# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — Additional translation corrections

OpenAI GPT-6.2 Sol compared both editions with the verified English manuscript. The French text distinguishes a counting error from additional deaths. The Haitian Creole text clarifies who was killed and who carried out the killings. Both editions clarify the repulse of the attack on Port-au-Prince. The English text and its independent verdict are unchanged. No human review took place.

## 2026-12-31 — French and Haitian Creole translation review

Restored the subtitle, expanded the Declaration of Use of AI to record English-edition verification details and translation scope, and localized residual English connectors inside citation brackets in both editions; replaced four instances of `asasina` with neutral killing phrasing and fixed minor wording in Haitian Creole; normalized French non-breaking spaces and refined `manuel par pays` / `de l'occupant` phrasing. A Google Gemini session compared both translations with the verified English manuscript and rebuilt and visually inspected the PDFs. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — AI translation correction

- Haitian Creole (§6): corrected the interval for acknowledging the addition error to “within two weeks” of publication, including the fourteenth day.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1920-haiti-casualty-addition-error-en.tex` and `manuscripts/1920-haiti-casualty-addition-error-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in Kreyòl ayisyen (`ht`), Français (`fr`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from draft `0.2.1` after passing Stage 5 Independent Adversarial Review (**`PASS`**, Round 3).
- **Verification Scope:** Audited all entries in `sources.yaml` (including the 20 entries from Round 2 plus the added primary source in `0.2.1`), verbatim quotations against Senate inquiry scans and contemporary reports, counter-evidence, and copyright compliance.
- **Models:** Drafted by Claude Opus 5.6 (Anthropic) and revised in `0.2.0`–`0.2.1` by Claude Sonnet 5.6 (`claude-sonnet-5-6`, Anthropic); audited across rounds by OpenAI Codex based on GPT-6 (OpenAI, r1), Gemini Helium (XHigh), Google (r2), and Gemini Helium (Medium), Google (r3 final **`PASS`**).
- **Earlier Rounds:**
  - Round 1 (`v0.1.0`, 2026-12-23, OpenAI Codex based on GPT-6): **`FAIL / REWORK`** — evidence file silently supplied missing text from a later transcription, manuscript altered the question Barnett answered, and the Baroco citation had a locator defect.
  - Round 2 (`v0.2.0`, 2026-12-24, Gemini Helium XHigh, Google): **`PASS WITH MINOR REVISIONS`** — five minor precision/citation items, all resolved in `v0.2.1` and confirmed in Round 3.
- **Known Limitations:** Confidence tier is `CORROBORATED-SYNTHESIS`; the corrected 2,250 total is a Marine Corps tabulation of reported kills of armed opponents rather than a verified total death toll, and underlying field patrol reports remain undigitized/unexamined.
- **Disclaimer:** Independently verified by an isolated cross-company AI verifier; not verified by any human.
