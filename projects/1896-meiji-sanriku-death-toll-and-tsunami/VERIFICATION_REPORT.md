# Independent Adversarial Verification Report — `1896-meiji-sanriku-death-toll-and-tsunami`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent using only `drafts/`, `raw/`, `REVISION.diff`, the rule files and live external sources. No draft file or earlier report was changed, and nothing was submitted to any external service.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `0.2.0` (`meta.yaml`), revised files dated 2026-12-27 15:19–15:20
- **Review Inputs:** 53 files (8 in `drafts/`, 45 in `raw/`), all OK against the regenerated `INPUT_MANIFEST.sha256` (SHA-256 `b7fae4cbe0ee05dc37f68f12b357df150f65e93e64d60296c5554996d5111397`); no unlisted or missing files. `REVISION.diff` was reverse-applied to a temporary copy of `drafts/`; the resulting hashes reproduce the round 1 manifest exactly (`863e1f0e6e4035ebd4646d855a21e73d9cc25b9cb0f0513d6db55e40871da3c5`). The diff is therefore the complete change since round 1, and `raw/` is unchanged.
- **Drafting Model(s):** Gemini Helium (XHigh), Google; OpenAI GPT-6 (Codex), OpenAI
- **Verifier Model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`), Anthropic. Cross-company independence confirmed.

**Carried over and rechecked.** "Carried" means the draft text and `raw/` file are unchanged since round 1, so the round 1 finding (live comparison and reading, same day) stands without repetition. "Rechecked" means the item was tested again in this round.

**Viewed in this round:** Hepburn 1872 title page and p. 567 (page images); Cabinet Office chapter 3 p. 42 (rendered); Wordorigins and ADS-L pages, live and archived (text). Other pages viewed in round 1 were not rendered again: *Sunpu-ki* canvases 4, 114, 117–119, 270; *Miyagi-ken Kaishoshi* canvases 3, 185, 189, 248; Scidmore pp. 285–286; Yamashita 2000 (all pages), 2002 (PDF pp. 1–2), 2005 (all); Miyako p. 102; ministry panel PDF pp. 1 and 4; Cabinet Office p. 39.

---

## 1. Executive Audit Summary

All seven round 1 defects are resolved, and each new statement, quotation and locator matches its source. The decisive new evidence, Hepburn's 1872 headword, is confirmed on the page image, character for character. I found no new defect and no change unrelated to the findings. Quotations, figures and calculations carried over from round 1 remain sound.

Open defect count: **0 CRITICAL, 0 MAJOR, 0 MINOR.**

---

## 2. Round 1 Findings

| Finding | Status | Evidence checked in this round |
| :--- | :---: | :--- |
| D1 (MAJOR): pre-1896 evidence missed | RESOLVED | `P04` added and verified. `en.md` §§1, 4.1, 6, `claims.yaml` `C01`, `README.md` and `meta.yaml` now say coinage in 1896 is ruled out, and separate this from the date of English borrowing. First use is still left open. |
| D2 (MAJOR): prior scholarship absent | RESOLVED | `S12` added as `abstract_only` and cited only for what the abstract's last sentence says. July 1896 newspaper uses are reported through `M08` and `M09` and marked as unexamined. |
| D3 (MINOR): Yamashita's own role | RESOLVED | `en.md` §5 and the `S01` note match S01 pp. 89 and 91; locator now includes Section 1. |
| D4 (MINOR): purpose of the commission | RESOLVED | `en.md` §4.2 and the `S05` note match the NDL text (授産方法取調, departure next day, volunteered damage survey). |
| D5 (MINOR): horse count | RESOLVED | p. 42 image: Table 3-3 prints 510 and 507 with no subtotal columns and 1,017 under 馬. `P03` p. 349 has subtotal 1,017 next to 661. The wording is properly hedged ("appears"). |
| D6 (MINOR): article's named sources | RESOLVED | `M04` line 124 cites Utsu et al. (2001), Usami (2003) and *Rika Nenpyo*; the last resolves to the undated entry at line 185. Stated as uninspected. |
| D7 (MINOR): limits section | RESOLVED | §6 now gives the charitable reading of the coinage claim and states that survivor and village accounts were not consulted directly. |

---

## 3. Source-by-Source Verification Matrix (100% Coverage)

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Round 2 basis and notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | Carried. |
| `P02` | YES | YES | YES | YES | Carried. |
| `P03` | YES | YES | YES | YES | Note rechecked (D5); rest carried. |
| `P04` | YES | YES | YES | YES | **New.** Title page: Hepburn, second edition, Shanghai, American Presbyterian Mission Press, 1872. Image n604 = p. 567, right column, TSUNAMI, ツナミ, 海嘯. ARK `t6n05vg6r` matches IA metadata. |
| `S01` | YES | YES | YES | YES | Locator and note rechecked (D3); rest carried. |
| `S02` | YES | YES | YES | YES | Carried. |
| `S03` | YES | YES | YES | YES | Note rechecked (D5); rest carried. |
| `S04` | YES | YES | YES | YES | Carried. |
| `S05` | YES | YES | YES | YES | Note rechecked (D4); rest carried. |
| `S06` | YES | YES | YES | YES | Carried. |
| `S07` | YES | YES | YES | YES | Carried. |
| `S08` | YES | YES | YES | YES | Carried. |
| `S09` | YES | YES | YES | YES | Carried. |
| `S10` | YES | YES | YES | YES | Carried. |
| `S11` | YES | YES | YES | YES | Carried. |
| `S12` | YES | YES | YES (abstract) | YES | **New.** Crossref record fetched in round 1 the same day: authors, title, 62(2), 151–166, DOI, and the abstract's final sentence. Full text not read (HTTP 403), as the entry says. |
| `M01` | YES | YES | YES | YES | Carried. |
| `M02` | YES | YES | YES | YES | Carried. |
| `M03` | YES | YES | YES | YES | Carried. |
| `M04` | YES | YES | YES | YES | Note rechecked (D6); rest carried. |
| `M05` | YES | YES | YES | YES | Carried. |
| `M06` | YES | YES | YES | YES | Carried. |
| `M07` | YES | YES | YES | YES | Carried. |
| `M08` | YES | YES | YES | YES | **New.** David Wilton, 1 April 2024. Live page and Wayback 20240515151525 both report the *Evening Star* of 20 July 1896 with a cry of "tsunami". |
| `M09` | YES | YES | YES | YES | **New.** ADS-L 097130, Jonathan Lighter, 1 March 2010, quoting Mullins, Clements (*Philadelphia Inquirer*, 26 July 1896) and Shapiro (*Semi-Weekly Cedar Falls Gazette*, 28 July 1896). Live page and Wayback 20250512091330 opened. |

`sources.yaml` and `sources.md` each list the same 25 IDs. Every ID cited in `en.md`, `README.md`, `claims.yaml` and the translation files resolves.

---

## 4. Quotation Audit (100% Coverage)

| Quote Location | Source ID & Locator | Compared Against | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §4.1 and `sources.yaml` `P04`, "A large wave which rolls over and inundates the land." | `P04`, p. 567 | Page image (this round) | YES | Entry is complete; only the line break is joined. No cut. |
| `en.md` §4.1, "a great earthquake wave (*tsunami*)" | `P02`, p. 285 | Carried | YES | |
| `en.md` §4.1 and `P02` entry, "a *tsunami* of forty years ago" | `P02`, p. 286 | Carried | YES | |
| 溺死者五千人、世曰津波云々、本多上野介言上之、 (`en.md`, `P01.md`, `sources.yaml`) | `P01`, p. 224 | Carried | YES | |
| `translations/P03.md` total cells and 三、三八七 | `P03`, pp. 348–349 | Carried | YES | Only the closing commentary paragraph changed. |
| 死者 21,959 | `S04` | Carried | YES | |
| 死者は21,959名、家屋流出全半壊1万戸以上、船の被害約7千隻 | `S05` | Carried | YES | |
| "Different Reports of Epicenters and Effects" | `S06` | Carried | YES | |
| from Japanese tsunami, from tsu "harbor" + nami "waves." | `M03`, `M07` | Carried | YES | |

**Translation:** No translation changed. Hepburn's gloss is his own English. Rendering the headword as ツナミ (海嘯, *tsunami*) matches the entry.

---

## 5. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | YES | YES | `ai-independently-verified` | Rechecked. `DIRECT-PRIMARY` is justified by `P04`, `P02` and `P01` for what each print shows. |
| `C02` | YES | N/A | YES | `ai-independently-verified` | Supporting notes rechecked (D3, D4); figures carried. |
| `C03` | YES | N/A | YES | `ai-independently-verified` | Carried, unchanged. |
| `C04` (non-core) | YES | N/A | YES | `ai-independently-verified` | Contrast note rechecked (D6); figures carried. |

---

## 6. Adversarial Counter-Evidence Search

- **Carried from round 1:** searches on the word's history and earlier attestations, and on re-estimates of the death toll (no competing modern re-estimate found).
- **This round:** the new argument was tested for overreach. A 1872 headword rules out coinage for the 1896 disaster. It does not show English borrowing or first use, and the draft claims neither. The July newspaper reports are secondhand and labeled so.
- **Steelman:** §6 now treats the word-history claim fairly alongside the death-toll and counting arguments.

---

## 7. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type C`) Accurate?** YES.
- **Confidence Tier Conservative & Accurate?** YES — `CORROBORATED-SYNTHESIS`, set by `C02`.
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — local government compilations are used; §6 states that survivor and village accounts were not consulted directly.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES.
- **Project Status and Tier Equal the Weakest Core Claim?** YES.
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — no new media; short excerpt from an 1872 book, paraphrase of the rest.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES.

---

## 8. Required Revisions / Failure Defects

None.

**Observations, not conditions of this verdict** (no change is requested):
- `M08` and `M09` carry reference-account IDs although they report antedatings and are not the dominant narrative. The text attributes them clearly.
- The `P04` entry gives the year and page but not "second edition"; the 1872 date and ARK identify the copy.
- `raw/` holds no working copy of `P04`, `M08`, `M09` or `S12`; they were checked live.

**Limits of this audit:** the full text of Cartwright and Nakamura (2008) and the three July 1896 newspapers were not inspected, as the draft itself discloses. Works cited only through intermediaries were not opened. `scripts/check_quotes.py` and `scripts/validate_project.py` are not in the sealed directory and were not run.

**Final Verdict:** PASS
