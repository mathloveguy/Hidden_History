# Independent Adversarial Verification Report: 1904-head-tax-working-time

- **Study slug:** `1904-head-tax-working-time`
- **Round:** 2
- **Audit Date:** 2026-12-29
- **Draft Version Audited:** 0.2.2; minor revisions re-checked in 0.2.3
- **Drafting Model(s):** OpenAI GPT-6 (Codex), the only model listed in `drafts/meta.yaml` `ai_provenance.drafting_models`
- **Verifier Model:** Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic
- **Final Verdict:** `PASS`

> **Isolation:** Separate session. The verifier did not draft, rework or internally review the study. Only the rule files, template, `drafts/`, `raw/` and live public pages were used. No earlier report or drafting note was opened. The verifier's company (Anthropic) differs from the drafting company (OpenAI).

- **Review Inputs:** 48 files hashed at intake (manifest in section 8; SHA-256 of the manifest text `7e250ff138caf66b88c5d0c02f2907af7c026345bf1be2355feaf9937f775225`); re-hashed at close: all unchanged; no files were added to `raw/` or `drafts/`.

## 1. Executive audit summary

Every quotation checked against page images matches, and all 44 rows of the calculation table and all 34 arrival rows reconcile. The core findings survive: the fact sheet's two months implies $250 a month, no examined rate reaches it, and only entries 9, 12, 24, 26 and 27 give a repayment horizon. The defects are bounded wording and disclosure faults, chiefly that the study drops the word "many" from two teaching accounts that it compares. None changes a figure, a quotation or a core claim. Required items are listed in section 7.

## 2. Source matrix

"Raw" means the saved copy. "Size match" means a live header request returned the same byte length as the saved copy; content was not compared byte for byte.

| ID | Accessible | Metadata | Locator supports | License safe | What was opened and notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| P01 | YES | YES | YES | YES | Raw gallery images i-33325-001/002 (pp. 105-106). Live page answers. |
| P02 | YES | YES | YES | YES | Raw images i-30828-001/002. Live page answers. |
| P03 | YES | YES | YES | YES | Raw PDF pp. 15, 72-75 as images; title, submission as text. Size match. |
| P04 | YES | YES | YES | YES | Raw PDF pp. 95-96 as images; pp. 1, 92 as text. Size match. |
| P05 | YES | YES | YES | YES (brief quotation) | Raw pp. 1, 3-6 as images. Size match. |
| P06 | YES | YES | YES | YES | Raw PDF p. 220 as image; title as text. Size match. |
| P07 | YES | YES | YES | YES | Raw front page and column crop. Size match. |
| P08 | YES | YES | YES | YES | Raw PDF pp. 157-158, 162-164, 187 as images; pp. 7, 165 as text. Size match. |
| P09 | YES | YES | YES | YES | Raw PDF pp. 153, 158, 160, 161, 618 as images; pp. 11, 615 as text. Live request only returned a redirect. |
| S01 | YES | YES | YES | YES (citation only) | Raw article text pp. 101, 105-106, 109; p. 106 also as image (note 18 marks the wage sequence). Live article page answers. |
| S02 | YES (raw) | YES | YES, with defect R4 | YES (citation only) | Raw PDF pp. 134-135, 367 (p. 367 also as image). Live host did not answer; not retried. |
| S03 | YES | YES | YES, see R5 | YES (citation only) | Raw PDF text pp. 1, 9 and Table 1. Size match. |
| M01 | YES | YES | YES | YES (citation only) | Raw text and p. 1 image. Size match. |
| M02 | YES | YES | YES, with defect R2 | YES (citation only) | Raw pp. 30, 63 as text, p. 31 as text and image, p. 2 copyright. Size match. |
| M03 | YES | YES | NO as characterised (R1) | YES (citation only) | Raw printed p. 6 as text and image. Size match. |
| M04 | YES | YES | YES | YES | Live page fetched: Fact Sheet sits between the CD Hoy story and the quote sheet. |
| M05 | YES | YES | YES | YES (no article text) | Raw HTML and live fetch of revision 91374372; reference 3 marked permanently dead. |

## 3. Quotation audit

All compared with page images unless stated.

| Quotation (location) | Source | Match | Note |
| :--- | :--- | :---: | :--- |
| Commencement, English (translations) | P01 p. 105 | YES | |
| Commencement, French (en.md 2, translations) | P02 p. 105 | YES | Rendering is faithful. |
| "a tax of five hundred dollars ... such payment" | P01 p. 106 | YES | Exemption lead-in retained. |
| "un droit de cinq cents piastres ... obligation" | P02 p. 106 | YES | |
| "Surface hands (white)"; "(Chinese)" | P06 H 206 | YES | 2.50 and 1.00, 10 hours each. |
| "from $25 to $40 a month with food"; "for the same services, $60 to $70" | P03 p. 71 | YES | |
| "$2.50 ... only $1 was received" (1908) | P03 p. 71 | YES | No "a day". |
| "$2.50 a day ... only $1 was received" | P04 p. 95 | YES | |
| "thirty-five Chinese" | P03 p. 13 | YES | |
| "The seventeenth came out under circumstances exactly similar." | P03 p. 72 | YES | |
| "The thirty-fourth had had a laundry for four years in Montreal." | P03 p. 73 | YES | |
| "the statements of thirty-three Chinese" | P04 p. 96 | YES | |
| "He expected to be able to pay back the $500 in four or five years." | P03 p. 72 | YES | |
| "A cousin in China gave me ... pay him back." | P07 p. 1 | YES | |
| "Only three of the twelve ... promises of work." | P07 p. 1 | YES | |
| "I make a bargain when I see my cousin" was the favorite reply. | P07 p. 1 | YES | |
| "My father sold a piece of land." | P05 p. 3 | YES | Speaker Quan; prompt names both sums. |
| "Deduct three months wages for winter" | P09 p. 366 | YES | |
| "Chinese are paid for actual time worked only ... $75 per month." | P08 p. 140 | YES | |

## 4. Claim audit

| Claim | Supported | Translation | Counter-evidence checked | Recommended status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| C01 | YES | YES | YES | verify | Assent 10 July 1903, force 1 January 1904. |
| C02 (core) | YES | N/A | YES | verify after R1, R5 | $225 and $43 from p. 366; Gray's $45 confirmed on p. xi; season sums 164.18, 98.30, 75.00, 84.93 and person-years 32, 14, 14, 9 confirmed; $239 confirmed on Kim p. 9, not replicated. |
| C03 | YES | N/A | YES | verify | 35, 34, 33, the dots and the added daily unit confirmed. |
| C04 (core) | YES | N/A | YES | verify after R2 | All 34 entries reread; five horizons; only no. 9 pairs $500. |
| C05 | YES | N/A | YES | verify | $15 a month concerns Hong Kong; $500, about $200 and land sale confirmed. |

## 5. Counter-evidence and prior work

Web searches were run in English, French and Chinese. These are search-result summaries unless a page is said to have been fetched.

- The Canadian Encyclopedia (English and French), the Canadian Museum for Human Rights and a British Columbia government page give about two years' wages. A Library and Archives Canada page was summarised as more than a year. These agree with the study's direction; it claims no novelty for "two years".
- No published discussion of the fact sheet's "two months" wording was found. This is not evidence that none exists.
- Royal Alberta Museum, "Chinese Head Tax: George Yee's Story" (fetched): a $500 debt paid off in 13 years, by 1936, for an arrival apparently in 1923. It is outside the study period and does not contradict the statement that the five 1907 plans record no outcome. Optional: mention it in Limits, since it is a longer completed repayment than any 1907 forecast.
- Quan, P05 p. 4, says he had saved enough for a trip to China by 1918. It says nothing about repaying the land. Optional nuance.
- Exhibit 52 and the other rates give no support for $250 a month.
- Kim's own Table 1 gives a higher pooled earnings figure (R5).

## 6. Calibration, copyright, ethics and tone

- **Finding type C:** acceptable (parallel accounts, numerical discrepancy).
- **Confidence tier DIRECT-PRIMARY:** acceptable. The monthly-rate test and arrival count rest on inspected primary pages. "About two years" also leans on an unreplicated working paper (Tier 3), which the text discloses.
- **Affected side:** Appendix C (signed by Huang Sic Chen) and Quan's interview are used; the lack of contemporaneous Chinese-language testimony is stated.
- **Abstract-only or metadata-only sources:** none.
- **Project tier equals weakest core claim:** YES.
- **Source criticism:** adequate for Gray, King, Yip Sang's interest and the newspaper.
- **Copyright and media:** no full texts, scans or images in `drafts/`; short quotations only.
- **Living persons and sensitivity:** no defamation risk seen; historical racial labels are quoted or framed as source classifications.
- **Tone:** calm and non-polemical.
- **AI notice:** present in the draft README and edition.
- **Internal path leaks in `drafts/`:** none found by text search.
- **Not run:** `check_quotes.py` and `validate_project.py` are not among the inputs; PDF and TeX editions do not yet exist and were not audited.

## 7. Required revisions (all bounded)

**R1. The magazine's duration for $500 is blurred.** Locator: `en.md` section 2, "A useful check ... the larger sum is described in years"; `sources.yaml` and `sources.md` M03 note; `claims.yaml` C02 `mainstream_contrast`. Evidence: M03 p. 6 reads "$500 (many years' wages)". This is not "about two years", yet the article is offered as a check without saying so. Smallest fix: replace "described in years" with "called 'many years' wages', a looser and apparently longer measure than the backgrounders' about two years"; add the same words to the C02 contrast.

**R2. "Many years" becomes "several" or "years".** Locator: draft `README.md`, At a glance row 3, "Several years to repay [M02] [M05]"; `en.md` section 2, "the years needed to service loans". Evidence: M02 p. 31 reads "needed many years to pay off the loans". M05 gives three to five. Smallest fix: row label "Many years [M02]; three to five [M05]" and "the many years needed".

**R3. King's judgment is softened, and the draft README summary is unintelligible in one paragraph.** (a) Locator: `en.md` section 1, "little prospect of recovery"; README summary, "judged recovery unlikely even after years of work". Evidence: P03 p. 71, "no hope of being able to recover, even after many years". Fix: "no hope of recovery even after many years", as section 4.1 already has. (b) Locator: README executive summary, second paragraph. "Only three of twelve" appears although the twelve are never introduced. Fix: open the newspaper sentence with "A November 1907 newspaper account of twelve arrivals put a four-year story in a single voice."

**R4. Speaker of the $15 and $30 figures.** Locator: `en.md` section 4.1, "he gives $15 and $30 per month ... names neither the merchant". Evidence: S02 pp. 125-126 attributes both figures to an unnamed merchant said to have told King; no merchant is introduced in the study's sentence, so the figures read as Satzewich's own. Smallest fix: "he reports that an unnamed merchant told King that monthly cannery wages rose from $15 to $30". In the next sentence write "does not name the merchant".

**R5. Adjacent figure in the earnings source is not disclosed.** Locator: `en.md` sections 4.1 and 6; S03 record. Evidence: Table 1 of the same working paper gives mean annual earnings of $412.2 for China-born men aged 18 or over, pooling the 1901, 1911 and 1921 censuses, against the $239 for 1901 quoted on p. 9. At $412.2, $500 is about 1.21 years. Smallest fix: one sentence saying so and why the 1901-only figure is preferred (the pooled figure includes later censuses).

**R6. Garbled method sentence.** Locator: `en.md` section 3, "We compared the English and French statutory images at Pier 21 with a provincial mining report, ...". Evidence: the statutes are not compared with the mining report. Smallest fix: "We compared the English and French statutory images at Pier 21 with each other. We also read a provincial mining report, ..." and make the list the object of "read".

The verifier must recheck the exact diff before `PASS`.

## 8. SHA-256 manifest of inputs at intake

```
5d0d507e3155859e4b289573e0998a38e8e528dafcb2345798de53bd8650aeb8  ./AGENTS.md
99e48810a1bb0689eb7ddec1eb3405fcaad2ba06fdc3eeed0afc873dc4d6f4b4  ./METHODOLOGY.md
47899ae15e9a221d7ff0946b572ca288e050ad4480e03f91a4e35a492c3130d3  ./WORKFLOW.md
af718b8c32da86afbc3e889d60752fee471c79d7325cdc15680a0613b56e7a74  ./drafts/README.md
619f7aff88b20f95fce4f2ca3965fb09e336f18342feec14967f395edacdfe94  ./drafts/claims.yaml
ec33b75a994f80d7b929608457eec024b3995e63071d3b4db99ae2379f97ea32  ./drafts/evidence/ATTRIBUTION.md
e7a86bf0e2067633c70cde8decd1f1b376144070bf44f0a51de5481bc670b210  ./drafts/evidence/arrivals.csv
7c52979e6a080bd89cb10bbc50c9f07e8451d948a49618a9a467382212012df7  ./drafts/evidence/working-time.csv
b9fa376423c8ae3043cc1cd1be187eb8f87f9e57dcffc35950c05374a6daa4ed  ./drafts/manuscripts/en.md
e03a39f02d90919d75a86f9876eaf1d40813664f1e0c1bcf39307274a4cad5cb  ./drafts/meta.yaml
2daed4aa1796b4659d3baee93b793a1d19c1a88a6712b46fe34161f0d591cb18  ./drafts/sources.md
e089c6ad7577699fba5b0b744797d5eb038966444a276f5236a02d6c221d8675  ./drafts/sources.yaml
47e707be5135e98def874cef867f6594bba0fdde36246c9ecf55710b70fd547f  ./drafts/translations/P01.md
a69c11bf685fdc4703d5ffa8bb9b952c09aaef44c71c3e8e557388e5133e9a36  ./raw/bc-background-pdf30-31.txt
891bdf4cbf790f9d40a174223661fe7e7ebb4ed3a52d5593cabe9661b1e7c779  ./raw/bc-background-pdf63-64.txt
a0f6f3729d4c067208e22429a7cc001cf4e9274135650d3727769029c9f4dc06  ./raw/bc-background.pdf
9c4b19f846b784e9f9c1638e5f498ddfc4100220c94955c7ea8eeee546063d7b  ./raw/canning.pdf
c632f7d413eedf111d6ac2110b419986c3ec3fe9d6fcd94656b726c5a102ec75  ./raw/canrefs.html
ba8a156ea0135c17e75ce7362426d81453e15e82b65068541494853b5b257361  ./raw/charlie-pdf3.ocr-eng.txt
fbf6c3ee2c8498c2cdd537af1271c1eb7feb59ea8451888af4ede60df8abc42a  ./raw/charlie.pdf
069b448e0045d044b43ee35230c5b63b99e814f6d7a995fed7cc70d07c9bcba4  ./raw/commission1885.pdf
5c7d3259d0e5194a24b79fd3e39bb5dcaabbe948b98b93ef1a24de536d7f76f5  ./raw/commission1902.pdf
c21790f6f6a62febf54cd3e506973fa8c874afee91d9c17bcb65d09f31dd3ed8  ./raw/fact1885.pdf
c262c4a7af5665efb42b52b60ed1cacb8126c7fe577b4dbf70645530f0524120  ./raw/fact1885.txt
57a5f6f36f902f58c3839264e7320d63c2d265d7c20f757939b1c635c98c4e31  ./raw/gr9.html
0ebdb5972a8eaa2d296ed283e2a3302344d694d1220a23513e421640e6562094  ./raw/history-kay.pdf
b7e590430da1989e0f69bbba85aabd8a0f7dce57d9bdae5d2b3bb4113e5fdd8a  ./raw/history-kay.txt
a0be8dbf43d2b667c652701845983786c863e87bf44412b9323571c90609ff8e  ./raw/i-30828-001.jpg
cf93ca365057e9a03a73d74b33c62b13670332a2a5537eff6c52e762c4de93de  ./raw/i-30828-001.ocr-eng.txt
4f35112301b61bf6a5f63096f99fcdc0e32f6c968c2147253bce871e541d76d4  ./raw/i-30828-002.jpg
7bb628e3f1f1340bc94da2c208b7734f54382949ef6010b626ebd6b71a14f9bb  ./raw/i-30828-002.ocr-eng.txt
1ca838da422fd9798fcb44963bc9fd653e80a20fec74b4025bd8923a38ab468b  ./raw/i-33325-001.jpg
adf1d3c797595edde9288b4b550f338aed111159fdcd75783ed3ebeda1bfea47  ./raw/i-33325-001.ocr-eng.txt
e441885088b03d8c5568558d06f8500439c582be6bf160035334a5e4fdc46486  ./raw/i-33325-002.jpg
bef35047c6976bb054226b9fd85ad988ca772f808abd5708768e91aabc04a44b  ./raw/i-33325-002.ocr-eng.txt
25abfae19ab0e930015f64d3c538d452e9fb282f714ee368a9217454c04c5382  ./raw/kim.pdf
44c4e94abc845d25b03f3f800c6875c7aceedc6db398f13d9cb0286ebc00ece2  ./raw/king-ia-pdf69-75.txt
a283263e1dfa27a3dfc7722733b8a252d4333a3e71278ec17f02a143e82a5d1a  ./raw/king-ia.pdf
6889bf5846474338aa8dc296d920921f000cd47a81f17674a4526a9b9728e8c9  ./raw/labour-ia-pdf92-96.txt
e2c7cec28c00ded58f66a6744890a3a5c9865055ddeb79a595c20830cd9cbbd4  ./raw/labour-ia.pdf
5c85160191a9907f2f56529bdd5b7056f3124d0e5d76b90d6324d28a9048418f  ./raw/mines1903-pdf219-221.txt
a6e38aa30fe514a5ec66758e2b0cf6b7c5345f132b1d335e038530b432c5bbe8  ./raw/mines1903.pdf
b745a1d51690eae4cd2db4a24e6346f360edf88a2d4eca055b975d1a9d9f40b7  ./raw/nov12-pdf1.txt
f88f5df843f8b4e82379709c2f95035072a7c49fd247536c353233c84cd8ba13  ./raw/nov12.pdf
082c6624e715c37e19f4ac2ce667bbcb17de183085590029e57ccb0a625dd2af  ./raw/satz.html
3fd6687a085daaad3afe8b7145920c153e3f660f77bc2cbb2de9a2cb91770f94  ./raw/satz.pdf
5197f78ac18fddf1e54ac497508642a6f899aa00ab9e72ef6be4d69ad3eab8a3  ./raw/zh-rev.html
ad669e23845e2e42c1b6d9e079821cfea8b548d8fb33a29e3d60c28f8258afc4  ./templates/workspace/VERIFICATION_REPORT.md
```

**Verdict before revisions:** PASS WITH MINOR REVISIONS

## Re-check of minor revisions

**Date:** 2026-12-29. **Version re-checked:** 0.2.3, applied by the drafting model, OpenAI GPT-6 (Codex), as reported by the coordinator. It is already listed in `ai_provenance.drafting_models`. Sections 1-7 above describe version 0.2.2.

**Scope:** every changed line between 0.2.2 and 0.2.3. The supplied difference file has the same changed lines as an independent comparison of the two folders. Six files changed: `README.md`, `claims.yaml`, `manuscripts/en.md`, `meta.yaml`, `sources.md` and `sources.yaml`. The evidence tables and parallel text are unchanged. No change falls outside R1-R6 and the version number. The three YAML files parse. The intake files of section 8 are unchanged.

| Item | Result | Accuracy check of the new wording |
| :--- | :---: | :--- |
| R1 | Resolved | M03 p. 6 gives "many years' wages" for $500. The comparison with "about two years" is suitably hedged. Carried into `en.md`, the C02 contrast and both M03 notes. |
| R2 | Resolved | M02 p. 31 says many years to repay the loans; M05 gives three to five. |
| R3 | Resolved | "No hope ... even after many years" agrees with P03 p. 71. The newspaper's twelve arrivals are now introduced, in agreement with P07. |
| R4 | Resolved | S02 pp. 125-126 attributes the rise from $15 to $30 to an unnamed merchant who is said to have told King. |
| R5 | Resolved | S03 Table 1, p. 31: $412.2, China-born men aged 18 or over, pooled 1901, 1911 and 1921 censuses; 500 / 412.2 = 1.21. The added locator is correct. |
| R6 | Resolved | The sentence now separates the bilingual statute comparison from the other records read. |

No defect remains that blocks a pass. The source, quotation and claim findings above otherwise carry over, and both core claims (C02, C04) are supported as revised. Only status fields, dates and audit notes may change from this point without a further verifier check.

### SHA-256 manifest of version 0.2.3

```
bcb616791bcc8fb8255dacd4863cc3ac42c245435abcda4d6860c1d76b645910  drafts_revised/README.md
d4e99c9414fb67bd9a974b8e6821f92ae5c7cd5eb2d8aaf5cfd140b03f284e8d  drafts_revised/claims.yaml
ec33b75a994f80d7b929608457eec024b3995e63071d3b4db99ae2379f97ea32  drafts_revised/evidence/ATTRIBUTION.md
e7a86bf0e2067633c70cde8decd1f1b376144070bf44f0a51de5481bc670b210  drafts_revised/evidence/arrivals.csv
7c52979e6a080bd89cb10bbc50c9f07e8451d948a49618a9a467382212012df7  drafts_revised/evidence/working-time.csv
836a8cc823c0110a154e454ea533718e2a93bf34a0a603507eff0f65c4fdf591  drafts_revised/manuscripts/en.md
2bf246b8568cb69e098df9f174b492156a146147e681d8aaff8e7b5bb3b48c77  drafts_revised/meta.yaml
dafcc435f80bec94e2dcd76bdb5f09e07a818899f3259b977546783f0e37599d  drafts_revised/sources.md
2f7dd70569eef8869d801fc81b7256f95fbf9c1b8739075ddad055424e84e575  drafts_revised/sources.yaml
47e707be5135e98def874cef867f6594bba0fdde36246c9ecf55710b70fd547f  drafts_revised/translations/P01.md
```

**Final Verdict:** `PASS`
