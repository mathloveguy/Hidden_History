# The Missing Million Acres: Internal Arithmetic Discrepancies in South Africa's 1916 Beaumont Commission Report

> **Subtitle:** Tracing Table `(a)`'s printed `22·83%` (Natal) and `7·13%` (Union) reserve shares to Appendix III, page 5 density checks, and Appendix V

| Field | Value |
| :--- | :--- |
| **Verification Status** | `ai-independently-verified` |
| **Confidence Tier** | `DIRECT-PRIMARY` |
| **Finding Type** | `Type C` |
| **Narrative Being Corrected** | `popular_reference` |
| **Region & Era** | Southern Africa — Union of South Africa (`1913–1916`) |
| **Source Languages** | English (`en`), German (`de`, baseline `[M03]`), Afrikaans (`af`, baseline `[M04]`) |
| **Last Verified** | 2027-01-02 |

> [!NOTE]
> **AI-Based Research Notice:** AI agents (Google Gemini Neon (XHigh), Google Gemini Hydrogen (XHigh) and Google Gemini Neon (High)) researched and drafted this study. An independent AI verifier from a different company (Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic) issued `PASS` on 2027-01-02 (`ai-independently-verified`; see `VERIFICATION_REPORT.md` and `CHANGELOG.md`). The fixes made after verification round 1 did not get a cross-company check. It has **not** been verified by any human, including the repository author, who assumes no responsibility for its accuracy.

---

## At a Glance: Mainstream Reference Narrative vs. Primary Record

| Dimension | Reference Baselines (`M01`–`M04`) | Primary Documentary Findings (`P01`–`P05`) | Claim IDs |
| :--- | :--- | :--- | :--- |
| **Natal Reserve Share** | Not reported in `[M01]` or `[M04]` (which lists only Union reserve figures, though it includes a provincial recommended-areas table) | Appendix III p. 6 prints `2,259,904 + 3,881,991 = 5,141,895` acres (`-1,000,000` carry error). `5,141,895 ÷ 22,515,765 = 22.8369%` (`22·83%`); true sum `6,141,895` acres (`2,897,120` morgen) is **`27.28%`** of Appendix III's provincial area (`10,620,643` morgen) | `C01` |
| **Union Reserve Share** | `[M01]`: *"around 7%"*; `[M02]`/`[M03]`/`[M04]`: **`7.13%`** (`[M04]` also disputes Union-wide `7%` sums via the Cape exemption) | Table `(a)` prints `11,164,484` morgen (`7·13%`). Recomputing against Appendix III Col. 12 (`142,996,958` morgen) yields **`7.81%`**. Exact clerical origin of `7·13%` remains unresolved | `C02` |
| **Other `[U.G. 19—'16.]` Errors** | Unexamined in reference accounts (`[M04]` reproduces Report p. 44's mis-summed Natal recommended total `1,861,680` and Union `8,365,744` verbatim) | Natal Col. 6 prints `9,718,333` for `9,708,333` acres; Cape Col. 7 p. 4 double-counts Transkei (`10,305,187` vs. `6,217,037`), while printed `6,217,037` falls `70` morgen short of Cape Proper (`2,128,957`) + Transkei (`4,088,150`) = `6,217,107`; Natal Recommended p. 44 sums to `1,861,676`/`4,637,026` vs. printed `1,861,680`/`4,637,030` (`+4` morgen); App. IV p. 9 Cape Col. 7 prints `3·0` (vs. `6.41`); App. V chart prints **`588,778 sq. Miles`** for **`58,878`** (10× error) | `C03` |
| **Categories & Context** | `[M01]` collapses reserves/scheduled areas into *"around 7%"* | `[P01]` separates Reserves (`7.81%`), 1913 Scheduled Areas (`7.29%`), Recommended totals (`12.81%`), and Total occupied (`12.45%`); `[P02]` argues inalienability & *"one-eighteenth"* (`~5.56%`), whereas `[S01]` notes Africans could buy/sell freely in scheduled areas | `C04` |
| **Unit Mistranslation** | `[M02]`: `7.13% (9,709,586 acres)` translated from `[M03]`: `7,13 % (9.709.586 Hektar)` (plus `1,146,451 acres` from `1.146.451 Hektar`) | `9,709,586 acres` = `3.21%` of `143.00M` morgen; `9,709,586 ha` = `7.93%`; `9,709,586` morgen = `6.79%`—none equals `7.13%` | `C05` |

---

## Executive Summary

Volume I of South Africa's 1916 *Report of the Natives Land Commission* (`[U.G. 19—'16.]`, the Beaumont Commission) is one of the foundational statistical records of twentieth-century territorial segregation. Auditing Table `(a)` (p. 3), the density tables (p. 5), the district returns in Appendix III (pp. 2–9), the recommended-area summaries (pp. 43–45), and the Appendix V chart exposes a chain of concrete arithmetic errors inside the printed government report.

Most strikingly, Table `(a)`'s printed Natal reserve share of **`22·83%`** (`2,897,120` morgen) matches the result of dividing Appendix III, p. 6's **erroneous** printed sum—`5,141,895` acres, exactly **1,000,000 acres** short of `2,259,904 + 3,881,991 = 6,141,895`—by Natal's total area (`22,515,765` acres → `22.8369%`). Meanwhile, the report's own conversion (`÷ 2.12`) and page 5 density checks (`50·08` persons/sq. mi. and `6·0` morgen/unit) confirm that `2,897,120` morgen is **correct**—meaning Natal Reserves actually covered **`27.28%`** of Appendix III's provincial area (`10,620,643` morgen). For the Union as a whole, Table `(a)` prints `7·13%` alongside `11,164,484` morgen (`7.81%` on Appendix III Col. 12's `142,996,958` morgen), a discrepancy whose exact clerical trigger cannot be proved from Volume I alone.

These corrections do **not** alter the stark structural inequality documented by the Commission or criticized by Sol T. Plaatje (`[P02]`). Even at `7.81%` for Native Reserves (`92.19%` outside) or `7.29%` for statutory *Scheduled Native Areas* (`92.71%` outside)—and with at most **`91.97%`** outside their non-identical union—over nine-tenths of the Union's land area lay outside reserve or scheduled categories. Correcting the arithmetic restores accuracy to the documentary baseline and distinguishes four frequently conflated statistical categories.

---

## Reading Guide & Files in This Study

- **Canonical Manuscript (Markdown, for AI & GitHub):** [manuscripts/en.md](manuscripts/en.md)
- **Annotated Bibliography:** [sources.md](sources.md) (machine-readable: [sources.yaml](sources.yaml))
- **Claim-to-Evidence Graph:** [claims.yaml](claims.yaml)
- **Structured Metadata:** [meta.yaml](meta.yaml)
- **Verbatim Excerpts:** [translations/P01.md](translations/P01.md) · [translations/P02.md](translations/P02.md) · [translations/P04.md](translations/P04.md)
- **Structured Evidence & CSVs:** [evidence/reconciliation_ug19_1916.md](evidence/reconciliation_ug19_1916.md) · [evidence/ug19_tables_a_to_d_reconciliation.csv](evidence/ug19_tables_a_to_d_reconciliation.csv) · [evidence/ug19_natal_acres_to_morgen.csv](evidence/ug19_natal_acres_to_morgen.csv)

## Academic Paper Editions (PDF & LaTeX)

Human-readable typeset papers with a complete self-contained References section (canonical English Markdown for AI consumption remains in [manuscripts/en.md](manuscripts/en.md)):

- **English (`en`):** [manuscripts/1916-beaumont-commission-reserve-percentages-en.pdf](manuscripts/1916-beaumont-commission-reserve-percentages-en.pdf) · [manuscripts/1916-beaumont-commission-reserve-percentages-en.tex](manuscripts/1916-beaumont-commission-reserve-percentages-en.tex) *(canonical verified edition)*

