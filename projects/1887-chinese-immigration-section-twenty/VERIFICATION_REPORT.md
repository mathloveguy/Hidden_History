# Independent Adversarial Verification Report — `1887-chinese-immigration-section-twenty`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only the rule files, the report template, `drafts/`, `raw/`, and live public sources. No parent folder, other report, or drafting rationale was consulted.

> **Published with the project:** The final report is copied to `projects/<slug>/`. It contains no private file contents and no long copyrighted passages.

- **Round:** 1
- **Audit Date:** 2026-12-29 (KST), intake about 15:04, report written about 15:40
- **Draft Version Audited:** `meta.yaml` version 0.1.0; `manuscripts/en.md` SHA-256 `8fe9790bb3b611e8f2676e82b0b01edf7a76ce20fcb47dab43a7268caa25065b`
- **Review Inputs:** 117 files at intake (3 rule files, 1 template, 10 files in `drafts/`, 103 in `raw/`). SHA-256 of the sorted SHA-256 manifest: `486b163fc79d933760701dac1e05ea4b9cb4ab21d5e5d29943942abb2cdd2aab`. Recomputed before this report was written: identical, with no additions or changes to the inputs. External pages fetched for counter-evidence were kept outside the study folder and are listed in section 5.
- **Drafting Model(s):** OpenAI GPT-6 (Codex), OpenAI (the only entry in `meta.yaml` `ai_provenance.drafting_models`)
- **Verifier Model:** Claude Sonnet 5.6 (model ID `claude-sonnet-5-6`), Anthropic. Cross-company independence is confirmed.
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

The documentary core holds. The school file is the 1886 revision (chapter 67), the English and French Senate journals for 16 June 1887 do name section 13(2) and article 20 respectively, and both assented texts of chapter 35 amend section 20. Every quotation matched its page, every cited source exists, and the section and image tables checked out in full. No fabrication, altered quotation, or wrong page locator was found. Six bounded defects remain: two dropped qualifiers in paraphrase, one omission of directly relevant debate wording, one unconsulted French revised statute on which the French side of the argument depends, one source without the required persistent identifier, and one unstated link between the bill print and the text the Senate received.

---

## 2. Source-by-Source Verification Matrix

"Live identical" means a fresh download on 2026-12-29 was byte-identical to the `raw/` copy. Wayback captures listed in `sources.yaml` were each opened and returned HTTP 200 at the stated timestamp.

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened and Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | Four page images `i-30824-001` to `004`; web page and images live identical; capture opens with the same four images. Title, assent 20 July 1885, pp. 207-212, §§1-24 confirmed. |
| `P02` | YES | YES | YES | YES | Six images `i-33477-001` to `006`; live identical; capture opens. pp. 214-219, art. 1-24 confirmed. |
| `P03` | YES | YES | YES | YES | All five PDF pages of the Grade 10 file, read on the image; live identical; capture byte-identical. Byte-identical to `M01`, so one witness. |
| `P04` | YES | YES | YES | YES | `raw/` title page and p. 975 images; live record page returned 200 (dynamic HTML, so it differs). Page images were not refetched; p. 975 was compared independently with the Canadiana copy of volume I. **The source record lacks an accepted persistent identifier or snapshot (R5).** |
| `P05` | YES | YES | YES | YES | p. 692; live identical; capture byte-identical. |
| `P06` | YES | YES | YES | YES | `raw/commission.pdf` title page and the statement pages. Not downloaded again: its SHA-1 equals the SHA-1 in the live Internet Archive metadata. ARK `ark:/13960/t6g16385n` confirmed. |
| `P07` | YES | YES | YES | YES | Frames 229-230; images and viewer page live identical; capture opens with the stated ARK. |
| `P08` | YES | YES | YES | YES | Title, pp. 187, 213-215, 236-237; viewer page and images of pp. 187, 214, 236, 237 live identical; capture opens with the ARK. |
| `P09` | YES | YES | YES | YES | Title, pp. 187, 213-215, 236-237; viewer page and p. 214 image live identical; capture opens with the ARK. |
| `P10` | YES | YES | YES | YES | Title and every saved debate page (pp. 295-313, 350-358, 446-450, 493-495, 504-512), OCR-searched; cited passages read on the image. Viewer page and images of pp. 447-449 and 494 live identical; capture opens with the ARK. |
| `P11` | YES | YES | YES | YES | Title, pp. 334, 355, xxiv; also pp. 91 and 197. Viewer page and images of pp. 334 and 355 live identical; capture opens with the ARK. |
| `P12` | YES | YES | YES | YES | Image `i-30830-001`; live identical; capture opens with the same image. |
| `P13` | YES | YES | YES | YES | Image `i-33476-001`; live identical; capture opens with the same image. |
| `P14` | YES | YES | YES | YES | Image `i-30831-001`; live identical; capture opens. 13-14 George V, c. 38, p. 301, assent 30 June 1923. |
| `S01` | YES | YES | YES | YES | Full six-page article with notes; live identical; capture byte-identical. pp. 23-24 and note 17 support the paraphrase. |
| `M01` | YES | YES | YES | YES | All five pages; live identical; capture byte-identical. Caption and lower block read as described. |
| `M02` | YES | YES | YES | YES | Gallery index; live identical; capture byte-identical. The link sits between the coroner's inquest and the report. |
| `M03` | YES | YES | YES | YES | All 24 pages (text extraction); live identical; capture byte-identical. Periods on pp. 5-6 and 9, cautions on pp. 10-12, copyright year 2015. |

License column: the drafts contain only short quotations, links, and the study's own tables. No scan, image, or document is included.

---

## 3. Quotation Audit

Read against page images in `raw/` (live identical unless noted above). Normalizations (italics, line breaks, nested quotation marks) are disclosed at the head of `translations/P01.md`.

| Quote Location | Source and Locator | Compared Against | Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §2 (C05) | `P06`, p. 162 | scan | YES | |
| `en.md` §2, link label | `M02` | live HTML | YES | |
| `en.md` §4.3, French | `P09`, p. 214 | scan | YES | Print uses double inner marks; normalized to single. |
| `en.md` §4.4, motion | `P10`, p. 449 | scan | YES | |
| `en.md` §4.5, English | `P12`, §4 | scan | YES | |
| `en.md` §4.5, French | `P13`, art. 4 | scan | YES | |
| `translations` §24 | `P01`, p. 212 | scan | YES | |
| `translations` art. 24 | `P02`, p. 219 | scan | YES | |
| `translations` §1 | `P03`, p. 975 | scan | YES | |
| `translations` caption | `M01`, p. 1 | scan | YES | Missing space before "1885" is in the source. |
| `translations` Huang | `P06`, p. 162 | scan | YES | |
| `translations` §13(2) | `P03`, p. 978 | scan | YES | |
| `translations` Bill §13(2) | `P07`, p. 2 | scan | YES | |
| `translations` two fragments | `P08`, p. 214 | scan | YES | Explicitly marked as separate. |
| `translations` French addition | `P09`, p. 214 | scan | YES | |
| `translations` motion | `P10`, p. 449 | scan | YES | |
| `translations` §20 | `P03`, p. 979 | scan | YES | |
| `translations` §4 and art. 4 | `P12`, `P13` | scan | YES | |

The English renderings of the French are accurate.

**Tables.** `evidence/sections.csv`: all 24 rows (French and English page spans, revised section, notes) agree with the three printings. `evidence/frames.csv`: all 79 rows have URLs listed in `raw/ORIGINS.json`; viewer frame numbers and canvas identifiers agree with the saved viewer pages. The narrative tables in `en.md` §2, §4.1, and §4.3 agree with the pages.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | YES | YES | `ai-independently-verified` once the revisions are re-checked | Chapters 71, 67, 38 confirmed; fix the `P04` record (R5). |
| `C02` | YES | N/A | YES | same | 21 revised sections cite 23 old sections: 19 cite one, two cite two; only old §23 is uncited. |
| `C03` | YES | YES | YES | same | Journals differ as stated. Neither revised §13(2) nor Bill 54 §13(2) has "or both". See R3, R4, R6. |
| `C04` | YES | YES | YES | same | Both assented texts name section 20; no return deadline. The claim is sound; its manuscript paragraph needs R1. |
| `C05` | YES | N/A | YES | same (non-core) | Huang's statement and the transit provision are reported correctly. |

---

## 5. Adversarial Counter-Evidence Search

**Checks that could have overturned the thesis**

1. **French Revised Statutes, c. 67** (not in the draft). Opened *Les statuts revisés du Canada*, Canadiana `oocihm.9_08082`, `ark:/69429/m0125q814r56`, pp. 1015-1020. The words "ou des deux peines à la fois" occur in arts. 17, 18, 19, and 20. Art. 20 (pp. 1019-1020) is the residual penalty, matching English §20. Art. 13 has no penalty. The French instruction is therefore workable on the French text, and the thesis survives.
2. **Did the Commons change the bill before the Senate saw it?** `P11` p. 197 (31 May): reported "without any amendment", read a third time, passed. `P11` p. 91 records first reading on 5 May. Commons Debates, 31 May, pp. 642-643, agree; they mention the fraudulent-certificate penalty only in summary and discuss no penalty wording.
3. **Do the Commons records preserve the Senate's wording?** `P11` pp. 334 and 355 record receipt and agreement without the text. An OCR search of Commons Debates pp. 1173-1276, which include the 22 June sitting, found no mention of the Chinese bill (pp. 1180, 1185, and 1188 returned a server error). The members' index entry under Chapleau lists only p. 277 and p. 642.
4. **Was the clause corrected at Senate third reading?** `P08` pp. 236-237 records no amendment to the penalty clause at third reading, and an OCR search of `P10` pp. 504-512 found none.
5. **Later legislation.** The 1892 amending act (55-56 Vict., c. 25; Pier 21 page image) shows §§1-2, which replace only §13 and bring in a six-month return condition. It does not touch §§17-20.
6. **Prior accounts.** `S01` does not discuss the penalty amendment; its three-to-six-months-then-dropped narrative agrees with the debates. Web searches in English, French, and Chinese found no account of the section 13 / section 20 disagreement. This is not proof of novelty, and the draft does not claim it.

Additional pages (parliamentary ones from the `oop.debates_HOC0601_02` viewer, `ark:/69429/m0rj48p5zr4x`), with SHA-256 prefixes of the downloaded images: Commons Debates p. 642 `0cf260c05ee211c2`, p. 643 `da29906e2b79d208`; Commons Journals p. 91 `dc5627a592117a68`, p. 197 `42f03ab53784f23a`; French c. 67 pp. 1019 `949c511ff03a1032`, 1020 `54b7e4a79f94749b`; 1892 act image `bdd296d81cf9f96c`.

**Limits of this audit.** Not consulted: monographs such as Patricia Roy's *A White Man's Province*; newspapers; original amendment slips, messages, or manuscript parliamentary files; any Senate print of Bill 54; the Canada Gazette; Chinese-language community archives (a University of Victoria collection appeared in search results but was not examined). The repository scripts `check_quotes.py` and `validate_project.py` were not run because they lie outside the permitted folder. Typeset editions do not exist yet.

**Steelman (`en.md` §6).** It states the case for the 1885 label and for the French number fairly and keeps the question open. It does not give the strongest wording for revised §17 (R3) or test the French number against the French revision (R4).

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type accurate?** YES. Type C: parallel English and French records compared. The "narrative" corrected is one school file's labels, and the draft says so without extending it to the lesson or to historians.
- **Confidence Tier conservative and accurate?** YES. `DIRECT-PRIMARY` fits claims about what printed records say.
- **Affected side's own sources used, or their absence explained?** YES, at the minimum. `P06` is a Chinese consular statement, but it dates from 1885 and supports only non-core `C05`. See advisory A1.
- **`abstract_only` / `metadata_only` sources cited only as allowed?** YES. None is used.
- **Project status and tier equal the weakest core claim?** YES. All are `author-claimed` / `DIRECT-PRIMARY`.
- **Source criticism applied; claims not stronger than sources?** YES, apart from the paraphrases in R1 and R2.
- **Zero copyrighted full texts or unlicensed media in `drafts/`?** YES.
- **Living-person defamation or cultural sensitivity clear?** YES.
- **Tone calm, forensic, non-polemical?** YES.
- **AI-research and non-author-verified disclaimer present?** YES, in `README.md` and `en.md`.

---

## 7. Required Revisions

All six are bounded. None is a misquotation, fabrication, or wrong locator.

1. **R1, dropped qualifier (`en.md` §4.5).** "Chapter 35 ... exempts a woman of Chinese origin married to someone not of Chinese origin" is too broad. §1 says no **duty** is payable in respect of her. Write "exempts from the entry duty". The nationality clause that follows is correct. This is judged a paraphrase to tighten, not an altered quotation.
2. **R2, dropped qualifier (`en.md` §4.4).** In revised §17 the impersonation and forged-certificate offences apply to "Every Chinese person", and the aiding limb to anyone who aids "any such Chinese person". The summary reads as if it applied to everyone. Restore the limitation.
3. **R3, significant omission (`en.md` §4.4 and §6).** On p. 447, in the paragraph the draft cites, Abbott describes the law he means to amend as penalizing a Chinaman "committing any of those frauds, described in the Act". This points to revised §17 and away from residual §20, which excludes specially punished offences. On p. 448 he also restates the money penalty as a maximum of not more than $500, in answer to a question the draft does not mention. Add both and say how they bear on §17, while keeping the recorded conflict with art. 20 and chapter 35 §4.
4. **R4, source gap (§3, §4.3, `sources.yaml`, `sources.md`, `claims.yaml` C03/C04).** The French journal's "article 20" is interpreted only through the English revision. Add French R.S.C. c. 67 (identifier in section 5 above), state that art. 20 is the residual penalty and that arts. 17-20 all contain the French phrase, and give it its own source record.
5. **R5, methodology rule (`sources.yaml`, `sources.md`, `P04`).** A Google Books ID is not one of the accepted persistent identifiers, and `snapshot_url` is null (METHODOLOGY §3). Add a snapshot, or cite the Canadiana volume I copy `oocihm.9_08080`, `ark:/69429/m04q7qn5zc5n`, whose p. 975 (canvas 995) agrees with the draft.
6. **R6, unstated link (`en.md` §3 or §4.2, `P11` locators).** The argument tests the Senate orders against the Commons first-reading print without showing that the Commons passed it unchanged. Cite `P11` p. 197 (viewer frame 215), and p. 91 (frame 109) for first reading.

**Advisory, not conditions of the verdict**

- **A1.** Say in §6 that no record from Chinese residents and no Chinese-language source on the 1887 amendment was found or examined, and where the search went.
- **A2.** Several blocks in `translations/P01.md` (both §13(2) texts and §20) run well past the 25-word guide; shorten where practical.
- **A3.** One sentence could note that a six-month return condition appears in the 1892 act, so that the 1887 absence is not read as lasting.

**Stage 5 verdict: PASS WITH MINOR REVISIONS**

The draft stays `author-claimed` until R1-R6 are applied and the verifier has re-checked the exact diff.

---

## 8. Re-check of minor revisions

Same verifier (Claude Sonnet 5.6, `claude-sonnet-5-6`, Anthropic), re-check of round 1, 2026-12-29 (KST). The round-1 verdict was `PASS WITH MINOR REVISIONS`. Section 7, including its closing line, records that round and is superseded by the verdict at the end of this section. Inputs: `RECHECK_r1.diff`, `drafts/`, `drafts_v0.1.0_audited/`, `raw/`, this report, the rule files, and live public sources.

### Diff identity and scope

- `RECHECK_r1.diff` SHA-256: `f7d4b645d1a1606300f0386d38f9b1ee31eeb2376522d93bbf2a40ac59269d5d`. A `diff -ru` regenerated from the two folders has the same hash.
- The ten files in `drafts_v0.1.0_audited/` match the round-1 intake hashes. `README.md`, `translations/P01.md`, and `evidence/sections.csv` are byte-identical in the revised draft.
- All 103 round-1 `raw/` files are unchanged. Nine scans were added.
- Every change serves R1-R6 or follows from it (version 0.1.1, `minor_revision_models`, `verifier_models`, one sentence in `ATTRIBUTION.md`). A1-A3 were not applied.
- Revised `manuscripts/en.md` SHA-256: `a766ee0e75c70f7017f723a3c513d2c22eb12842c85c4d3f0e892cc72184d07e`.

### New scans

The seven revised-statute images (English images 2 and 995; French images 2, 1033, 1034, 1037, and 1038) are byte-identical to fresh downloads from Canadiana. `cj-p91.jpg` and `cj-p197.jpg` are identical to the copies downloaded in round 1. Both volume records returned HTTP 200 and carry the stated ARKs. The six new `frames.csv` rows give the correct page, image number, and canvas.

### R1-R6

| Item | Checked against | Result |
| --- | --- | --- |
| R1 | §4.5 against chapter 35 §1 | Correct: no duty payable, wife of a person not of Chinese origin, nationality clause kept. |
| R2 | §4.4 against revised §17 | Correct: the two principal offences are limited to a "Chinese person", and aiding to "any such Chinese person". |
| R3 | §4.4, §6, `C03` note against Senate Debates pp. 447-449 | Quotations exact. Kaulbach's question and the $500 answer are correctly placed. The $500 ceiling is rightly opposed to the $500 minimum in Bill §13(2). The conflict with art. 20 and chapter 35 is kept. |
| R4 | §3, §4.3, `P15` record, `C03`, `C04` against French c. 67, pp. 1015-1020 | Title, ARK, locators, and French quotations correct. The phrase occurs three times on p. 1019 (arts. 17-19), once on p. 1020 (art. 20), and not on pp. 1015-1018. |
| R5 | `P04` record | Canadiana URL and ARK resolve. Title page (image 2) and p. 975 (image 995) support the locator. |
| R6 | §3 against Commons Journals pp. 91 and 197 | Correct: first reading 5 May; on 31 May reported "without any amendment", read a third time, passed. |

The three YAML files parse. The 19 source records have unique IDs, every claim `source_id` and every citation in `en.md` and `README.md` resolves, and `frames.csv` has 85 well-formed rows.

### Judgement calls accepted

- §6 calls "those frauds, described in the Act" the strongest wording for the fraud offences. Page 449 names forgery and personation outright, but in a reply about sub-section 2, which fits the removed Bill §13(2) as well as revised §17. The p. 447 phrase is the one that ties the frauds to the existing Act, and the sentence keeps its limits.
- §4.4 paraphrases the p. 447 description without repeating that Abbott spoke of "a Chinaman". The §17 paragraph below states the limitation.
- The French quotations added to §4.3 are explained by the surrounding English and are not separately translated.

### Not blocking

- `[P11, pp. 91, 197]` is the only bracket citation that carries a locator. The paper build and `validate_project.py` were not run; check how it renders.
- The `P04` note still says "book ID", carried over from the Google Books record. The Google ID is still named in the repository field.
- `raw/ORIGINS.json` was not updated for the new scans.

### Required at promotion

The editor of these fixes and the verifier run the same model. Under the Stage 5 maintainer exception, the public AI notice (`README.md` and `manuscripts/en.md`) and `CHANGELOG.md` must say that the R1-R6 fixes did not get a cross-company check. The current notices do not yet say so. Add it on the notice line when the status fields are updated. The drafting model (OpenAI) and the verifier (Anthropic) remain from different companies. Any other edit returns to the verifier as a diff.

No new error, misquotation, or overstatement requiring correction was found.

**Final Verdict:** `PASS`
