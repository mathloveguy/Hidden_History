# Independent Adversarial Verification Report — `1880-treaty-of-nango`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agents using `drafts/`, `raw/`, the revision diffs, the earlier verification reports supplied for these re-checks, and live external sources. No project note or request queue was opened.

> **Published with the project:** The final report is copied to `projects/1880-treaty-of-nango/`. It contains no private file contents and no long copyrighted passages.

- **Project:** `1880-treaty-of-nango`
- **Round:** 4 (re-check of the 0.2.2 diff)
- **Audit Date:** 2026-12-26
- **Draft Version Audited:** `0.2.2`. SHA-256 prefixes: `en.md` 80a7fdda, `claims.yaml` 57d8863c, `sources.yaml` 841775fa, `sources.md` e7246c0b, `meta.yaml` ac321603, `README.md` 1d270667, P02 translations c172f66b, P01 translations 63b4e58f, CSV 7e40db91, `ATTRIBUTION.md` 3f2711a5
- **Drafting Model(s):** Google Gemini Neon (Google); OpenAI GPT-6 (Codex), OpenAI gpt-6.1-terra and OpenAI gpt-6.3-astra (OpenAI), as listed in `meta.yaml`
- **Verifier Model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`), Anthropic. No Anthropic model is listed in `ai_provenance.drafting_models`.

The verdict is on the last line.

---

## 1. Executive Audit Summary

Both revisions required in round 3 are applied: `M05` and `S07` now record web archive snapshots, which were opened and contain the cited text. All nine revisions required in round 2 were found applied in round 3 and remain unchanged. Every quotation audited in rounds 2 and 3 matched, and no quotation has changed since. No required revision remains. The optional points in section 7 do not affect any claim.

### What the 0.2.2 diff changes

| File | Change | Result of the R4 re-check |
| :--- | :--- | :--- |
| `sources.yaml` | `snapshot_url` added for `S07` and `M05` | Both addresses opened; support confirmed |
| `sources.md` | "Archived copy" link added for `S07` and `M05` | Same addresses as in `sources.yaml` |
| `README.md`, `manuscripts/en.md` | Disclaimer label now reads "AI-Based Research Notice:" | The rest of each disclaimer sentence is unchanged; the notice is preserved |
| `meta.yaml` | `version` 0.2.1 to 0.2.2 | No other field changed |

**Nothing else changed.** Reverse-applying the diff to a copy of `drafts/` reproduces the SHA-256 prefixes recorded in round 3 for all ten files. All three YAML files parse.

**Archive checks.**
- `S07`: capture of 2015-05-03 at the earlier `webafriqa.net` address. The cited passage, from the start of the negotiations to note 9, is identical to the live `.site` page read in round 3. Notes 7 and 9 give the works and page ranges that `en.md` §6.4 cites.
- `M05`: capture of 2025-10-19. It has the entry's title and the sentence on Nango and Gouri as read on the live page.

**Carried over / rechecked.** "R2" is the audit of 2026-12-23; "R3" and "R4" are the audits of 2026-12-26. Rows marked R2 or R3 rest on text shown unchanged by the reverse-patch tests (0.2.2 to 0.2.1, and 0.2.1 to 0.2.0).

### Revision compliance

| Required revision | Applied? | Checked |
| :--- | :---: | :--- |
| R2-1. Larousse and narrower summary | YES | R3 |
| R2-2. Fofana's identification of the heading | YES | R3 |
| R2-3. Contemporary grounds and arms argument | YES | R3 |
| R2-4. Article I | YES | R3 |
| R2-5. Road work and flintlocks | YES | R3 |
| R2-6. Rambaud's point on the French wording | YES | R3 |
| R2-7. Article VI variant and signature | YES | R3 |
| R2-8. Guillot as counter-source for `C04` | YES | R3 |
| R2-9. Unread specialist literature | YES | R3 |
| R3-1. Snapshot for `M05` | YES | R4 |
| R3-2. Snapshot for `S07` | YES | R4 |

---

## 2. Source-by-Source Verification Matrix

"Live SHA-1" means the stored PDF's SHA-1 equalled one published in the live Internet Archive file list on 2026-12-26.

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | R3: live SHA-1; stored Basel images of pp. 405, 406, 407, 409, 410 (Google Play not re-fetched). R2: other pages. |
| `P02` | YES | YES | YES | YES | R3: live SHA-1; stored scans and live page images of pp. 404, 460, 461, 462. R2: other pages and BnF copy. |
| `P03` | YES | YES | YES | YES | R2 |
| `P04` | YES | YES | YES | YES | R2 |
| `P05` | YES | YES | YES | YES | R3: live SHA-1; scans of pp. 13–14. R2: p. 18 and contents. |
| `P06` | YES | YES | YES | YES | R2 |
| `P07` | YES | YES | YES | YES | R3: live SHA-1; scan of p. 405. R2: pp. 406–407. |
| `P08` | YES | YES | YES | YES | R2 |
| `P09` | YES | YES | YES | YES | R3: scan of p. 653 and live `oldid=14462881` text. |
| `S01` | YES | YES | YES | YES | R3: stored PDF (pp. 826, 833, 843) and live Cambridge article text via the DOI. |
| `S02` | YES | YES | YES | YES (citation only) | R2 |
| `S03` | YES | YES | YES | YES (citation only) | R2 |
| `S04` | YES | YES | YES | YES (citation only) | R3: stored PDF, passage starting on p. 122. R2: p. 123. |
| `S05` | YES | YES | YES | YES (cited only) | R2 |
| `S06` | YES | YES | YES | YES (method cited only) | R2 |
| `S07` | YES | YES | YES | YES (citation only) | R3: live page, Nango paragraph and nn. 7, 9; Open Library record for the ISBN. R4: archive capture. |
| `S08` | YES | YES | YES | YES (citation only) | R3: live Cambridge page, n. 65; Crossref. |
| `S09` | YES | YES | YES (record only) | YES (citation only) | R3: live Persée record; Crossref. Article not read. |
| `S10` | YES | YES | YES (record only) | YES (citation only) | R3: live Persée record, identified by Persée's own document identifier. Chapter not read. |
| `M01` | YES | YES | YES | YES | R3: stored revision, Nango sentence. R2: live check. |
| `M02` | YES | YES | YES | YES | R2 |
| `M03` | YES | YES | YES | YES | R2 |
| `M04` | YES | YES | YES | YES | R2 |
| `M05` | YES | YES | YES | YES (citation only) | R3: live Larousse entry 105069. R4: archive capture. |
| `M06` | YES | YES | YES | YES | R3: live `oldid=242031268`, entry of 3 November and n. 15 (link to p. 103); revision timestamp 2026-12-07. |

Traoré (2012), p. 103, was not inspected. The draft says it could not check that page either.

### Stored files inspected in R3 (SHA-256 prefixes)

Matching the stored source manifest: P01 PDF 45cbb63f; PA405 9bf29c21, PA406 f4a94091, PA407 bf28479b, PA409 9660ec5d, PA410 2374f4d1; P02 PDF 793c639f; P05 PDF 5d50a0e9; P07 PDF cc1d01f7; P09 HTML 25e86e82, p. 653 scan 2269c486; S01 PDF 2baa29f9; S04 PDF a48985a2; M01 HTML 52885500. Page images not compared with the manifest: Gallieni leaves 414 f59fd725, 470 6418bd35, 471 5a48ba77, 472 4587c89e; Bayol p. 13 25233170, p. 14 b5bcadee; Ancelle p. 405 51fc3cc7. R4 added no stored file.

---

## 3. Quotation Audit

No quotation was added or changed in 0.2.2. The rows below are carried over.

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §4.1 and P02 translations, "le protectorat français" | `P02` p. 460; `P09` p. 653 | scans; live page and live text (R3) | YES | Both keep the territorial limit and lack *exclusif*. |
| `en.md` §4.1, "le protectorat exclusif de la France" | `P01` p. 409 | Basel scan (R3) | YES | |
| P02 translations, first objection | `P02` p. 461 n. 1 | stored and live images (R3) | YES | Cut follows "en premier lieu," and ends before the second objection. |
| P02 translations, second objection | `P02` p. 461 n. 1 | stored and live images (R3) | YES | Omitted tail says the concessions were made by the sultan at Nango; meaning unchanged. |
| P02 translations, "sous la signature d'Ahmadou" | `P02` p. 460 | stored and live images (R3) | YES | The sentence continues that the sultan's titles are set out at length (Observation G). |
| P02 translations, Rambaud on the French wording | `P09` p. 653 | scan and live text (R3) | YES | Introduced in the source as Gallieni's observation; the row label says so. |
| P02 translations, signature and seal on both versions | `P09` p. 653 | scan and live text (R3) | YES | |
| P02 translations, "Al-ṣulḥ wa al-hudna wa al-muʿāmala", "umam Frāns" | `S01` p. 843 n. 121 | stored PDF and live article (R3) | YES | |
| All other quotations in `en.md`, `README.md`, `claims.yaml` and both translation files | as listed in R2 | R2 | YES | Unchanged. |

No quotation from `M05`, `S07` or `S08` appears in `drafts/`.

**Translations.** The English renderings added in 0.2.1 omit no qualifier and add no meaning (R3).

### Factual statements changed in 0.2.1 (carried over from R3)

| Statement | Source | Result |
| :--- | :--- | :--- |
| Article I: reciprocal expulsion and punishment in French; placed on the governor, with refugees and asylum, in translation | `P01` p. 407 | Supported |
| Seïdou would allow road improvement if flintlocks were added to the cannon; objects to a white resident | `P02` p. 404 | Supported |
| Gallieni lists and disputes two criticisms | `P02` pp. 461–462 n. 1 | Supported |
| Matthew: arms decisive, divergence the stated reason | `S07` at n. 9 | Supported |
| Ancelle: non-ratification linked to demands judged excessive | `P07` p. 405 | Supported (Observation A) |
| Larousse on Nango and Gouri | `M05` | Supported |
| Saint-Louis translation has no comparable protection clause for the Niger | `P01` pp. 409–410 | Supported |
| Fofana's date, identification, file and transliteration; unverified relation to signed copies | `S01` pp. 833, 843 | Supported |
| Guillot: approval, exclusive Upper Niger trade, dead letter, Bayol's earlier departure | `P05` pp. 13–14 | Supported |
| Gallieni's report of 12 October 1881, known through `S08` | `S08` n. 65 | Supported; second-hand status disclosed |
| Traoré link and Wikipedia attribution of refusal | `M06` n. 15 | Supported as a report of the page |
| Unread works and their page ranges | `M01` nn. 19–20; `S01` nn. 30, 70; `S07` nn. 7, 9 | Supported |

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

`claims.yaml` is unchanged from 0.2.1.

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | YES | YES | `ai-independently-verified` | Changed contrast and counter-sources checked in R3. |
| `C02` | YES | YES | YES | `ai-independently-verified` | The related `en.md` paragraph matches p. 407. |
| `C03` | YES | YES | YES | `ai-independently-verified` | Non-core. Wording follows Gallieni and Fofana. |
| `C04` | YES | YES | YES | `ai-independently-verified` | Guillot included as counter-evidence. |
| `C05` | YES | YES | YES | `ai-independently-verified` | Statement limits the two grounds to what Gallieni reports. |
| `C06` | YES | N/A | YES | `ai-independently-verified` | R2; only the review note changed since. |

---

## 5. Adversarial Counter-Evidence Search

The round 2 searches in English, French and Arabic are carried over. R3 was limited to the changes: the pages cited for them and their surroundings were read, with no new open-ended search. R4 ran no search, since 0.2.2 changes no claim or evidence statement.

Nothing found defeats a core claim. `en.md` §6 states the case for French priority, including Rambaud's strongest point, and §6.1 treats the Larousse reading fairly.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type A`/`B`/`C`) Accurate?** YES — Type C comparison; no discovery claimed.
- **Confidence Tier Conservative & Accurate?** YES — `CORROBORATED-SYNTHESIS`; the Arabic original remains unseen and this is stated.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — `S09` and `S10` appear only as unread works.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — all `author-claimed`, same tier.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — new copyrighted sources are paraphrased or cited only; the archive entries are links.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — in `README.md`, `en.md` and `meta.yaml`.
- **Files in `drafts/` agree with each other?** YES.
- **Rework-history notes in `drafts/`?** None that disclose earlier verdicts or defects. One provenance label mentions the rework (Observation F).

**Scope of the independence check.** It covers the models listed in `meta.yaml`. The 0.2.2 edit adds the two archive links proposed in round 3, changes a disclaimer label and raises the version number. The files do not show who or what applied it, and no entry was added to `drafting_models`. If a model applied it, project rules require that model to be listed, and the verifier's company must differ from it.

---

## 7. Required Revisions / Failure Defects

None.

### Observations (optional)

- A. `en.md` §4.5, "which he considered excessive": Ancelle writes that the demands "parurent tellement exagérées". "Which he says appeared excessive" is closer.
- B. `M06` also describes a most-favoured-nation grant and an assurance against conquest of Toucouleur lands. The draft reports only its attribution of the refusal.
- C. `S07`, in the same paragraph, says the French obtained a protectorate. This supports the Larousse reading and could be noted in §6.1.
- D. `P05`, pp. 13–14, says the Arabic articles did not correspond to the French ones. This corroboration from the French side is not reported.
- E. B. O. Oloruntimehin, *The Segu Tukulor Empire* (1972), listed under further reading in the `M01` revision, is not among the unread works in §6.4.
- F. `meta.yaml`, "OpenAI gpt-6.3-astra (Codex CLI, v0.2.1 rework)": the version note is provenance and could be shortened. When the round closes, add this verifier to `verifier_models`.
- G. P02 translations, engraving section: Gallieni's sentence also says that the sultan's titles are set out at length. Quoting it in full would help `C03`.
- H. `S10` can also take a `snapshot_url` if wanted: `https://web.archive.org/web/20260512123839/https://www.persee.fr/doc/sfhom_1768-7144_1981_mel_5_2_989`. Its Persée identifier already identifies the record consulted.
- I. The "review is pending" sentences and status fields in `README.md`, `en.md`, `meta.yaml` and `claims.yaml` are to be updated at promotion.

---

**Final Verdict:** `PASS`
