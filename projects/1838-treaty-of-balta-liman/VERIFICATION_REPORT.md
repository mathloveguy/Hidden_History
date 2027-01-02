# Independent Adversarial Verification Report — `1838-treaty-of-balta-liman`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, the rule files and blank template supplied with them, and live external sources.

> **Published with the project:** The final report is copied to `projects/<slug>/`. It contains no private file contents or long copyrighted passages.

- **Round:** 1
- **Audit Date:** 2027-01-02
- **Draft Version Audited:** `0.1.0` (`author-claimed`), as fixed by the manifest hash below
- **Review Inputs:** 53 files (10 in `drafts/`, 43 in `raw/`). Manifest SHA-256 at intake `d4f97c1a5152abf539ab1c5e1a250443a12365ec2b07589214acaf7ed6d66419`; identical at close. No files added or changed.
- **Drafting Model(s):** `Google Gemini Neon (XHigh)`, `Google Gemini Helium (High)`, `Google Gemini Neon (High)` (Google)
- **Verifier Model:** `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

The primary-source core holds up. The treaty clauses on the 3% + 2% import duties, the 9% + 3% export duties, the two paragraphs of Additional Article III, the 16 November 1838 Declaration and the signing date all match the page images, and no fabricated or materially altered quotation was found. Four bounded defects remain: one misreading of the Turkish Wikipedia baseline (it touches the mainstream contrast of core claim `C02`), one omitted qualifier on the Straits exemption, one characterization of an uninspected book, and one shelfmark string I could not confirm. None changes a treaty finding. All four were corrected and the exact diff re-checked the same day (section 8); the matrices below keep the round 1 findings and mark where they are now closed.

---

## 2. Source-by-Source Verification Matrix

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened (2027-01-02) & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES (shelfmark string unconfirmed, fix 4) | YES | YES | IA metadata live (ARK matches); `raw/` PDF images: title page, PDF pp. 299–303 |
| `P02` | YES | YES | YES | YES | Same volume, PDF pp. 304–305 |
| `P03` | YES | YES | YES | YES | Same volume, PDF pp. 305–306 |
| `P04` | YES | YES | YES | YES | Same volume, PDF pp. 256, 258–259, 261–262 |
| `P05` | YES | YES | YES | YES | IA metadata live; `raw/` images of title page and pp. 533–537 |
| `P06` | YES | YES | YES | YES | IA metadata live (catalog says 1903, title page 1900, as disclosed); PDF pp. 12, 54–55, 344, 346, 348–350 |
| `P07` | YES | YES | YES | YES | IA metadata live; `raw/` images of title page and pp. 695, 697–702 |
| `S01` | YES (`raw/` copy) | YES | YES | YES (short quotes) | `raw/` PDF pp. 38–39 as images, text for the rest. Live site returned HTTP 403 to my request; not bypassed |
| `S02` | YES | YES | YES | YES (short quotes) | DOI resolves live to DergiPark; `raw/` scan pp. 422–425 |
| `S03` | YES | YES | YES | YES (short quotes) | Live article page (vol. 34, no. 266, pp. 67–108) and PDF; `raw/` text search |
| `S04` | YES | YES | YES | YES (short quotes) | DOI resolves live; `raw/` PDF text search (printed pp. 21–25, abstract, bibliography) |
| `S05` | YES | YES | YES | YES (short quotes) | TTK PDF responds live; `raw/` text for p. 606, e-ISBN, footnote citing Avcıoğlu p. 107 |
| `M01` | YES | YES | YES | YES (CC BY-SA, short quotes) | Live revision fetched; identical to `raw/` |
| `M02` | YES | YES | YES | YES | Live revision fetched; identical to `raw/` |
| `M03` | YES | YES | **NO in part** | YES | Live revision fetched; identical to `raw/`. Round 1: the study misread which list item one paragraph explains (fix 1). Corrected; see section 8 |
| `M04` | YES | YES | YES | YES | Live revision fetched; identical to `raw/` |
| `M05` | YES | YES | YES | YES | Live revision fetched; identical to `raw/` |

Limits: treaty and scholarship page images were taken from the drafting side's `raw/` copies. For the four Internet Archive volumes I confirmed the live item metadata, not the live page images.

---

## 3. Quotation Audit

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §4.1, Add. Art. I; `translations/P01.md` passage 3 | `P01` p. 279 | `raw/` page image | YES | |
| `en.md` §4.2, Add. Art. III paras 1–2; `P01.md` passages 4–5 | `P01` p. 280 | `raw/` page image | YES | |
| `en.md` §4.3, Art. IV; `P01.md` passage 2 | `P01` p. 278 | `raw/` page image, zoomed | YES | "per cent," as printed |
| `en.md` §4.3, Art. III phrase; `P01.md` passage 1 | `P01` p. 277 | `raw/` page image | YES | |
| `en.md` §4.4, Art. I and II variant readings | `P01` p. 277; `M01` | `raw/` image; live wikitext | YES | Duplicated clause and typos confirmed in `M01`; Art. VI–VIII readings also confirmed |
| `en.md` §4.4, Declaration; `P02_P03.md` passage 2 | `P02` pp. 281–282 | `raw/` page images | YES | |
| `P02_P03.md` passage 1 | `P02` p. 281 | `raw/` page image | YES | |
| `en.md` §4.4–4.5, Firman; `P02_P03.md` passage 3 | `P03` pp. 282–283 | `raw/` page images | YES | |
| `en.md` §4.1–4.3; `P04_P05_P06.md` passages 1–2 | `P04` pp. 235–236, 238–239 | `raw/` page images | YES | Arts. IV, V, VII and tariff No. 10 |
| `en.md` §3, §4; `P04_P05_P06.md` passage 3 | `P05` pp. 533–537 | `raw/` page images | YES | |
| `en.md` §4.5; `P04_P05_P06.md` passage 4 | `P06` pp. XLI–XLII, 249, 251, 253 | `raw/` page images | YES | Both heading typos and the period after "Balta-Liman" confirmed |
| `en.md` §3–4; `P07.md` all passages | `P07` pp. 695, 697–702 | `raw/` page images | YES | "1828", "18 août", "Calendu" confirmed |
| `en.md` §4.2, block quote | `S01` p. 39 | `raw/` page image | YES | English translation faithful |
| `en.md` §1, §4.4, short phrases | `S01` pp. 39–40 | `raw/` image and text | YES | |
| `sources.yaml` `S02` excerpt | `S02` p. 422 note | `raw/` page image | YES | |
| `en.md` §4.2, `avaidilnemiyye` | `S02` p. 425 | `raw/` page image | YES | |
| `sources.yaml` `S03` excerpt; `en.md` §4.2, §6 | `S03` pp. 104–108 | `raw/` PDF text | YES | |
| `en.md` §2, §4.4; `sources.yaml` `S04` excerpt | `S04` abstract, p. 21, bibliography | `raw/` PDF text | YES | The closing period in "and in any manner of trade therein." is `S04`'s; `P01` p. 277 has a comma |
| `en.md` §4.2; `sources.yaml` `S05` excerpt | `S05` p. 606 | `raw/` PDF text | YES | |
| `en.md` §2, §4, §6 and `README.md` | `M01`, `M02` | live wikitext | YES | |
| `en.md` §2, §4 | `M03`, `M04`, `M05` | live wikitext | YES | Quoted words match (link markup removed); see fix 1 for the `M03` interpretation |

Translations in `translations/` are faithful, including the disclosure of the printed "1828" typo. The conversion of "13 Mars" 1839 to 1 March Julian is arithmetically correct.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | YES | YES | `ai-independently-verified` | Add "as quoted in `M01`" to the Badem note (fix 3) |
| `C02` | YES for the treaty text; NO for one part of the `M03` contrast | YES | YES | `ai-independently-verified` (fix 1 confirmed, section 8) | Both paragraphs confirmed in `P01`, `P04`, `P05`, `P07`, `S02` |
| `C03` | YES | YES | YES | `ai-independently-verified` | 9% + 3% confirmed also in `S02` p. 423 |
| `C04` | YES | YES | YES | `ai-independently-verified` | Seven articles plus `Hatime` confirmed in `S02` pp. 422–424 |
| `C05` | YES | YES | YES | `ai-independently-verified` | |
| `C06` | YES | N/A | YES | `ai-independently-verified` | Shared French wording and composite features of `P06` confirmed |

Figures recomputed: 3 + 2 = 5% on imports sold inland or at the port; 9 + 3 = 12% on exports from the interior; 2% equals two thirds of 3%; November 2012 to December 2026 is more than 14 years.

---

## 5. Adversarial Counter-Evidence Search

- Read the treaty and annexes in context (pp. 276–283) for clauses that would defeat the two-tier transit reading. Article V concerns passage permits only; nothing found overrides Additional Article III.
- Read all five Wikipedia revisions to test the "omits" statements. They hold, apart from the `M03` interpretation in fix 1.
- One web search on the rate structure and transit clause. The result summaries (an 1844 House of Lords debate, a December 1838 press item and reference pages) showed nothing contradicting the component rates. I did not open those pages, so they are not relied on.
- The Ottoman-Turkish print, *BFSP*, Hertslet, *Parliamentary Papers* and Badem's book were not inspected. The study discloses all but the last (fix 3).

Section 6 of `en.md` states the combined-rate reading and the prior Turkish scholarship fairly, subject to fix 3.

---

## 6. Calibration, Copyright, Ethics & Tone Audit
- **Finding Type (`Type A`/`B`/`C`) Accurate?** YES — compression in reference works, with specialist scholarship credited.
- **Confidence Tier Conservative & Accurate?** YES — `CORROBORATED-SYNTHESIS` is appropriate without the Ottoman print.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — Ottoman instruments in translation and Latin-script transcriptions are used; the uninspected original is explained.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — none are listed.
- **Project Status and Tier Equal the Weakest Core Claim?** YES.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES, except fixes 1–3.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — only short quotations from modern works.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — no defamation risk; fix 3 is an accuracy point about a named historian.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — `README.md` and `en.md`.

---

## 7. Required Revisions (bounded, issued in round 1; all applied)

1. **Turkish Wikipedia misreading.** The paragraph with the Salonica–Istanbul example opens with "Yukarıda sıralanan maddelerin sonuncusu" ("the last of the items listed above"). It explains item 5 (customs paid once), not item 4 (transit tax). Remove every statement that it illustrates item 4 or the abolished transit tax. Say only that item 4 states the official tax on transit trade with Britons was abolished and does not give the 0% / 3% distinction of Additional Article III; if the example is kept, attach it to item 5. Places: `manuscripts/en.md` §2 (Turkish Wikipedia bullet) and §4.2 (paragraph beginning "In Turkish scholarship"); `README.md` table, "Transit Duties" row; `sources.md` `[M03]` entry; `claims.yaml` `C02` `mainstream_contrast` and the `M03` baseline note and locator.
2. **Straits exemption is limited to British trade.** `P01` Additional Article III exempts British goods, including foreign goods charged in British vessels and belonging to British subjects. Add that qualifier in `en.md` §1 item 2 (which now reads "Goods passing through the Straits"), in `README.md` (Executive Summary item (4) and the "Transit Duties" table cell) and in the `meta.yaml` `summary`.
3. **Badem was not inspected.** In `en.md` §6 item 1, remove the statement of what "historians who cite 3%", including Badem, "highlight" and leave "without folding in". Say that the sentence is assessed only as quoted in `M01` and that the book (cited there at pp. 59–61) was not inspected. Add it to the uninspected items in §6 item 3, and mark the Badem note under `claims.yaml` `C01` the same way.
4. **Unconfirmed shelfmark.** I confirmed the Foreign Office printed-library stamp on the `P01` title page, but not the string "50 Turkey". Remove that string from `en.md` §3 item 1, `sources.yaml` `P01` `notes` and the `sources.md` `[P01]` entry.

---

## 8. Re-check of the Bounded Fixes (2027-01-02)

**What was compared:** the audited `drafts/` (confirmed file by file against the round 1 intake manifest) and the fixed `drafts/`, line and word level. `raw/` is unchanged. Six files differ: `README.md`, `claims.yaml`, `manuscripts/en.md`, `meta.yaml`, `sources.md`, `sources.yaml`. The four translation files are unchanged. Manifest SHA-256 of the fixed `drafts/` plus the unchanged `raw/` (53 files): `711ba1e67e448c99cf5523de0b3ac1ec8b8fddb0a732c9f03b4cfcf009628016`.

| Item | Result | Checked |
| :--- | :---: | :--- |
| 1. Turkish Wikipedia reading | Closed | `en.md` §2 and §4.2, `README.md` table, `sources.md` `[M03]`, `claims.yaml` `C02` contrast, note and locator. No statement still ties the example to item 4; `en.md` §2 attaches it to item 5, which matches the wikitext |
| 2. Straits qualifier | Closed | `en.md` §1 item 2, `README.md` (table and Executive Summary), `meta.yaml` `summary` |
| 3. Badem not inspected | Closed | `en.md` §6 items 1 and 3, `claims.yaml` `C01` note |
| 4. Shelfmark string | Closed | Removed from `en.md` §3, `sources.yaml` and `sources.md`; no occurrence left in `drafts/` |

**Other changes:** only the disclosure required for the maintainer exception: one sentence in the AI notice of `README.md` and of `en.md`, and `ai_provenance.minor_revision_models` in `meta.yaml`. No quotation, figure or claim statement about the treaty changed beyond the Straits qualifier. `meta.yaml`, `claims.yaml` and `sources.yaml` parse as YAML. I did not run the repository's validator or quote-check scripts.

**Independence note:** the fixes were made by the coordinating session, `Claude Sonnet 5.6`, the same model as this verifier. Under the maintainer exception for minor revisions, those fixes did **not** get a cross-company check. The public AI notice says so; `CHANGELOG.md` must say the same when it is created at Stage 6.

No open items.
