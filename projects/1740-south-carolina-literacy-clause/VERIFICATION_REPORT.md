# Independent Adversarial Verification Report — `1740-south-carolina-literacy-clause`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent in a fresh isolated view using only `workspace/1740-south-carolina-literacy-clause/drafts/`, `workspace/1740-south-carolina-literacy-clause/raw/`, `REVISION_0.1.1.diff`, `VERIFICATION_REPORT.r1.md` (earlier round), `AGENTS.md`, `WORKFLOW.md`, `METHODOLOGY.md`, `templates/workspace/VERIFICATION_REPORT.md`, and live external sources/web searches. No other project notes (`BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`) or unrelated folders were opened. Temporary working files were written solely to `/tmp/verify-sc-r2-gemini/`.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2 (Revision Check of `v0.1.1`)
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `0.1.1` (`meta.yaml`; `published_date: null`, `last_verified: null`)
- **Drafting Model(s):** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic (original draft and round-1 revisions)` (per `meta.yaml`)
- **Verifier Model:** `Gemini Helium (Medium), Google` *(Round 1: `Gemini Helium (XHigh), Google`; both cross-company against Anthropic Claude)*
- **Previous Round:** [VERIFICATION_REPORT.r1.md](VERIFICATION_REPORT.r1.md) (`v0.1.0`, `PASS WITH MINOR REVISIONS`, 2026-12-24)
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

This Round 2 revision check audited every line of `REVISION_0.1.1.diff` (covering `README.md`, `meta.yaml`, `claims.yaml`, `sources.md`, `sources.yaml`, `manuscripts/en.md`, and `translations/P01.md`) against the Round 1 required revisions, the preserved `raw/` scans (verified against `SHA256SUMS.txt`), and live Wayback Machine snapshots. All 7 items in Round 1 §7—including the colonial `"current money"` currency gloss, `P01`–`P04`/`P09`/`S01`/`S02`/`S04` metadata and locator cleanups, the 1803 (`No. 1811`) and 1820 (`No. 2236` s. VI) intervening statutes, the 1834 `s. I` internal drafting quirk and `s. III` scope, the `No. 670` `s. LIII` broad-construction clause, the `M01` link punctuation, Sarah Grimké's chronology cue, Ed. R. Laurens's 1832 remark, the standalone AI-research notice in `en.md`, and the optional high-value additions (`P10` engrossed act, `S05` Monaghan 2000, and `M07` Boundless citogenesis chain)—have been accurately applied. Every added or changed quotation matches the original page scan or archived text character-for-character (with line-end hyphen joins explicitly disclosed in `translations/P01.md`). Independent web searches confirm no new counter-evidence overturning `C01`–`C04`. One harmless summary shorthand in `en.md` §4.3 (omitting `"unless by unavoidable accident"` in the `No. 2236` s. VI return-from-banishment clause) is noted below and does not affect any claim. All automated checks (`check_quotes.py` and `validate_project.py --mode draft --check-git`) ran cleanly with every `FUZZY`/`UNMATCHED` item visually or textually resolved against `raw/`.

---

## 2. Round 1 Required Revisions Verification Matrix

| Round 1 §7 Item | Requirement | Status in `v0.1.1` | Rechecked Against |
| :---: | :--- | :---: | :--- |
| 1 | Add `"current money"` vs. sterling currency gloss (`translations/P01.md` & `en.md` §4.1) | **APPLIED** | `P08_leaf0107.jpg` (Dalcho p. 95 fn. `*`), `README.md`, `en.md` §4.1, `translations/P01.md` |
| 2a | Update `"title page not inspected"` on `P01`–`P04`; add `N°. 695` on `P02`; restore `Grimké` acute accent on `P02`, `P09` | **APPLIED** | `P01_leaf0007.jpg`, `P09_leaf0013.jpg`, `sources.yaml` / `sources.md` / `en.md` / `README.md` |
| 2b | Update `P01` `No. 702` locator to `pp. 417–419` (s. V begins p. 418) | **APPLIED** | `P01_leaf0442.jpg` (p. 418), `P01_leaf0443.jpg` (p. 419), `sources.yaml`, `en.md` §4.1 |
| 2c | Add purpose/audience source criticism to `P01`–`P04` `notes`; note `No. 1161` `"seventeenth day of May"` typo & 1751/1754 carve-outs | **APPLIED** | `P01_leaf0009.jpg` (`NOTICE`), `sources.yaml`, `sources.md` |
| 2d | Clarify `P05`/`P06` `Tier 1` applies to antebellum reception (`C04`), not `C01` | **APPLIED** | `sources.yaml`, `sources.md` |
| 2e | Cite or remove unused `S02` p. 167 locator | **APPLIED** (removed) | `sources.yaml`, `sources.md` |
| 2f | Note `S01` is a Vanderbilt Ph.D. dissertation and drops `"not exceeding"`/`"not more than"` on p. 166 | **APPLIED** | `sources.yaml`, `sources.md`, `claims.yaml` `C02` |
| 2g | Update `S04` (scan-checked pp. 13–14, title, next article p. 22, US PD since 2023, Woodson/SPG fn. 3 note) | **APPLIED** | `S04_leaf0020.jpg` (p. 13), `S04_leaf0021.jpg` (p. 14), `sources.yaml`, `sources.md`, `en.md` §2 |
| 3 | Note 1803 amendment (`No. 1811`, pp. 448–449) and 1820 act (`No. 2236` s. VI, p. 460) in `en.md` §4.3 & `claims.yaml` `C03` | **APPLIED** | `P01_leaf0472.jpg`–`473.jpg`, `P01_leaf0484.jpg`, `P01` OCR (`incendiary`/`circulat`) |
| 4 | Note `No. 2639` `s. I` `"imprisonment"` drafting quirk and `s. III` `"free white person"` / `"written and express order"` | **APPLIED** | `P01_leaf0492.jpg` (p. 468), `P01_leaf0493.jpg` (p. 469), `en.md` §4.2, `claims.yaml` `C02` |
| 5 | Add `No. 670` `s. LIII` broad-construction clause; note `M01` L11 trailing period; Angelina Feb. 1805 + Sarah `"about twelve"`; Laurens 1832 remark | **APPLIED** | `P01_leaf0439.jpg` (p. 415), `P09_leaf0013.jpg` (p. 5), `P09_leaf0020.jpg` (p. 12), `en.md` §6.1/6.2/6.4 |
| 6 | (Optional) Add citogenesis chain (`M05` → `M07` → `M06`), engrossed act `P10`, and Monaghan `S05` | **APPLIED** | `boundless_20170205.html`, `engrossed1740_wayback_teachingushistory.pdf` p. 14, `monaghan_aas_44525153.pdf` pp. 316–317, live Wayback URLs |
| 7 | Include standalone AI-research notice in `en.md` | **APPLIED** | `en.md` header note (to be updated to `ai-independently-verified` only at Stage 6) |

---

## 3. Source-by-Source Verification Matrix (100% Coverage)

Rows marked **[r1 carried over]** were audited in `VERIFICATION_REPORT.r1.md` and were unchanged in substance; rows marked **[r2 rechecked]** were directly inspected in this Round 2 session. `SHA256SUMS.txt` in `raw/` passed integrity checks (all lines `OK`).

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Review Basis & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | **[r2 rechecked]** Opened `P01_leaf0007.jpg` (title page), `P01_leaf0009.jpg` (`NOTICE`), `P01_leaf0439.jpg` (p. 415, s. LIII), `P01_leaf0442.jpg`–`443.jpg` (pp. 418–419, No. 702 s. V), `P01_leaf0472.jpg`–`473.jpg` (pp. 448–449, No. 1811), `P01_leaf0484.jpg` (p. 460, No. 2236 s. VI), `P01_leaf0492.jpg`–`493.jpg` (pp. 468–469, No. 2639 ss. I & III), and `statutesatlargeo07edit_djvu.txt` (`incendiary`: 0 hits; `circulat`: 3 hits matching No. 2236 s. VI and index). All metadata and locators accurate. |
| `P02` | YES | YES | YES | YES | **[r1 carried over + diff check]** Acute accent `Grimké`, `N°. 695`, and title page note verified in `sources.yaml`/`sources.md`. |
| `P03` | YES | YES | YES | YES | **[r1 carried over + diff check]** Title page note and legal-reference context verified. |
| `P04` | YES | YES | YES | YES | **[r1 carried over + diff check]** Title page note, 1751/1754 carve-outs, and `"seventeenth day of May"` typo note verified against r1 findings. |
| `P05` | YES | YES | YES | YES | **[r1 carried over + diff check]** `Tier 1` reception-vs-statute clarification accurate. |
| `P06` | YES | YES | YES | YES | **[r1 carried over + diff check]** `Tier 1` reception-vs-statute clarification accurate. |
| `P07` | YES | YES | YES | YES | **[r1 carried over]** Unchanged in `REVISION_0.1.1.diff`. |
| `P08` | YES | YES | YES | YES | **[r2 rechecked]** Opened `P08_leaf0107.jpg` (Dalcho p. 95, fn. `*`): confirms `"Paper Money, called Currency or Carolina Money. This was finally settled at seven for one sterling."` |
| `P09` | YES | YES | YES | YES | **[r2 rechecked]** Opened `P09_leaf0013.jpg` (p. 5: `Sarah, Nov. 26, 1792 ; Angelina, Feb. 20, 1805.`) and `P09_leaf0020.jpg` (p. 12: `"When Sarah was about twelve years old"`). Acute accent `Grimké` restored. |
| `P10` | YES | YES | YES | YES | **[r2 new / checked]** Rendered scan p. 14 of `raw/engrossed1740_wayback_teachingushistory.pdf` (17 pp., `/tmp/verify-sc-r2-gemini/p10_p14-14.png`): visually confirmed handwritten s. XLV at foot of p. 14 covers writing only, sets forfeiture of `"One hundred pounds Current money"`, and names no prison term. Live Wayback URL (`20150914191653id_`) resolved via HTTP `302` to `200`, `10443358` bytes (exact match to `raw/`). |
| `S01` | YES | YES | YES | YES | **[r1 carried over + diff check]** Vanderbilt Ph.D. dissertation note and p. 166 `"not exceeding"`/`"not more than"` omission note match r1 findings. |
| `S02` | YES | YES | YES | YES | **[r1 carried over + diff check]** Unused `p. 167` locator removed. |
| `S03` | YES | YES | YES | YES (citation only) | **[r1 carried over]** Properly marked `abstract_only`; unchanged in diff. |
| `S04` | YES | YES | YES | YES (cited only) | **[r2 rechecked]** Opened `S04_leaf0020.jpg` (p. 13 title: `EDUCATION OF THE NEGRO IN CHARLESTON, SOUTH CAROLINA, PRIOR TO THE CIVIL WAR`) and `S04_leaf0021.jpg` (p. 14 quote with fn. 3 to *An Account of the Endeavors...*, p. 15, reproducing Woodson's sentence omitting `"to write"` after `"taught"`). US PD (1927). |
| `S05` | YES | YES | YES | YES (citation/fair-use only) | **[r2 new / checked]** Rendered PDF pp. 8–9 (printed pp. 316–317) of `raw/monaghan_aas_44525153.pdf` (34 pp.). Live Wayback URL (`20251116114736id_`) returned HTTP `200`, `9117917` bytes (exact match to `raw/`). Properly flagged `Copyrighted (citation/fair-use only)`, `excerpt`. |
| `M01` | YES | YES | YES | YES (CC BY-SA) | **[r1 carried over + diff check]** Pound-sterling link, trailing period inside wikilink, Boundless (`M07`), and Span (2005) notes match r1 findings. |
| `M02` | YES | YES | YES | YES (CC BY-SA) | **[r1 carried over]** Unchanged in diff. |
| `M03` | YES | YES | YES | YES (CC BY-SA) | **[r1 carried over]** Unchanged in diff. |
| `M04` | YES | YES | YES | YES (CC BY-SA) | **[r1 carried over + diff check]** Note pointing to `P10` link verified. |
| `M05` | YES | YES | YES | YES (CC BY-SA) | **[r1 carried over]** Unchanged in diff. |
| `M06` | YES | YES | YES | YES (CC BY-SA) | **[r1 carried over]** Unchanged in diff. |
| `M07` | YES | YES | YES | YES (CC BY-SA 4.0) | **[r2 new / checked]** Parsed `raw/boundless_20170205.html` (L130–143, L253–255, L284–289): confirms `20 Nov. 2016` date, Wikipedia *Slave codes* source attribution, `"revised in 1739"` framing, and `"100 pounds and six months in prison"` bullet. Live Wayback URL (`20170205013548id_`) returned HTTP `200`, `90792` bytes (exact match to `raw/`). |

---

## 4. Quotation Audit (All Added/Changed Quotes in `v0.1.1`)

All unchanged quotes from `v0.1.0` are carried over from `VERIFICATION_REPORT.r1.md` §3 (where every quote was verified against live scans/API text). Below are **every** added or modified quotation in `REVISION_0.1.1.diff`, checked letter-for-letter including words immediately preceding and following any cut/ellipsis:

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §2 (`"prohibited enslaved people from learning to write and restricted their ability to read"`) | `M01`, rev `1388901772` L7 | `raw/M01_rev1388901772.wikitext` (r1 live API) | YES | Exact match (full phrase replaces shorter r1 excerpt). |
| `en.md` §2 (`"The wording of the law, however, is crystal clear: only writing was prohibited"`) | `S05`, p. 317, n. 17 | Rendered scan `monaghan-09.png` | YES | Exact match. Surrounding text confirms: *"It is worth noting that most modern scholars who discuss the South Carolina law of 1740 have interpreted it as a law that prohibits reading as well as writing. The wording of the law, however, is crystal clear: only writing was prohibited."* |
| `en.md` §4.1 & `translations/P01.md` (`"finally settled at seven for one sterling"`) | `P08`, p. 95, fn. `*` | Scan `P08_leaf0107.jpg` | YES | Exact match. Preceding words: *"This was"*. |
| `en.md` §4.2 & `translations/P01.md` Passage 5 (`"the same fine, imprisonment and corporal punishment"`) | `P01`, No. 2639 s. I, p. 468 | Scan `P01_leaf0492.jpg` | YES | Exact match (`punish-` / `ment` line-end join disclosed in `translations/P01.md`). |
| `en.md` §4.2 & `translations/P01.md` Passage 5 (`"free white person"`) | `P01`, No. 2639 s. III, p. 469 | Scan `P01_leaf0493.jpg` | YES | Exact match. |
| `en.md` §4.2 & `translations/P01.md` Passage 5 (`"written and express order"`) | `P01`, No. 2639 s. III, p. 469 | Scan `P01_leaf0493.jpg` | YES | Exact match (`or-` / `der` line-end join disclosed in `translations/P01.md`). |
| `en.md` §4.3 & `translations/P01.md` Passage 6 (`"any written or printed paper, with intent to disturb the peace or security of the same, in relation to the slaves"`) | `P01`, No. 2236 s. VI, p. 460 | Scan `P01_leaf0484.jpg` | YES | Exact match (`se-` / `curity` line-end join disclosed in `translations/P01.md`). Following words: *"of the people of this State"*. |
| `en.md` §4.3 (`"death is the penalty for circulating incendiary literature"`) | `M02` | `raw/M02_rev1382464923.wikitext` (r1 live API) | YES | Exact match (check_quotes.py flagged `UNMATCHED` only because `.wikitext` is not scanned as djvu text). |
| `en.md` §6.1 (`"via an amendment to its 1740 Negro Act."`) | `M01`, rev `1388901772` L11 | `raw/M01_rev1388901772.wikitext` (r1 live API) | YES | Exact match; trailing period explicitly noted as sitting inside the wikilink! |
| `en.md` §6.1 & `translations/P01.md` Passage 4 (`"be construed most largely and beneficially for the promoting and carrying into execution this Act, and for the encouragement and justification of all persons to be employed in the execution thereof"`) | `P01`, No. 670 s. LIII, p. 415 | Scan `P01_leaf0439.jpg` | YES | Exact match. |
| `en.md` §6.2 (`"about twelve years old"`) | `P09`, p. 12 | Scan `P09_leaf0020.jpg` | YES | Exact match. Preceding words: *"When Sarah was"*. |

*Automated quote check (`python3 scripts/check_quotes.py workspace/1740-south-carolina-literacy-clause/drafts`):* `EXACT=4, NORMALIZED=11, FOLDED=0, FUZZY=5, UNMATCHED=5 (total=25)`. Every `FUZZY` item is OCR noise (`imprison, ed`, `oaicn'lafed`, `loljG cori`, `not be`/`Nor`), and every `UNMATCHED` item is from Wikipedia wikitext (`M01`/`M02`/`M04`) or Monaghan's image-only PDF (`S05`); **all 10** were visually verified against scans/rendered PDFs/wikitext above or in Round 1.

---

## 5. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A (EN) | YES | `ai-independently-verified` | Strengthened by `P10` (engrossed act p. 14), `P08` p. 95 currency gloss, and `S05` (Monaghan 2000 p. 317 n. 17), while fairly citing `P01` s. LIII and `S02` p. 34 as nuance/counter-sources. |
| `C02` | YES | N/A (EN) | YES | `ai-independently-verified` | Now accurately notes `s. I` internal `"imprisonment"` drafting quirk, `s. III` scope (`"free white person"`, `"written and express order"`), and `S01` p. 166 dropping statutory maximums. |
| `C03` | YES | N/A (EN) | YES | `PROVISIONAL-HYPOTHESIS` / `ai-independently-verified` | `core: false`. Now accurately incorporates `No. 1811` (1803) and `No. 2236` s. VI (1820). Minor harmless shorthand in `en.md` §4.3: omits `"unless by unavoidable accident"` in the 1820 return-from-banishment death proviso. |
| `C04` | YES | N/A (EN) | YES | `ai-independently-verified` | `core: false`. Accurately adds Monaghan (2000) and her observation that most modern scholars discussing the law had read it as covering reading too. |

---

## 6. Adversarial Counter-Evidence Search

Independent web searches (`"South Carolina" "1740" "Negro Act" "only writing" "read" Monaghan scholarship` and `"No. 2639" "1834" "South Carolina" "teach any slave to read or write"`) corroborate the draft's exact framing:
- Specialist literacy scholarship (notably Monaghan 2000, now cited as `S05`) explicitly distinguishes writing from reading in the 1740 clause, while observing that many modern secondary references still conflate the two—making the draft's calibration (`narrative_target: popular_reference`, quoting `S05` n. 17 candidly in §1, §2, and §6.1) notably honest.
- No digitized pre-1834 South Carolina statute imposing a general ban on teaching a slave to read was found in `P01` OCR (`incendiary`: 0 hits; `circulat`: `No. 2236` s. VI only) or web searches.

---

## 7. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type C`) Accurate?** YES — side-by-side comparison of printed/engrossed statutes against popular reference accounts.
- **Confidence Tier Conservative & Accurate?** YES — `CORROBORATED-SYNTHESIS` matches both core claims (`C01`, `C02`).
- **Affected Side's Own Sources Used?** YES — `P07` (Daniel Alexander Payne, 1891).
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — `S03` (Rasmussen 2010).
- **Project Status and Tier Equal Weakest Core Claim?** YES (`C01`, `C02`).
- **Source Criticism Applied; Claims Not Stronger Than Sources?** YES — `P01`–`P06` now include explicit purpose, audience, and independence notes; `S05` scope limits disclosed (`pp. 316–317 read closely`).
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — `S05` is cited via brief fair-use quote only (`monaghan_aas_44525153.pdf` remains strictly in gitignored `raw/`). `validate_project.py --mode draft --check-git` passed with 0 errors and 0 warnings.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — in `README.md`, `meta.yaml`, and standalone `manuscripts/en.md`.

---

## 8. Non-Blocking Minor Observation (Optional Future Polish)

- In `manuscripts/en.md` §4.3, the summary of `No. 2236` s. VI (1820) writes *"and death only for returning from banishment"*; the statute (`P01` p. 460) adds the proviso *"unless by unavoidable accident"*. This is a harmless omission in a high-level summary and does not affect any claim or require blocking promotion.
- Eligible for Stage 6 promotion to `projects/1740-south-carolina-literacy-clause/` (`ai-independently-verified`) after standard Stage 6 status/date updates and `validate_project.py --mode published --compare-draft`.
