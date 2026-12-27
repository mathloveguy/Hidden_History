# Independent Adversarial Verification Report — `1885-bombay-burmah-hluttaw-blunder`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agents using only the sealed `drafts/`, `raw/`, `REVISION.diff`, the rule files supplied with them, live external sources, and the verifier's own round 1 report. No other review or verification report was opened.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `meta.yaml` version 0.2.0 (`published_date: null`, `last_verified: null`)
- **Review Inputs:** 53 files in `INPUT_MANIFEST.sha256` (manifest SHA-256 `c26fb60611e255b75af8aba95d526998e09ad535357235540b774daef4555690`); all 53 matched. The revision is taken from `REVISION.diff`: `README.md`, `claims.yaml`, `manuscripts/en.md`, `meta.yaml`, `sources.md`, `sources.yaml`, `translations/S01.md`. File times agree: only these seven files are newer than the round 1 report. No input was changed by the verifier.
- **Drafting Model(s):** Gemini Helium (XHigh), Google; GPT-6 (Codex), OpenAI (which also made this revision)
- **Verifier Model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`), Anthropic. Independent of both drafting companies.
- **Verdict:** see the last line.

**Rechecked in round 2:** page images of P01 printed pp. 200, 202 and 206; P02 p. 135; S01 p. 707 (PDF 726). S01 pp. 705–706 and P01 p. 203 were read at the close of round 1 from the same, unchanged files. Burmese strings were compared by code point. Everything marked "carried over" rests on the round 1 audit of 2026-12-27 and was not repeated.

---

## 1. Executive Audit Summary

All seven round 1 findings are addressed. The new figures, attributions and locators agree with the pages, and both Burmese quotations now match the print. No critical or major defect was found. Two small wording fixes remain in the new text of `manuscripts/en.md`: two chronicle statements are given in the author's own voice without the proposal they answer, and one paraphrase of Geary drops the qualifier "real".

### Disposition of round 1 findings

| Finding | Status | Evidence |
| :--- | :--- | :--- |
| D1 (major) neaped logs | Resolved | p. 202 margin reads "including 18,728 neaped from 1881"; p. 200 carries Jones's objection of 21 August and Popert's certificate and deduction argument. `en.md`, `README.md`, `claims.yaml`, `sources.md` and `sources.yaml` report them as contentions, not as a corrected count. |
| D2 (major) Symes §8 | Resolved | p. 206 §8 supports all three new sentences. |
| D3 (major) Geary | Resolved, one word (item 2) | p. 135 supports the actor, motive and opposing minister. |
| D4 (major) chronicle non-payment and seizure | Resolved, attribution wording (item 1) | S01 p. 706 supports non-payment, the third-state tribunal reply and seizure; p. 707 says the Viceroy sent the ultimatum on hearing of the seizure. |
| D5 (minor) tone marks | Resolved | U+1037 present in the right position in `en.md`, `translations/S01.md` and `sources.yaml`; no old form remains. |
| D6 (minor) prior-work disclosure | Resolved | The new limits paragraph names what was not consulted. |
| D7 (minor) S01 record | Resolved by disclosure | Publisher added; the record says no snapshot could be verified. See the note under §7. |

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Basis |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | Carried over (live IA metadata, URL status, file hashes, page offsets). Rechecked: pp. 200, 202, 206 for the new statements and the new `sources.yaml` note. |
| `P02` | YES | YES | YES | YES | Carried over. Rechecked: p. 135. |
| `P03` | YES | YES | YES | YES | Carried over; not touched by the revision. |
| `S01` | YES | YES | YES | YES (short phrases only) | Carried over (catalogue page, identical live scan hash, title and printing pages with publisher). Rechecked: p. 707 and the changed record. A CDX query for the catalogue page on 2026-12-27 returned no snapshot; the query for the scan link timed out. |
| `M01` | YES | YES | YES | YES | Carried over (live revision 1020968 identical to `raw/`). |
| `M02` | YES | YES | YES | YES | Carried over (live revision 1390862769). |
| `M03` | YES | YES | YES | YES | Carried over (live revision 1390633680). |

---

## 3. Quotation Audit (100% Coverage Required)

| Quote Location | Source ID & Locator | Character-for-Character Match? | Basis |
| :--- | :--- | :---: | :--- |
| `en.md`, `translations/P01.md`: p. 205 §7 sentence | P01 p. 205 | YES | Carried over |
| `en.md`, `translations/P01.md`: "obvious blunder in addition" sentence | P01 p. 207 §2 | YES | Carried over |
| `en.md`, `translations/P01.md`: petition condition | P01 p. 256 | YES | Carried over |
| `sources.yaml` P01 excerpt | P01 p. 205 | YES | Carried over |
| `en.md`, `translations/S01.md`: relief phrase | S01 p. 708 | YES | Carried over |
| `en.md`, `translations/S01.md`, `sources.yaml`: "over 56,000" | S01 p. 702 | YES | Rechecked by code point against the round 1 scan reading |
| `en.md`, `translations/S01.md`: "over 2,300,000" | S01 p. 702 | YES | Rechecked by code point against the round 1 scan reading |
| `translations/M01.md` (three clauses), `sources.yaml` M01 excerpt | M01 lines 31, 33 | YES | Carried over |

The S01 title strings in `sources.md` and `sources.yaml` were checked by code point and are intact. Transliterations and English renderings of the two corrected phrases are unchanged and remain accurate. No new quotation was introduced.

**Calculations.** `calculations.csv` is unchanged and its round 1 recomputation stands. In the changed text, 109,669 + 4,388 = 114,057, which is 76 below 114,133.

### New and changed statements

| Statement (file) | Source checked | Result |
| :--- | :--- | :--- |
| Margin says 114,057 includes 18,728 neaped from 1881; 76-log gap unexplained (`en.md`) | P01 p. 202 | Supported |
| Jones, 21 August; Popert's certificate on 1881–82 logs; drift to be deducted (`en.md`, `claims.yaml`, `README.md`, `sources.md`, `sources.yaml`) | P01 p. 200 | Supported |
| Full inquiry needed; decree nevertheless rests on insufficient and inaccurate data; demand far above what could be due or paid (`en.md`, `claims.yaml`) | P01 p. 206 §8 | Supported |
| Geary: no intention of insisting; Kinwoon Mingyee, friend of the company, against the Tyndah (`en.md`, `claims.yaml`) | P02 p. 135 | Supported except the dropped "real" (item 2) |
| Non-payment; third-state tribunal; seizure of elephants and forest property; ultimatum on hearing of it (`en.md`) | S01 pp. 706–707 | Supported as the chronicle's account; wording needs item 1 |
| Representatives asked the envoy to seek relief; he relayed it (`en.md`, `claims.yaml`, `README.md`) | S01 p. 706 | Supported |
| Seizure does not establish receipt; neither text records a final settlement or amount (`en.md`, `claims.yaml`, `README.md`) | S01 pp. 706–709, P01 p. 256 | Supported, appropriately cautious |
| Limits paragraph on Keeton, Stewart and the Sein Mi Mi Oo front matter (`en.md`) | `raw/` listing and round 1 reading | Consistent |
| Ledi Mandaing Press, Rangoon; local catalogue number only (`sources.yaml`, `sources.md`) | S01 title page (carried over) | Supported |
| Version 0.2.0, review summary, abstract (`meta.yaml`) | diff and manuscript | Consistent; status remains `author-claimed` |

No unrelated content change appears in the diff.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | N/A | YES | `ai-independently-verified` after PASS | Carried over; statement unchanged. |
| `C02` | YES | YES | YES | `ai-independently-verified` after PASS | Counter-note now carries the neaped-log, drift and Symes objections. |
| `C03` | YES | YES | YES | `ai-independently-verified` after PASS | Now reports non-payment and seizure without inferring receipt or remission. |

The confidence tier stays `PROVISIONAL-HYPOTHESIS` for all three.

---

## 5. Adversarial Counter-Evidence Search

Carried over from round 1: English and Burmese searches, a 2024 Yadanabon University article and the Banerjee excerpt in `raw/`, both of which repeat Rs. 23,59,066 without noting the addition error. Nothing found refutes the arithmetic. Keeton, Stewart, Macaulay and the body of the Sein Mi Mi Oo dissertation were not read; the draft claims no novelty and no specialist consensus.

One further observation, not a required change: Geary p. 135 describes the Burmese refusal of arbitration as a refusal to submit a revenue decree to a foreign arbitrator, while the chronicle says the Hluttaw would accept a tribunal of a state friendly to both countries. The draft attributes the chronicle version to the chronicle, which is sufficient.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type accurate?** YES — Type C.
- **Confidence tier conservative and accurate?** YES.
- **Affected side's own sources used, or their absence explained?** YES.
- **`abstract_only` / `metadata_only` sources cited only as allowed?** YES — none.
- **Project status and tier equal the weakest core claim?** YES.
- **Source criticism applied; claims not stronger than their sources?** YES, subject to item 1.
- **Zero copyrighted full texts or unlicensed media in `drafts/`?** YES.
- **Living-person defamation / cultural sensitivity clear?** YES.
- **Tone calm, forensic, non-polemical?** YES.
- **AI-research and non-author-verified disclaimer present?** YES.

---

## 7. Required Revisions

Both items are in `manuscripts/en.md`. Each old text occurs exactly once.

### Item 1 — minor: attribute the chronicle's account and state what the Hluttaw answered

Old text:

> In its account, the Hluttaw replied that only a foreign state friendly to both countries should form a tribunal. Officials then seized the company's elephants and forest property. The Viceroy sent his ultimatum on hearing of the seizure. [S01] pp. 706–707.

New text:

> In its account, the Hluttaw answered a proposal for a tribunal under an officer sent by the Viceroy by saying that only a foreign state friendly to both countries should form one. The chronicle says that officials then seized the company's elephants and forest property, and that the Viceroy sent his ultimatum on hearing of the seizure. [S01] pp. 706–707.

Reason: S01 p. 706 reports that proposal before the reply. The reason for the ultimatum is the chronicle's assertion, and the draft elsewhere says the texts considered cannot weigh the timber case in the decision for war.

### Item 2 — minor: restore Geary's qualifier

Old text:

> Geary wrote in 1886 that there was no intention of insisting on payment.

New text:

> Geary wrote in 1886 that there was no real intention of insisting on payment.

Reason: P02 p. 135 says "no real intention".

### Notes for promotion (outside the text verdict)

- `S01` has a canonical URL and a local catalogue number but no persistent identifier or snapshot. The draft says so. The pre-promotion checklist and METHODOLOGY ask for one, so the coordinator should resolve this before publication.
- (Superseded by the re-check below.) The round 2 outcome was not yet a pass. Under WORKFLOW Stage 5 the exact diff of the two items must be re-checked first. If the coordinator applies them, record the editor under `ai_provenance.minor_revision_models` and disclose that those fixes had no cross-company check.
- The internal-review entry precondition of Stage 5 could not be checked from the sealed folder.

---

Round 2 outcome before the re-check: minor revisions required (superseded by the section below).

---

## Re-check of the two minor revisions (2026-12-27)

- **Draft version:** 0.2.1. **Inputs:** 53 of 53 files match the regenerated `INPUT_MANIFEST.sha256` (SHA-256 `1a5cfebf0d80966a12306d5bcce936058c81fe973ee1b4b8320bb66528e3a64a`). Only `manuscripts/en.md` and `meta.yaml` are newer than the report above, matching `REVISION2.diff`.
- **Item 1:** applied exactly. The old text is gone and the new text occurs once. It agrees with S01 pp. 706-707.
- **Item 2:** applied exactly. It agrees with P02 p. 135.
- **`meta.yaml`:** version 0.2.1 and `ai_provenance.minor_revision_models` (Claude Sonnet 5.6, Anthropic) added. No other change.
- **Who checked what:** the editor and this verifier are the same model from the same company, and the applied wording is the wording this verifier proposed. These two fixes therefore had no cross-company check. The maintainer exception in WORKFLOW Stage 5 permits this with disclosure.
- **`S01` identifier:** not counted as a defect. The round 1 fix allowed recording that no snapshot could be confirmed, and the record says so. METHODOLOGY names DOI, ARK, IIIF manifest, HathiTrust handle or a web snapshot, and a catalogue number is not in that list, so accepting it is the coordinator's policy decision. The precedent the coordinator mentioned was not checked. No save request was submitted.

No defect remains in the audited text.

**Required at promotion (audit note):** the public AI notice in `manuscripts/en.md` and `README.md` does not yet disclose the exception. Add this sentence to both notices, state the same in `CHANGELOG.md`, and carry it into any localized edition: "After the independent review, the coordinating session (Claude Sonnet 5.6, Anthropic) applied two small wording fixes that did not get a cross-company check." Apart from this note, status fields and dates, any further edit goes back to the verifier as a diff.

**Final Verdict:** PASS
