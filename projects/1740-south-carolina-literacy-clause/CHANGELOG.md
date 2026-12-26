# Changelog, Audit Record & Errata

All substantive changes, independent verification outcomes, external disputes, and corrections are logged transparently here.

---

## [1.1.0] - 2026-12-26
### Publication Format & Multilingual Editions
- Added human-readable academic-paper editions (`manuscripts/1740-south-carolina-literacy-clause-en.tex` and `manuscripts/1740-south-carolina-literacy-clause-en.pdf`) built via `scripts/build_manuscripts.py` with a complete, self-contained scholarly References section and a concise Declaration of Use of AI.
- No changes were made to the verified historical claims, `claims.yaml`, `sources.yaml`, or `manuscripts/en.md`.

## [1.0.0] - 2026-12-24
### Published (`ai-independently-verified`)
- Promoted from `workspace/1740-south-carolina-literacy-clause/` after passing Stage 5 Independent Adversarial Review (`PASS`, Round 2).
- **Verification Scope:** Audited all entries in `sources.yaml`, verbatim statutory and antebellum quotations against page scans, intervening statute checks (`1803`, `1820`, `1834`), counter-evidence (including `s. LIII` broad construction), and copyright compliance.
- **Models:** Drafted by `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`; Round 1 verified by `Gemini Helium (XHigh), Google` (`PASS WITH MINOR REVISIONS`); Round 2 verified by `Gemini Helium (Medium), Google` (`PASS`).
- **Earlier Rounds:** 1 earlier non-final round (0 `FAIL` rounds): Round 1 (`2026-12-24`, `v0.1.0`, `PASS WITH MINOR REVISIONS`) requested a colonial `"current money"` vs. sterling currency gloss, metadata/locator cleanup across `P01`–`P04`, `P09`, `S01`, `S02`, `S04`, noting intervening 1803/1820 statutes, noting 1834 `s. I` drafting quirks, and adding the `No. 670` `s. LIII` broad-construction clause to the steelman section. All items were resolved in `v0.1.1`.
- **Known Limitations:** Negative finding on intervening statutes (`C03`) relied partly on OCR searches of digitized statute volumes; unprinted colonial manuscript acts and enforcement court records were not inspected.
- **Disclaimer:** Independently verified by an isolated AI verifier; not verified by any human.
