# Independent Adversarial Verification Report — `1908-aves-de-rapina-judgments`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent(s) in a fresh session using only `workspace/1908-aves-de-rapina-judgments/drafts/`, `workspace/1908-aves-de-rapina-judgments/raw/SHA256SUMS.txt` (and its listed `raw/baselines/` files), `REVISION_0.2.4.diff`, `VERIFICATION_REPORT.r3.gemini.md`, live Wayback snapshot URL, and project validation scripts. No drafting notes were opened, and no files inside `drafts/` or `raw/` were modified.

- **Round:** 4 (final diff-check of `v0.2.4` against `VERIFICATION_REPORT.r3.gemini.md`)
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `0.2.4`
- **Drafting Model(s):** `Claude Opus 5.6 (Anthropic)`; `Claude Sonnet 5.6 (claude-sonnet-5-6, Anthropic)` (per `drafts/meta.yaml`)
- **Verifier Model:** `Gemini Helium (Medium), Google` (cross-company against Anthropic)
- **Final Verdict:** `PASS`

---

## 1. Executive Summary

Version `0.2.4` resolves the single remaining minor provenance defect identified in `VERIFICATION_REPORT.r3.gemini.md` (§7): Sandy Lichauco's blog post (*The Paper They Couldn't Kill*, 2026-11-30) is now archived via Wayback Machine Save Page Now, entered as **`M09`** in `drafts/sources.yaml` and `drafts/sources.md`, and cited as `M09` in `drafts/README.md` and `drafts/manuscripts/en.md`. All automated validators exit `0` with `0` warnings. This draft is cleared for Stage 5→6 promotion.

---

## 2. Diff & Provenance Verification (`REVISION_0.2.4.diff`)

| Check Item | Result | Verification Details (`2026-12-24`) |
| :--- | :---: | :--- |
| `M09` in `drafts/sources.yaml` & `drafts/sources.md` | **PASS** | Canonical URL, publication/update dates (`2026-11-30`, updated `2026-12-04`), Wayback `snapshot_url`, `accessed_date: "2026-12-24"`, copyright notice, `inspection_level: "excerpt"`, and `verified_excerpt_original` are complete and consistent. |
| Cross-references in `README.md` & `manuscripts/en.md` | **PASS** | `README.md:41` and `manuscripts/en.md:51` both cite `M09`. `en.md:51` accurately states `"We found no public archive copy of it, so we requested one on 24 December 2026; it is entered as [M09]"`. |
| Live Wayback Snapshot HTTP & Content | **PASS** | `https://web.archive.org/web/20261224062756/https://www.nineteenkopongkopong.com/post/the-paper-they-couldn-t-kill` returned **HTTP `200`**, `1,457,248` bytes, SHA-256 `50dae79da433` — byte-for-byte identical to `raw/baselines/lichauco_2026_wayback_20261224062756.html`. |
| Verbatim Excerpt Check | **PASS** | Exact string `"On 22 December 1910, the Philippine Supreme Court affirmed the convictions"` and `"twelve months"` confirmed in the live Wayback response, the saved Wayback HTML (`50dae79da433`), and the saved live HTML (`d953ea8a2d6d`, `1,416,064` bytes). |
| `raw/SHA256SUMS.txt` | **PASS** | `shasum -a 256 -c SHA256SUMS.txt` exited `0`: both `baselines/lichauco_2026_paper_they_couldnt_kill.html` and `baselines/lichauco_2026_wayback_20261224062756.html` returned `OK`. |
| Stale `"no archive exists"` wording check | **PASS** | Grep across `drafts/` found no stale claim that the post remains unarchived in `README.md`, `manuscripts/en.md`, `sources.md`, or `sources.yaml`. |
| `validate_project.py --mode draft --check-git` | **PASS** | Exit `0`, `0 warnings`. |
| `check_quotes.py` | **PASS** | Exit `0`; new `M09` title matches `EXACT` against `baselines/lichauco_2026_paper_they_couldnt_kill.html`. |

---

## 3. Non-Blocking Promotion Note

- In `drafts/meta.yaml:45`, `verification_summary` still says `"adds the unarchived blog post as M09"`. Update this phrasing (e.g., to record the Wayback snapshot and this `PASS` verdict) when updating `verification_status` during Stage 5→6 promotion. No other changes are required.
