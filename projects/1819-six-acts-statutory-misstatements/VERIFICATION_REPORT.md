# Independent Adversarial Verification Report — `1819-six-acts-statutory-misstatements`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agents using only `drafts/`, `raw/` and live external sources. No earlier verification or review report was opened. No draft or raw file was changed. No connectors, apps or cloud storage were used.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `0.2.2` (source access dates 2026-12-26)
- **Review Inputs:** 282 files under `drafts/` and `raw/`. `shasum -a 256 -c ../../INPUT_MANIFEST.sha256` passed 282/282 at intake and again before this report was written. No additions. Manifest SHA-256 `82febb3f46c5e09cbd339901c01283403f9117545f224ea86f8b6405fe9449c4`.
- **Drafting Model(s):** `Gemini Helium (XHigh)`, Google; `Codex based on GPT-6`, OpenAI
- **Verifier Model:** `Claude Sonnet 5.6` (`claude-sonnet-5-6`), Anthropic. Anthropic differs from both drafting companies, so cross-company independence holds against every model in `ai_provenance.drafting_models`.
- **Verdict:** given on the last line.

**Inspected visually (page images):** P05 pp. [61]-64; P11 p. 690; P25 title leaf, pp. 16-17; P24 leaves n137, n139, n140, n142, n144; P27 PDF 10, 112, 132-137, 327, 332, 339, 340; S02 title leaf and p. 138; S03 n4, n7, n92 (p. 77, fetched live), n93 (p. 76), and p. 77 in `raw/`; 1825 c. 47 pp. 1-2 (uncited statute in `raw/`).
**Text only:** P11 pp. 689 and 691; P15, P16, P18, P23, P26, P28, M01, M02, S04 (live HTML); S02 pp. 137, 153-55, 289 (raw OCR).
**Not inspected:** P24 leaves n138, n141, n143; P27 PDF 328, 333-338; S02 pp. 136, 139, 156, 288, 290 as images; S03 pp. 74-75 and 78.

---

## 1. Executive Audit Summary

The central reading of 60 Geo. 3 & 1 Geo. 4 c. 8 is correct: post-passage conduct and conviction, a later second conviction, banishment, and only then transportation of up to fourteen years for being at large. Every quotation I compared matches its source, and no source or locator was found to be invented or wrong. The main defect is an omission: an Act of 1825, which the drafting side saved in `raw/` but did not use, introduced the same banishment and fourteen-year sequence for sedition and blasphemy in Scotland, and the 1830 Act did not repeal it. There is also one material omission in the legislative history (the pending bill's capital penalty) and four smaller items. None reverses a core finding, and each has a bounded fix.

---

## 2. Source-by-Source Verification Matrix (100% Coverage)

| ID | Exists / accessible | Metadata accurate | Locator supports text | License safe | Opened 2026-12-27 and notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| P05 | YES | YES | YES | YES | Live legislation.gov.uk PDF; SHA-256 identical to `raw/`. Royal assent 30 December 1819; ss. III-VII, X as described. Damage on p. 63 confirmed. |
| P11 | YES | YES | YES | YES | Live PDF identical to `raw/`. 23 July 1830; recital, s. I operative words, ss. II-III. See D3. |
| P15 | YES | YES | YES | YES | Live Hansard, HL, cc747-8. Title spelling "Lebel" confirmed. No snapshot found (D6). |
| P16 | YES | YES | YES | YES | Live Hansard, cc1169-75; anchors HOC_21 and HOC_37 exist. See D2, D6. |
| P18 | YES | YES | YES | YES | Live Hansard, cc1414-45; quote at 1425; second reading carried 190 to 72 at 1445. D6. |
| P23 | YES | YES | YES | YES | Live Hansard, cc678-726; warning at 709. D5, D6. |
| P24 | YES | YES | YES | YES | `raw/` page images and IA catalogue: vol. 69 no. 9, 27 February 1830, letter dated 24 February, signed col. 271; ARK matches. |
| P25 | YES | YES | YES | YES | `raw/` title leaf (Raithby, 1822) and pp. 16-17; IA ARK matches. |
| P26 | YES | YES | YES | YES | Live Hansard, cc1515-68; Denman at 1524 confirmed as speaker; committee at 1567-68. D6. |
| P27 | YES | YES | YES | YES | `raw/` PDF: title page (vol. IV, A. Strahan, 1821); pp. 95, 115-20, 314, 319, 329; IA ARK matches. |
| P28 | YES | YES | YES | YES | Live Hansard, cc826-9. See D4, D6. |
| S02 | YES | YES | YES | YES | `raw/` title leaf (Allen & Unwin), p. 138 image, OCR for pp. 137, 153-55, 289. |
| S03 | YES | YES | YES | YES | `raw/` title leaf (Barnes & Noble, New York), notice (1961), pp. 76-77. The odd order p. 77 = n92, p. 76 = n93 is correct on the live repository. Paraphrase only. |
| S04 | YES | YES | YES | YES | Live Cambridge page: ch. 9, pp. 194-213, 9 May 2024, BY-NC-ND 4.0; note 7 cites Wickwar. |
| M01 | YES | YES | YES | YES | Live revision 1392522824 (last edited 20 December 2026). Sentence, background passage (citing Halévy 76-77), amendment list and "London" imprint confirmed. No mention of banishment found. |
| M02 | YES | YES | YES | YES | Live post and Wayback snapshot 20251206044904; both contain the maximum sentence, "rarely implemented" and the 1830 repeal. Author and date confirmed. |

No login, paywall or CAPTCHA was bypassed.

---

## 3. Quotation Audit (100% Coverage)

Each entry was compared letter by letter, with the surrounding words read. Page images were read by eye; this is not a machine diff.

| Quote (opening words) | Location in drafts | Compared against | Match |
| :--- | :--- | :--- | :---: |
| "be legally convicted of having after the passing..." | excerpts, P05 p. 62 | scan | YES |
| "and shall, after being so convicted, offend..." | excerpts; `en.md` 4.1 | scan p. 62 | YES |
| "or to be banished from the United Kingdom..." | excerpts, p. 63 | scan | YES |
| "within Thirty Days after the pronouncing..." | excerpts, p. 63 | scan | YES |
| "without some lawful Cause, before the Expiration..." | excerpts, p. 63 | scan | YES |
| "being thereof lawfully convicted, shall be transported..." | excerpts; `en.md` 4.1 | P25 p. 17 image | YES |
| "the Law or Practice of Scotland regarding..." | excerpts, p. 64 | scan | YES |
| "or be transported to such place... seven years." | excerpts, P15 | live text | YES |
| "They therefore pray that the bill..." | excerpts, P16 | live text | YES |
| "he would in the committee propose..." | excerpts, P18 col. 1425 | live text | YES |
| "Now, the offence might have been committed..." | excerpts, P26 col. 1524 | live text | YES |
| "was capable of being construed retrospectively" | excerpts, P26 col. 1567 | live text | YES |
| "F. Burdett, Kirby Park, August 22nd, 1819." | excerpts, P27 p. 117 | scan | YES |
| "and to be imprisoned three calendar months." | excerpts, P27 p. 329 | scan | YES |
| "he might, by a second conviction, suffer..." | excerpts; `en.md` 4.3 | live text | YES (see D5) |
| "Then the offender is to be transported..." | excerpts, P24 col. 262 | scan | YES |
| "for any term short of fourteen years" | excerpts; `en.md` 4.3 | P24 col. 264 scan | YES |
| "His measure would also contain a clause..." | excerpts, P28 col. 827 | live text | YES |
| "as relate to the Sentence of Banishment..." | excerpts, P11 p. 690 | scan | YES |
| "The maximum sentence was increased to fourteen years' transportation." | `en.md` 2 | live M01 | YES |
| "The maximum sentence was transportation for up to fourteen years." | `en.md` 2 | live M02 and snapshot | YES |

**Translation audit.** All sources are English. The modern-English glosses add no anachronism I could find. The disclosed normalizations are consistent with the scans.

**Tables and arithmetic.** `libel_procedure.csv`: 8 data rows, 6 columns throughout; each row agrees with P05, P25 or P11. The 30-day and 40-day intervals both run from pronouncement. The 14-year maximum is inclusive. The count of 52 petitioners is correctly attributed to J. Smith. The Burdett dates (22 and 25 August 1819, before 30 December 1819; spring-assize trial before November 1820) are consistent.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim | Supported | Translation accurate | Counter-evidence checked | Recommended status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| C01 (core) | YES | N/A | YES | verify after D1 | Statutory reading correct for c. 8. Scotland sentence needs the 1825 qualification. |
| C02 | YES | N/A | YES | verify after D2 | No false statement; capital penalty omitted. |
| C10 (core) | YES | N/A | YES | verify after D5 | Case identification is properly hedged. The conduct test follows from s. IV's wording; the draft says no court ruled on it. |
| C11 | YES | N/A | YES | verify after D1, D3, D4 | Statement true; reach of the repeal and content of s. II incomplete. |

---

## 5. Adversarial Counter-Evidence Search

Searches (English, the language of the parties and sources): web searches on the bill's amendments and capital or seven-year penalties; on whether banishment was imposed; and on Harling and Lobban. I also read the Lords debates of 6 and 9 December 1819 (live), the saved December 1819 debates, the 1830 Act and the saved 1825 Act. I did not search Scottish-language, newspaper, court or transportation records.

- **1825 Scottish Act:** found in `raw/`, identical to the live print. See D1.
- **Cobbett's alternative** (a post-Act verdict alone could count): defeated by the words "of having after the passing of this Act composed"; the draft addresses it.
- **Strongest reading of M01 and M02:** both state the correct ultimate ceiling. Section 6 says so fairly.
- **Enforcement:** the 9 December Lords report records a speaker's belief that banishment under earlier law had never been inflicted; nothing found shows a sentence under c. 8. The draft properly leaves non-use unverified.
- **Unread scholarship:** Philip Harling, "The Law of Libel and the Limits of Repression, 1790-1832", *Historical Journal* 44 (2001), appeared in search results. I did not read it, so I make no claim about its contents.

---

## 6. Calibration, Copyright, Ethics and Tone

- **Finding Type C accurate?** YES. Statute, debates, press, law report and public summaries are compared.
- **Confidence tier conservative?** YES for C01 and C10 as scoped.
- **Affected side's sources used?** YES. The booksellers' petition (as reported) and Cobbett.
- **Abstract/metadata-only sources?** YES; none cited.
- **Project status and tier equal the weakest core claim?** YES (`author-claimed`, `DIRECT-PRIMARY`).
- **Source criticism applied; claims not stronger than sources?** YES, except D4.
- **No copyrighted full texts or unlicensed media in `drafts/`?** YES.
- **Living persons / cultural sensitivity clear?** YES.
- **Tone calm and forensic?** YES.
- **AI-research and non-author-verified notice present?** YES (README and manuscript).
- **Internal path leaks in `drafts/`?** None found.

---

## 7. Required Revisions

### D1. The 1825 Scottish Act is missing (material omission; fix first)

- **Files and exact text:**
  - `manuscripts/en.md` 4.1: "Section X preserves Scottish law and practice on punishment for composing, printing, publishing or circulating these libels. [...] No uniform sentencing rule for the entire United Kingdom can be inferred here."
  - `manuscripts/en.md` 4.4, "What Parliament repealed", which discusses only c. 8 and its 1830 repeal.
  - `README.md`: "Section X preserved Scottish punishment law and practice."
  - Same point in `claims.yaml` C01 and the "Scope" row of the CSV.
- **What the source says:** 6 Geo. 4 c. 47, 22 June 1825, "An Act for restricting the Punishment of Leasing-making, Sedition, and Blasphemy, in Scotland" (`raw/pdfs/ukpga_18250047_en.pdf`; live https://www.legislation.gov.uk/ukpga/Geo4/6/47/pdfs/ukpga_18250047_en.pdf; both SHA-256 `6c005b0f...aa21d`). The preamble says these crimes should be punished as they would be in England. Section I limits a first conviction to fine or imprisonment or both. Section II allows banishment on a second conviction. Section III provides removal after thirty days. Section IV provides transportation "for any Term not exceeding Fourteen Years" for being at large after forty days (PDF pp. 1-2; the second is printed p. 434). P11 repeals only parts of the 1819 Act.
- **Effect:** the draft's period is 1819-1830. A reader would not learn that Scots law changed in 1825, or that the 1830 repeal left this Scottish sequence untouched.
- **Smallest fix:** add the Act as a new primary source (for example P29). In 4.1 add: "Section X preserved Scots practice in 1819. In 1825 Parliament, by 6 Geo. 4 c. 47, introduced a comparable sequence for sedition and blasphemy in Scotland: banishment on a second conviction and up to fourteen years' transportation for being at large [P29, ss. I-IV]." Replace or date the "No uniform sentencing rule" sentence. In 4.4 add: "The 1830 Act did not mention the Scottish Act of 1825." Make the matching short changes to README, C01, C11, CSV and `sources.md`. Do not state when the Scottish provision ended without checking it; I did not.

### D2. The pending bill's capital penalty is omitted

- **File and text:** `manuscripts/en.md` 4.2: "He spoke of transportation on return without Crown consent. The enacted test of being at large without lawful cause reaches beyond a return journey." (Also `claims.yaml` C02.)
- **Source:** P16 col. 1171, the petition quoting the pending bill: an offender "at large [...] without some lawful cause, before the expiration of the term" and lawfully convicted "shall suffer death as in cases of felony without benefit of clergy". The draft records only that petitioners "feared transportation and even death on return", and reads as if the at-large test were new.
- **Smallest fix:** add: "The pending bill, as the petition quoted it, already used an at-large test and attached death without benefit of clergy to a conviction under it [P16, col. 1171]. Enacted section VI added the forty-day threshold and provided transportation for up to fourteen years [P05]."

### D3. Section II of the 1830 Act is only half described

- **File and text:** `manuscripts/en.md` 4.4: "Section II extends the coverage of new recognizances and bonds under the publications legislation to damages and costs." (Also C11: "The Act extends securities to damages and costs.")
- **Source:** P11 p. 690 also raises the sums, to £400 for a new recognizance and £300 for a new bond (principal, and the like sum for sureties). This is the added security debated in P28.
- **Smallest fix:** "Section II raises the sums for new recognizances (to £400) and bonds (to £300), for principals and sureties, and extends them to damages and costs." C11: "raises and extends securities".

### D4. Attorney General's reason is slightly restated

- **File and text:** `manuscripts/en.md` 4.4: "He argued that some proprietors had escaped payment for lack of property."
- **Source:** P28 cols. 827-28: "persons who had been guilty of such Libels [...] had escaped the payment of damages, because they had no tangible property." He does not say they were proprietors.
- **Smallest fix:** "He argued that some people responsible for serious libels had escaped payment because they had no tangible property."

### D5. Burdett did identify the statute, in general terms

- **File and text:** `claims.yaml` C10, P23 note: "The underlying case and the statute are unnamed."
- **Source:** P23 col. 709, immediately before the quoted words: "by the new Law of Libel, a law which was a disgrace to the Statute-book".
- **Smallest fix:** "The underlying case is unnamed; he calls the statute 'the new Law of Libel'."

### D6. Six parliamentary records lack a required persistent identifier or snapshot

- **File and text:** `sources.yaml` P15, P16, P18, P23, P26, P28: `snapshot_url: null`; `persistent_id` is only a Historic Hansard page anchor.
- **Rule:** METHODOLOGY 3.2 requires a DOI, ARK, IIIF manifest, handle or web-archive snapshot.
- **Smallest fix:** add these to `sources.yaml` and `sources.md` after opening each one (the availability service reported them; I did not open them):
  - P16 https://web.archive.org/web/20251110081028/https://api.parliament.uk/historic-hansard/commons/1819/dec/15/blasphemous-libel-bill-petition-of-the
  - P18 https://web.archive.org/web/20240712164148/https://api.parliament.uk/historic-hansard/commons/1819/dec/21/blasphemous-libel-bill
  - P23 https://web.archive.org/web/20230129165239/https://api.parliament.uk/historic-hansard/commons/1830/feb/18/parliamentary-reform
  - P26 https://web.archive.org/web/20260120183107/https://api.parliament.uk/historic-hansard/commons/1819/dec/23/blasphemous-libel-bill
  - P28 https://web.archive.org/web/20250813064521/https://api.parliament.uk/historic-hansard/commons/1830/may/18/imprisonment-for-debt-libel-law
  - P15: none reported; create one.

### Optional, not blocking

- `meta.yaml` still says internal review is pending; correct this with the status fields if it has been completed.
- README table: "The reported address [...] dates from August 1819" could say it is the address in the one case found that fits Cobbett's account.
- Consider reading Harling (2001), or listing it under limits.

---

## Basis for the verdict

D1 is the weightiest item. I treat it as a bounded revision, not a rework, because no quotation or locator fails, the c. 8 findings are unchanged, and the missing Act has the same conditional structure the study argues for. This is a judgment about severity. The draft is not eligible for promotion until the fixes are made and a verifier has checked the exact diff, including the new source.

Initial verdict on version 0.2.2, superseded by the re-check below: PASS WITH MINOR REVISIONS.

---

## 8. Re-check of the revision, 2026-12-27 (version 0.2.3)

- **Verifier:** `Claude Sonnet 5.6` (`claude-sonnet-5-6`), Anthropic.
- **Reviser:** `OpenAI gpt-6.3-astra, Codex CLI`, now listed in `drafting_models`; Anthropic remains independent. The coordinator reports that it wrote no draft text; I cannot verify authorship from the files.
- **Inputs:** `INPUT_MANIFEST.sha256` (SHA-256 `d4c6f21ca85298cd9751469e6eb073bf4bbb66c120e0d9d695c0bb344a284dda`) passed 296/296.

### Nothing else changed

`REVISION.diff` covers nine draft files, which are all the draft files. Reverse-applying it to a copy in `tmp/` restored all nine to the byte sizes recorded at the first intake (total 73,414). The 14 added files are all in `raw/`; no earlier `raw/` file has a newer modification time. I did not keep the first per-file hashes, so this check rests on sizes and times, not on old hashes. The evidence table still has 8 rows and 6 columns.

### New source P29

| Item | Result |
| :--- | :--- |
| Identity and print | New `raw/pdfs/P29-pdf-023.pdf` is identical to the copy and live print checked earlier (SHA-256 `6c005b0f...aa21d`). |
| Title, date, chapter | Catalogue title "The Leasing-making (Scotland) Act 1825" confirmed in the saved legislation.gov.uk page; 22 June 1825, 6 Geo. 4 c. 47. |
| Sections I-IV | Page images read; the descriptions of banishment, removal and transportation agree. |
| New quotation | "for any Term not exceeding Fourteen Years." (s. IV, p. 434) matches letter by letter. |
| Persistence and license | legislation.gov.uk identifier URI, treated as for P05 and P11; `snapshot_url` null (the saved availability reply lists none). OGL attribution is consistent. |

### Snapshots

I opened all six parliamentary snapshot URLs in `sources.yaml` over HTTPS, about 12 seconds apart. Each returned HTTP 200 and contains the passage cited from it: P15 (`20261226162508`, newly created), P16 (`20251110081028`), P18 (`20240712164148`), P23 (`20230129165239`), P26 (`20260120183107`), P28 (`20250813064521`).

### Original defects

| Defect | Status | Note |
| :--- | :--- | :--- |
| D1, 1825 Scottish Act | Fixed | README, 4.1, 4.4, C01, C11, evidence table, attribution, excerpts and both source files agree with P29. The undated "No uniform sentencing rule" sentence is gone. See N2. |
| D2, capital penalty | Fixed, with a new defect | The penalty is stated correctly from P16 col. 1171. See N1. |
| D3, s. II sums | Fixed | £400 recognizances and £300 bonds, principal and sureties, damages and costs: matches P11 p. 690. |
| D4, Attorney General's reason | Fixed | Matches P28 cols. 827-28. |
| D5, C10 note | Fixed | Matches P23 col. 709. |
| D6, snapshots | Fixed | See above. |

### Remaining defects

**N1 (minor, introduced by the revision).** `manuscripts/en.md` 4.2 no longer says that the petitioners feared transportation. The sentence "They feared transportation and even death on return under the pending bill" was replaced instead of supplemented. The paragraph now runs from the death-penalty sentence to "The digital text leaves a gap where one expects a number in the quoted penalty at column 1171. The petitioners refer to seven years in their argument at column 1173." A reader cannot tell which penalty lacks a number, or seven years of what.
- **Source:** P16 col. 1173: "we may in such cases become liable to transportation for seven years, and to the punishment of death in case of return from transportation."
- **Smallest fix:** replace those two sentences with: "They also feared transportation for seven years, and death on return from it. [P16, col. 1173] The digital text leaves a gap where the number of years should appear in the quoted transportation clause at column 1171."

**N2 (minor, dropped condition).** Two new paraphrases omit where a person had to be at large.
- **Text:** `en.md` 4.1, "A further conviction for being at large without lawful cause after forty days from sentence"; `en.md` 4.2, "anyone convicted of being at large without lawful cause before a term".
- **Source:** P29 s. IV, and the bill as quoted at P16 col. 1171, both require being at large within the United Kingdom or another part of the King's dominions. Without those words the sentences would also cover a banished person living abroad. The draft itself faults Cobbett in 4.3 for omitting the territory. My suggested wording for D1 and D2 omitted it too.
- **Smallest fix:** in both places, after "being at large", add "in the United Kingdom or elsewhere in the King's dominions".

Optional: `en.md` section 3 lists the corpus citations without [P29].

Not rechecked: the unchanged text, beyond its consistency with the revised passages. The limits stated above still apply.

Verdict on version 0.2.3, superseded by the final re-check below: PASS WITH MINOR REVISIONS.

---

## 9. Final re-check, 2026-12-27 (version 0.2.4)

- **Verifier:** `Claude Sonnet 5.6` (`claude-sonnet-5-6`), Anthropic. **Reviser:** `OpenAI gpt-6.3-astra, Codex CLI`, listed in `drafting_models`.
- **Inputs:** `INPUT_MANIFEST.sha256` (SHA-256 `eee4af9b34541989d166056c66f68f7856de0c66f9e6f19374c968630de419bb`) passed 296/296.
- **Nothing else changed:** I rebuilt version 0.2.3 in `tmp/` from the first diff and compared it with the current drafts. Only `manuscripts/en.md` (three lines) and `meta.yaml` (the version number) differ, as `REVISION2.diff` shows. No `raw/` file is newer than at the last check, and the file count is unchanged.

| Item | Result |
| :--- | :--- |
| N1, 4.2 lost sentence | Fixed. "They also feared transportation for seven years, and death on return from it" matches P16 col. 1173. The gap in the quoted clause is correctly placed at col. 1171. |
| N2, territory in 4.1 | Fixed. Matches 6 Geo. 4 c. 47, s. IV. |
| N2, territory in 4.2 | Fixed. Matches the bill as quoted at P16 col. 1171. |
| [P29] in section 3 | Added. P29 is registered in `sources.yaml` and `sources.md`. |

No defect from this audit remains open. The two inserted phrases use a straight apostrophe in "King's" while the surrounding text uses a curly one; this is cosmetic and needs no change.

This PASS covers version 0.2.4. It rests on the checks and limits recorded above: the pages listed as not inspected, Harling (2001) not read, and no search of newspaper, court or transportation records. Only status fields, dates and audit notes should change before promotion.

**Final Verdict:** PASS
