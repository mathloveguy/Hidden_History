# Independent Adversarial Verification Report — `1871-chicago-relief-report-arithmetic`

> **Verifier Isolation Confirmation:** Conducted in a fresh session using only `drafts/`, `raw/`, and live external sources. No drafting rationale and no earlier verification or review report was opened. No connectors or cloud storage were used.

> **Published with the project:** The final report is copied to `projects/<slug>/`.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `0.2.2` (`meta.yaml`); revisions `0.2.3` and `0.2.4` re-checked in sections 8 and 9
- **Review Inputs:** 154 manifest entries, all `OK` with `shasum -a 256 -c` at intake and again before writing. `INPUT_MANIFEST.sha256` has SHA-256 `4d03b9a5c4e5ba63e5fdba823f37413de1267b3717aec222d5b6c1832f08a8b0`. No input was changed and no raw file was added. Temporary files are in `./tmp/`.
- **Drafting Model(s):** Gemini Helium (XHigh), Google; OpenAI Codex (GPT-6), revision; OpenAI gpt-6.1-terra, research assistance; for revisions 0.2.3 and 0.2.4, OpenAI gpt-6.3-astra via Codex CLI (as stated by the coordinator; see section 9)
- **Verifier Model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`), Anthropic. This company differs from Google and OpenAI, so cross-company independence holds for every listed model.
- **Verdict:** stated once, at the end of this report.

---

## 1. Executive Audit Summary

*Sections 1 to 7 record the first pass on version 0.2.2. Sections 8 to 10 record the re-checks; the outcome is in section 10.*

The arithmetic holds. All 58 calculations reproduce from the 501-row line-item file, and the seven non-zero table differences in P01 are present on the page images. All quotations match. The central transport finding is correct: P01 p. 182 gives 7,289 for the whole period and 6,017 for October, and Skarbek p. 168 attributes "more than 7,000" to 13–31 October. I found no fabricated source, figure or quotation. Two wording problems need correction: the README states the May 1874 balance more firmly than P01 does and leaves out S02's contrary account, and the draft describes a near-verbatim passage in P01 and P03 as different prose. Several smaller omissions on cited pages are listed in §7.

### Pages inspected visually

- P01: title; printed pp. 9–13, 129, 133, 134 (also a 300 dpi crop), 146–150, 180–182, 199–202, 282–283, 292–293, 439–440.
- P02: title; pp. 298, 299, 301. P06: copyright page; pp. 298, 299, 301.
- P03: title; pp. 50 (live image), 51, 318, 319 (also live), 440, 444, 445.
- P05: title; p. 612. P07: title; pp. 18–21. P08: title; p. iv; pp. 187–190. P09: title; pp. 60, 63, 64.

Text only: P10, S02, S06, S07, M01, M02, the 1873 unemployed-movement pamphlet in `raw/`, and OCR excerpts of P03.

### Live comparison of `raw/`

- Page images byte-identical to Internet Archive: P01 n28, n30, n169, n466; P02 n320; P03 n64; P05 n621; P06 n324.
- P03 n336 and n459 differ in bytes because the local copies are smaller derivatives. Both were viewed live and have the same content (including $171,000 for bridges on p. 444).
- PDF byte length equal to the live `Content-Length`: P01, P07, P08, P09 (not a hash comparison).
- M01 and M02 raw wikitext and the S07 PDF are byte-identical to the live copies.
- The other cited page images were checked in `raw/` or rendered from the `raw/` PDFs only.

---

## 2. Source-by-Source Verification Matrix (14 of 14 entries)

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe? | What was opened (2026-12-27) and notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| P01 | YES | YES | YES | YES | IA metadata (ark t21c25192, 1874, Riverside Press), title page, all listed pages. Leaf offsets correct. |
| P02 | YES | YES | YES | YES | IA metadata (ark t1td9qz47, 1872), title, pp. 298–299, 301. Weak final digits confirmed. |
| P03 | YES | YES | YES, with defect D2 | YES | IA metadata (ark t3zs3xb7d, 1871), title, listed pages and p. 50. |
| P05 | YES | YES | YES | YES | IA metadata (ark s2mjrsjwkg9), title (Samuel L. Hall, 1878), p. 612. |
| P06 | YES | YES | YES | YES | IA metadata (ark t9378jc1p; IA dates it 1872, the page shows 1871 copyright, as disclosed). |
| P07 | YES | YES | YES | YES | IA metadata (ark t2m61f08m), title, pp. 18–21: 132 machines, $20 instalment, 6,035 passes, 297 recommendations, 82 half fares. |
| P08 | YES | YES | YES | YES | IA metadata (ark t9g523p5q; creator Fowler), Commons file length equals raw, title, p. iv, pp. 187–190. |
| P09 | YES | YES | YES | YES | IA metadata (ark t2988476m, 1872), title, pp. 60, 63–64, signature "Elias Colbert". |
| P10 | YES | YES | YES, with defect D7 | YES (paraphrase only) | Live page and 2026-10-10 Wayback snapshot; 1942 date, age, memory caveat, Iowa tickets, Singer sentence. |
| S02 | SNAPSHOT only | Canonical URL dead (D11) | YES, partly reported (D1) | YES | Canonical `www` URL returns 404; non-`www` HTTP also 404, HTTPS timed out. 2019 snapshot read in full. |
| S06 | SNAPSHOT only | Journal title missing (D11) | YES | YES | Canonical host did not resolve. 2018 snapshot: 18,000 buildings, 100,000 homeless, on p. 34. |
| S07 | YES | YES | YES | YES (citation) | Live PDF identical to raw; Crossref confirms title, author, Public Choice 160:155–180, 2014. pp. 168–169 and n. 16 read. |
| M01 | YES | YES (revision 2026-12-14) | YES | YES | Live revision and API timestamp: 17,501; 17,000; 17,500; 17,450 (reference title); >100,000; 90,000; $222 million. |
| M02 | YES | YES (revision 2025-02-26) | YES | YES | Live revision: 5,000 machines; $600,000 citing Sawislak. |

---

## 3. Quotation Audit (100% coverage)

All sources are in English, so there is no translation to audit. The normalization note in `translations/` is accurate.

| Quote Location | Source & Locator | Compared Against | Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `translations` 1 and `sources.yaml` `verified_excerpt_original`: "The following statistics ... approximately reliable." | P01 p. 10 | page image, identical to live | YES | Complete sentence. |
| `translations` 2: "Taking the census of 1871 ... easy calculation." | P01 p. 146 | page image | YES | Complete sentence; it does close the first prose paragraph. |
| `translations` 3 and `en.md` §4.5: "Total Machine Orders" | P01 p. 202 | page image rendered from raw PDF | YES | |
| `translations` 4: "The total area burned was 2124 acres ... in width." | P05 p. 612 | page image, identical to live | YES | |

The paraphrase in `en.md` §6 drops a hedge (D3).

### Recalculation

- 58 of 58 rows of `comparison.csv` reproduce (parts count, sum, printed figure, difference). The counts in `ATTRIBUTION.md` are correct: 501 rows, 58 calculations, 40 P01 groups of which 37 are table comparisons.
- P01 non-zero table differences: buildings −80,000; general summary −50,500; public works +94,000; 1869 cash +0.90; wards −220; machines +90; Stewart recipients −6. All confirmed on page images. The 1869 rows are legible at 300 dpi.
- P02 summary −500; P03 wards −220 and works −6,000; P08 three of seven; P09 two of seven. All confirmed.
- Also confirmed: 39,242 × 4 = 156,968; 2,766 / 6,017; 3,659 / 7,289; $4,996,782.74 − $4,415,454.08 = $581,328.66.
- For the long donor lists on p. 439, the transcribed rows sum exactly to the printed totals. I did not compare each row against the image.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim | Supported? | Translation | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| C01 | YES | N/A | YES | verify after revisions | See D10. |
| C02 | YES | N/A | YES | verify after revisions | |
| C03 | YES | N/A | YES | verify after revisions | See D8. |
| C04 | Figures YES; source note NO | N/A | YES | verify after D2 | |
| C05 | YES | N/A | YES | verify after D1, D9 | |
| C07 | YES | N/A | YES | `ai-independently-verified` | |
| C09 | YES | N/A | YES | verify after D4–D6 | |
| C10 | YES | N/A | YES | verify after D7 | |

---

## 5. Adversarial Counter-Evidence Search

Searches run (English and German): surplus, 1873 unemployed demonstrations and Sawislak; the German equivalent (Hilfsgesellschaft, Überschuss, Arbeitslosen); and prior notice of errors in the loss totals. I also read cited and adjacent pages in `raw/`.

- **Prior notice of the addition errors:** none found. This does not show that none exists.
- **The surplus was contested.** The `raw/` reprint of the Chicago Daily Tribune of 23 December 1873 records an alderman referring to earlier Council action on "the funds in the hands of the Relief Society". [Mitrani's paper](https://thebhc.org/drupal10/web/sites/default/files/mitrani.pdf) reports that the Society refused a People's Party request to aid all the unemployed. A [web essay](https://thearchitectureprofessor.com/2020/05/26/4-4-the-1873-panic-grows-into-the-1874-depression/) reports that almost a million dollars was unspent in 1873; it gives no source for that figure and I do not rely on it. None of this changes the arithmetic, but it bears on D1.
- **German-language search:** no German primary account of the Society's totals or passes surfaced. A grep of the German text in `raw/` for relief and pass terms found nothing relevant.
- **Steelman section (§6):** fair on rounding, payment stages and double counting. It does not include S02's account of the surplus.

**Not checked:** Sawislak's *Smoldering City* (not read); the completeness of the archive searches listed in §6 (a process statement I cannot test); `check_quotes.py` and `validate_project.py` (not in this sealed folder); rights status beyond publication date and repository statements.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type C accurate?** YES.
- **Confidence tier conservative?** YES. The contribution against the popular baseline (M01, M02) is modest, and the draft mostly says so. The transport correction is aimed at a scholarly article (S07), not at M01 or M02, and should not be presented as a popular-reference correction.
- **Affected side's sources used, or absence explained?** YES. P10 and the limits paragraph.
- **`abstract_only` / `metadata_only` misuse?** None; no source has those levels.
- **Project status and tier equal the weakest core claim?** YES.
- **Source criticism; claims not stronger than sources?** Mostly. Exceptions are D1 and D3.
- **No copyrighted full texts or unlicensed media in `drafts/`?** YES.
- **Living persons and cultural sensitivity?** Clear. The criticism of S07 is factual and measured.
- **Tone?** Calm and forensic.
- **AI-research and non-author-verified notice?** YES, in README and manuscript.
- **Internal path leaks in `drafts/`?** None found by grep.

---

## 7. Required Revisions

**D1. Balance stated too firmly; contrary account omitted (moderate).**
- File: `README.md`, last table row. Text: "The May 1874 balance of $581,328.66 had to cover existing institutional commitments and continuing support for people dependent on the Society [P01], p. 440."
- Source: p. 440 says the Society believed that "with prudent management" the fund would be found sufficient for those purposes. S02 says the Society closed the fire books with $600,000 unspent, having concluded that all "honest need" born of the fire had been addressed, and that the surplus funded operations and a new headquarters.
- Fix: replace with "At 1 May 1874 the Society said it believed the $581,328.66 balance would suffice for its institutional commitments and for people left permanently dependent on it [P01], p. 440. Sawislak describes a surplus left after the Society judged fire need met, later used for operations and a new headquarters [S02]." Add the second sentence to `en.md` §4.6, and state in §6 that the 1873–74 public dispute over the fund was not examined.

**D2. P01 and P03 passage is not "different prose" (moderate).**
- Files: `en.md` §4.2, "The surrounding accounts of the calculation differ in wording [P03], p. 51, and [P01], pp. 146–147."; `claims.yaml` C04, P03 note "Matching ward entries, different prose."
- Source: the narrative on P03 pp. 50–51 and P01 p. 146 is nearly word for word the same (fire origin in the Ninth Ward, the four blocks of the Tenth, the dozen buildings left in the Second, the list of swept wards, the census basis). Differences are slight, such as "dwellings"/"buildings" and "computation"/"calculation".
- Fix: "The surrounding narrative is also nearly word for word the same (P03 pp. 50–51; P01 p. 146), so the two printings are not independent. The 220 difference was already in print in 1871." Change the claim note to "Same entries and near-identical narrative; dependent." Add p. 50 to the P03 locator.

**D3. Hedge dropped.** `en.md` §6, "The Society explicitly describes the property statistics as approximately reliable". P01 p. 10 says they "seem to be approximately reliable". Fix: "The Society says the property statistics 'seem to be approximately reliable'".

**D4. Later pass count omitted from a cited page.** `en.md` §4.4. P01 p. 292, which the draft cites for money, also records 1,081 passes for 1 May 1873 to 1 May 1874. Fix: add "A later statement records 1,081 passes for May 1873 to May 1874 [P01], p. 292; it gives no number of persons and does not say how many were fire relief."

**D5. Gay's figure and the table are not compared.** `en.md` §4.4, "His account gives no 31 October cutoff." The table totals only 6,238 persons through November 1871 and 6,445 through December, so Gay's 7,000 (written more than a month after the fire) exceeds it even without an October cutoff. The same passage, P03 pp. 318–319, estimates that 20,000 probably left within a few days. Fix: add both facts, and note that the difference is unexplained.

**D6. Summary answers its own question incompletely.** `en.md` §1 asks how many people the Society helped leave and gives only the October 6,017 before turning to 156,968. Fix: add "; the monthly table through April 1873 totals 7,289 persons". In `meta.yaml` `summary`, change "The report distinguishes" to "The report's separate tables give", since the report does not itself draw that contrast.

**D7. Memoir paraphrase drops a material phrase.** `en.md` §4.5, "Kehoe remembered Singer machines being readily available." She wrote that anyone could get one "just for the asking", which suggests no charge or screening and differs from P01 pp. 199–200. Fix (paraphrase): "Kehoe remembered that anyone could have a new Singer machine merely by asking, which differs from the payment terms the Society describes."

**D8. Third bridge figure omitted.** `en.md` §4.2. P09 p. 60, already cited, mentions eight bridges at $200,000, beside $71,000 (P01) and $171,000 (P03). Fix: add one sentence.

**D9. "Seven of 37" depends on the selection.** `README.md`, `en.md` §1 and `meta.yaml` `summary`. Several additions that agree on the same or neighbouring pages are not counted (other rows on p. 283, and the nationality tables on pp. 150 and 202), so the ratio depends on which additions were chosen. Fix: add "chosen by the authors; not a census of the additions on these pages" at the first README and summary mention, or drop the denominator there.

**D10. Strongest internal check left implicit.** `en.md` §4.1. With the two inferred digits, the P02 building table using $28,800,000 (16,000 × $1,800) adds to exactly $53,000,000. Fix: say so, and call a later copying slip a possible explanation, not an established one. P02 p. 298 also says its footings do not in all cases match figures given earlier in the chapter; mention it.

**D11. Bibliographic housekeeping.** `sources.yaml` and `sources.md`: note that the S02 and S06 original URLs did not load and the snapshots are the access route; add the journal title *Illinois History Teacher* to S06.

After these changes the drafter should send the exact diff back for re-check. No promotion until that re-check records `PASS`.

The first pass of Round 2 ended in "pass with minor revisions". The re-check below supersedes it.

---

## 8. Re-check of the revised draft (2026-12-27, version 0.2.3)

### Inputs and scope of change

- 154 entries in the regenerated `INPUT_MANIFEST.sha256` (SHA-256 `2b0e51894d97e14b9c46765e8e7bfd1c714a9a48f3e7655172e07129980aa028`), all `OK`. `REVISION.diff` SHA-256 `7b8446b613a5b249003c5f010a19fe2ca34b40044c650157e0b96aefba567007`.
- **The diff is exact.** Reverse-applying it to a copy of the new drafts, with the unchanged `raw/` entries, rebuilds the intake manifest byte for byte (SHA-256 `4d03b9a5...08a8b0`). Seven draft files changed; `raw/`, `evidence/` and everything else did not.
- `meta.yaml`, `claims.yaml` and `sources.yaml` parse.
- Changes outside D1-D11: the version bump and an added leaf number "(n28)" in `translations/`. Both are accurate and harmless.

### Fixes checked

| Item | Result | Checked against |
| :--- | :--- | :--- |
| D1 balance and surplus | Applied; see R2, R3 | P01 p. 440 image; S02 snapshot |
| D2 dependent narrative; 1871 | Resolved | P03 pp. 50-51, P01 p. 146 images; P03 title 1871; locators n63-64 correct |
| D3 quotation "seem to be approximately reliable" | Resolved, exact | P01 p. 10 image |
| D4 1,081 passes, 1 May 1873 to 1 May 1874 | Resolved | P01 p. 292 image; no person count or fire-relief split there |
| D5 Gay; 20,000; 6,238 and 6,445 | Resolved | P03 pp. 318-319; P01 p. 182; sums recomputed |
| D6 7,289 in summary; `meta.yaml` wording | Resolved | P01 p. 182 |
| D7 memoir paraphrase | Resolved | P10; differs from the general terms on P01 pp. 199-200 (which also allow full payment in cases of special destitution) |
| D8 eight bridges, $200,000 | Resolved | P09 p. 60 image |
| D9 denominator and selection caveat | Resolved | README, `en.md` section 1, `meta.yaml`; `claims.yaml` C05 keeps "of 37", which is correct |
| D10 table sums to $53,000,000; footing warning | Applied; see R1 | P02 pp. 298-299, P06 images; sum recomputed |
| D11 dead URLs; *Illinois History Teacher* | Resolved | S06 snapshot; `sources.md` and `sources.yaml` agree |

No quotation other than D3 was added. No new figure is wrong.

### Remaining defects

Parts of the D1 and R3 wording below come from my own suggested fixes, and R1 is a sentence I passed too readily in the first pass.

**R1. The authors state a view; the draft makes it a question.** `en.md` section 4.1, "They question whether $1,800 per building is too low [P02], p. 299." P02 p. 299 says flatly that the estimate of $1,800 "is very low". Fix: "They call their $1,800 estimate very low [P02], p. 299."

**R2. Qualifiers dropped.** `README.md` last table row, `en.md` section 4.6 and `claims.yaml` C05 (S02 note) say "judged fire need met". S02 says the Society concluded that all "honest need" born of the fire had been addressed. The quotation marks around "honest need" carry the screening standard. Fix: "after the Society concluded that all 'honest need' born of the fire had been addressed" (in the claim note too). In the same README row, P01 p. 440 limits the permanently dependent to those so placed by the fire: change "left permanently dependent on it" to "left permanently dependent on it by the fire".

**R3. New uncited assertion.** `en.md` section 6, "or examine the 1873–74 public dispute over the fund." This asserts that a dispute took place, and no entry in `sources.yaml` supports it. Fix: "We did not audit individual donor records or examine how the remaining fund was discussed publicly in 1873–74."

### Open condition for the coordinator (provenance)

`ai_provenance.drafting_models` is unchanged, and I do not know which model wrote the 0.2.3 edits. The diff headers point to a working folder inside a Claude Code session, which does not by itself show who wrote them. `AGENTS.md` requires every revision model to be recorded. If an Anthropic model wrote any of the new text beyond copying verifier-proposed fixes, or if the project treats copying them as revision by that model, record it and have the coordinator or maintainer decide whether a Claude verifier can still serve as the cross-company gate. A `PASS` must not be issued until this is settled.

R1-R3 are bounded wording fixes. They change no figure, quotation, calculation or core conclusion. Send the exact diff back once more.

The section 8 result was "pass with minor revisions". The final re-check below supersedes it.

---

## 9. Final re-check (2026-12-27, version 0.2.4)

### Provenance

The coordinator states as fact that both revision diffs were written and applied by OpenAI `gpt-6.3-astra` through the Codex CLI from this report's defect list, and that the coordinating Anthropic session only copied the files back and wrote no draft text. I rely on that statement; I cannot test it from the sealed folder. On that basis the open condition in section 8 is settled as to independence: every drafting and revision model is from Google or OpenAI, and this verifier is from Anthropic.

### Scope of change

- 154 of 154 entries `OK` in the refreshed manifest (SHA-256 `4e0dacea57fbccb353c035417048a32bf2d205442d25e8dd1b5c924070fb7740`); no unlisted files. `REVISION2.diff` SHA-256 `d7df7d8b0e3f37fe824f3bd52f05c297b55099811dab77c203c662ad84634b80`.
- Reverse-applying `REVISION2.diff` rebuilds the section 8 manifest exactly (SHA-256 `2b0e5189...129980aa028`). Only `README.md`, `claims.yaml`, `manuscripts/en.md` and `meta.yaml` changed, all as shown in the diff: the R1-R3 text and the version bump. Nothing else changed.
- `meta.yaml`, `claims.yaml` and `sources.yaml` parse.

### R1-R3

| Item | Result | Evidence |
| :--- | :--- | :--- |
| R1 | Resolved | `en.md` and the C01 note now say the authors call their $1,800 estimate "very low", as P02 p. 299 does. |
| R2 | Resolved | README, `en.md` section 4.6 and the C05 note carry "honest need" with its quotation marks, matching the S02 snapshot character for character. The README row adds "by the fire", as on P01 p. 440. |
| R3 | Resolved | `en.md` section 6 no longer asserts a dispute. |

No figure changed. The only new quoted words are "honest need".

### One remaining defect

**R4. Revision model not recorded.** `drafts/meta.yaml`, `ai_provenance.drafting_models`, lists Gemini Helium (XHigh), OpenAI Codex (GPT-6) and OpenAI `gpt-6.1-terra`. It does not list `gpt-6.3-astra`, which wrote versions 0.2.3 and 0.2.4. `AGENTS.md` invariant 4 and the Stage 4 checklist require every rework model by name. Smallest fix: add the line `- OpenAI gpt-6.3-astra (Codex CLI), revision` to that list. No content change is needed. If the next diff adds only that line, `PASS` can follow from checking the diff.

The section 9 result was "pass with minor revisions" on one metadata line. The check below supersedes it.

---

## 10. Closing check (2026-12-27, version 0.2.4)

- `REVISION3.diff` (SHA-256 `3dc0467b3b150ebc205ebd7b555c6dce9b7f318d06b82692547997819c3fc586`) adds one line to `drafts/meta.yaml`, `- OpenAI gpt-6.3-astra (Codex CLI), revision`, under `ai_provenance.drafting_models`. The coordinator states that `gpt-6.3-astra` added it through the Codex CLI.
- Reverse-applying it rebuilds the section 9 manifest exactly (SHA-256 `4e0dacea...0fb7740`). Only `meta.yaml` changed. All 154 entries of the refreshed manifest (SHA-256 `a46c329840f72403b2dc4b20b7acdc2b91cfc180a36d8d697fce80dcdc1617ef`) are `OK`, with no unlisted files.
- **R4 is resolved.** All four recorded drafting and revision models are from Google or OpenAI; the verifier is from Anthropic.
- D1-D11 and R1-R4 are closed. No defect from this audit remains open. The defect marks in section 2 are cleared.
- All eight claims (C01, C02, C03, C04, C05, C07, C09, C10) are recommended `ai-independently-verified` at confidence tier `CORROBORATED-SYNTHESIS`. This replaces the "verify after" entries in section 4.
- The limits stated in sections 1, 5 and 9 still apply. `check_quotes.py` and `validate_project.py` were not run here and remain part of the Stage 6 checklist.

**Final Verdict:** PASS
