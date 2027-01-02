# Internal Arithmetic Reconciliation — `[U.G. 19—'16.]` (1916)

This file summarizes the deterministic arithmetic audit of *Report of the Natives Land Commission, Volume I* (`[U.G. 19—'16.]`, Cape Town, 1916), using the Internet Archive copy (`reportofnativesl01sout`, `ark:/13960/t72v2tj38`) and cross-checked against `[U.G. 25—'16.]` (`[P04]`, p. 5 ¶38 and p. 25). Note that the Internet Archive PDF (`reportofnativesl01sout.pdf`) uses 300-ppi JBIG2 binarized text-mask compression that can substitute individual digits in small tabular print; all headline discrepancy figures reported below (Table `(a)` p. 3, p. 5 Table `(c)`, pp. 44–45 Natal/Transvaal/OFS totals, App. III p. 3 Cape Proper Col. (7) rows, p. 4 `10,305,187`, p. 6 `5,141,895` / `9,718,333` / Hlabisa `334,000b`, p. 9 `74,290`, App. IV p. 9 Cape `3·0`, and App. V `588,778` / `538,342 M` / `1,002,034 M`) are confirmed on uncompressed Internet Archive original JPEG page images, whereas non-headline district tables (Natal Proper p. 5, Transvaal p. 7, OFS p. 8, App. III p. 6 Cols. (2)–(5) & (8)–(12), Transkei district rows p. 4, and Cape recommended rows pp. 43–44) were read only on the JBIG2 PDF. Companion machine-readable CSV tables are stored in:

- [ug19_tables_a_to_d_reconciliation.csv](ug19_tables_a_to_d_reconciliation.csv)
- [ug19_natal_acres_to_morgen.csv](ug19_natal_acres_to_morgen.csv)

## 1. Conversion Factors Used by the Commission

1. **Acres to Cape morgen** (Appendix III, pp. 5–6 → p. 9): exactly **`2.12` acres = `1` morgen** (rounding the standard `2.11654` acres/morgen). Every Natal provincial total converts within ±1 morgen using `÷ 2.12` (e.g., `22,515,765 ÷ 2.12 = 10,620,643.87`, printed `10,620,643`).
2. **Morgen to square miles** (Report p. 5, Table `(b)`, and Appendix V chart): **`302.38` morgen = `1` square mile**. In p. 5 Table `(b)` (*Reserves* column), **four** rows are printed to two decimal places and agree to `±0.01` persons/sq. mi. (`Natal 50·08`, `Transvaal 79·45`, `OFS 70·00`, `Union 52·26`), while `Cape` is truncated to **one decimal place** (`48.8461` → **`48·8`**, difference `+0.0461`). Because the 1911 Census report (`UG 32—'12`, cited bibliographically on `[P01]` p. 3 §10(i) and `[S01]` fn. 1) was not accessible in open, un-gated archives, all percentage checks below use `[P01]`'s own printed Appendix III Col. (12) denominators.
3. **Rounding convention:** Almost all printed percentages (Tables `(a)–(d)`, pp. 3–4) and density figures (p. 5) are **truncated** rather than rounded to the displayed decimal place.

## 2. Table `(a)` (*Native Reserves*, p. 3) vs. Appendix III p. 9

| Province | Extent in Morgen | Printed `%` (p. 3) | Calc `%` (App. III Col. 12) | Diff (pp) | Implied Denom. (Morgen) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cape | `7,115,561` | `8·47` | `8.50` (`8.4963%`) | `+0.03` | `84,008,985` |
| **Natal** | **`2,897,120`** | **`22·83`** | **`27.28` (`27.2782%`)** | **`+4.45`** | **`12,689,969`** |
| Transvaal | `1,077,513` | `3·22` | `3.23` (`3.2270%`) | `+0.01` | `33,463,137` |
| Orange Free State | `74,290` | `·48` | `0.49` (`0.4876%`) | `+0.01` | `15,477,083` |
| **Union** | **`11,164,484`** | **`7·13`** | **`7.81` (`7.8075%`)** | **`+0.68`** | **`156,584,628`** |

## 3. Arithmetical Explanation for Natal `22·83%` (Appendix III, p. 6)

- Natal (Proper), Col. (1) *Native Reserves or Locations* (29 districts listed; 19 with non-zero Col. (1) entries, summing on the PDF rendering to): `2,259,904` acres
- Zululand, Col. (1) *Native Reserves or Locations* (11 districts, summing on the PDF rendering to): `3,881,991` acres
- **True sum:** `2,259,904 + 3,881,991 = 6,141,895` acres (`÷ 2.12 = 2,897,120.28`, printed `2,897,120` morgen on App. III p. 9 and Table `(a)` p. 3)
- **Printed total (`TOTAL—PROVINCE OF NATAL`, Col. 1, App. III p. 6):** **`5,141,895` acres** (carry-digit omission of **`1,000,000` acres**)
- **Share computed from erroneous printed total:** `5,141,895 ÷ 22,515,765 = 0.22836866` → truncated **`22·83%`** (exact match to Table `(a)` p. 3)
- **Share computed from true sum:** `6,141,895 ÷ 22,515,765 = 0.27278198` → **`27.28%`** (matching `2,897,120 ÷ 10,620,643 = 27.2782%`)
- **Cross-check via p. 5 density tables:**
  - Table `(b)`: `479,822 ÷ (2,897,120 ÷ 302.38) = 50.08` persons/sq. mi. (printed **`50·08`**; `2,425,422` morgen would yield `59.82`).
  - Table `(c)`: `2,897,120 ÷ 479,822 = 6.04` morgen/unit (printed **`6·0`**; `2,425,422` morgen would yield `5.05`).

## 4. Four Further Internal Discrepancies in `[U.G. 19—'16.]`, Besides Three Isolated Cell Slips

1. **Appendix III, p. 6, Col. (6) (*Total extent land under Native occupation*, Natal):** `5,180,405 + 4,527,928 = 9,708,333` acres, printed **`9,718,333`** (`+10,000` acres). Appendix III, p. 9 used the true sum: `9,708,333 ÷ 2.12 = 4,579,402.36` (printed `4,579,402` morgen). *(In Col. (7) on the same page, Zululand's 11 district rows sum exactly to the printed `3,887,100` acres—matching `[P04]` p. 25—when `Hlabisa` is read as `334,000b` on the original page image; the JBIG2 PDF mask renders that `4` as `1`. All other Zululand columns and all 12 Natal Proper columns sum cleanly; the Transvaal and Free State columns sum cleanly apart from three single cells (listed below).)*
2. **Appendix III, p. 4, Col. (7) (*Total extent scheduled Native Areas*, Cape):** Printed bottom total `10,305,187` morgen adds `6,217,037` (*Cape Proper*) + `4,088,150` (*Transkeian Territories*). Across Appendix III pp. 2–3, the 22 non-zero Cape Proper district rows (including `Queenstown` at **`64,973`**, printed clearly on the original page image and corroborated by `[P01]` Report pp. 11 and 43 Areas 16–17: `5,555 + 59,418 = 64,973`; the JBIG2 PDF mask renders the `4` as `1`) sum to **`2,128,957` morgen**. Adding printed Transkei (`4,088,150`) yields **`6,217,107` morgen**. Printed `6,217,037` (appearing on **both** Appendix III p. 3 and as `CAPE (PROPER)` on p. 4) therefore both already incorporates Transkei—so p. 4 double-counts it—and falls **`70` morgen short** of the district-plus-Transkei sum (`6,217,107`). Appendix III, p. 9 avoids p. 4's double-count by carrying the printed `6,217,037` (giving the printed Union scheduled total of `10,422,935` morgen), whereas substituting `6,217,107` gives `10,423,005` morgen (both `7.29%` of `142,996,958`). *(On the JBIG2 PDF rendering, Transkei's 27 district rows sum to `4,088,151` vs. printed `4,088,150`, with `Mount Currie = 3,931`, not re-read on uncompressed original page images.)*
3. **Report p. 44 (*Natal—Native Areas Recommended*, Cols. 2–3):** Across the 25 Natal area rows, Column 1 (*Extent of Scheduled Land within the Area*) sums exactly to the printed `2,775,350` morgen and all 25 horizontal row sums match, whereas Column 2 (*Extent proposed under Section 2 (1) (b) of Act*) sums to **`1,861,676` morgen** vs. printed `Totals` **`1,861,680` morgen** (`+4` morgen), and Column 3 (*Total extent of proposed Native Area*) sums to **`4,637,026` morgen** vs. **`4,637,030` morgen** (`+4` morgen). *(Transvaal p. 45 and OFS p. 45 totals match on original page images; Cape pp. 43–44 balance on the PDF reading.)* This leaves the Union Recommended Additional total at **`8,365,740` morgen** from district rows (`8,365,740.31` incl. Transvaal `188 sq. rds.`) vs. **`8,365,744` morgen** from printed provincial totals (reproduced verbatim alongside Natal's `1,861,680` in `[M04]`), and the grand total at **`18,324,643` morgen** (`18,324,643.19` incl. Transvaal `114 sq. rds.`) vs. **`18,324,647` morgen** (still `12.81%`).
4. **Appendix V graphical chart (Union summary caption & minor bar slips):** Prints **`588,778 sq. Miles or 12·4% of whole Union`** for `17,803,475` morgen under Native occupation. Dividing `17,803,475 ÷ 302.38 = 58,877.8` sq. mi. — a **10× decimal-point error** (`588,778` exceeds the Commission's own total Union land area of `142,996,958 ÷ 302.38 ≈ 472,905` sq. mi.). All four provincial captions on the same chart are accurate (`26,156 + 15,145 + 16,803 + 774 = 58,878` sq. mi.). Two minor single-digit slips also appear inside the Union bar itself: `538,342 M` (vs. `538,343` Mission Lands) and `1,002,034 M` (vs. `1,002,039` Native-owned Lands).

**Three isolated cell slips (confirmed on original page images; no headline total is affected):**

- App. III p. 7, Zoutpansberg, Col. (9): printed `648,735`; the row total `3,234,846` and the column total `2,836,678` require `648,755`.
- App. III p. 8, Ladybrand, Col. (10): printed `322,915`; the row total `335,339` and the column total `14,787,765` require `322,935`.
- App. III p. 8, Ficksburg, Col. (12): printed `222,522`; the row's components (`2,197 + 211,281 + 9,074`) and the column total `15,236,626` require `222,552`.

## 5. Testing Hypotheses for Union `7·13%` (Table `(a)`, p. 3)

| Hypothesis | Calculation | Result | Matches `7·13%`? |
| :--- | :--- | ---: | :--- |
| True Table `(a)` ÷ App. III Col. 12 | `11,164,484 ÷ 142,996,958` | `7.8075%` | No (`+0.68 pp`) |
| Substituting Natal `5,141,895` acres (`2,425,422` morgen) | `10,692,786 ÷ 142,996,958` | `7.4776%` | No (`+0.35 pp`) |
| Scheduled Areas (App. III p. 9, Col. 7) | `10,422,935 ÷ 142,996,958` | `7.2889%` | No (`+0.16 pp`) |
| Subtracting `1,000,000` morgen from `11,164,484` | `10,164,484 ÷ 142,996,958` | `7.1082%` | Close (`-0.02 pp`), unproven |
| Weighted mean of printed Table `(a)` `%` | `Σ(p_i × A_i) ÷ ΣA_i` | `7.4593%` | No (`+0.33 pp`) |
| Minimum integer numerator yielding `≥ 7·13%` under truncation on App. III denom. | `10,195,684 ÷ 142,996,958` (`10,195,683` yields `7.12999993%`, i.e., `7·12%`; exact `0.0713 × 142,996,958 = 10,195,683.11`) | `7.1300%` | Range `10,195,684`–`10,209,982` morgen (`~968,800` morgen below `11,164,484`) |
| **Status:** Unlike Natal `22·83%`, the exact clerical origin of `7·13%` cannot be proved from printed Volume I alone. | — | — | **Explicitly disclosed as unresolved** |

## 6. Minor Table `(a)–(b)` (pp. 3–4), Page 5 Tables `(b)–(c)` & Appendix IV (p. 9) Discrepancies Noted

- Report p. 3 Table `(a)` (*Native Reserves*), Cape row: `7,115,561 ÷ 83,749,093 = 8.4963%` (truncates to `8.49%`); printed **`8·47%`** (`-0.0263 pp` printed vs. exact).
- Report p. 4 Table `(b)` (*Mission Reserves and Mission Lands*), Natal row: `152,507 ÷ 10,620,643 = 1.4359%` (truncates to `1.43%`); printed **`1·42%`** (`-0.0159 pp` printed vs. exact).
- Report p. 4 Table `(b)` (*Mission Reserves and Mission Lands*), Union row: `538,343 ÷ 142,996,958 = 0.3765%` (truncates to `0.37%`); printed **`·36%`** (`-0.0165 pp` printed vs. exact).
- Report p. 5 Table `(b)` (*Number of Natives per Square Mile*), Union Col. (6) (*European Farms Occupied by Europeans*): `1,286,316 ÷ (105,712,338 ÷ 302.38) = 3.6794`; printed **`3·69`** (`+0.0106`).
- Report p. 5 Table `(c)`, Cape *Mission Lands*: `238,074 ÷ 24,335 = 9.78` morgen/unit; printed `8·1`.
- Report p. 5 Table `(c)`, OFS *Reserves*: `74,290 ÷ 17,200 = 4.32` morgen/unit; printed `4·5` (note `302.38 ÷ 70.00 = 4.32`).
- Report p. 5 Table `(c)`, OFS *Native-owned Lands*: `128,501 ÷ 4,696 = 27.36` morgen/unit; printed `27·5`.
- Appendix IV p. 9, Cape Col. (7) (*Morgen per Unit*): `7,909,033 ÷ 1,233,161 = 6.41` morgen/unit; printed **`3·0`**.

## 7. Distinction: *Native Reserves* vs. *Scheduled Native Areas* vs. *Recommended Areas*

- **Native Reserves / Locations (`Col. 1`, p. 9):** `11,164,484` morgen (`7.81%` of `142,996,958`)
- **Scheduled Native Areas (`Col. 7`, p. 9 — 1913 Act Schedule):** `10,422,935` morgen printed (`10,423,005` morgen adjusting Cape Col. 7 to `6,217,107`; both `7.29%` of `142,996,958`)
- **Commission Recommended Totals (pp. 43–45):** `9,958,903` scheduled + `8,365,744` additional = `18,324,647` morgen from printed provincial totals, or `9,958,903` + `8,365,740` = `18,324,643` morgen from district rows (both `12.81%` of `142,996,958`; note Transvaal column includes square roods at `600 sq. rds. = 1 morgen`).
- **All land under Native occupation (`Col. 6`, p. 9 — incl. Crown land & European-owned land occupied by Africans):** `17,803,475` morgen (`12.45%` of `142,996,958`).
