# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## 2026-12-31 — French translation review

Preserved the ambiguity of the time written as 4.15, clarified the comparison with the station log and kept the source table under its heading. An OpenAI Codex session compared the translation with the verified English manuscript. The English text and independent verdict are unchanged. No human review took place.

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1858-atlantic-cable-queen-message-en.tex` and `manuscripts/1858-atlantic-cable-queen-message-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- Added localized human-readable academic papers (`.tex` and `.pdf`) in Français (`fr`), faithfully translated by AI from the independently verified `manuscripts/en.md` while preserving all primary-source quotations verbatim in their original languages (independent Stage 5 adversarial verification audited `en.md`).
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from `workspace/1858-atlantic-cable-queen-message/` after passing Stage 5 Independent Adversarial Review (`PASS`, Round 2).
- **Verification Scope:** Audited all entries in `sources.yaml` (`P01`–`P06`, `M01`), verbatim quotations against page scans and live APIs, arithmetic checks (word rates, elapsed times, word positions), counter-evidence/alternative interpretations, and copyright compliance.
- **Models:** Drafted by `Anthropic Claude Sonnet 5.6 (claude-sonnet-5-6)`; Round 1 verified by `Gemini Helium (XHigh), Google` (`FAIL / REWORK`); Round 2 verified by `Gemini Helium (Medium), Google` (`PASS`).
- **Earlier Rounds:** 1 earlier `FAIL` round: Round 1 (`2026-12-24`, `v0.1.0`, `FAIL / REWORK`) failed because `P05` (*New-York Daily Tribune*, 1858-08-18) on `loc.gov` was gated by Cloudflare and lacked a snapshot, and noted a minor locator mix in `en.md` §6.1 (`P02` p. 231 vs. p. 232) and unnoted print quirks in `P02`/`P06`. Revised as `v0.1.1` with verifiable primary sources; all Round 1 defects resolved.
- **Known Limitations:** Epistemic tier remains `PROVISIONAL-HYPOTHESIS`. What the 67-minute figure specifically timed (initial reception vs. return confirmation copy) cannot be conclusively determined from the inspected 1858–1878 sources.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
