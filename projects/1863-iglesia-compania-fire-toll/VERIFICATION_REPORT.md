# Independent Adversarial Verification Report — `1863-iglesia-compania-fire-toll`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, and live external sources.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `0.4.0`
- **Review Inputs:** 87 files in the regenerated `INPUT_MANIFEST.sha256` (SHA-256 `73a408ab4b4da86e3c94def89110a8605f0d029484770c07121bb6ad5e49fa83`), all passing `shasum -c`, plus `REVISION.diff`. Reverse-applying that diff to a temporary copy of `drafts/` reproduces the round 1 manifest hash `1556b160eebce94fade77dded079983798aa318474d262e847a36e3ff14eae40` exactly. The diff is therefore the complete change: seven files changed, and `raw/`, `translations/` and the CSVs did not.
- **Images inspected this round** (PDF pages): P02 140 (top of p. 137); P09 131 (p. 117); P10 106–108, 111–112. Other rows rest on round 1 inspection.
- **Drafting Model(s):** `OpenAI GPT-6 (Codex)`
- **Verifier Model:** `Claude Sonnet 5.6 (claude-sonnet-5-6)`, Anthropic

In the tables, **R2** marks a row rechecked this round and **C** a row carried over from round 1.

---

## 1. Executive Audit Summary

All six round 1 findings have been addressed, and both major defects are resolved. The new statements about the shared press list, the skipped scan opening, the Serrano estimate, the body-removal report and the prior compilations match their sources. One new minor error remains: the alternative name-based count of the p. 137 continuation omits a named servant and gives 13 where it should give 14. The main sums (1,663; 1,719; 766) are unchanged and remain correct.

---

## 2. Source-by-Source Verification Matrix (100% Coverage)

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Status and Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | C. Page 35 now correctly reported as naming *El Ferrocarril*. |
| `P02` | YES | YES | YES | YES | R2 for p. 137; rest C. |
| `P03` | YES | YES | YES | YES | C |
| `P04` | YES | YES | YES | YES | C |
| `P05` | YES | YES | YES | YES | C |
| `P06` | YES | YES | YES | YES | C |
| `P07` | YES | YES | YES | YES | C |
| `P08` | YES | YES | YES | YES | C |
| `P09` | YES | YES | YES | YES | R2. New note on PDF p. 150 matches the round 1 finding; p. 117 transition checked. |
| `P10` | YES | YES | YES | YES | R2. Expanded columns and page range for nos. 27 and 28 confirmed. |
| `S01` | YES | YES | YES | YES | C. Page 30 estimate now reported. |
| `S02` | YES | YES | YES | YES | R2 against round 1 text extraction: just over 1,300; more than 2,000; pp. 591–592. |
| `S03` | YES | YES | YES | YES | R2. Page 20 n. 34 is *El Ferrocarril*, 10 December; n. 35 is *El Bien Público*. |
| `S04` | YES | YES | YES | YES | C (live page parsed in round 1): register ends at 2070; 988–989 are unnamed servants. |
| `M01` | YES | YES | YES | YES | C |
| `M02` | YES | YES | YES | YES | C |
| `M03` | YES | YES | YES | YES | C |

---

## 3. Quotation Audit (100% Coverage)

The revision adds or alters no direct quotation, and `translations/` is unchanged. All rows are carried over.

| Quote Location | Source ID & Locator | Compared Against | Char-for-Char Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §2 "month of May" | P05 p. 168 | page image | YES | C |
| `en.md` §2 two English-article sentences | M01 | live revision | YES | C |
| `en.md` §4.1, `S03.md` "1719 según una de las últimas nóminas oficiales" | S03 p. 20 | live PDF | YES | C. Surrounding body count now reported. |
| `en.md` §4.1, `P10.md` heading and "(Continuará)." | P10 no. 29 | page images | YES | C |
| `en.md` §4.3, `P01.md`, `P02.md` two Cádiz readings | P01 p. 36; P02 p. 108 | page images | YES | C |
| `en.md` §4.4, `P06.md` two Casanova phrases | P06 p. 48 | page image | YES | C |
| `en.md` §4.5, `P04.md` col. 6 sentence; "month of Mary"; "2,074 persons ..." | P04 | page image | YES | C |
| `en.md` §4.5, `P05.md` three phrases | P05 pp. 168–169 | page image, live text | YES | C |
| `en.md` §4.5, `P07.md` judicial phrase | P07 p. 42 | page image | YES | C |
| `P01.md` pp. 35, 37, 41 | P01 | page images | YES | C |
| `P02.md` Advertencia, pp. 109, 113, 131, 135 | P02 | page images | YES | C |
| `P03.md` forenames | P03 PDF 181 | page image | YES | C |
| `P08.md` opening | P08 PDF 1 | page image | YES | C |
| `P09.md` four excerpts | P09 pp. 108, 116, index | page images | YES | C |
| `P10.md` "Unas lavanderas." | P10 no. 30 | page image | YES | C |

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | YES | YES | `ai-independently-verified` | R2. Shared list and body report added. |
| `C02` | YES | YES | YES | `ai-independently-verified` | R2. Dependence now stated. |
| `C03` | YES | YES | YES | `ai-independently-verified` | C |
| `C04` | YES | YES | YES | `ai-independently-verified` after item 1 | R2. Main result correct; one note has a wrong alternative count. |
| `C05` | YES | YES | YES | `ai-independently-verified` | R2. Serrano and body-removal report added. |

Statuses take effect only after item 1 is applied.

---

## 5. Adversarial Counter-Evidence Search

The round 1 searches are carried over; no new search was run. No inspected source establishes a secure minimum above 2,500. The omitted evidence found then (Serrano, the 1,800 body report, the sizes of prior compilations) is now in the draft. Section 6 steelmans the higher figure adequately.

**Rechecks of new statements (R2).**

- No. 27 runs from p. 108 to the start of p. 117; p. 117 then continues with the opening entries of no. 28. The draft's extents are correct.
- The Argomedo entry counts 3 in no. 27 and 2 on p. 108, as stated.
- No. 29 from Dolores Arancibia: the first 75 cells equal the last 75 on p. 119; 103 − 8 + 12 = 107.
- *El Ferrocarril*, as quoted by Palacios Roa: more than 1,600 plus more than 200, total 1,800, expected to pass 2,000. The original is correctly declared uninspected.
- The sentences on the two differing endings and on comparing physical copies are gone, and no leftover of that framing was found.

**Observation (no change required).** The README and §1 name the *El Bien Público* printing as the list revised, while §4.2 rightly leaves open which newspaper's printing the compilers used.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type C`) Accurate?** YES — R2.
- **Confidence Tier Conservative & Accurate?** YES — R2; the two inferences faulted in round 1 are corrected.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — C.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — C.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — still `author-claimed`.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES — R2, subject to item 1.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — R2; only short paraphrase added.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — C.
- **Tone Calm, Forensic & Non-Polemical?** YES — R2.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — R2.

---

## 7. Required Revisions / Failure Defects

**Round 1 findings.** D1 resolved. D2 resolved. D3 resolved in `en.md`; its new supporting figure needs item 1. D4 resolved. D5 resolved. D6 resolved.

### Item 1 — MINOR: the name-based alternative omits a named servant

P02 p. 137, line 10 of the continuation, reads "Cármen Valdivia, i su sirviente" and carries a 1. Counting the daughter on line 7 but not this servant is inconsistent. Twelve lines plus both gives 14, hence 766 + 3 = 769.

**1a. `drafts/evidence/ATTRIBUTION.md`**

Old:

> Counting one person per name line plus the daughter gives 13 instead of 11, or 768 overall if only this section changes.

New:

> Counting everyone mentioned on these lines (one per line, plus the daughter on line seven and the servant on line ten, “Cármen Valdivia, i su sirviente”, which carries a 1) gives 14 instead of 11, or 769 overall if only this section changes.

**1b. `drafts/claims.yaml` (C04, P02 note)**

Old:

> Counting one per line plus the daughter gives 13.

New:

> Counting everyone mentioned, including the daughter on line seven and the servant on line ten, gives 14.

No other text needs to change; neither figure appears in `en.md` or the README.

Verdict at this stage of round 2: pass with minor revisions (item 1). The re-check below supersedes it.

---

## 8. Re-check of the Minor Revision (2026-12-27)

- **Version checked:** `0.4.1`, regenerated `INPUT_MANIFEST.sha256` (SHA-256 `b836aa12ef69a5e9d2a53e1d5c61242b47b4972f077f68c99b4e0153ad95a88c`); all 87 files pass `shasum -c`.
- **Diff completeness:** reverse-applying `REVISION2.diff` to a temporary copy of `drafts/` reproduces the round 2 manifest hash `73a408ab4b4da86e3c94def89110a8605f0d029484770c07121bb6ad5e49fa83`. Only `claims.yaml`, `evidence/ATTRIBUTION.md` and `meta.yaml` changed.
- **Item 1a and 1b:** applied exactly as written. The figures 14 and 769 agree with p. 137 (766 + 3). No "768" or "gives 13" remains in `drafts/`. The three YAML files parse.
- **Other changes:** `meta.yaml` moves to `0.4.1` and records the editor in `ai_provenance.minor_revision_models`, as the maintainer exception in WORKFLOW.md Stage 5 requires. `verification_status` is unchanged.
- **Independence note:** the editor of this fix, Claude Sonnet 5.6 (Anthropic), is the same model and company as this verifier. The fix therefore had no cross-company check. The drafting company (OpenAI) still differs from the verifier's.
- **Required at promotion (audit notes, not a draft defect):** as WORKFLOW.md Stage 5 directs, the public AI notice and `CHANGELOG.md` must say that the version 0.4.1 minor fix did not get a cross-company check.
- **Result:** item 1 is closed and no defect remains. The claim statuses in section 4 now apply: `C01`–`C05` `ai-independently-verified`. The one-error remark in section 1 is superseded.

**Final Verdict:** PASS
