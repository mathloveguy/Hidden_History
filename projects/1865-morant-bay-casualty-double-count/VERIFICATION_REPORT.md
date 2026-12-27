# Independent Adversarial Verification Report — `1865-morant-bay-casualty-double-count`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, live external sources, the supplied `REVISION.diff`, and this verifier's own round 1 report. Nothing was submitted to any external service.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2 (same verifier session as round 1)
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `0.2.0` (changed files dated 2026-12-27 15:07–15:08)
- **Review Inputs:** 43 files in the regenerated `INPUT_MANIFEST.sha256` (SHA-256 `ebf7e86b…a94e`); all 43 passed `shasum -c`. Reverse-applying `REVISION.diff` to a temporary copy of `drafts/` restores the round 1 byte sizes of all six changed files and the manuscript's 1,598 words, so no unlisted change was found in them. `translations/en.md` and both `evidence/` files keep their earlier sizes and timestamps. The four raw PDFs hashed again give the values matched to the live files in round 1. No new page images were rendered in this round.
- **Drafting Model(s):** OpenAI GPT-6 (Codex), OpenAI
- **Verifier Model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`), Anthropic. Cross-company independence confirmed.
- **Outcome:** `PASS WITH MINOR REVISIONS` on 0.2.0; see the re-check of 0.2.1 at the end for the final verdict

---

## 1. Executive Audit Summary

All seven round 1 defects are resolved, and every new figure and attribution matches its source. The core arithmetic is unchanged. The revision introduced two small wording faults, each a lost antecedent: one in `README.md` and one in §5 of the manuscript. Both have exact replacements in section 7.

### Round 1 findings

| Finding | Status | Re-check |
| :--- | :--- | :--- |
| D1 (major), Hole's "About sixty" | Resolved | §4.2 gives about sixty shot, names unascertained [P02, p. 288, answer 3] against 25 casual shootings [P01, p. 24], and says they cannot be reconciled. Matches both page images read in round 1. C01 and C02 record it. |
| D2 (major), competing estimates | Resolved | §6 matches P02 pp. 16–17: at least 800 shot, chiefly by Maroons; 1,500 probably moderate; Eyre's objection (newspapers, rumour, unnamed officers); Eyre's own lack of means to judge; Elkington's ceiling of 500. P. 1 (PDF 6, text layer) confirms the dispatch to Cardwell, January 1866. Fyfe's 25 is in §4.2 [P02, p. 16]. |
| D3 (major), undecided allegations | Resolved | Two allegations, Ensign Cullen's detachment (three men) and Staff Assistant-Surgeon Morris (William Gray), match P01 p. 26. C02 note agrees. |
| D4 (minor), earlier pairing | Resolved, with R2 below | Revision 21524236 (2005-08-21T21:35:26Z) carries the same sentence as 25279084. Registered as `M07`; heading, README, C01 and reference count updated. |
| D5 (minor), Connolly's "soldiers" | Resolved | §2 now says Connolly attributes all 439 to soldiers and contrasts "those engaged in the suppression" [P01, p. 25]. |
| D6 (minor), affected-side gap | Resolved | §6 states the limit of the search, the reliance on British records and accounts, and where to look next. The search history itself cannot be checked; the statement is consistent with the registry, which holds no such testimony or Jamaican newspaper of 1865–1866. |
| D7 (minor), concessions and scope | Resolved | Spanish Town witnesses, agreement with the official execution lists, "many… often" and the hearing of material witnesses match P01 pp. 26 and 8. The limit on Connolly's point is fairly hedged with "chiefly". |

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

"Carried" rows were established in round 1 the same day and their cited text did not change.

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Round 2 basis and notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | Carried (live UFDC PDF, SHA-256 match; printed pp. 7–8, 23–27, 37, 40–41 visual). Pp. 8, 24, 25, 26 rechecked against new text. |
| `P02` | YES | YES | YES | YES | Rechecked: added locators pp. 1, 16–17 (PDF 6, 21–22) and Hole's third answer on p. 288. Other pages carried. |
| `P03` | YES | YES | YES | YES | Carried. |
| `P04` | YES | YES | YES | YES | Carried. |
| `P05` | YES | YES | YES | YES | Carried. |
| `S01` | YES | YES | YES | YES | Rechecked: passage around notes 78–80 and "soldiers killed 439 people". |
| `M01` | YES | YES | YES | YES (cited only) | Carried. |
| `M02` | YES | YES | YES | YES (cited only) | Rechecked against the August sentence. |
| `M03` | YES | YES | YES | YES (cited only) | Rechecked against new §5 wording. |
| `M04` | YES | YES | YES | YES (cited only) | Carried. |
| `M05` | YES | YES | YES | YES (cited only) | Carried. |
| `M06` | YES | YES | YES | YES (copyrighted; cited only) | Carried (live page and Wayback snapshot). |
| `M07` | YES | YES | YES | YES (cited only) | New. Live API wikitext fetched in round 1: timestamp, paragraph opening "Governor Edward Eyre", sentence, edit summary "merged". |

All `source_id` values in `claims.yaml` and all `[P##]`, `[S##]`, `[M##]` citations in the manuscript resolve in `sources.yaml`. Both YAML files parse.

---

## 3. Quotation Audit (100% Coverage Required)

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| §4.1 block and translation | `P01`, p. 25 | Scan, round 1 | YES | Carried; unchanged. |
| §4.2 block and translation | `P01`, p. 26 | Scan, round 1 | YES | Carried; unchanged. |
| §4.3 block and translation | `P03`, p. 118 | Scan, round 1 | YES | Carried; unchanged. |
| §1 "354 more"; §6 "more" | `M01` | Live wikitext, round 1 | YES | Carried; unchanged. |
| §2 "those engaged in the suppression" | `P01`, p. 25 | Scan, round 1 | YES | New quotation; exact. |

### Tables and calculations

Carried, unchanged: 194 + 89 + 68 + 3 = 354; 439 − 354 = 85; 33 + 54 = 87 against 89; 439 + 354 = 793; 354 + 50 + 25 + 10 = 439. New: six Wikipedia revisions (`M01`–`M05`, `M07`), correct.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` (core) | YES | N/A | YES | `ai-independently-verified` after R1–R2 are confirmed | Rechecked: baseline history and counter-source note. |
| `C02` (core) | YES | N/A | YES | `ai-independently-verified` after R1–R2 are confirmed | Rechecked: supporting and counter-source entries. |
| `C03` (non-core) | YES | N/A | YES | `ai-independently-verified` after R1–R2 are confirmed | Carried; unchanged. |

---

## 5. Adversarial Counter-Evidence Search

Carried from round 1: English-language searches of the cited volume, the adjacent report text, the web, and the Wikipedia history and talk page. Its two substantial results, Hole's figure and the estimates in Eyre's dispatch, are now in the manuscript. Still not inspected: Heuman's monograph and the commission's evidence appendix (neither is a registry source). The UK National Archives blog that returned HTTP 403 remains an unverified lead. The §6 steelman now presents the competing estimates fairly.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

Items marked "carried" were not affected by the revision.

- **Finding Type (`Type A`/`B`/`C`) Accurate?** YES — carried.
- **Confidence Tier Conservative & Accurate?** YES — the draft now states that the counts rest on British records and that completeness is not claimed.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — rechecked (§6).
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — none in the registry.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — `author-claimed`, `DIRECT-PRIMARY`.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES — rechecked.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — carried.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — carried.
- **Tone Calm, Forensic & Non-Polemical?** YES — new text checked.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — `README.md`.
- **Internal paths or rework-history notes in `drafts/`?** None found. `meta.yaml` changed only its version.
- **Tooling limit:** `scripts/check_quotes.py` and `validate_project.py` are not in the sealed package and were not run.

---

## 7. Required Revisions / Failure Defects

Both are minor and were introduced by the revision. Apply exactly; change nothing else.

### R1 — `README.md`: "It" no longer refers to the study

- **Exact old text:** `It does not estimate deaths missed by the inquiry.`
- **Exact new text:** `The study does not estimate deaths missed by the inquiry.`
- **Reason:** The sentence before it was replaced, so "It" now reads as the October revision.

### R2 — `manuscripts/en.md` §5: "that merge" has no antecedent

- **Exact old text:** `English Wikipedia revision 21524236 of 21 August 2005 paired 439 deaths`
- **Exact new text:** `English Wikipedia revision 21524236 of 21 August 2005, saved with the edit summary “merged”, paired 439 deaths`
- **Reason:** The next sentence says "before that merge", but the manuscript never mentions a merge. The live revision history gives the edit summary "merged".

### Observations (no change required)

- **O1 (carried):** Revision 396021176 also adds a sentence on Gordon and William Bogle with the same Police News reference.
- **O2:** Eyre gives Elkington's ceiling of 500 together with 251 executions then shown by returns (P02 p. 17), fewer than the commission's later 354. The draft omits the 251; the reported ceiling itself is accurate.

**Outcome of round 2 before the re-check (version 0.2.0):** PASS WITH MINOR REVISIONS

---

## 8. Re-check of version 0.2.1 (2026-12-27)

- **Scope:** `REVISION2.diff` only, by the same verifier session and model. 43 of 43 files pass the regenerated manifest (SHA-256 begins `296102dc05d3f2c2`); no file falls outside it.
- **Nothing else changed:** 0.2.0 rebuilt forward from the 0.1.1 reconstruction plus `REVISION.diff` is identical (`diff -r`) to 0.2.1 with `REVISION2.diff` reversed. The four raw PDF hashes are unchanged.
- **R1:** applied exactly in `README.md`. Resolved.
- **R2:** applied exactly in `manuscripts/en.md` §5. The live Wikipedia API, queried again, gives revision 21524236, 2005-08-21T21:35:26Z, parent 16778769, edit summary `merged`. Resolved.
- **Other changes:** version 0.2.0 to 0.2.1, and the new `ai_provenance.minor_revision_models` field naming Claude Sonnet 5.6, Anthropic. `meta.yaml` parses.
- **Independence of this re-check:** the editing model is the same model as this verifier, and the replacement wording was proposed in section 7 above. This re-check confirms exact application and source support; it is not a cross-company check of those two edits.
- **Rule basis, not verified here:** the coordinating session states that a maintainer exception for minor revisions is written in `WORKFLOW.md` Stage 5. The sealed copies of `WORKFLOW.md` and `AGENTS.md` do not contain it, and `AGENTS.md` there requires every revision model to be listed in `drafting_models`. The verdict below covers the draft's content; the exception itself must be confirmed against the current rules before promotion. `validate_project.py` was not available to check the new field.
- **Claim status:** `C01`, `C02` and `C03` may be recorded as `ai-independently-verified`.

**Final Verdict:** PASS
