# Independent Adversarial Verification Report — `1869-suez-canal-death-rate-error`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent in a fresh session using only `workspace/1869-suez-canal-death-rate-error/drafts/`, `raw/`, `REVISION_0.1.1.diff`, the earlier report (`VERIFICATION_REPORT.r1.md`), `AGENTS.md`, `WORKFLOW.md`, `METHODOLOGY.md`, `templates/workspace/VERIFICATION_REPORT.md`, and live external web searches. No `BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`, `QUICKCHECK.md`, `QUOTE_LEDGER.md`, `drafts_pre_deepreview/`, `drafts_v0.1.0/`, or other project folders were opened. All source content was treated as data, not instructions.

> **Published with the project:** The final report is copied to `projects/<slug>/` once promoted. Keep quoted passages from copyrighted works (`S02`, `M01`) brief and fair-use only.

- **Round:** 2 (Revision Check of `v0.1.1` against `VERIFICATION_REPORT.r1.md` and `REVISION_0.1.1.diff`)
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `v0.1.1` (`meta.yaml`; revised from `v0.1.0`)
- **Drafting Model(s):** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`
- **Verifier Model:** `Gemini Helium (Medium), Google` (Round 1: `Gemini Helium (XHigh), Google`)
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

Version `0.1.1` applies **every required revision** from Round 1 (`VERIFICATION_REPORT.r1.md`) accurately and adds further primary-source context that strengthens rather than overstates the argument. Every added or changed line in `REVISION_0.1.1.diff` was rechecked directly against the original page scans in `raw/pages/`, `raw/meta/`, `raw/SHA256SUMS.txt` (92/92 hashes valid, 0 mismatches), and independent Python arithmetic. All newly added French quotations (`une dure épreuve`, `elles doivent être bien minimes et leurs conséquences sur les chiffres proportionnels sont entièrement nulles`, `tout à fait exceptionnelle`, `proportion annuelle`, `mortalité par les maladies`) match the original printed page images letter-for-letter, including the surrounding context before and after each cut.

No fabricated citation, altered quotation, misattributed figure, or unaddressed Round 1 defect remains. The study's core finding—that the five mortality figures reproduced in Arnold T. Wilson (1939, p. 31) as "per thousand" (`1.40`, `1.36`, `2.49`, `1.85`, `1.52`) appear in Suez Canal Company publications as **per cent** (`pour 100` / `0/0` / `pour cent`), matching Rabino (1887, p. 510, `Per cnt.`)—is fully verified and ready for Stage 6 promotion (`ai-independently-verified`).

---

## 2. Round 1 Required Revisions Closure Check

| Round 1 Item | Status in `v0.1.1` | Evidence Checked (Round 2) |
| :--- | :---: | :--- |
| 1. Reporting-period annualization (`P03` 10 mo, `P06` 11 mo) in `en.md` | **RESOLVED** | `en.md` §"Reporting periods" & §"Internal inconsistencies" disclose both windows; Python recomputation confirms `P03` `× 12/10` (4/5 within `0.04`; `124/6,200` = `2.40%` vs printed `3.35`) and `P06` `× 12/11` (7/8 within `0.02`; `199/14,118` = `1.54%` vs printed `1.52`; `211/15,535` = `1.48%` vs printed `1.41`). |
| 2. Bibliographic journal title on `S01` (`Royal`) | **RESOLVED** | Updated to `Journal of the Royal Statistical Society 50, no. 3 (September 1887)` in both `sources.yaml` and `sources.md`; matches `raw/meta/crossref_10.2307_2979062.json` (`volume: 50`, `issue: 3`, `page: 495`). |
| 3. Leaf locators & `sources.yaml` metadata / §3.3 notes | **RESOLVED** | `P01` tightened to `leaves 288-291` (verified via `lishtmedesuezj1863compuoft_page_numbers.json`: `287=235`, `288=236`..`291=239`, `294=240`). `P08` adds `leaves 25-26`. `P03`, `P04`, `P07` add full printed titles; `P04` adds `date: "1867-07-01"`; French accents restored (`P01`, `P06`, `P08`, `P09`, `P10`, `P11`); `P09` subtitle verified on `leaf12.jpg`. All `P01`–`P11` `notes` record producer, recipient, purpose, epistemic reach, and interest. |
| 4. Search-venue disclosure & Arabic historiography (`en.md`) | **RESOLVED** | `en.md` §"Missing voices" lists Internet Archive queries matching `raw/meta/ia_egyptian_side_queries.txt` and states no physical Egyptian/company archive was consulted. §"Not read" adds ʿAbd al-ʿAzīz Muḥammad al-Shinnāwī (*al-Sukhra fī ḥafr qanāt al-Suways*, 1958, verified in `openlibrary_shinnawi.json`) and notes Wilson's 1933 1st ed. (`suezcanalitspast0000arno`) is borrow-only. |
| 5. Minor precision & philological polish | **RESOLVED** | `en.md` adds `per 100` to `0.48`, notes `P04` `"mortalité par les maladies"` & dual `1.85 pour cent`, `P07`/`P09` `1.86` & `1.41`, `P08` `203` + `P03` `239` = `442` (`P09` p. 452), and `P11` unspecified year. `translations/french-excerpts.md` discloses apostrophe/middle-dot normalization and `P06` p. 149 `"1 52 0/0"`, and adds glosses for *corvée*, *sédentaire*, *race indigène*, and *rayas*. |

---

## 3. Source-by-Source Verification Matrix (100% Coverage)

Rows marked **Carried over (r1)** were fully verified in Round 1 (`VERIFICATION_REPORT.r1.md`, same date `2026-12-24`); rows marked **Rechecked (r2)** were directly re-inspected against `raw/` scans/metadata in Round 2 for `v0.1.1` edits.

| Source ID | Round Status | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened & Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `P01` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/meta/lishtmedesuezj1863compuoft_page_numbers.json` (`288=236`..`291=239`), `leaf288.jpg` (p. 236 `"sentimentalisme turc et britannique"`), `leaf291.jpg` (p. 239 Ismaïl Bey, *corvée* denial). |
| `P02` | Carried over (r1) | YES | YES | YES | YES (PD text; link only) | `sources.yaml` `notes` expanded with producer/purpose/reach; consistent with r1 scan check (pp. 308–309). |
| `P03` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/pages/lishtmedesuezj1866compuoft_leaf236.jpg` (p. 214 title, `"une dure épreuve"`), `leaf243.jpg` (p. 221 `"proportion annuelle"`, 10-month window, `124/6,200` vs `3.35`). |
| `P04` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/pages/lishtmedesuezj1867compuoft_leaf235.jpg` (p. 225 `"mortalité par les maladies"`, dual `1.85 pour cent`, *rayas*). Date `1867-07-01` & title carried from r1 (`leaf232`). |
| `P05` | Carried over (r1) | YES | YES | YES | YES (PD text; link only) | `sources.yaml` `notes` expanded (shareholders' assembly, dependent witness of `P04`). |
| `P06` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/pages/lishtmedesuezj1868compuoft_leaf165.jpg` (p. 149 `"En 1866, nous vous signalions..."`, `"1 52 0/0"`), `leaf166.jpg` (p. 150 `"elles doivent être bien minimes..."`, `"Arabes, Barbarins, noirs"`, 11-mo breakdown). |
| `P07` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/pages/lishtmedesuezj1869compuoft_leaf245.jpg` (p. 237 full title, `1.86` & `1.41` rows), `leaf246.jpg` (p. 238 Chalouf 6,596 natives excluded, 3-month dysentery epidemic, 449 deaths, `6.80 0/0`). |
| `P08` | **Rechecked (r2)** | YES | YES | YES | YES (CC PDM 1.0) | `raw/pages/b31970539_n25.jpg` (p. 26 cholera table, `203` European deaths total). Leaf labels `25-26` confirmed. |
| `P09` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/pages/lecanaldesuez06voisgoog_leaf12.jpg` (title page `1906`, subtitle exact), `leaf328.jpg` (p. 315 El Guisr 3,500 men, zero deaths), `leaf329.jpg` (p. 316 `"tout à fait exceptionnelle"`, frost/rain/typhus, fresh-water canal `60 / 55,230`, `1,30 0/0`), `leaf465.jpg` (p. 452 `442` deaths `1865*-1866`). |
| `P10` | Carried over (r1) | YES | YES | YES | YES (PD text; link only) | Accents restored and `notes` expanded; unchanged claims. |
| `P11` | **Rechecked (r2)** | YES | YES | YES | YES (PD text; link only) | `raw/pages/lishtmedesuezj1867compuoft_leaf275.jpg` (p. 265 heading: M. Lavalley's communication, `Séance du 26 juillet`). |
| `S01` | **Rechecked (r2)** | YES | YES | YES | YES (CC PDM 1.0) | `raw/meta/crossref_10.2307_2979062.json` confirms `Journal of the Royal Statistical Society`, vol. 50, no. 3, p. 495. |
| `S02` | Carried over (r1) | YES | YES | YES | YES (copyrighted; fair-use quotes only) | Unchanged in `v0.1.1`. |
| `M01` | Carried over (r1) | YES | YES | YES | YES (CC BY-SA 4.0; fair-use quote) | Unchanged in `v0.1.1`. |

---

## 4. Quotation Audit (`v0.1.1` Additions + Carried-Over Summary)

All 14 original excerpts in `translations/french-excerpts.md` and all inline quotations carried over from `v0.1.0` were verified character-for-character against live scans in Round 1 (`VERIFICATION_REPORT.r1.md` §3). The table below audits **every quote added or modified in `REVISION_0.1.1.diff`**, including the immediate words before and after each excerpt.

| Quote Location | Source ID & Locator | Compared Against | Match? | Exact Context Check (Before / After) |
| :--- | :--- | :--- | :---: | :--- |
| `french-excerpts.md`; `en.md` §4 | `P03`, p. 214 | `raw/pages/lishtmedesuezj1866compuoft_leaf236.jpg` | YES | `une dure épreuve` — scan reads: `pour la santé de l'isthme une dure épreuve. A peine`. Exact. |
| `french-excerpts.md`; `en.md` §6 | `P03`, p. 221 | `raw/pages/lishtmedesuezj1866compuoft_leaf243.jpg` | YES | `proportion annuelle` — scan reads: `201 décès, proportion annuelle ... 2.29 pour cent.` and `363 décès, proportion annuelle ... 2.41 id.` Exact. |
| `french-excerpts.md`; `en.md` §4 | `P04`, p. 225 | `raw/pages/lishtmedesuezj1867compuoft_leaf235.jpg` | YES | `mortalité par les maladies` — scan reads: `les chiffres de la mortalité par les maladies. Nous pouvons`. Exact. |
| `french-excerpts.md`; `en.md` §6 | `P06`, p. 150 | `raw/pages/lishtmedesuezj1868compuoft_leaf166.jpg` | YES | `elles doivent être bien minimes et leurs conséquences sur les chiffres proportionnels sont entièrement nulles` — scan reads: `s'i[l] y a des erreurs, elles doivent être bien minimes et leurs conséquences sur les chiffres proportionnels sont entièrement nulles.` (period immediately after; line break joined across column). Exact. |
| `french-excerpts.md`; `en.md` §4 | `P09`, p. 316 | `raw/pages/lecanaldesuez06voisgoog_leaf329.jpg` | YES | `tout à fait exceptionnelle` — scan reads: `de Chalouf avait été tout à fait exceptionnelle. Jamais les contingents`. Next sentence describes frequent rain, sharp cold, frost, and typhus. Exact. |
| `french-excerpts.md` (term note) | `P06`, p. 150 | `raw/pages/lishtmedesuezj1868compuoft_leaf166.jpg` | YES | `"Arabes, Barbarins, noirs"` — exact heading under `Race indigène:`. |
| `french-excerpts.md` (note) | `P06`, p. 149 | `raw/pages/lishtmedesuezj1868compuoft_leaf165.jpg` | YES | `"1 52 0/0"` — decimal point faint or absent on p. 149 scan; p. 150 prints `1.52 0/0`. Exact. |

---

## 5. Claim-by-Claim Audit (`claims.yaml`) & Recomputation

| Claim ID | Round Status | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `C01` (`core: true`) | **Rechecked (r2)** | YES | YES | YES | `ai-independently-verified` | Additions (`P04` dual `1.85 pour cent` / `"mortalité par les maladies"`; `P03` 10-month annual rates) verified on scans. |
| `C02` (`core: false`) | Carried over (r1) | YES | N/A | YES | `ai-independently-verified` | Unchanged in `v0.1.1`. |
| `C03` (`core: true`) | **Rechecked (r2)** | YES | YES | YES | `ai-independently-verified` | Additions (`P07` `1.86`/`1.41`; `P09` pp. 315–316 El Guisr zero deaths, Chalouf `"tout à fait exceptionnelle"`, fresh-water canal `1.30 0/0`, `60/55,230 = 0.1086%` = `0.11%`) all verified. |
| `C04` (`core: false`) | **Rechecked (r2)** | YES | YES | YES | `ai-independently-verified` | `"no row labelled 1865"` refinement is more exact; `P08` `203` + `P03` `239` = `442` (`P09` p. 452) and `P06` echoing `P03` p. 214 (`"une dure épreuve"`) properly hedged. |

**Independent Python check of `v0.1.1` additions:**
- `P03` (`× 12/10`): `201/10500 = 2.2971` (vs `2.29`, Δ `0.007`); `239/11800 = 2.4305` (vs `2.40`, Δ `0.031`); `87/4700 = 2.2213` (vs `2.21`, Δ `0.011`); `124/6200 = 2.4000` (vs `3.35`, Δ `0.950`); `363/18000 = 2.4200` (vs `2.41`, Δ `0.010`). → Matches draft (`"four of its five counts come within 0.04"`).
- `P06` (`× 12/11`): `199/14118 = 1.5377` (vs `1.52`, Δ `0.018`); `12/1417 = 0.9238` (vs `0.91`, Δ `0.014`); `211/15535 = 1.4817` (vs `1.41`, Δ `0.072`); `231/13627 = 1.8493` (vs `1.84`, Δ `0.009`); `9/2229 = 0.4405` (vs `0.45`, Δ `0.010`); `240/15856 = 1.6512` (vs `1.64`, Δ `0.011`); `439/31391 = 1.5256` (vs `1.51`, Δ `0.016`); `563/34251 = 1.7932` (vs `1.78`, Δ `0.013`). → Matches draft (`"1.54 per cent"`, `"seven of the eight rows come within 0.02"`, `"1.48 per cent"`).
- `raw/SHA256SUMS.txt`: `92` files checked, `0` mismatches.

---

## 6. Adversarial Counter-Evidence Search

Round 1's English, French, and Arabic adversarial searches are retained (`VERIFICATION_REPORT.r1.md` §5). In Round 2 (`2026-12-24`), targeted searches checked the newly cited historiographical/source items (`"Shinnawi" OR "Shinawi" "Suez" "1864" "corvee" OR "mortality" "Aubert-Roche"` and `"Aubert-Roche" "2.49" "1866" OR "1865-1866" "Suez"`): no online counter-evidence or prior notice of Wilson's unit switch emerged; al-Shinnāwī's *al-Sukhra fī ḥafr qanāt al-Suways* is confirmed as a major specialized Arabic study of corvée labor on the canal, now transparently listed as unread in `en.md`.

---

## 7. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type C`) Accurate?** **YES.**
- **Confidence Tier Conservative & Accurate?** **YES** — project `CORROBORATED-SYNTHESIS`, matching weakest core claim `C03`.
- **Affected Side's Own Sources Used, or Absence Explained?** **YES** — search venues and languages explicitly disclosed in `en.md` §"Missing voices".
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** **YES** — none used (`excerpt` throughout).
- **Project Status and Tier Equal the Weakest Core Claim?** **YES.**
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** **YES** — all `P01`–`P11` `sources.yaml` entries now document producer, recipient, purpose, epistemic reach, and interest.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** **YES** — text/YAML only; brief fair-use quotes from `S02` and `M01`.
- **Living-Person Defamation / Cultural Sensitivity Clear?** **YES.**
- **Tone Calm, Forensic & Non-Polemical?** **YES.**
- **AI-Research & Non-Author-Verified Disclaimer Present?** **YES** (update status/disclaimer wording during Stage 6 promotion).

---

## 8. Required Revisions / Failure Defects

None. All Round 1 required revisions are closed and no new defect was introduced in `v0.1.1`. Eligible for Stage 6 promotion (`ai-independently-verified`).
