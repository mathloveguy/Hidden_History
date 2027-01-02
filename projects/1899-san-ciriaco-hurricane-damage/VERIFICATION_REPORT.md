# Independent Adversarial Verification Report — `1899-san-ciriaco-hurricane-damage`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only the draft package, the collected source copies, the project rule files and blank template, and live public sources. No review notes or drafting rationale were read.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 1
- **Audit Date:** 2027-01-02
- **Draft Version Audited:** `0.1.0`, as received 2027-01-02
- **Review Inputs:** 11 draft files and 32 source files. Manifest SHA-256 at intake `38aeaa88dd434d756640cf3d898a0bb8d9b794824fb2cce0584c3e23e2f8f1ea`; identical at close. No additions.
- **Drafting Model(s):** `Google Gemini Neon (XHigh)`, `Google Gemini Helium (High)`, `Google Gemini Neon (High)` (Google)
- **Verifier Model:** `Claude Sonnet 5.6 (claude-sonnet-5-6)`, Anthropic
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

The central finding holds: the 35,889,013 figure is printed in pesos, the official rate was $0.60 per peso, and English Wikipedia's $35.8 million replaced $20 million in one body sentence on 4 October 2018. The quotations checked match the page images or live revisions, and the figures and the 72-row mortality table recompute exactly. The main defect is an inference the sources do not make: two of Davis's minimums are added into a ">$21.8 million" floor although they may overlap. The other defects are an omitted counter-figure in one claim, some overstated attributions and characterizations, and an unmentioned thesis in the baseline article. All are bounded text fixes, listed in Section 7.

**Live-source check.** The saved PDFs of `P03`, `P04` and `P05` match the checksums Internet Archive currently publishes. The saved `P01` and `S01` PDFs are byte-identical to fresh copies from their cited addresses. For `P02` the saved page images could not be checksum-matched, but the saved OCR text of the same item matches Internet Archive's checksum. The saved `M01` wikitext equals the live revision.

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened (2027-01-02) & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | GovInfo PDF pp. 1, 4, 10 (31 Stat. 77, 80, 86). Rate, approval date and 1 May 1900 effect confirmed. |
| `P02` | YES | YES | YES | YES | Page images pp. 29, 30, 31, 67, 68, 104. Listed p. 69 not inspected; no claim rests on it. |
| `P03` | YES | YES | YES | YES | Page images pp. 150, 151, 166, 169, 172, 173, 189, 190, 210, 212 (text layer), 219, 555, 611, 612, 613, 659, 670, 672, 673, 674, 675, 710, 715, 723, 724, 769, 770. Listed pp. 174, 716, 772–773 not inspected; no quotation rests on them. |
| `P04` | YES | YES | YES | YES | Title page and printed pp. 55–56. |
| `P05` | YES | YES | YES | YES | Printed p. 297. |
| `S01` | YES | YES | YES | Quotation only | Printed pp. 303, 304, 308, 310, 313, 314, 330. Other pages not re-read. |
| `M01` | YES | YES | YES | YES | Live `oldid=1391147054` through the MediaWiki API. |
| `M02` | YES | YES | YES | YES | Live `oldid=176813020`; creation revision 138748635 in the saved revision list records the translation from English. |
| `M03` | YES | YES | YES | YES | Live revisions 553384272 and 553410472 compared. |
| `M04` | YES | YES | YES | YES | Live revisions 861960253 and 862486810 compared: only 20 became 35.8. |
| `M05` | YES | YES | YES | YES | Saved diff and live revision metadata. |
| `M06` | YES | YES | YES | YES | Saved diff and live revision metadata. |

---

## 3. Quotation Audit (100% Coverage Required)

Typographic differences in spacing were ignored. No altered, stitched or invented quotation was found.

| Quote Location | Source ID & Locator | Compared Against | Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| §1, §2.3, §4.1, §5 "Here $ represents pesos." | `S01` p. 308 n. 23 | page image | YES | |
| §2.1 accounts in provincial denominations | `P02` p. 31 | page image | YES | |
| §2.2 lead and body quotations; "official estimate" | `M01` | live revision | YES | The ellipsis drops one unrelated sentence. |
| §2.2 Spanish sentence, translation, "3369 víctimas mortales" | `M02` | live revision | YES | |
| §2.3 "20 million dollars (about 36 million pesos)" sentence; "more than three thousand deaths" | `S01` p. 304 | page image | YES | |
| §2.3 "more than 18-million-peso loss" | `S01` p. 308 | page image | YES | |
| §2.3 "highest rates (57–58)", "diminished food supply" | `S01` pp. 313–314 n. 47 | page image | YES | |
| §4.1 total property loss; §4.4 drowning, wind and starvation sentences | `P04` p. 55; `P05` p. 297 | page images | YES | |
| §4.2 sixty-cent clause | `P01` p. 80 | page image | YES | |
| §4.2 "$0.60 United States money..." | `P02` p. 104 | page image | YES | |
| §4.2 "For 10 pesos he received $6..." | `P03` p. 173 | page image | YES | |
| §4.3 25,000,000-peso paragraph; "nearly 9,000,000 pesos" | `P02` p. 68 | page image | YES | |
| §4.3 "25 million to 30 million pesos in bonds" | `M01` | live revision | YES | |
| §4.3 $10,000,000 and $12,000,000 clauses | `P03` p. 169 | page image | YES | See defect 1 on framing. |
| §4.3 "$7,000,000 or $8,000,000" | `P03` p. 166 | page image | YES | |
| §4.4 "bring the number of deaths up to 2,700"; "from 70 to 80 miles an hour" | `P02` p. 67 | page image | YES | |
| §4.4 August 8 paragraph; "Probably more than half of these"; "in the main" | `P03` p. 611 | page image | YES | |
| §4.4 "killing and drowning of nearly 3,000 people" | `P03` p. 210 | page image | YES | |
| §4.4 outright starvation clause | `P03` p. 710 | page image | YES | |
| §4.4 "many thousands of human lives have been saved" | `P02` p. 68 | page image | YES | |
| §4.4–4.5, §6 anæmia, dysentery, shelter, food-shipment and fruit passages | `P03` p. 612 | page image | YES | |
| §4.4 wind quotations (100, 85, 70 miles) | `P03` pp. 611, 675 | page images | YES | |
| §4.4 "the diminished food supply" | `P03` p. 219 | page image | YES | |
| §4.5, §6 "directly or remotely traceable" sentence | `P03` p. 672 | page image | YES | |
| §4.5 "chronic starvation" | `P03` p. 673 | page image | YES | |
| §4.6 Ciales, Gurabo (two), Barros quotations | `P03` pp. 723–724 | page images | YES | |
| §4.6 "very little food has failed to reach..." | `P02` p. 68 | page image | YES | |
| Translation file, four Spanish excerpts | `P03` pp. 769–770 | page images | YES | Accents as printed. Translations are faithful; see defect 6 on one gloss. |

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A | YES | `ai-independently-verified` after fixes 1, 3 | |
| `C02` | YES | N/A | YES | `ai-independently-verified` after fixes 1, 2 | Arithmetic exact: $21,533,407.80; +$14,266,592.20; +66.25%. |
| `C03` | Partly | N/A | YES | `ai-independently-verified` after fix 1 | The added-up floor in the statement is not in `P03`. |
| `C04` | YES | N/A | YES | `ai-independently-verified` after fix 8 | The p. 613 columns sum to 852 + 1,378 = 2,230 (47 rows). |
| `C05` | YES | N/A | YES | `ai-independently-verified` after fix 7 | Every cell of the transcription matched the p. 715 image; all totals recompute. |
| `C06` | YES | N/A | YES | `ai-independently-verified` | |

Other recomputations confirmed: 79.0%; every conversion-table row; sector shares; $11,800,638 as the sum of the printed rows; 46,422 and 23,000 (p. 219); 23,936 (p. 151).

---

## 5. Adversarial Counter-Evidence Search

- Web searches in English and Spanish for other damage and death figures, and for the $35.8 million value. The results largely repeated $20 million, $35.8 million and 3,369. A news list that gives $35.8 million appeared in a search summary; it was not opened and may derive from Wikipedia. No earlier or independent basis for $35.8 million as U.S. dollars was established.
- A search of the `P03` text layer found no island-wide dollar total for the hurricane.
- `S01` p. 304 itself gives $20 million for about 36 million pesos. The manuscript reports this in §2.3 and §6 but `C02`, §4.2 and the summary table do not (fix 2).
- `S01` p. 304 n. 3 calls the lower Coll y Toste figures "a careful compilation", which the draft omits (fix 8).
- The current `M01` Puerto Rico paragraph also cites a 2015 Columbia doctoral thesis by Ingrid A. Olivo. It could not be opened: one host refused the request and the university repository showed a bot check, which was not bypassed. Its content is **unverified** (fix 4).
- `P03` p. 613 says the estimated 500 are besides those recorded in the table, which is consistent with the draft's 2,730 reading.
- §6 states the main opposing readings fairly, apart from the point in defect 1.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type Accurate?** YES — Type C.
- **Confidence Tier Conservative & Accurate?** YES — `CORROBORATED-SYNTHESIS`; no higher tier is justified.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — only an official Spanish circular and translated local letters; the missing newspapers and the 1905 volume are disclosed.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — none is listed; the 1905 volume is cited through `S01`.
- **Project Status and Tier Equal the Weakest Core Claim?** YES.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** NO until Section 7 is applied.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — only short quotations from `S01`.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES.

---

## 7. Required Revisions (bounded)

### 1. Remove the added-up ">$21.8 million" floor
Davis (`P03` p. 169) gives at least $10,000,000 for hurricane losses to coffee estates and wrecked buildings, then refers "in this connection" to his statement on three coffee harvests. He does not add them. Losses to estates can include lost crops.

- `manuscripts/en.md` §1: replace ", which together already exceed `$21.8 million` without counting other sectors." with ". Davis did not add these two figures, and they may overlap."
- §4.3: replace everything from "Because these figures are minimums for distinct categories" to the end of that paragraph with: "Davis did not add the `$10,000,000` and `$12,000,000` figures, and they may overlap, since losses to coffee estates can include lost crops. They are therefore neither an island-wide total nor a test of the `$21.53 million` conversion or of `$35.8 million`."
- §4.3: replace "adding immediately that" with "adding immediately, in a cross-reference to an earlier chapter, that"; replace "—backed by a three-year coffee export-shortfall calculation" with "—a figure that matches the three-year coffee export-shortfall calculation".
- §6 item 1: delete ", which together already exceed `$21.8 million`".
- `README.md` summary table: replace ", exceeding `$21.8 million` combined." with "; Davis did not add them, and they may overlap."
- `README.md` Executive Summary: replace ", which together already exceed `$21.8 million`." with ". Davis did not add them, and they may overlap."
- `claims.yaml`, three places (the `P03` notes under `C01` and `C02`, and the `C03` statement): replace the "which together already exceed ..." clause, with its leading dash or comma, by ". Davis did not add them, and they may overlap."
- `claims.yaml`, `C03` `P03` supporting note: replace "; >$21.8M combined" with "; not summed by Davis and possibly overlapping".
- `meta.yaml` summary: replace ", exceeding $21.8 million combined" with ", which Davis did not add and which may overlap".

### 2. Show Schwartz's own dollar figure beside the conversion
- `manuscripts/en.md` §4.2, after "(`$0.5573/peso`).": add "Schwartz likewise gives `$20 million` for about 36 million pesos (`[S01]`, p. 304) without stating a rate; `$21,533,407.80` is this study's official-rate conversion, not a published damage total."
- `claims.yaml` `C02` `counter_or_nuance_sources`: add `S01`, "Printed p. 304", note "States total damage as 20 million dollars (about 36 million pesos), with no conversion rate."
- `README.md` summary table, "Official USD conversion" row, primary/scholarly cell: add "Schwartz (`S01`, p. 304) gives `$20 million` for about 36 million pesos without a rate."

### 3. Do not say Schwartz "rounded" the Weather Bureau figure
`S01` p. 308 summarizes municipal inventories and never cites 35,889,013.

- `claims.yaml` `C01`: replace "Schwartz rounded it to '$35,889,000' while explicitly disclosing in footnote 23 that" with "Schwartz, summarizing municipal loss inventories, gave '$35,889,000' and stated in footnote 23 that".
- `README.md` summary table: replace "rounded to `$35,889,000`" with "gives `$35,889,000` from municipal inventories,".
- `en.md` §4.1: replace "the rounded sum" with "the total"; replace "p. 308, rounded to `$35,889,000`" with "p. 308, total `$35,889,000`"; replace "Rounded municipal total" with "Municipal total".

### 4. Disclose the uninspected thesis in the baseline paragraph
`en.md` §2.3, after the note on the secondary-literature baseline, add: "The current `[M01]` Puerto Rico paragraph also cites Ingrid A. Olivo's 2015 Columbia University doctoral thesis on the 1899, 1928 and 1956 hurricanes; that citation was not there at the October 2018 edit, and this study did not inspect the thesis."

### 5. Correct the attribution to *Bulletin H*
`en.md` §4.1: replace "explicitly reproduce R. M. Geddings's San Juan Weather Bureau report (*Bulletin H*, pp. 53–54)." with "reproduce R. M. Geddings's San Juan Weather Bureau report. Alexander identifies it as *Bulletin H*, pp. 53–54; Van Middeldyk names only Geddings's report."

### 6. Remove an unsupported gloss
`translations/P03_es_circular_1899.md`: replace "In late-nineteenth-century Puerto Rican official Spanish, *miseria* denotes acute destitution or starvation rather than merely \"misery.\"" with "Here *miseria* means destitution or dire want rather than merely \"misery.\""

### 7. Do not call one year's movement seasonal
- `en.md` §4.5 table: "Elevated winter mortality" to "Elevated mortality"; "Seasonal uptick" to "Later rise".
- `en.md` §6: "seasonal peaks in May–June 1900" to "the renewed rise in May–June 1900".
- `claims.yaml` `C05`: "rose seasonally in May–June 1900" to "rose again in May–June 1900".

### 8. Report how Schwartz describes the lower count
- `en.md` §2.3: after "Cayetano Coll y Toste's municipal compilation" add ", which Schwartz calls \"a careful compilation\"".
- `claims.yaml` `C04`, `S01` note: add "Schwartz calls the Coll y Toste figures a careful compilation."

### Non-blocking observations
- `M05` metadata prints an anonymous editor's IP address; "an unregistered user" would suffice.
- `S01`'s canonical link is a third-party copy of a copyrighted article; the DOI is the safer primary link.
- The 1900 row of `P03`'s coffee table appears to be off by about $1,000 in the source itself (37,113,828 pounds at 10.84 cents is about $4,023,139, printed $4,022,138).
- August 1899 on p. 715 itself contains two cells marked estimated.

---

## 8. Diff Re-check (2027-01-02)

The coordinating session (`Claude Sonnet 5.6`, Anthropic) applied fixes under the WORKFLOW.md maintainer exception. Five files changed: `README.md`, `claims.yaml`, `manuscripts/en.md`, `meta.yaml` and `translations/P03_es_circular_1899.md`. No file was added or removed, and the source copies are unchanged. Manifest SHA-256 of the revised `drafts/` files: `6b82fc234c8da9c6144059c538d3e7e6bc40908a339288dd0c1164beb71ef905`.

**Applied correctly:** fixes 1, 3, 5, 6 and 7; the manuscript parts of fixes 2 and 8. Every changed line corresponds to a required revision or to the `minor_revision_models` record in `meta.yaml`. No other change was found.

**Still open.** The verdict stays `PASS WITH MINOR REVISIONS` until these are applied and re-checked.

1. **Fix 4, not applied.** In `manuscripts/en.md` §2.3, after the note on the secondary-literature baseline, add: "The current `[M01]` Puerto Rico paragraph also cites Ingrid A. Olivo's 2015 Columbia University doctoral thesis on the 1899, 1928 and 1956 hurricanes; that citation was not there at the October 2018 edit, and this study did not inspect the thesis."
2. **Fix 2, `claims.yaml` part missing.** Add to `C02` `counter_or_nuance_sources`: `S01`, locator "Printed p. 304", note "States total damage as 20 million dollars (about 36 million pesos), with no conversion rate."
3. **Fix 2, `README.md` part missing.** In the "Official USD conversion" row, primary/scholarly cell, add: "Schwartz (`S01`, p. 304) gives `$20 million` for about 36 million pesos without a rate."
4. **Fix 8, `claims.yaml` part missing.** Append to the `C04` `S01` note: "Schwartz calls the Coll y Toste figures a careful compilation."
5. **Exception disclosure (WORKFLOW.md requirement, not a content defect).** The AI notices in `README.md` and `manuscripts/en.md` do not yet say that these fixes had no cross-company check. Add, in both: "Small fixes requested by the verifier were applied by a Claude model (Anthropic), the same company as the verifier, so those fixes did not get a cross-company check." The same belongs in `CHANGELOG.md` at Stage 6.

### Second re-check (2027-01-02)

Manifest SHA-256 of the revised `drafts/` files: `12948b993d56bcf6164794bafeb45ceddb25509be3dee30dcce01c11d3951527`. No file was added or removed, and the source copies are unchanged. The only changes since the first re-check are the additions for the open items.

**Now correct:** item 1 (thesis sentence, §2.3), item 3 (`README.md` conversion row), item 4 (`C04` note) and item 5 (disclosure in both AI notices).

**Still open (one):** item 2. The new `S01` "Printed p. 304" entry was inserted in `C01` `counter_or_nuance_sources`, not in `C02`, which still lists only `P02` and `P03`. Move that entry, unchanged, to the `C02` list. Its wording is correct. The verdict stays `PASS WITH MINOR REVISIONS` until this is re-checked.

### Third re-check (2027-01-02)

The `S01` "Printed p. 304" entry is now in `C02` `counter_or_nuance_sources`, unchanged, and `C01` lists only `P02` and `P03` there. Moving it back in memory reproduces the second re-check manifest exactly, so nothing else changed. Final manifest SHA-256 of the `drafts/` files: `11e5111f562a0614f325e2149d4bb1b4eed1b3fd6783b5d76219d023287bacd1`.

All Section 7 revisions and the disclosure are applied. The "NO until Section 7 is applied" in Section 6 (claims not stronger than their sources) is now **YES**, and `C01`–`C06` are recommended for `ai-independently-verified`. The round-1 limits on what was inspected still apply, including the unopened thesis. The verdict is `PASS`.
