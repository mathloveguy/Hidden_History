# Independent Adversarial Verification Report — `1793-philadelphia-yellow-fever-mortality`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, the rule files and template in the audit folder, and live external sources.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 1, with re-check of the required revisions (same day)
- **Audit Date:** 2027-01-02
- **Draft Version Audited:** `0.1.0` (10 files as present on 2027-01-02)
- **Review Inputs:** `drafts/` 10 files, `raw/` 29 files (27 listed in the two SHA-256 manifests, all 27 match). SHA-256 of the sorted `shasum` listing: `drafts/` `00c6a58b18d82d2a07ede049bd8c1dd76f8e8d6189154f481660f98568713a92`, `raw/` `e029843720e5298e2abfcdc99f250551cea66112867e5d522f533532d7408f9c`. No additions or changes during the first pass. Re-check inputs: `fixes.diff` (SHA-256 `c71c896744ad90fdd1b7b8f049fe6e507c22c3b0fe902f9f38269229d6ee6083`), the audited copy (same listing hash as above) and the fixed `drafts/` (listing hash `d16249afaa8f9d60d9de9566d43e64b23a97a0757b1ea292faabc0263ef73a27`).
- **Drafting Model(s):** `Google Gemini Neon (XHigh)`, `Google Gemini Helium (High)`, `Google Gemini Neon (High)` (Google)
- **Verifier Model:** `Claude Sonnet 5.6 (claude-sonnet-5-6)` (Anthropic), different company from every drafting model
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

*Sections 1–7 record the first pass on the audited files, which ended in `PASS WITH MINOR REVISIONS`. Section 8 records the re-check that closes R1–R3.*

The primary-source core holds: the four 1793–1794 register totals, the Committee Minutes matrix, Rush's daily column and cumulative errors, the 701 peak week, Jones and Allen's 67 and 305, and the baseline Wikipedia and PBS wording all match the scans and live pages. No quotation was found to be fabricated. Three defects must be fixed: (1) a block quotation from Klepp in `S01` is presented as Hogarth's own unquoted prose; (2) the summary says every examined Carey edition shows the October 1,993 / 1,999 mismatch, but the examined 1830 edition prints October 30 as `10` and its daily figures sum to exactly 1,993; (3) a parenthetical says Jones and Allen did not address symptom severity, which their p. 15 contradicts.

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

For `P01`–`P08`, the saved PDF and OCR text are byte-identical (SHA-1) to the files listed by the live archive.org metadata API on 2027-01-02. ARKs and page counts match. Pages were rendered from those PDFs.

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened (URL / file, date) & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | `8710344`; PDF pp. 1, 75, 76, 94–96, 98, 101–106 |
| `P02` | YES | YES | YES | YES | `2545038R`; PDF pp. 5, 108–112 |
| `P03` | YES | YES | YES | YES | `8709061`; PDF pp. 1, 78, 79, 109, 113–117, 121, 136 |
| `P04` | YES | YES | YES | YES | `101276873`; PDF pp. 1, 8, 63, 94, 113–117, 121, 134, 163, 164 |
| `P05` | YES | YES | YES | YES | `2559020R`; PDF pp. 5, 15, 16, 18–20 |
| `P06` | YES | YES | YES | YES | `2569009R`; PDF pp. 5, 111, 142–144, 334 |
| `P07` | YES | YES | YES | YES | `2567003R`; PDF pp. 5, 217–220 |
| `P08` | YES | YES | YES | YES | `0140550`; PDF pp. 5, 6, 90, 91. See defect R2 |
| `P09` | YES | YES | YES | YES (not redistributed) | Live PBS pages and JPEG, identical to `raw/`; link chain `3p1590` → `3h457` → `3h457b` → image confirmed. Subtitle, Stranger's Ground 1639 / 305 / 238 legible. Since-August rows are soft |
| `S01` | YES | YES | YES, attribution wrong (R1) | YES (short quotation) | Live PMC6727299, article text identical to `raw/`. Page 1337 not independently confirmed: the HTML has no page breaks (article spans 1337–1338) |
| `S02` | YES | YES | YES | YES (short quotation) | Live page and `raw/`; endnotes 6, 19, 21, 22, 42 checked; no mention of 5,000 or a third edition found |
| `S03` | YES | YES | YES | YES (short quotation) | Live PMC6727282, identical to `raw/`; no mortality table |
| `M01` | YES | YES | YES | YES | Live `oldid=1386039006` wikitext identical to `raw/`; timestamp and seven langlinks confirmed by API |
| `M02` | YES | YES | YES | YES (short quotation) | Live `3p1590.html` identical to `raw/` |
| `M03` | YES | YES | YES | YES | Live `oldid=176165690` identical to `raw/`; timestamp confirmed |

Wayback: the availability API confirms the three cited snapshots exist (`3h457b`, `3p1590`, O'Malley). Retrieving snapshot content returned HTTP 429, so their contents were **not** compared.

---

## 3. Quotation Audit (100% Coverage Required)

Long-s normalization is as disclosed. "Scan" means a page image rendered from the checksum-matched PDF.

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §4.1 register heading | `P01` PDF p. 102 | scan | YES | |
| §4.1 "Potter's field, including the new ground" | `P01` PDF p. 106 | scan | YES | |
| §4.1 deaths total; cause caveat | `P06` p. 128 | scan | YES | Two intervening sentences, as stated |
| §4.1 Preface, "extreme inacuracy" | `P04` PDF p. 8 | scan | YES | |
| §4.1 p. 121 footnote | `P04` p. 121 | scan | YES | |
| §4.1 resolution, five thousand | `P08` PDF p. 6 | scan | YES | Dated 22 March 1794, signed M'Kean |
| §4.1 April 16, 1830 footnote | `P08` p. 93 | scan | YES | |
| §4.1 counterfactual 4000 / 6000 | `P01` p. 96, `P03` p. 109, `P04` p. 94, `P08` p. 92 | scan | YES | 1830 wording "probably lost 6000" confirmed |
| §4.2 list preface; duplicate names | `P03` PDF p. 121 | scan | YES | |
| §4.2 `JEWS.` names; `David Franks, merchant`; p. 134 entries | `P03` PDF pp. 121, 136; `P04` p. 134 | scan | YES | |
| §4.2 p. 100 footnote | `P01` p. 100 | scan | YES | |
| §4.3 St. Mary's footnote | `P07` PDF p. 220 | scan | YES | |
| §4.4 Carey 1st ed. passage | `P01` p. 78 | scan | YES | |
| §4.4 Bush-hill, "above fifteen" and "cursorily" | `P03` p. 79 | scan | YES | |
| §4.4 revised incidence line; Bush-hill "nearly twenty"; footnote dagger | `P04` p. 63 | scan | YES | |
| §4.4 "nearly 20"; "minutes of the committee" | `P06` p. 320 | scan and OCR | YES | Four sentences apart, as stated |
| §4.4 retraction passage | `P06` p. 97 | scan | YES | |
| §4.4 bill of mortality; 67 / 305 | `P05` pp. 15–16 | scan | YES | |
| §4.4, `P09` headings and subtitle | `P09` | live JPEG | YES | |
| §2 `M01` four statements; §4.2 "names of the dead" | `M01` | live wikitext | YES | |
| §2 "nearly 4000"; "240 of them died" | `M02` | live HTML | YES | |
| §2 Hogarth first quotation | `S01` | live HTML | YES | |
| §2 second quotation (`en.md` line 49) | `S01` | live HTML markup | Words YES, **attribution NO** | R1 |
| `S02` excerpt; `S03` excerpt | `S02`, `S03` | live HTML | YES | |
| `M03` three Spanish phrases | `M03` | live wikitext | YES | |
| `translations/primary_excerpts.md` | `P01`–`P09` | same scans | YES | All excerpts are English originals; no translation involved |

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A | YES | `ai-independently-verified` after fixes | Totals 4,031 / 4,041 / 4,044 confirmed |
| `C02` | YES | N/A | YES | `ai-independently-verified` after fixes | `M01`'s Carey bibliography entry links NLM `8710344`, which is `P01` itself and has no pp. 121–164; this strengthens the claim |
| `C03` | YES | N/A | YES | `ai-independently-verified` after R2 | Scoped to the four 1793–1794 editions it is correct |
| `C04` | YES | N/A | YES | `ai-independently-verified` after R1 | 305 − 67 = 238; 305 / 67 = 4.55 |
| `C05` | YES | N/A | YES | `ai-independently-verified` after R1 | Tier correctly `CORROBORATED-SYNTHESIS` |

**Recomputation.** The Rush, Committee and Carey daily columns in the CSV give Aug. 325, Sept. 1,442, Oct. 1,996 (Rush, Committee) or 1,999 (Carey printed), Nov. 118; 3,881 + 163 = 4,044. Rush's 101 rows were compared with the scan. Rush cumulative values: exact 1,767, 3,381, 3,881 against printed 1,768, 3,318, 3,818. Oct. 7–13 = 701 and is the largest seven-day window; Aug. 1–Sept. 7 = 456. Congregation tables sum to 4,031 / 4,031 / 4,041 / 4,041 / 4,044; monthly summaries to 4,031 / 4,031 / 4,042 / 4,042. Friends cells re-added to 43 + 159 + 13 (August, September, November, `P01`) + 163 (October, `P02`) = 378, matching the `P07` column. October German Lutheran and Calvinist cells, read from `P02`, give 366 and 143 (365 and 142 after the later cell changes).

**Limit of the check.** August and September grids of `P02`–`P04` were only compared by eye with `P01` at reduced scale, not re-added digit by digit; the other editions' October grids were checked at the disputed rows and by eye. No difference beyond those the draft reports was seen.

---

## 5. Adversarial Counter-Evidence Search

- **1830 edition daily table (`P08` p. 93).** October 30 reads `10` (row total 93 = 20 + 63 + 10), where `P01`–`P04`, `P06` and `P07` read `16`. The October column then sums to 1,993. The Free Quakers figure there is broken type that appears to be `38`, which would make the 1830 summary add to its printed 4,041. The draft missed this (R2). It does not affect the 1793–1794 totals.
- **Contemporary estimates near 5,000.** OCR searches of `P05`, `P06`, `P07` and `P04` found no further mortality estimate of 5,000. This is an OCR search, not a full reading.
- **Committee house census (`P07` PDF pp. 217–218).** These tables have a deaths column with their own totals, a separate contemporaneous count that the manuscript mentions only as "census tables". It is not a racial breakdown of deaths. Not a required change.
- **Bush-hill figure.** No Black-patient figure was found in the OCR text of the printed Committee Minutes (`P07`). The draft's reading that Rush's figure comes from committee records rests on Rush's own p. 320 wording, and is an inference.
- **Steelman.** §6 presents the case for rounded figures of 5,000 and 240 fairly, and states the limits of `P09` and of Klepp cited at second hand.

---

## 6. Calibration, Copyright, Ethics & Tone Audit
- **Finding Type (`Type C`) Accurate?** YES
- **Confidence Tier Conservative & Accurate?** YES — core claims `DIRECT-PRIMARY`; `C05` non-core and lower.
- **Affected Side's Own Sources Used?** YES — `P05`; one characterization of it must be corrected (R3).
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — none used. Klepp 1997 is cited through `S01` and disclosed.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES, apart from R2 and R3. Observations, not required: the title's "305 Annual Black Burials" omits the Stranger's Ground scope that the text stresses; `en.md` §6 quotes "both inaccurate and defective" without the source's qualifier "in various instances".
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — period racial wording appears only inside quotations with context.
- **Tone Calm, Forensic & Non-Polemical?** YES
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES

Not run: `check_quotes.py` and `validate_project.py` (not part of the audit folder).

---

## 7. Required Revisions

Line numbers refer to the audited files under `drafts/`.

### R1. Klepp's block quotation presented as Hogarth's prose

In the live and saved `S01` HTML, the words after the lead-in "As Klepp has made clear," are inside `<blockquote>`, with an endnote pointing to Klepp p. 168. They are Klepp's words as quoted by Hogarth. The draft says they are Hogarth's and are set without quotation marks.

1. `manuscripts/en.md` line 20: change `Hogarth (`[S01]`, citing Klepp 1997, p. 168) cautions` to `Klepp (1997, p. 168), block-quoted by Hogarth (`[S01]`), cautions`.
2. `manuscripts/en.md` line 47: replace the whole line with: `Hogarth (`[S01]`, p. 1337) then block-quotes Klepp (1997, p. 168) on the evidentiary ceiling of surviving 1793 records regarding African American deaths (Klepp's chapter was not directly inspected; the words are quoted as reproduced in `[S01]`):`
3. `manuscripts/en.md` line 49: delete `As Klepp has made clear, ` from inside the quotation, so it begins `"the true proportion`.
4. `manuscripts/en.md` line 218: change `noted by Hogarth (`[S01]`, citing Klepp 1997, p. 168)` to `stated by Klepp (1997, p. 168), as block-quoted in `[S01]`,`.
5. `README.md` line 35: change `As Hogarth (`S01`, citing Klepp 1997, p. 168) notes,` to `As Klepp (1997, p. 168), block-quoted by Hogarth (`S01`), states,`.
6. `sources.md` line 109: change `and Hogarth's caution (citing Klepp 1997, p. 168, without quotation marks; Klepp's chapter not directly inspected) that` to `and a block quotation from Klepp (1997, p. 168; chapter not directly inspected) stating that`.
7. `sources.yaml` line 190: change `summarizing Klepp (1997, p. 168) in Hogarth's own prose without quotation marks ('As Klepp has made clear, ...')` to `block-quoting Klepp (1997, p. 168), introduced by Hogarth's 'As Klepp has made clear,',`.
8. `claims.yaml` line 43: change `Hogarth's under-recording caution (citing Klepp 1997, p. 168)` to `the under-recording caution (Klepp 1997, p. 168, block-quoted in S01)`.
9. `claims.yaml` line 139: change `states (in Hogarth's prose without quotation marks, citing Klepp 1997, p. 168; Klepp's chapter not directly inspected) that` to `block-quotes Klepp (1997, p. 168; chapter not directly inspected) to the effect that`.
10. `claims.yaml` line 173: change `Hogarth (citing Klepp 1997, p. 168, without quotation marks; Klepp's chapter not directly inspected) writes that` to `S01 block-quotes Klepp (1997, p. 168; chapter not directly inspected):`.

### R2. The 1830 edition's October column

1. `manuscripts/en.md` line 19: change `Every examined Carey edition prints October = `1,993` in its monthly summary while its printed October daily totals sum` to `All four 1793–1794 Carey editions print October = `1,993` in their monthly summaries while their printed October daily totals sum`.
2. `manuscripts/en.md` line 146: after the sentence ending `actually sum to **`1,999`** (`+6`).`, insert: `Carey's 1830 fifth edition (`[P08]`, printed p. 93 / PDF p. 91) prints `10` rather than `16` for October 30, so its October daily totals sum to exactly `1,993`; `[P01]`–`[P04]`, `[P06]` and `[P07]` all print `16`, and these scans do not show which figure reflects the original returns.`
3. `README.md` line 26: change `Carey prints Oct. = `1,993` while` to `Carey's 1793–1794 editions print Oct. = `1,993` while`; after `(cells: `1,998` in `P01`–`P02`; `1,996` in `P03`–`P04`).` add `(The 1830 edition, `P08`, prints Oct. 30 as `10`, not `16`, and its daily totals sum to `1,993`.)`
4. `claims.yaml` line 83: change `Carey prints October=1,993 in his monthly summary while his printed daily totals sum to 1,999` to `Carey's 1793–1794 editions print October=1,993 in the monthly summary while their printed daily totals sum to 1,999`.
5. `claims.yaml`, `C03` `counter_or_nuance_sources` (after line 113): add an entry with `source_id: "P08"`, `locator: "printed p. 93 (PDF p. 91)"`, `note: "The 1830 fifth edition prints October 30 as 10 (16 in P01–P04, P06 and P07), so its October daily totals sum to 1,993."`
6. `sources.yaml` line 152 (`P08` notes): append `Its daily table prints October 30 as 10 (16 in P01–P04, P06 and P07), so the October column sums to the printed 1,993.`
7. `sources.md` line 89 (`P08` Relevance): append the same sentence.

### R3. Jones and Allen on severity

1. `manuscripts/en.md` line 182: delete ` (without addressing claims of milder symptom severity)`. `P05` p. 15 states that "we have suffered equally with the whites, our distress hath been very great". This is the only occurrence in `drafts/`.

After these edits, the verifier re-checks the exact diff before granting `PASS`.

---

## 8. Re-check of the Required Revisions (2027-01-02)

The revisions were applied by the coordinating session, `Claude Sonnet 5.6` (Anthropic), under the maintainer exception for bounded fixes. This is the same company and model as the verifier, so **these fixes did not get a cross-company check**. `meta.yaml` records the editor under `ai_provenance.minor_revision_models`, not `drafting_models`, and the AI notices in `README.md` and `manuscripts/en.md` say so. `CHANGELOG.md`, created at promotion, must say the same.

The differences between the audited and fixed trees were compared line by line and match `fixes.diff`.

| Item | Result | Checked |
| :--- | :---: | :--- |
| R1 (10 edits) | CLOSED | Klepp's words are now attributed to Klepp as block-quoted in `S01`; the lead-in is outside the quotation; the quoted words are unchanged. No leftover "own prose" or "without quotation marks" attribution found |
| R2 (7 edits) | CLOSED | The mismatch is scoped to the 1793–1794 editions and the 1830 reading of `10` is disclosed in the manuscript, `README.md`, `claims.yaml`, `sources.yaml` and `sources.md` |
| R3 (1 edit) | CLOSED | The parenthetical on symptom severity is deleted |
| Exception disclosure | ACCEPTED | One sentence in each of the two AI notices, and `minor_revision_models` in `meta.yaml` |

No other change was found. `claims.yaml`, `sources.yaml` and `meta.yaml` parse. The `evidence/` and `translations/` files are unchanged. No quotation or figure other than those in R1–R3 was altered.

**Result:** R1–R3 are closed and no required item remains open. The verdict is `PASS`, so `C01`–`C05` may be recorded as `ai-independently-verified`. The limits stated in sections 2 and 4 still apply, and the observations marked "not required" in sections 5 and 6 were left as they were.

**Second re-check (2027-01-02).** The paper builder rejects internal claim IDs, so one sentence in `manuscripts/en.md` section 6 (line 221) now says "the related non-core claim about the completeness of Black mortality counts" where it said "non-core claim `C05`". The meaning is unchanged. This edit falls outside R1–R3. It was compared with the passed version, and no other file or line differs. Fixed `drafts/` listing hash: `e9db7431f4c89707fc7b1584f512d346f35e0be4abba95ea0860b22be8f16be1`. Verdict unchanged: `PASS`.
