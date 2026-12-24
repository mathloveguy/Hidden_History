# Independent Adversarial Verification Report — `1839-coringa-cyclone-death-toll`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent in a fresh isolated view using only `workspace/1839-coringa-cyclone-death-toll/drafts/`, `workspace/1839-coringa-cyclone-death-toll/raw/`, and independent web searches. No prior verification reports (`VERIFICATION_REPORT.r1.md`), project notes (`BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`), scripts, other workspace folders, `plans/`, or `human_action_requests.md` were opened. Neither `chroniclingamerica.loc.gov` nor `www.loc.gov` was requested.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `v0.1.1` (`meta.yaml`, `README.md`, `manuscripts/en.md`, `claims.yaml`, `sources.md`, `sources.yaml`)
- **Drafting Model(s):** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic (initial draft 0.1.0; round-1 minor revisions, internal pre-publication edits, counter-evidence pass and internal check of it 0.1.1)`
- **Verifier Model:** `Gemini Helium (Medium), Google`
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

Version `0.1.1` of `1839-coringa-cyclone-death-toll` is rigorously bounded, conservatively calibrated, and thoroughly evidenced. All 39 files in `raw/` passed SHA-256 verification against `raw/SHA256SUMS.txt`. Every single one of the 9 sources in `sources.yaml` (`P01`–`P03`, `S01`–`S04`, `M01`–`M02`), every verbatim quotation (including surrounding lines before and after ellipses/cuts), and every claim (`C01`–`C06`)—including the revised core claim `C04`—was audited directly against the stored high-resolution page scans and API JSON snapshots. No fabricated citations, altered quotations, or overclaimed conclusions were found. The manuscript honestly marks the 300,000-death hypothesis as *unsupported, not disproved*, transparently notes the non-independence of `S02` (p. 1129) and `S03` (p. 282), leaves `S02`'s anomalous "1837" date unresolved between 1832 and 1839, and flags the absence of contemporary Telugu records and official final returns.

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

All `raw/` SHA-256 hashes verified `OK` (`shasum -a 256 -c raw/SHA256SUMS.txt`, 39/39 files).

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened (URL / file, date) & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | `raw/P01_p397_leaf0435.jpg`, `P01_p404_leaf0442.jpg`, `P01_p405_leaf0443.jpg`, `P01_p409_leaf0447.jpg`, `P01_p410.jpg` (2026-12-24). Public domain (1840). Covering report headed "Collector of Coringa" says "16th ultimo" and compares 1787 and 10 May 1832; Observations headed "Collector of the District of Rajamundry" say "16th instant" and give the feared minimum of five thousand. Separate unsigned account on p. 409 gives "more than 20,000", attributed at p. 410 to *Madras Herald, 27th Nov.* |
| `P02` | YES | YES | YES | YES | `raw/P02_titlepage_pagen5.jpg`, `P02_p222_leaf0542.jpg`, `P02_p223_leaf0543.jpg` (2026-12-24). Public domain (1840). Title page shows Vol. XXXI.—New Series (January 1840); running head on p. 222 shows `[MARCH,` 1840. Quotes *Spectator*, "Decembr 7" (exact spelling), citing a letter of the 29th with "ten thousand" from chance travellers; p. 223 states accurate computation was yet impossible. |
| `P03` | YES | YES | YES | YES | `raw/P03_issue_header_leaf0000.jpg`, `P03_p311_leaf0050.jpg` (2026-12-24). Public domain (1738). *London Magazine*, June 1738, p. 311 ("FOREIGN AFFAIRS, 1738"): reports Bengal hurricane of 11–12 Oct. 1737, 20,000 craft cast away, 300,000 souls said to have perished. Long s (`ſ`) normalized to `s` as disclosed. |
| `S01` | YES | YES | YES | YES | `raw/S01_titlepage_leaf0006.jpg`, `S01_p_xxxiii_leaf0046.jpg`, `S01_appA_p1_leaf0226.jpg`, `S01_appA_p2_leaf0227.jpg`, `S01_appA_p4_leaf0229.jpg` (2026-12-24). Public domain (title page prints `MDCCCLVI`). App. A p. 1 prints October 7 hurricane between 1648 and 1746 (year digit `3` broken/smudged, visually resembling `8`); p. 2 prints 1787 May 19 entry (20,000 people, 500,000 cattle, marked `H. B., p 171`) and footnote explaining `P. M.`/`H. B.`; p. 4 prints November 1839 entry (70 vessels, 700 people lost at sea, 6000 said to have been drowned on shore, no `P. M.`/`H. B.` mark). |
| `S02` | YES | YES | YES | YES | `raw/S02_titlepage_leaf0009.jpg`, `S02_p813_pagen824.jpg`, `S02_p814_pagen825.jpg`, `S02_p1129_leaf1141.jpg` (2026-12-24). Public domain (1885, 3rd ed., Vol. I). pp. 813–814 *s.v. Coringa* print May 1787 ("4000 in number") and "A similar catastrophe occurred in 1837, when 15,000 people and 100,000 head of cattle were destroyed". p. 1129 *s.v. Floods* prints Coringa entries under `1832` and `1839, December` (no Coringa entry under `1837`), giving "above 7000 people were drowned", "£100,000 worth of property destroyed on shore", "70 vessels were lost, with about 700 lives", and closes by crediting `Edye in Lond. As. Trans. 1835, ii. p. 342; Dr. Buist's Catalogue.` (Minor note: `sources.yaml` logs `accessed_date: "2026-12-24"` while `sources.md` logs `2026-12-23`, reflecting access across the two dates as pp. 813–814 were added.) |
| `S03` | YES | YES | YES | YES | `raw/S03_p81_n96.jpg`, `S03_p282_n297.jpg` (2026-12-24). Public domain (1885). Vol. II, App. XII, p. 81 gives 1832 ("The last great cyclone was in 1832. The sea broke in at Coringa, and destroyed a great number of men, cattle, and houses") followed by 16 November 1839 with no death figure. Vol. II, App. XLIV, p. 282 contains `1789, Coringa.`, `1787, Injaram.`, `1839, Coringa.` (no 1832 entry) and prints "More than 20,000 persons are said to have perished" in wording closely tracking `P01` p. 409. |
| `S04` | YES | YES | YES | YES | `raw/S04_p138_n163.jpg`, `S04_p143_n168.jpg`, `S04_p144_n169.jpg`, `S04_p211_n236.jpg` (2026-12-24). Public domain (1915). p. 138 quotes Sir Henry Montgomery's report of 18 March 1844, para. 30, on the May 1832 hurricane without mentioning deaths. pp. 143–144 describe the 1839 inundation ("loss of life and property was very great"; wrecked vessels carried "it was said, four miles inland") with no 1832 entry under sea inundations. p. 211 notes 1839 ("suffered severely") and pairs 1787 and 1832 ("twice (in 1787 and 1832) been nearly swept away by tidal waves"). |
| `M01` | YES | YES | YES | YES | `raw/M01_wikipedia_rev1358501662.json` and `M01_wikipedia_rightsinfo.json` (2026-12-24). CC BY-SA 4.0. Revision `1358501662` timestamped `2026-06-09T02:29:23Z`. Accurately quoted. |
| `M02` | YES | YES | YES | YES | `raw/M02_talk_rev1238818646.json` (2026-12-24). CC BY-SA 4.0. Revision `1238818646` timestamped `2024-08-05T20:59:57Z`. Accurately quoted. |

---

## 3. Quotation Audit (100% Coverage Required)

Every verbatim quotation across `manuscripts/en.md`, `README.md`, and `claims.yaml` was verified character-for-character on the corresponding high-resolution scan or API JSON file.

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §1 | `M01`, Lead | `raw/M01_wikipedia_rev1358501662.json` | YES | `"It killed over 300,000 people, making it the second-deadliest storm worldwide after the 1970 Bhola cyclone."` |
| `en.md` §1 | `M01`, Body | `raw/M01_wikipedia_rev1358501662.json` | YES | `"All 200,000 ships in the harbour were destroyed and houses were washed away."` |
| `en.md` §1 | `M01`, Body | `raw/M01_wikipedia_rev1358501662.json` | YES | `"an estimated 300,000 individuals inland and at sea"` |
| `en.md` §1 | `M02`, Death toll | `raw/M02_talk_rev1238818646.json` | YES | `"clearly uses wikipedia as a source"` |
| `en.md` §2 | `P01`, p. 405 | `raw/P01_p405_leaf0443.jpg` | YES | `"caused a very heavy loss of life, I fear, at least, to an extent of five thousand; including those from the number of vessels wrecked."` (Typography: scan has a space before `;`, standard 19th-century typesetting.) |
| `en.md` §2 | `P02`, p. 222 | `raw/P02_p222_leaf0542.jpg` | YES | `"who informed them that Coringa was now a desolate waste of sand, and that it was computed ten thousand persons had perished."` |
| `en.md` §2 | `P01`, p. 409 | `raw/P01_p409_leaf0447.jpg` | YES | `"It is said that more than 20,000 people have perished by this terrible hurricane, which lasted only five or six hours."` |
| `en.md` §2 | `P02`, p. 223 | `raw/P02_p223_leaf0543.jpg` | YES | `"The extent of the loss of human life it was yet impossible to compute with accuracy."` |
| `en.md` §3 | `S01`, App. A, p. 4 | `raw/S01_appA_p4_leaf0229.jpg` | YES | `"70 vessels and 700 people lost at sea, 6000 said to have been drowned on shore."` |
| `en.md` §3 | `S02`, p. 1129 | `raw/S02_p1129_leaf1141.jpg` | YES | `"above 7000 people were drowned"` and `"Dr. Buist's Catalogue"`. |
| `en.md` §3 | `S02`, pp. 813–814 | `raw/S02_p813_pagen824.jpg`, `S02_p814_pagen825.jpg` | YES | `"4000 in number"` and `"A similar catastrophe occurred in 1837, when 15,000 people and 100,000 head of cattle were destroyed; and the ships in the bay and on the stocks were swept far inland."` |
| `en.md` §3 | `S03`, App. XII, p. 81 | `raw/S03_p81_n96.jpg` | YES | `"and destroyed a great number of men, cattle, and houses"` |
| `en.md` §3 | `P01`, p. 404 | `raw/P01_p404_leaf0442.jpg` | YES | `"nothing in comparison with the present"`, `"equally disastrous"`. |
| `en.md` §3 | `S03`, App. XLIV, p. 282 | `raw/S03_p282_n297.jpg` | YES | `"More than 20,000 persons are said to have perished"` |
| `en.md` §3 | `S04`, pp. 143–144 | `raw/S04_p144_n169.jpg` | YES | `"very great"`, `"it was said"`. |
| `en.md` §4 | `P03`, p. 311 | `raw/P03_p311_leaf0050.jpg` | YES | `"300,000 Souls are said to have perished"` and `"It is computed that 20,000 Ships, Barks, Sloops, Boats, Canoes, &c. have been cast away."` (Long `ſ` normalized to `s` as disclosed in `sources.yaml`.) |
| `en.md` §5 | `P01`, p. 404 | `raw/P01_p404_leaf0442.jpg` | YES | `"of a like nature, and equally disastrous in its consequences"` |
| `en.md` §5 | `S01`, App. A, p. 2 | `raw/S01_appA_p2_leaf0227.jpg` | YES | `"supposed to have perished"` |
| `en.md` §5 | `S02`, p. 813 | `raw/S02_p813_pagen824.jpg` | YES | `"4000 in number"` |
| `claims.yaml` `C01`–`C06` | Various | Checked scans & JSON | YES | All inline quoted phrases match the corresponding source text verbatim. |

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A | YES | `ai-independently-verified` | `P01` (pp. 404–405, 409) and `P02` (p. 222) place the storm on the night of 16–17 Nov. 1839; `S02` p. 1129 anomaly ("December") disclosed. |
| `C02` | YES | N/A | YES | `ai-independently-verified` | Accurately frames Collector G. A. Smith's "at least" 5,000 as a feared minimum including wrecked vessels, with 1787 comparison noted in counter-sources. |
| `C03` | YES | N/A | YES | `ai-independently-verified` | Properly distinguishes hearsay/computed reports (10,000 from chance travellers; >20,000 in *Madras Herald* letter) from verified counts. |
| `C04` | YES | N/A | YES | `ai-independently-verified` | **Updated in `v0.1.1`:** Accurately pairs Buist's 1856 entry (`6,000` + `700`) and Balfour's 1885 *Floods* entry (`above 7,000` + `about 700`), transparently notes their probable non-independence alongside their differences (month, count, earthquake option, extent/value), and presents Balfour's *Coringa* article (`1837` / `15,000`) plus `P01`, `S03`, and `S04` evidence bearing both ways on whether `1837` stands for 1832 or 1839. |
| `C05` | YES | N/A | YES | `ai-independently-verified` | Appropriately scoped to inspected pre-1900 sources and calibrated as `PROVISIONAL-HYPOTHESIS`. Explicitly states the 300,000 figure is *unsupported, not disproved*. |
| `C06` | YES | N/A | YES | `ai-independently-verified` | Non-core comparison claim; accurately documents 1737 Bengal hurricane numbers in `P03` and `S01` while refusing to claim a proven transfer chain to 1839 Coringa. |

---

## 5. Adversarial Counter-Evidence Search

Independent web searches conducted on 2026-12-24 in both English and Telugu (`"1839 Coringa cyclone" "300,000" origin`, `"Coringa" "1839" "25 November" "16 November"`, `"Coringa" "1837" "15,000" "100,000" cattle`, `"1839" Coringa cyclone death toll peer-reviewed journal OR IMD`, `"Coringa" "1839" "300,000" "1737"`, and `కోరంగి తుఫాను 1839`):

- **Result:** No contemporaneous 1839–1840 primary source, official Madras return, or peer-reviewed historical study was located that independently substantiates a 300,000 death toll or the 25 November 1839 date. Virtually every popular English and Telugu article returned repeats the exact same cluster of figures (`25 November 1839`, `300,000`, `40-foot` storm surge, `20,000 vessels` or `200,000 ships`) echoing `M01`.
- **1837/15,000 figure:** No independent source was found corroborating a 1837 Coringa catastrophe with 15,000 dead and 100,000 cattle; Balfour's `1837` entry remains an isolated anomalous date, fairly handled in `en.md` §3 and `C04`.
- **Steelman check:** `en.md` §5 fairly steelmans the strongest case against the study (early/incomplete figures, Collector's "at least", 1787 comparison via `P01` p. 404 and `S01` App. A p. 2, lack of Telugu/Madras archival series, and uninspected modern web references).

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type A`/`B`/`C`) Accurate?** YES — `Type A` (archival/primary-source recovery) accurately describes the comparison of 1840 primary prints and 19th-century compilations against a popular reference account.
- **Confidence Tier Conservative & Accurate?** YES — `PROVISIONAL-HYPOTHESIS` matches the weakest core claim (`C05`), reflecting the absence of an official final return and Telugu-language sources.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — `en.md` §5 item 3 explicitly lists the Telugu searches performed and explains the resulting limitation.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — All 9 sources are `excerpt` or `full_text`; none are `abstract_only` or `metadata_only`.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — Both `meta.yaml` and `claims.yaml` (`C05`) are `PROVISIONAL-HYPOTHESIS` and `author-claimed` (ready to upgrade to `ai-independently-verified` at Stage 6).
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES — Non-independence (`S02`←`S01`, `S03`←`P01`) and hearsay wording ("I fear, at least", "It is said", "computed") are rigorously maintained throughout.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — `drafts/` contains only Markdown and YAML files; zero images or copyrighted full texts.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — Concerns 18th–19th century historical disasters and public archival/wiki texts only.
- **Tone Calm, Forensic & Non-Polemical?** YES — Neutral, measured, and scholarly throughout.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — Present in `drafts/README.md` (to be updated to reflect Round 2 `PASS` during Stage 6 promotion).

---

## 7. Required Revisions / Failure Defects (If Not Clean `PASS`)

None. (Non-blocking observation: `sources.yaml` records `S02` `accessed_date: "2026-12-24"` while `sources.md` records `(accessed 2026-12-23)`, reflecting initial vs. follow-up inspection of `S02` pages; no factual impact.)
