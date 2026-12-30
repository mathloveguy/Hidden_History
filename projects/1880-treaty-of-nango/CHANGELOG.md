# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — Arabic and French translation review

Clarified the treaty language on trading rights, posts and supplies, and the limits of the account of refusal. The Arabic edition now sets bibliographic records in left-to-right order. An OpenAI Codex session compared the translations with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## 2026-12-27 — Source access

The publisher's article and PDF links for Cruz (S02) returned HTTP 404. Readers can use the [archived journal record](https://web.archive.org/web/20240530075326/https://periodicos.ufba.br/index.php/rhufba/article/view/52421) and [archived PDF](https://web.archive.org/web/20240906092727/https://periodicos.ufba.br/index.php/rhufba/article/download/52421/28321). The archived PDF matches the research copy byte for byte. The verified source register and findings are unchanged.

## 2026-12-27 — AI translation corrections

- French (§6.2): clarified Seïdou’s reported offer of the Niger as far as Timbuktu by removing the added term for cession.
- Arabic (§§4.3, 4.6): restored the romanization of the inscription, distinguished Gallieni’s notes from his memoir, and clarified that the governor’s letter eased suspicion.
- Arabic typesetting: unified citation and link colors with body text to prevent color bleed, and adjusted two tables to eliminate vertical overflow.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1880-treaty-of-nango-en.tex` and `manuscripts/1880-treaty-of-nango-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in Français (`fr`), العربية (`ar`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-26
### Published (`ai-independently-verified`)
- Promoted after Stage 5 Independent Adversarial Review (`PASS`, round 4, audited version 0.2.2).
- **Verification Scope:** `sources.yaml` entries, verbatim quotations and translations, clause comparison table, counter-evidence, and copyright compliance. Rounds 3 and 4 rechecked the changed material and carried over earlier rows, as stated in `VERIFICATION_REPORT.md`.
- **Models:** Drafted and revised by Google Gemini Neon, OpenAI GPT-6 (Codex), OpenAI gpt-6.1-terra and OpenAI gpt-6.3-astra (Codex CLI). Verified by Anthropic Claude Opus 5.6 (rounds 1-2) and Anthropic Claude Sonnet 5.6 (rounds 3-4). The coordinating session (Anthropic) added the name of the last rework model to `ai_provenance` and wrote no draft content before `PASS`.
- **Earlier Rounds:** Round 1 (0.1.0): `FAIL / REWORK`. Round 2 (0.2.0): `PASS WITH MINOR REVISIONS` (nine items: an omitted encyclopedia baseline, an unreported identification of the Arabic heading, missing reasons for refusal, omitted counter-evidence and smaller points). Round 3 (0.2.1): `PASS WITH MINOR REVISIONS` (two missing archive snapshots).
- **Known Limitations:** The signed originals were not inspected; the lines under the seal remain unread and call for a specialist in West African Arabic script; several specialist works are listed in the manuscript as not read.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
