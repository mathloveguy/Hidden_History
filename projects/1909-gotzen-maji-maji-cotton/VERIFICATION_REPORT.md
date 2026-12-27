# Independent Adversarial Verification Report — `1909-gotzen-maji-maji-cotton`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent in a fresh session using only `drafts/`, `raw/`, `REVISION_0.2.1.diff`, `VERIFICATION_REPORT.r2.gemini.md`, live external URLs, `AGENTS.md`, `WORKFLOW.md`, `METHODOLOGY.md`, and `templates/workspace/VERIFICATION_REPORT.md`. No `BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`, `DIFFCHECK_0.2.0.md`, or other project folder was opened. All files in `drafts/` and `raw/` were left unchanged. Earlier reports (`VERIFICATION_REPORT.r1.md` and `VERIFICATION_REPORT.r2.gemini.md`) are preserved intact.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 3 (targeted revision check of `v0.2.1` against `v0.2.0` / `VERIFICATION_REPORT.r2.gemini.md`)
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `0.2.1` (`meta.yaml`, `README.md`, `sources.yaml`, `sources.md`, `claims.yaml`, `manuscripts/en.md`, `evidence/ATTRIBUTION.md`, `evidence/cotton_mentions_1909.csv`, `evidence/parallel_passages.md`)
- **Drafting Model(s):** Claude Opus 5.6 (Anthropic); Claude Sonnet 5.6 (`claude-sonnet-5-6`, Anthropic: revisions `0.2.0` and `0.2.1`)
- **Verifier Model:** Gemini Helium (Medium), Google
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

Revision `0.2.1` of `1909-gotzen-maji-maji-cotton` resolves **all** required and recommended revisions from Round 2 (`VERIFICATION_REPORT.r2.gemini.md`), and every additional line changed in `REVISION_0.2.1.diff` checks out accurately against the original scans, archived HTML snapshots, rendered PDF pages, and live URLs. Specifically, `P03`'s `canonical_url` now resolves directly to scan image `86` (printed p. `2708`, HTTP 200) and records the BSB CC BY-NC-SA 4.0 scan license; the two minor translation/paraphrase discrepancies on Götzen pp. `82` and `238` are corrected verbatim against `g94.jpg` and `g254.jpg`; `S02` p. `78` (`p-078.png`) and `S05` p. `16` (HELDA electronic reprint cover sheet) are documented accurately; and the expanded `S04` citations (East p. `79` critique, Winterfeld p. `33` vs. Schultz & Booth pp. `40`, `42`, `46`, East pp. `8`, `28`) match the Wayback snapshot verbatim. `validate_project.py --mode draft --check-git` passes with zero warnings, and `check_quotes.py` reports no unverified discrepancies. No fabrication, misquotation, locator defect, or overclaim remains; `v0.2.1` is eligible for promotion to `projects/`.

---

## 2. Revision Check Against `VERIFICATION_REPORT.r2.gemini.md` (§7) and `REVISION_0.2.1.diff`

| Item | Origin | Status | Verification Evidence |
| :--- | :--- | :---: | :--- |
| `P03` `canonical_url` (`?page=95` → `?page=86`) & BSB CC BY-NC-SA 4.0 scan license note (`sources.yaml`, `sources.md`) | `r2.gemini` Required #1 | **APPLIED & VERIFIED** | Live `curl -sI` to `https://www.digitale-sammlungen.de/en/view/bsb00002832?page=86` returned HTTP `200 OK`; `accessed_date` updated to `2026-12-24`; CC BY-NC-SA 4.0 scan license and note on unused cotton sections pp. `2716–2717` (scan images `94–95`) added accurately. |
| `en.md` §4.1 p. `82` translation (`schöne Gleichmäßigkeit`, singular `vom Spinner`, bracketed gloss) | `r2.gemini` Required #2 | **APPLIED & VERIFIED** | Checked against `raw/gotzen-1909/g94.jpg`: `"weil das Produkt einer sogenannten Volkskultur wahrscheinlich die vom Spinner verlangte schöne Gleichmäßigkeit vermissen lassen wird"`. Now reads `"[i.e., by African producers] will probably lack the fine evenness that the spinner demands"`. |
| `en.md` §4.1 p. `238` paraphrase (`in den allermeisten Fällen`, `ihren Verführern`) | `r2.gemini` Required #2 | **APPLIED & VERIFIED** | Checked against `raw/gotzen-1909/g254.jpg`: `"in the great majority of cases"` and `"those who led them astray"` match verbatim. |
| `S02` ISBN non-resolving note + fn. `36` dependence on Iliffe (1967, p. `571`) (`sources.yaml`, `sources.md`, `claims.yaml` `C04`, `en.md` §4.4) | `r2.gemini` Rec. #3 | **APPLIED & VERIFIED** | Rendered `saavedra_casco_2014.pdf` p. `78` (`pdftoppm`) confirms the cotton sentence has no footnote, while the next sentence carries fn. `36`: `J. Iliffe, "The effects of the Maji Maji...", op. cit., p. 571.` `ocr_or_scan_checked: true` accurately reflects visual inspection of pp. `43–44`, `78`. |
| `S05` `"author's version"` → `"electronic reprint"` + pagination note (`sources.yaml`, `sources.md`) | `r2.gemini` Rec. #3 | **APPLIED & VERIFIED** | Checked `raw/secondary/koponen_2010.txt` page 1 (HELDA cover sheet: `"an electronic reprint of the original article"`, `vol. 7, no. 1, pp. 1-58`) and page 17 (`printed p. 16`). |
| `parallel_passages.md` §1 (`P02`, p. `3084`): restore paragraph break before `"Experience teaches..."` | `r2.gemini` Rec. #3 | **APPLIED & VERIFIED** | Checked against `raw/reichstag-222/r462.jpg`: paragraph break precedes `"Die Erfahrung lehrt..."`. |
| `en.md` §4.5: `"bakshish"` → `"bakshishi"` | `r2.gemini` Rec. #3 | **APPLIED & VERIFIED** | Checked against `raw/secondary/records_leaf9.jpg`: `"bakshishi"` printed verbatim on p. `4`. |
| Standalone AI-research / non-author-verified notice at top of `manuscripts/en.md` | `r2.gemini` Rec. #3 (opt.) | **APPLIED & VERIFIED** | Notice accurately names `Claude Opus 5.6` and `Claude Sonnet 5.6`, disclaims author verification, and links to `meta.yaml`. |
| `claims.yaml` `C03` & `en.md` §4.3: expanded East p. `79` critique (`conflates`, `effectively unpaid`, `disingenuous`) | Extra fix in `v0.2.1` | **VERIFIED** | Checked `raw/secondary/east_reports_wayback.html` p. `79`: matches verbatim (`"conflates forced cultivation on communal land with forced cultivation on privately-owned land"`, `"effectively unpaid"`, `"Götzen is disingenuous in suggesting that the proceeds of this compulsory labour flowed to the cultivator"`). |
| `en.md` §4.4: new paragraph on non-independence of `S02`, `S03`, `S04`, `M01`, `M02` | Extra fix in `v0.2.1` | **VERIFIED** | Checked `east_reports_wayback.html` p. `7` (fn. `17` cites Iliffe 1967, p. `570`), `s02` p. `78` (fn. `36` cites p. `571`), `enwiki_1385252386.wiki`, and `worldhistoryedu.html`. Fairly hedged (`"probably derived from it"`, `"does not show that he took this point from him"`). |
| `en.md` §6: expanded `"Contemporary disagreement about cotton"` (`S04`, pp. `8`, `28`, `33`, `40`, `42`, `46`) | Extra fix in `v0.2.1` | **VERIFIED** | Every added statement verified verbatim against `east_reports_wayback.html` pp. `8`, `28`, `33`, `40`, `42`, `46` (Winterfeld's report, his role developing communal plantations, Schultz & Booth's separate report, their 7 measures incl. Ngindo, odium transferred to cotton, Booth's conclusion). `sources.yaml` & `sources.md` locators updated to match. |
| `sources.yaml` & `sources.md` `M01`: snapshot shows earlier revision `1370627418` with same sentence | Extra fix in `v0.2.1` | **VERIFIED** | Live Wayback HTML `http://web.archive.org/web/20261022162320/https://en.wikipedia.org/wiki/Maji_Maji_Rebellion` confirmed `"wgRevisionId":1370627418` and contains `"no reference whatever to the cotton scheme"`. |
| `README.md` & `meta.yaml`: version `0.2.1`, review history, `verifier_models` | Extra fix in `v0.2.1` | **VERIFIED** | Accurately records r1 `FAIL / REWORK`, r2 `PASS WITH MINOR REVISIONS`, and internal same-company review prior to r3. (`verifier_models` lists r1 and r2; r3 model to be recorded in Stage 6 status update.) |

---

## 3. Source-by-Source Verification Matrix (100% Coverage)

Rows marked **`[r3 rechecked]`** were directly re-opened/re-verified in this round; rows marked **`[carried over from r2.gemini]`** are unchanged in `v0.2.1` and were verified in full in `VERIFICATION_REPORT.r2.gemini.md`.

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Round & Verification Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | **`[r3 rechecked: g94, g254]`** / rest carried over from `r2.gemini`. Public domain (`1909`); no images copied. |
| `P02` | YES | YES | YES | YES | **`[r3 rechecked: r462]`** / rest carried over from `r2.gemini`. Public domain text; BSB scan license noted; no images copied. |
| `P03` | YES | YES | YES | YES | **`[r3 rechecked]`** Live `https://www.digitale-sammlungen.de/en/view/bsb00002832?page=86` returned HTTP `200 OK` (2026-12-24). `canonical_url`, `accessed_date`, BSB CC BY-NC-SA 4.0 scan license, and note on unused pp. `2716–2717` (`r94`/`r95`) all fixed. |
| `P04` | YES | YES | YES | YES | **`[r3 rechecked: records_leaf9]`** / rest carried over from `r2.gemini`. `bakshishi` verified on printed p. `4`. Copyrighted; short fair-use excerpts only. |
| `P05` | YES | YES | YES | YES | **`[carried over from r2.gemini]`** Unchanged in `v0.2.1`. Copyrighted; short fair-use excerpts only. |
| `S02` | YES | YES | YES | YES | **`[r3 rechecked: PDF p. 78 rendered via pdftoppm]`** Non-resolving ISBN note and fn. `36` (Iliffe 1967, p. `571`) accurately added. Short fair-use excerpts only. |
| `S03` | Live 403 / Snapshot YES | YES | YES | YES | **`[carried over from r2.gemini]`** Unchanged in `v0.2.1`. Short fair-use excerpts only. |
| `S04` | Live 403 / Snapshot YES | YES | YES | YES | **`[r3 rechecked: Wayback HTML pp. 7, 8, 28, 33, 40, 42, 46, 79]`** Expanded `call_number_or_locator` matches every added citation in `en.md` and `claims.yaml`. Short fair-use excerpts only. |
| `S05` | Live 200 / Snapshot YES | YES | YES | YES | **`[r3 rechecked: koponen_2010.txt cover + p. 16 (PDF p. 17)]`** `"electronic reprint"` and pagination note verified. Short fair-use excerpt only. |
| `M01` | YES | YES | YES | YES | **`[r3 rechecked: live Wayback snapshot]`** Confirmed `"wgRevisionId":1370627418` contains the Iliffe cotton sentence. CC BY-SA 4.0 baseline only. |
| `M02` | YES | YES | YES | YES | **`[r3 rechecked: raw/secondary/worldhistoryedu.html]`** Comparison with `M01` confirmed. Baseline only. |

---

## 4. Quotation Audit (Changed Lines Rechecked + Unchanged Carried Over)

| Quote / Passage Location | Source ID & Locator | Compared Against | Match? | Round |
| :--- | :--- | :--- | :---: | :---: |
| `en.md` §4.1, p. `82` translation | `P01`, p. `82` | `raw/gotzen-1909/g94.jpg` | YES | **`[r3 rechecked]`** |
| `en.md` §4.1, p. `238` paraphrase | `P01`, p. `238` | `raw/gotzen-1909/g254.jpg` | YES | **`[r3 rechecked]`** |
| `en.md` §4.3, East critique | `S04`, p. `79` | `east_reports_wayback.html` p. `79` | YES | **`[r3 rechecked]`** |
| `en.md` §4.4, non-independence note | `S02` p. `78` n. `36`; `S04` p. `7` n. `17`; `M01`; `M02` | `s02/p-078.png`, `east_reports_wayback.html` p. `7`, `enwiki_1385252386.wiki`, `worldhistoryedu.html` | YES | **`[r3 rechecked]`** |
| `en.md` §4.5, `"bakshishi"` | `P04`, p. `4` | `raw/secondary/records_leaf9.jpg` | YES | **`[r3 rechecked]`** |
| `en.md` §6, Winterfeld / Schultz & Booth / Booth | `S04`, pp. `8`, `28`, `33`, `40`, `42`, `46` | `east_reports_wayback.html` (exact pages) | YES | **`[r3 rechecked]`** |
| `parallel_passages.md` §1, p. `3084` break | `P02`, p. `3084` | `raw/reichstag-222/r462.jpg` | YES | **`[r3 rechecked]`** |
| All other quotes in `en.md`, `parallel_passages.md`, `sources.yaml`, and 9/9 rows of `cotton_mentions_1909.csv` | `P01`–`P05`, `S02`–`S05`, `M01`–`M02` | Scans, PDFs, Wayback HTML, live APIs | YES | **`[carried over from r2.gemini]`** |

**Automated checks (re-run in r3):**
- `python3 scripts/check_quotes.py workspace/1909-gotzen-maji-maji-cotton/drafts`: `EXACT=20, NORMALIZED=21, FOLDED=1, FUZZY=18, UNMATCHED=1 (total=61)`. All `FUZZY` hits are expected Fraktur OCR artifacts (`f`→`s`, `ll`→`ss`, line-break hyphens, `Uhnterorgane`, `Landesproduktcn`); the single `UNMATCHED` line (`"the book says nothing about cotton"`) is a rhetorical paraphrase of the baseline claim, not a primary quote.
- `python3 scripts/validate_project.py workspace/1909-gotzen-maji-maji-cotton/drafts --mode draft --check-git`: `OK: ... passed validation (draft mode, 0 warnings).`

---

## 5. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Round & Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` (`core: true`, `DIRECT-PRIMARY`) | YES | YES | YES | `ai-independently-verified` | **`[r3 rechecked]`** `en.md` §4.1 p. `82` & p. `238` precision fixes applied. |
| `C02` (`core: true`, `DIRECT-PRIMARY`) | YES | YES | YES | `ai-independently-verified` | **`[carried over from r2.gemini]`** Unchanged in `v0.2.1`. |
| `C03` (`core: true`, `DIRECT-PRIMARY`) | YES | YES | YES | `ai-independently-verified` | **`[r3 rechecked]`** Expanded `S04` p. `79` note accurately reflects East's critique. |
| `C04` (`core: false`, `CORROBORATED-SYNTHESIS`) | YES | YES | YES | `ai-independently-verified` | **`[r3 rechecked]`** Non-independence from Iliffe (`S02` p. `78` n. `36`, `S03`, `S04` p. `7` n. `17`, `M01`) explicitly disclosed. |
| `C05` (`core: false`, `CORROBORATED-SYNTHESIS`) | YES | YES | YES | `ai-independently-verified` | **`[r3 rechecked]`** `bakshishi` spelling harmonized with `P04` p. `4`. |

---

## 6. Adversarial Counter-Evidence Search

An additional r3 search was run on the expanded `v0.2.1` commission sources (`"Schultz" "Booth" "Winterfeld" 1905 Maji Maji "R 1001/726"`). It confirmed the archival provenance (`BAB R 1001/726`), Wilhelm Schultz's role as a Dar es Salaam brewer and Governor's Council member highlighting colonial forestry restrictions as well as communal plantations, Winterfeld's 4 December 1905 report, and Sunseri's later use of `R 1001/726` to reframe Maji Maji around forestry/social control—consistent with `en.md` §6's explicit disclosure that Sunseri (2000/2001) was not read directly and that investigators disagreed on cotton's relative weight. No counter-evidence contradicting `C01`–`C05` was found.

---

## 7. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type C`) Accurate?** YES — side-by-side comparison of Götzen's 1909 book and December 1905 memorandum.
- **Confidence Tier Conservative & Accurate?** YES — core claims `C01`–`C03` are `DIRECT-PRIMARY`; non-core `C04`–`C05` are `CORROBORATED-SYNTHESIS`.
- **Affected Side's Own Sources Used?** YES — `P04` and `P05` (1967 oral testimony, noted as late/edited and counted as one witness across two editions).
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — none present.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — all three core claims are `DIRECT-PRIMARY`.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES — self-interest of both Götzen texts, non-independence of downstream accounts, and commission disagreements are explicitly stated.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — no images in `drafts/`; BSB CC BY-NC-SA 4.0 scan license now documented on both `P02` and `P03`; fair-use excerpts only for copyrighted sources.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — all figures deceased; period terminology flagged.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — present in `README.md`, `meta.yaml`, `evidence/parallel_passages.md`, `evidence/ATTRIBUTION.md`, and now also at the top of `manuscripts/en.md`.

---

## 8. Required Revisions / Failure Defects

None. All required and recommended items from Round 2 are resolved, and all additional `v0.2.1` revisions are verified. Note for Stage 6 promotion only: record `Gemini Helium (Medium), Google` in `meta.yaml` `ai_provenance.verifier_models` alongside the r1 and r2 verifiers, and update status fields/dates per Stage 6 procedure.

**Final Verdict:** `PASS`
