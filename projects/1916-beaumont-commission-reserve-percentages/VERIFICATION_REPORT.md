# Independent Adversarial Verification Report — `1916-beaumont-commission-reserve-percentages`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, and live external sources.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 1
- **Audit Date:** 2027-01-02
- **Draft Version Audited:** `0.1.0`
- **Review Inputs:** 13 files in `drafts/`, 102 files in `raw/`. Manifest SHA-256 at intake `17392a7b0af8d4a269719ccd8071e32247a6d84a614c4c215fab5263c0293e52`; identical at close (no changes or additions). All 24 entries in the `raw/` checksum lists also match.
- **Drafting Model(s):** `Google Gemini Neon (XHigh)`, `Google Gemini Hydrogen (XHigh)`, `Google Gemini Neon (High)` (Google)
- **Verifier Model:** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`
- **Minor-Revision Editor:** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic` (coordinating session; same company as the verifier, under the maintainer exception in WORKFLOW.md Stage 5)
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

*Sections 1–7 record the round 1 audit of the intake draft. The required revisions were then applied and re-checked (Section 8); the final verdict is `PASS`.*

The central finding holds. On the original page image of Appendix III, p. 6, Natal (Proper) 2,259,904 plus Zululand 3,881,991 is printed as 5,141,895 acres, exactly 1,000,000 short; all Natal Proper and Zululand district columns support the parts, and 5,141,895 / 2.12 against the Natal total gives the printed 22·83 per cent. The Union 7·13 per cent anomaly is also real, and the draft correctly leaves its cause unresolved. Quotations compared character for character matched. The defects found are bounded: the draft states that all Transvaal and Free State columns sum cleanly, but three printed cells do not; two supporting statements are worded more strongly than the evidence allows; and paragraph numbers in the Minute of Dissent are not disclosed as the study's own count.

Method: figures were checked against Internet Archive page images (IA `reportofnativesl01sout`, downloaded for inspection only) because the PDF's text mask can substitute digits. Pages inspected on those images: Report pp. 3, 13, 41, 43–45; Appendix III pp. 2–9; Appendix IV p. 9; Appendix V.

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

All opened 2027-01-02.

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | IA item metadata (ark matches), page images, `raw/` PDF. Contents page prints U.G. 19—'16. Public-domain 1916 print. |
| `P02` | YES | YES | YES | YES | IA item and `raw/` text and page scans of Plaatje; pp. 19–20, 46–47. Public domain. |
| `P03` | YES | YES | YES | YES | politicsweb transcription of the 1913 Act (live; Wayback snapshot available): s.1(1)–(2), s.7(1), s.8(2). Statute text only is quoted. |
| `P04` | YES | YES | YES | YES | UNISA Digital Collections item SBC/40 (live; snapshot available): title page, pp. 5, 20, 22, 25. |
| `P05` | YES | YES | YES | YES | UNISA item SBC/24 (live; snapshot available): title page and contents leaf print U.G. 22—'16. |
| `S01` | YES | YES | YES | YES | Crossref record; IA copy and `raw/` text, pp. 41–43. Copyrighted article, quoted briefly only. |
| `S02` | YES | YES | YES | YES | SciELO full text (live); DOI handle resolves to the AJOL record. |
| `M01` | YES | YES | YES | YES | Wikipedia API for the cited oldid (date and size match); `raw/` baseline. |
| `M02` | YES | YES | YES | YES | As above; quoted wikitext string confirmed. Creation revision checked in page history. |
| `M03` | YES | YES | YES | YES | German Wikipedia oldid and the cited history revisions. The Kurz 1981 footnote is uninspected, as the draft says. |
| `M04` | YES | YES | YES | YES | Afrikaans Wikipedia oldid; `raw/` baseline. |

---

## 3. Quotation Audit (100% Coverage Required)

| Quote Location | Source ID & Locator | Compared Against | Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §§1–2 encyclopedia quotations | `M01`–`M04` | live oldids and `raw/` baselines | YES | Includes the Afrikaans sentences and the `{{Convert}}` wikitext. |
| Table (a) and Appendix III strings | `P01` p. 3; App. III pp. 4, 6, 9 | page images | YES | |
| §10(i)–(ii) wording and "Census Returns of 1911" | `P01` p. 3 | page image / `raw/` scan | YES | |
| Minute of Dissent quotations | `P01` p. 41 | page image | YES | Paragraphs are unnumbered in print (revision 2). |
| Appendix V bar caption | `P01` App. V | page image | YES | |
| Plaatje quotations | `P02` pp. 19–20 | page scans | YES | |
| Act s.1(1) | `P02` pp. 46–47; `P03` | page scans / live text | YES | |
| U.G. 25—'16 pars. 167, 173 and area totals | `P04` pp. 20, 25 | live scan | YES | |
| Feinberg and Horn quotations | `S01` p. 42 | IA copy / `raw/` | YES | |
| Kloppers and Pienaar 8 per cent passages | `S02` | live text | YES | |
| `drafts/translations/` P01, P02, P04 | as above | as above | YES | No distortion found. |

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A | YES | `ai-independently-verified` | Natal Proper columns 1–7 and all Zululand columns re-added from page images; carry error confirmed. |
| `C02` | YES | N/A | YES | `ai-independently-verified` | 11,164,484 / 142,996,958 = 7.81%; printed 7·13. Cause remains unproven, as stated. |
| `C03` | YES | N/A | YES | `ai-independently-verified` | The four listed errors are confirmed. The list is incomplete for App. III pp. 7–8. |
| `C04` | YES | YES | YES | `ai-independently-verified` | Column distinctions and totals confirmed. One explanatory note overstates par. 167. |
| `C05` | YES | YES | YES | `ai-independently-verified` | Revision history supports the described chain; the machine-translation reading is worded as "likely". |

---

## 5. Adversarial Counter-Evidence Search

- Web searches for a published 7.8 per cent reserve figure, a noted 5,141,895 error, or an alternative explanation of 7·13 found nothing that contradicts the study. This does not show that no one has noticed it.
- The Report's p. 5 density tables and Appendix III, p. 9 both support 11,164,484 as the intended Union reserve area, which rules out a misprinted numerator.
- The drafters could not check Cape column 1 district by district. Re-added here from page images, the Cape Proper rows plus Transkei give 7,115,561 exactly. Natal Proper (p. 5), the Transkei rows (including the 1-morgen difference in column 7) and the Cape recommended rows also hold on the original images, not only on the PDF rendering.
- `P04` p. 25 also prints the Zululand reserve total as 3,881,991 acres, independent corroboration of one addend that the draft does not use.
- The limits section treats the Cape-exemption and rounding objections fairly. The Plaatje estimate and the statutory 7.29 per cent figure are not presented as refuted.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type Accurate?** YES — Type C, a forensic comparison within and across printed records.
- **Confidence Tier Conservative & Accurate?** YES — `DIRECT-PRIMARY` for arithmetic shown on the printed page.
- **Affected Side's Own Sources Used?** YES — Plaatje. The figures themselves come from the government report.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES
- **Project Status and Tier Equal the Weakest Core Claim?** YES
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES, after the revisions in Section 7 (re-checked in Section 8).
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — historical terminology appears as source quotation or official titles.
- **Tone Calm, Forensic & Non-Polemical?** YES
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES

---

## 7. Required Revisions (bounded)

Carry each change into every file that repeats the affected statement, including `sources.md` and any translation.

1. **Three further cell slips; remove the "sum cleanly" statement.** Confirmed on the original page images:
   - App. III p. 7, Zoutpansberg, Col. (9) prints `648,735`; the row total `3,234,846` and column total `2,836,678` require `648,755`.
   - App. III p. 8, Ladybrand, Col. (10) prints `322,915`; the row total `335,339` and column total `14,787,765` require `322,935`.
   - App. III p. 8, Ficksburg, Col. (12) prints `222,522`; the row's components (`2,197 + 211,281 + 9,074`) and the column total `15,236,626` require `222,552`.

   (a) In `evidence/reconciliation_ug19_1916.md` §4 item 1, replace the sentence beginning "All other Zululand columns" with: "All other Zululand columns and all 12 Natal Proper columns sum cleanly; the Transvaal and Free State columns sum cleanly apart from three single cells (listed below)." Add the three cells to that section.
   (b) Add the three cells to `en.md` §4.3, noting that no headline total is affected.
   (c) Where `en.md` §4.3, `claims.yaml` `C03`, `meta.yaml` and the evidence §4 heading say "four further/additional" errors, reword so the count does not exclude these cells (for example "four further errors, besides three isolated cell slips").

2. **Dissent paragraph numbers.** State once in `en.md` (and in `claims.yaml` `C01` locator) that "paragraph 2/4/8", "par. 3" and "pars. 2–7" are the study's own count; the printed paragraphs on p. 41 are unnumbered.

3. **Par. 167 wording.** In the `C04` note in `claims.yaml`, the `P04` notes in `sources.yaml` / `sources.md`, and the matching `en.md` passages, do not say that "Crown-land and Glen Grey rules" restrict European acquisition. Par. 167 ties the bar on Europeans to the Reserves being Crown land; Glen Grey tenure is mentioned in connection with the franchise.

4. **Unsupported timing remark.** In `en.md` §4, delete "before the Commission's tables circulated in Britain"; no cited source establishes it. "Writing in 1916" may stay.

5. **CSV coverage.** In `en.md` §3, replace "Full CSV reconciliations accompany this manuscript" with wording limited to what ships: CSV tables for Tables (a)–(d) and the Natal figures.

Optional, not required: cite `P04` p. 25 for the 3,881,991 Zululand total; update the "read only on the JBIG2 PDF" caveats using Section 5.

---

## 8. Re-check of Applied Revisions (2027-01-02)

The exact diff between the audited and revised `drafts/` was compared. The audited copy is identical to the round 1 intake. Seven files changed: `README.md`, `claims.yaml`, `meta.yaml`, `sources.yaml`, `manuscripts/en.md`, `evidence/reconciliation_ug19_1916.md` and `translations/P01.md`; none added or removed. The three YAML files parse. Manifest SHA-256 of the revised `drafts/` with the unchanged `raw/`: `23b4f6bdfa5941fea8932e06145a01c0aff408f256aa4ac4e04e4c41bdd54bb0`.

| Revision | Result |
| :--- | :--- |
| 1. Three cell slips; "sum cleanly" statement; error count | Applied. Figures match the page images. |
| 2. Dissent paragraph numbering disclosed | Applied. |
| 3. Par. 167 wording | Applied. Re-read against the scan of `P04` p. 20. |
| 4. Timing remark deleted | Applied. |
| 5. CSV coverage wording | Applied. |

The only other changes are the exception disclosure: one sentence in the `README.md` AI notice, the same notice added to `manuscripts/en.md`, and `minor_revision_models` in `meta.yaml`. `drafting_models` is unchanged. These fixes did not get a cross-company check.

Two wording points need no change: in `en.md` §4.3, the Ficksburg cell is itself the row total, so it is the row components and column total that require `222,552`; and the par. 167 paraphrases omit the source's "per se" for communal occupation. Neither affects a figure or claim.

At promotion, status fields only: update the "currently `author-claimed`" notice to verified wording while keeping the exception sentence, and record the same exception in `CHANGELOG.md`.
