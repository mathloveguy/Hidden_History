# Independent Adversarial Verification Report — `1904-general-slocum-casualty-mismatch`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, and live external sources. No earlier verification or review report was opened.

> **Published with the project:** The final report is copied to `projects/<slug>/`. It contains no private file contents or long copyrighted passages.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** 0.2.1 (full audit, sections 1–7), then 0.2.2 (diff re-check, section 8), both on 2026-12-27
- **Review Inputs:** 162 files at intake; all 162 passed `shasum -c` against `INPUT_MANIFEST.sha256` (manifest SHA-256 `ceb84cd6431229b3bff8598a2403fd9e939c3b0f91a7f7ed85af9e06efc946d4`). Rechecked during the audit with no mismatch. The only addition to the audit folder is this report (temporary files are in `./tmp/`).
- **Drafting Model(s):** Gemini Helium (XHigh), Google; GPT-6 (Codex), OpenAI; "OpenAI Codex based on GPT-6", OpenAI
- **Verifier Model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`), Anthropic. A different company from every listed drafting model.

**Inspected visually:** Northrop n388–n391 and library stamp (n9); Denkschrift n22, n28, n29, n49, n62; Eagle Almanac n470, n482, n603, n619; Ogilvie n6, n8, n10, n51, n52, n64, n65, n66; Commerce and Labor n39; The Independent n12; World Almanac n198; title pages (World n68, Commerce n7, Independent n0, Eagle n6, Denkschrift n20, Northrop n8–9); O'Donnell PDF pp. 2, 5, 9, 18; Commission PDF p. 30.
**Inspected as text only:** Commission PDF pp. 1, 13, 31 and a keyword search of the whole text; Wikipedia wikitext; OpenAlex, Crossref and Open Library JSON; Geneanet HTML; unused `raw/` OCR texts (keyword search only).

---

## 1. Executive Audit Summary

Every quotation matches its original, every headline figure matches its source, and all 33 formulas in the data file recompute correctly. I found no fabricated, altered or stitched quotation, and no counter-evidence that overturns the central arithmetic. Four bounded defects remain: two core claims labelled `DIRECT-PRIMARY` lack verbatim source text, one online citation has no persistent identifier or snapshot, the cited source behind the 1,342 figure is not disclosed, and a verifiable dating clue for the police report is missing. **Re-check:** all four are fixed in 0.2.2 and the diff introduces no new defect (section 8).

---

## 2. Source-by-Source Verification Matrix (17 of 17 entries)

"Same image" means the live Internet Archive page image compared with `raw/` by grayscale RMSE (0 = identical at comparison size).

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened (2026-12-27) & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | Live Wayback PDF, SHA-256 identical to `raw/`. Title page, pp. 6, 23–24 confirmed. Direct Coast Guard URL returned 403 (unverified live). Retypeset copy, as disclosed. |
| `P02` | YES | YES | YES | YES | IA metadata; live n7 and n39 same image (RMSE 0). p. 33 gives 957. |
| `P03` | YES | YES | YES | YES | IA metadata; live n9, n388–n391 same pages (RMSE ≤ 0.019). Title page from `raw/`. See D4. |
| `P04` | YES | YES | YES | YES | IA metadata; live n22, n29, n49, n62 RMSE 0. n20 and n28 from `raw/`. |
| `P05` | YES | YES | YES | YES | IA metadata; live n12 RMSE 0; cover from `raw/`. IA lists another publisher name, but the cover shows New York; the draft matches the cover. |
| `P06` | YES | YES | YES | YES | IA metadata; live n470, n482, n619 RMSE 0, n603 0.013. |
| `P07` | YES | YES | YES | YES | IA metadata; live n10, n51, n52, n64, n65 RMSE 0, n66 0.017; n6 and n8 from `raw/`. |
| `P08` | YES | YES | YES | YES | IA metadata; live n198 RMSE 0; title n68 from `raw/`. |
| `S01` | YES | YES | YES | YES | Live OpenAlex and Crossref: title, author, 29(3), 513–530, online 2023-07-23; abstract gives approximately 1,021. Used within `abstract_only` limits. |
| `S02` | YES | YES | YES | YES | Live Open Library OL3563862M: 1st ed., Broadway Books, 2003, ISBN 0767909054. Metadata use only. |
| `S05` | YES | YES | YES | YES (citation only) | Live PDF, SHA-256 identical to `raw/`. p. 99 title, p. 103, p. 112 note 5 confirmed. Lacked persistent ID or snapshot in 0.2.1 (D2); resolved in 0.2.2 by citing the print article (section 8). The host copy appears to be a third-party scan of a copyrighted article; only cite it, never copy it. |
| `M01` | YES | YES | YES | YES | Live raw wikitext identical to `raw/`; API timestamp 2026-11-27. |
| `M02` | YES | YES | YES | YES | Live raw wikitext identical to `raw/`; 2026-11-23. No casualty table in this revision, consistent with the draft. |
| `M03` | YES | YES | YES | YES | Live raw wikitext identical to `raw/`; 2026-07-10. |
| `M05` | YES | YES | YES | YES | Live raw wikitext; line 51 gives 1,342/1,021, line 124 gives 321, table lines 126–148. |
| `M06` | YES | YES | YES | YES | Live raw wikitext. API `parentid` shows it directly follows M05; the whole diff is one line, 321 to 431. |
| `M07` | YES | YES | YES | YES (citation only) | Live Wayback copy: Sean Daly, posted Jun 15, 2022; 1,331 / 863 / 61 and 1,358 / 893 / 62 confirmed. Direct Geneanet URL returned 403. |

---

## 3. Quotation Audit (all quotations in `drafts/`)

| Quote Location | Source ID & Locator | Compared Against | Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §2, "There were 431&nbsp;survivors." | M01 l.74, M02 l.108 | live wikitext | YES | Context read. |
| `en.md` §2, "mindestens 1388 Personen" | M03 l.78 | live wikitext | YES | Rendering "at least 1,388 people" is accurate. |
| `en.md` §4, "Between 1,400 and 1,500 people, so far as can be learned, started out on the Slocum." (also P07 `verified_excerpt_original`) | P07 p. 5 | page image | YES | Full sentence. |
| `sources.yaml` P02 excerpt | P02 p. 33 | page image | YES | Full sentence. |
| `sources.yaml` P04 and `P04.md`, "beinahe ein Tausend" | P04 p. 3 | page image | YES | "nearly one thousand" is accurate. |
| `P04.md`, "Von den 2500 Frauen und Kindern … verloren hatten." (full sentence checked) | P04 p. 3 | page image | YES | Translation complete; no survivor total implied. |
| `P04.md`, "Was aus den Anderen geworden ist, weiß ich nicht." | P04 p. 10 | page image | YES | Attributed to Minnie Weiß, correctly. |
| `P04.md`, "Nach seiner Behauptung … Auskunft zu geben." (two sentences) | P04 p. 30 | page image | YES | "According to him" is acceptable. |
| `P04.md`, italic words *anvertraut*, *wurden*, *blühende Menschenleben*, *Ueber* | P04 pp. 3, 30 | page image | YES | |

`claims.yaml` and the CSV contain no verbatim quotations.

**Recalculations:** Commission table (893+62=955; 955+175+228=1,358; 2+5+23=30; 957+431=1,388), police rows (938+93=1,031; 179+236=415; total 1,446), 42+38=80, and differences 46, 58, 6, 64, 74, 1, 15, 110 are all correct. All 33 CSV formulas equal their stated values.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A | YES | `ai-independently-verified` | Figures and revision history confirmed. |
| `C02` | YES | YES | YES | `ai-independently-verified` | M03 supplies the German figures but is listed only under `counter_or_nuance_sources`; moving it to supporting would be clearer (optional). |
| `C03` | YES | N/A | YES | `ai-independently-verified` | p. 339 also says the annexed list covers every person in one of the four categories, which is consistent with the conditional sum. |
| `C04` | YES | YES | YES | `ai-independently-verified` | All group figures confirmed on the page images. |

---

## 5. Adversarial Counter-Evidence Search

Searches run in English and German: the 1,021 / 321 / 1,342 / 957 combination; German terms for toll, survivors and persons aboard, with research and dissertation terms; 1,021 with the Department of Public Charities, coroner and 1,331; an Internet Archive search for 1904–1910 Slocum publications and the city charities report.

- A page presented as a New York Public Library account (read through a GitHub mirror) gives 1,358 passengers, 321 survivors and 1,021 dead, which do not add up (1,358 − 321 = 1,037).
- An amNY centenary article says the city issued 1,021 and later 1,031, based on death certificates. This is a popular account and I did not verify it.
- The 1920 *Encyclopedia Americana* entry held in `raw/` gives about 1,800 aboard, attributes 938 deaths to the Steamboat Inspection Service and 1,031 to the police. It is a late tertiary summary.
- No German-language scholarship reconciling these counts surfaced. No openly available 1904 Charities report or printed Commission report surfaced (the Charities volume found covers 1903). This is not evidence that none exist.

None of these overturns the thesis, which leaves the toll open. §6 of `en.md` states the main alternative (different dates or groups) fairly and discloses the selective search.

**Not checked:** the printed 1904 Commission report; the 1904 Charities annual report; Luc Sante, *Low Life*; the text of *Ship Ablaze*; the full Daniel article; police, parish or city registers. `scripts/check_quotes.py` and `scripts/validate_project.py` are not in the sealed copy and were not run.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type Accurate?** YES — Type C, a comparison of parallel counts.
- **Confidence Tier Conservative & Accurate?** YES for 0.2.2 — the evidence is direct, and the verbatim source text missing in 0.2.1 (D1) is now recorded.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — the German-language memorial (P04), with survivor testimony.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — S01 and S02.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — `author-claimed`, `DIRECT-PRIMARY`.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES for 0.2.2 (D4 resolved). P02 and P05 report on the same federal inquiry and should not be read as independent counts; the text does not claim they are.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — `README.md` and `en.md`.
- **No internal path or rework-note leaks in `drafts/`:** confirmed by text search.

---

## 7. Defects Found in 0.2.1 (all resolved in 0.2.2)

### D1 (MINOR) — `DIRECT-PRIMARY` without verbatim text for P01 and P03
- **File:** `drafts/sources.yaml` (P01, P03); `drafts/claims.yaml` C01 and C03, `confidence_tier: "DIRECT-PRIMARY"`.
- **Problem:** Neither entry has a `verified_excerpt_original`, and no file in `drafts/` quotes either source. `METHODOLOGY.md` defines this tier as requiring verbatim original-language text. C03 rests on P03.
- **What the sources say:**
  - P01, p. 23: "Taking the figures from the finally revised list submitted by the New York Police Department, the following table is obtained:"
  - P03, p. 338 (spaces inside the printed quotation marks closed up): "I would further state, that the list of persons classified as “missing,” and containing the names of ninety-three persons, and who are positively known to have been on board the steamer General Slocum, at the time of the disaster, have not returned to their homes, and can be considered as having also perished, and which number added to the list of names, classified as “dead,” would increase the list of “dead” to a total of 1031 persons, and which would probably represent the entire actual mortality of the disaster."
  - P03, p. 339: 938 dead, 93 missing, 179 injured, 236 uninjured.
- **Smallest fix:** Add these two passages as `verified_excerpt_original` for P01 and P03, noting that line breaks are joined.

### D2 (MINOR) — S05 has no persistent identifier or snapshot
- **File:** `drafts/sources.yaml` S05 (and `drafts/sources.md`): `persistent_id: "ISSN 1551-5486 (print), vol. 65, no. 3, pp. 99–113"`, `snapshot_url: null`.
- **Problem:** An ISSN identifies the serial, not this article or scan. The Wayback availability query returned no snapshot on 2026-12-27. `METHODOLOGY.md` §3.2 requires one or the other for every online citation.
- **Smallest fix:** Record an article-level stable identifier, or a snapshot of the consulted URL. If neither is appropriate for a third-party scan, cite the print article by its full locator, drop it as an online citation, and keep the access URL only in `notes`.

### D3 (MINOR) — The cited source for 1,342 is not disclosed
- **File:** `drafts/manuscripts/en.md` §2: "Each lead gives an estimated 1,021 deaths among 1,342 people aboard." (also `claims.yaml` C01 `mainstream_contrast`).
- **What the source says:** In M01 line 24 and M02 line 55, that sentence carries a citation to Luc Sante, *Low Life* (2003), p. 16. The draft's "110 more" depends on 1,342, but readers are not told the entries cite a book that the study did not check.
- **Smallest fix:** Add after the quoted sentence: "Both leads cite Luc Sante, *Low Life* (2003), p. 16, for it. This study did not inspect that book and has not traced the origin of 1,342."

### D4 (MINOR) — A dating clue for the police report is missing
- **File:** `drafts/manuscripts/en.md` §4: "The printed report gives no submission date." and §6: "The connection between that particular list and Schmittberger’s summary remains open."; `drafts/sources.yaml` P03 `notes`.
- **What the sources say:** The scanned copy's copyright page (n9) carries a Library of Congress stamp, "Two Copies Received SEP 26 1904". So the printed police text is earlier than the Commission's October 8 report, which says it used a "finally revised list".
- **Smallest fix:** Add after the §4 sentence: "The scanned copy carries a Library of Congress receipt stamp of September 26, 1904, so this text is earlier than the Commission’s October 8 report, which cites a “finally revised” police list. Whether revision explains the differences is unknown." Mirror it briefly in the P03 note.

---

## 8. Re-check of Version 0.2.2 (2026-12-27)

**Scope and integrity.** All 162 files pass `shasum -c` against the regenerated manifest (manifest SHA-256 `1db8e29366d375bda1c747d816dc214dbe69c62e30fda4bcaac59dd76e30412e`). I reverse-applied `REVISION.diff`, with zero fuzz, to a temporary copy of `drafts/` and `raw/`. The result reproduces the audited manifest hash `ceb84cd6…6d4` given in the header. So the diff holds every change: `claims.yaml`, `manuscripts/en.md`, `meta.yaml`, `sources.md`, `sources.yaml`.

**New quotations**

| Quotation | Compared against | Match? |
| :--- | :--- | :---: |
| `sources.yaml` P01 `verified_excerpt_original` | P01 p. 23: PDF text (exact string) and page image | YES |
| `sources.yaml` P03 `verified_excerpt_original` (full sentence) | P03 p. 338 page image (n389), words and punctuation; OCR cross-check | YES; the stated line joins, hyphen and spacing changes are accurate |
| `en.md` §4, “finally revised” | P01 p. 23 | YES |

**New statements**

- Both English leads cite Luc Sante, *Low Life* (2003), p. 16: confirmed in M01 line 24 and M02 line 55.
- Library of Congress receipt stamp of September 26, 1904: confirmed on the P03 copyright page (n9). It precedes the Commission report dated October 8. The draft leaves open whether revision explains the differences, which is the correct limit.
- Added locators (P03 n9; P01 title page i and p. 23, PDF pages 1 and 30): correct.
- S05 is now a print citation with author, title, journal, volume, issue and pages. The scan URL is kept only in `notes`.

**Defect status**

| Defect | Status |
| :--- | :--- |
| D1 verbatim text for P01 and P03 | Resolved |
| D2 S05 persistence | Resolved |
| D3 Sante citation disclosed | Resolved |
| D4 police report dating | Resolved |

**Consistency.** The three YAML files parse. `sources.md` and `sources.yaml` agree. §4 and §6 of `en.md` agree. The version is 0.2.2 and no rework-history note was added.

**Non-blocking.** `sources.md` still gives PDF page numbers for S05 but no longer links the scan; the link is in `sources.yaml`. `check_quotes.py` and `validate_project.py` are not in the sealed copy. Run both before promotion, including the validator's handling of S05's null `canonical_url`.

**Independence premise, to be confirmed before promotion.** Independence was checked against the three models listed in `meta.yaml` (Google and OpenAI). The sealed folder does not record which model or tool applied the 0.2.2 edits. This verdict assumes it was one of those listed, or a non-AI edit. If an Anthropic model wrote or applied any part of the revision, it must be added to `ai_provenance.drafting_models`, this `PASS` does not satisfy the cross-company rule, and a verifier from another company is required.

**Final Verdict:** PASS
