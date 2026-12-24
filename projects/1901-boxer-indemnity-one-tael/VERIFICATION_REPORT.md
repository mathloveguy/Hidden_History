# Independent Adversarial Verification Report — `1901-boxer-indemnity-one-tael`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `workspace/1901-boxer-indemnity-one-tael/drafts/`, `raw/`, `REVISION_0.1.1.diff`, `VERIFICATION_REPORT.r1.md` (earlier round 1 report), `AGENTS.md`, `WORKFLOW.md`, `METHODOLOGY.md`, `templates/workspace/VERIFICATION_REPORT.md`, and live external sources downloaded to `/tmp/verify-boxer-r2-gemini/`. No other project notes (`BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`, `QUICKCHECK.md`) or other folders were opened.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2 (Revision Check of `v0.1.1`)
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `0.1.1` (`drafts/` files timestamped `2026-12-24 12:23`–`12:38`; diff: `REVISION_0.1.1.diff`)
- **Drafting Model(s):** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic` (as recorded in `drafts/meta.yaml`)
- **Verifier Model:** `Gemini Helium (Medium), Google` (Round 1 verifier: `Gemini Helium (XHigh), Google`)
- **Earlier Round Preserved:** [VERIFICATION_REPORT.r1.md](VERIFICATION_REPORT.r1.md) (`PASS WITH MINOR REVISIONS`, 2026-12-24)
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

All four required revisions and all three recommended philological/bibliographic polishes from Round 1 (`VERIFICATION_REPORT.r1.md` §7) have been accurately applied in `v0.1.1`. Every added or changed line in `REVISION_0.1.1.diff` was audited directly against `raw/` scans, `raw/SHA256SUMS.txt` (all 31 entries `OK`), and fresh live Internet Archive IIIF scans downloaded for the newly added `P01` pages (`_0188`, `_0250`, `_0251`). The newly added quotation from Rockhill's Dispatch No. 118 (`P01`, p. 245, 15 June 1901), the Chinese/French/Pinyin/English parallel text of Annex 12 (`P02`, pp. 324–325), the Protocol interest/term and GBP rate checks (`P02`, p. 307), the `$333,900,000` arithmetic correction (`P01`, pp. 6, 182; `P02`, p. 307), and the `M01` license correction (`CC BY-SA 4.0`) all check out verbatim and accurately. No unverified, fabricated, or silently altered quotation remains, and the manuscript's epistemic calibration and witness-independence disclosures now meet all publication standards.

---

## 2. Round 1 Required & Recommended Revisions Check

| Round 1 Item | Target File(s) | Status in `v0.1.1` | Verifier Check |
| :--- | :--- | :---: | :--- |
| **1. `M01` license mismatch** (`CC BY` → `CC BY-SA 4.0`) | `drafts/sources.yaml` L53 | **Applied** | Confirmed `license_status: "CC BY-SA 4.0"`, matching English Wikipedia and `notes`. |
| **2. Empty `secondary_sources` mismatch** (`["en"]` with 0 `S##`) | `drafts/meta.yaml` L26 | **Applied** | Confirmed `secondary_sources: []`. |
| **3. `$333,000,000` arithmetic wording** (`450M × 0.742 = $333,900,000`) | `drafts/manuscripts/en.md` §6.2; `sources.yaml`; `sources.md` | **Applied** | Confirmed exact statement: `$333,900,000` (`$900,000` more than p. 6), with `P01, p. 182` (`_0188`) added and verified against live IA scan. |
| **4a. `CORROBORATED-SYNTHESIS` calibration note** (0 `S##` entries) | `drafts/manuscripts/en.md` §6.3 | **Applied** | Explicitly states `CORROBORATED-SYNTHESIS` is a cautious cap below `DIRECT-PRIMARY` and that no scholarly work is cited as support. |
| **4b. Witness non-independence disclosure** (`P01` pp. 155–156 vs. `P02` pp. 324–325) | `drafts/manuscripts/en.md` §4.1; `drafts/claims.yaml` (`C01`) | **Applied** | Both explicitly note Annex 12 recalls the *same* 7 May communication and is not an independent witness to the 7 May estimate. |
| **5a. `P02` title bracketing** | `drafts/sources.yaml` L25 | **Applied** | Bracketed `[Final Protocol of 1901 with annexes]`. |
| **5b. `P02.md` orthography & term notes** | `drafts/translations/P02.md` L9, L34–35 | **Applied** | Clarifies `歷`/`卽` kept as printed (and `淸`→`清`); glosses `條款` ("articles"/"stipulations") and `償款`/`賠償`. |
| **5c. Protocol `3s. 0d.` = `£67,500,000` note** | `drafts/manuscripts/en.md` §4.1 | **Applied** | Confirmed on `P02` p. 307 scan (`= Livre sterling 3s. 0d.`) and in Python (`450,000,000 × 3/20 = 67,500,000.0`). |

---

## 3. Source-by-Source Verification Matrix (100% Coverage)

| Source ID | Round 2 Status | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened / Checked & Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `P01` | **Rechecked (new pages + SHA-256)** | YES | YES | YES | YES | Earlier pages (`_0005`, `_0010`, `_0119`–`_0120`, `_0122`–`_0125`, `_0161`–`_0162`, `_0230`–`_0231`, `_0378`) carried over from Round 1 with all SHA-256 hashes verified `OK` against `raw/SHA256SUMS.txt`. **Rechecked in Round 2** against both `raw/` and **live Internet Archive IIIF scans** (`1600px`, fetched 2026-12-24 to `/tmp/verify-boxer-r2-gemini/`): `_0188` (p. 182), `_0250` (p. 244, Dispatch No. 118, 15 June 1901), and `_0251` (p. 245, closing paragraphs of No. 118). Public domain (1901 US GPO print). |
| `P02` | **Rechecked (`_0323`, `_0340`, `_0341`)** | YES | YES | YES | YES | SHA-256 verified `OK` for all `P02` files in `raw/SHA256SUMS.txt`. **Rechecked in Round 2** visually on high-res `raw/` scans: `_0323` (p. 307, Article VI: `3s. 0d.`, `0.742`, 4% interest, 39-year amortization) and `_0340`–`_0341` (pp. 324–325, Annex 12: `(Traduction.)` heading, 24 May receipt date, 7 May reference, Chinese & French texts). Bracketed title fix in `sources.yaml` verified. Public domain (1917 print). |
| `M01` | **Rechecked (metadata/license fix)** | YES | YES | YES | YES (with attribution) | Content/wikitext carried over from Round 1 (`oldid=1391455144`, SHA-256 `OK` for both `.html` and `.wikitext.txt`). License fix checked in `sources.yaml`: now `"CC BY-SA 4.0"`, matching Wikipedia and `notes`. |

---

## 4. Quotation Audit (100% Coverage; Carried Over vs. Rechecked)

| Quote Location | Source ID & Locator | Round 2 Status | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `en.md` §2 (L21) | `M01`, § `Indemnity` | Carried over from r1 | Live MediaWiki wikitext (r1); `raw/` SHA-256 `OK` | YES | Unchanged in `v0.1.1`. |
| `en.md` §4.1 (L42); `sources.yaml` L16 | `P01`, p. 155 (`_0161`) | Carried over from r1 | Live IIIF scan (r1); `raw/` SHA-256 `OK` | YES | Unchanged in `v0.1.1`. |
| `en.md` §4.1 (L46) | `P01`, p. 370 (`_0378`) | Carried over from r1 | Live IIIF scan (r1); `raw/` SHA-256 `OK` | YES | Unchanged in `v0.1.1`. |
| `en.md` §4.1 (L52, L54, L56) | `P01`, pp. 155–156 (`_0161`–`_0162`) | Carried over from r1 | Live IIIF scans (r1); `raw/` SHA-256 `OK` | YES | Unchanged in `v0.1.1`. |
| `en.md` §4.1 (new ZH block); `translations/P02.md` Passage 2 (ZH) | `P02`, p. 325 (`_0341`; boundary `_0340`) | **Rechecked in r2** | `raw/P02_treatiesconvent01chin_0340.jpg`, `_0341.jpg` | YES | All 42 traditional characters match the scan, keeping printed forms `歷` (`U+6B77`) and `卽` (`U+537D`). Words immediately before cut (`各` ending p. 324, `國` starting p. 325) explicitly disclosed in `en.md` §4.1 (`... the sums paid out`) and `translations/P02.md`. Pinyin and English translation accurate. |
| `en.md` §4.1 (FR block); `translations/P02.md` Passage 2 (FR) | `P02`, p. 325 (`_0341`) | **Rechecked in r2** | `raw/P02_treatiesconvent01chin_0340.jpg`, `_0341.jpg` | YES | Matches French verbatim. New label `French (printed translation, headed "Traduction")` confirmed on p. 324 scan (`(Traduction.)`). Words before (`nous leur faisions connaître que`) and after (`En réponse à cette communication...`) match context without distortion. |
| `en.md` §4.2 (L80); `sources.yaml` L36; `translations/P02.md` Passage 1 (FR & ZH) | `P02`, p. 307 (`_0323`) | Carried over from r1 (p. 307 rates/interest **rechecked in r2**) | `raw/P02_treatiesconvent01chin_0323.jpg` | YES | Quotes unchanged in `v0.1.1`. Newly cited Art. VI clauses (`3s. 0d.`, `0.742`, `4%`, `trente-neuf années`) confirmed visually on `_0323`. |
| `en.md` §4.4 (L94) | `P01`, p. 224 (`_0230`) | Carried over from r1 | Live IIIF scan (r1); `raw/` SHA-256 `OK` | YES | Unchanged in `v0.1.1`. |
| `en.md` §6.1 (L108) | `P01`, pp. 117–118 (`_0123`–`_0124`) | Carried over from r1 | Live IIIF scans (r1); `raw/` SHA-256 `OK` | YES | Unchanged in `v0.1.1`. |
| `en.md` §6.2 (L110, two inline quotes + `$333,900,000` ref) | `P01`, p. 6 (`_0010`), p. 182 (`_0188`) | **Rechecked p. 182 in r2** (p. 6 carried over from r1) | Live IA IIIF scan `p01_0188_live.jpg` + `raw/_0188.jpg` | YES | Scan reads `450,000,000 of Haikuan taels (United States gold, $333-` / `900,000)`. Matches `en.md` §6.2 and `sources.yaml` note accurately. |
| `en.md` §6.2 (L110, **new quote**); `claims.yaml` (`C01` note) | `P01`, p. 245 (`_0251`; Dispatch No. 118, pp. 244–245) | **Rechecked in r2** | Live IA IIIF scans `p01_0250_live.jpg`, `p01_0251_live.jpg` + `raw/_0250`, `_0251` | YES | Exact letter-for-letter match: `"It is understood that the sum of 450,000,000 taels was only given to the Chinese as a convenient indication; that all the claims are in gold and payable in the currency of the country of the power claiming."` Surrounding context checked: sentence immediately before discusses the currency of interest/amortization payments; sentence immediately after notes payment locality not yet settled. `en.md` §6.2 accurately frames it as concerning the currency of payment. |

---

## 5. Claim-by-Claim Audit (`claims.yaml`) & Independent Arithmetic

| Calculation / Check (Round 2) | Formula | Recomputed Value | Draft Value | Match? |
| :--- | :--- | :--- | :--- | :---: |
| Protocol GBP rate (`P02`, p. 307) | `450,000,000 × 3 / 20` | `£67,500,000.00` | `exactly £67,500,000` | YES |
| Protocol USD rate (`P02`, p. 307) | `450,000,000 × 0.742` | `$333,900,000.00` | `$333,900,000` | YES |
| Diff vs. `P01` p. 6 (`$333,000,000`) | `333,900,000 − 333,000,000` | `$900,000.00` | `$900,000 more` | YES |
| `P01` p. 225 GBP rate | `450,000,000 / 6.6783` | `£67,382,417.68` | `about £67.4 million` | YES |
| `P01` p. 155 implied GBP rate | `450,000,000 / 62,500,000` | `7.2` | `7.2 taels to the pound` | YES |

*(All `P01` p. 225 table sums, Japanese sub-entries, and Hart per-head tax figures were independently recomputed in Round 1 and remain unchanged in `v0.1.1`.)*

| Claim ID | Round 2 Status | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `C01` (`core: true`) | **Rechecked** | YES | YES | YES | `ai-independently-verified` | Locator updated to `pp. 324-325`; witness non-independence note added; `P01, p. 245` added to `counter_or_nuance_sources` and verified verbatim. |
| `C02` (`core: true`) | Carried over from r1 | YES | YES | YES | `ai-independently-verified` | Unchanged in `v0.1.1`; `P02` p. 307 rechecked. |
| `C03` (`core: true`) | Carried over from r1 | YES | YES | YES | `ai-independently-verified` | Unchanged in `v0.1.1`; scope remains conservatively limited to inspected passages. |
| `C04` (`core: false`) | Carried over from r1 | YES | N/A | YES | `ai-independently-verified` | Unchanged in `v0.1.1`. |

---

## 6. Adversarial Counter-Evidence Search

Round 1 conducted full-volume OCR audits of `P01` (412 scans) and `P02` (996 scans), downloaded and checked Morse (1918, vol. III, pp. 351–354) and MacMurray (1921, vol. I), and surveyed EN/ZH/FR/JA Wikipedia plus specialist references (King 2006, Wang 1974). In Round 2, an additional targeted web check for `"Boxer indemnity" "450,000,000" "one tael" "population" myth OR coincidence OR "not calculated"` confirmed the same picture: popular summaries repeat the "one tael per person" trope, while archival/financial accounts describe 450 million Haikwan taels as a negotiated lump-sum ceiling derived from aggregate claims, with the alignment to China's ~400–450 million population viewed as retrospective symbolism or coincidence rather than a calculation formula. No counter-evidence refuting the revised draft's narrowly scoped thesis was found.

Also verified all other edits in `REVISION_0.1.1.diff`:
- `drafts/README.md`: AI-research notice honestly describes the Round 1 audit and pending re-check (ready to be updated to `ai-independently-verified` at Stage 6). `"Consistent with this:"` in the summary table improves neutrality.
- `drafts/manuscripts/en.md` §5: `"Two things should be kept apart."` and `"about one tael each for the principal, before interest"` tighten tone and accuracy.
- `drafts/manuscripts/en.md` §6.3: Removing the unarchived Chronicling America sentence in favor of `"The press of 1901-1902 was not examined in a way that this study can document, so nothing is claimed about it."` improves evidentiary discipline.
- `drafts/meta.yaml`: `version: "0.1.1"`, `secondary_sources: []`, `ai_provenance`, and `verification_summary` are accurate and internally consistent.

---

## 7. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type A`/`B`/`C`) Accurate?** YES — `Type A` fits digitized primary sources challenging a `popular_reference` baseline (`M01`).
- **Confidence Tier Conservative & Accurate?** YES — `CORROBORATED-SYNTHESIS` is retained as a conservative cap below `DIRECT-PRIMARY`, and `en.md` §6.3 now explicitly clarifies that no `S##` scholarly work is cited as support.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — `P02` Annex 12 reproduces the Chinese plenipotentiaries' 29 May 1901 dispatch; `en.md` §3 and §6.3 explicitly state that Qing court memorials and the 1901 Chinese press were not inspected.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — none cited.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — consistent across `meta.yaml`, `README.md`, `en.md`, and `claims.yaml`.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES — witness non-independence (`P01` pp. 155–156 vs. `P02` pp. 324–325), Rockhill's favorable US framing, currency caveat (`p. 245`), and rounded dollar figure (`p. 6` vs. `p. 182`) are all explicitly noted.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — `drafts/evidence/` is empty; `P01`/`P02` are public domain; `M01` license corrected to `CC BY-SA 4.0`.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — present in `drafts/README.md` and `drafts/meta.yaml`.

---

## 8. Required Revisions / Failure Defects

None. Ready for Stage 6 promotion (`author-claimed` → `ai-independently-verified`), updating only status fields, dates, verifier model record, and audit notes as specified in `WORKFLOW.md` Stage 6.
