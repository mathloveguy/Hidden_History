# Independent Adversarial Verification Report — `1903-chinese-immigration-section-six`

> **Verifier Isolation Confirmation:** I did not draft, rework or internally review this study. I used only the rule files, the template, `drafts/`, `raw/` and public sources. I opened no parent study, earlier report or drafting note.

- **Round:** 2
- **Audit Date:** 2026-12-29
- **Draft Version Audited:** 0.2.1 (full audit, `drafts/`); 0.2.2 (re-check of the changes, `drafts_revised/`)
- **Review Inputs:** 146 files; SHA-256 of the intake manifest `07d874d4978cb49e4ccc4208d6aa86b9364326e35f0613fe195fc3022683f0b0` (full manifest in the appendix). Re-hashed at close: no change, no additions to the inputs. This report file is the only file written in the folder.
- **Drafting Model(s):** OpenAI GPT-6 (Codex), the only drafting or rework model listed in `meta.yaml` `ai_provenance.drafting_models`. Cross-company independence from Anthropic is confirmed on that record.
- **Verifier Model:** Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic
- **Final Verdict:** `PASS`

Sections 1–7 and the appendix record the audit of version 0.2.1. The verdict above reflects the re-check of version 0.2.2 at the end of this report.

---

## 1. Executive Audit Summary

The central readings hold. On the page scans, both 1900 prints and the English 1903 print give the children the father's nationality; the French 1903 paragraph 4 ends at "son mari."; the French lesson changes the recipient and drops "satisfaisante"; the Senate inserted paragraph (d); and the eight pages of English c. 95 contain no attendant refund. Every quotation matches. I found no fabricated or altered wording and no prior work that defeats the comparison. Three bounded defects need correction: an undated description of Adilman's remark, a statement about the 1900 Act cited to other documents, and an undisclosed dependence between two teaching extracts.

## 2. Required Revisions

**R1 (MINOR) — Adilman's remark is not identified as concerning 1887.**
- Locator: `manuscripts/en.md` §2, "She doubted that the provision for women married to men outside the designated group assisted many women."
- Evidence: S01 printed p. 56 (PDF p. 4) speaks of the **1887** exemption from the tax ("The first exception occured in 1887 ... This legislation probably did not enable many women to immigrate"). The sentence names no year and sits in a discussion of the 1900 and 1903 wording, so it reads as an assessment of the later nationality paragraph, which §4.2 itself distinguishes from the 1887 duty rule.
- Smallest fix: replace "the provision for women married to men outside the designated group" with "the 1887 tax exemption for a woman of Chinese origin whose husband was not of Chinese origin".

**R2 (MINOR) — A claim about the 1900 Act lacks a citation to it.**
- Locator: `manuscripts/en.md` §4.1, last paragraph, "under section 18 of the 1900 act ... [P03] [P04] [M01] [M02]"; `sources.yaml` and `sources.md`, P01 locator.
- Evidence: P03 and P04 are the 1903 Act. The P01 locator covers §§2–4 and 6–8, pp. 215–217, images 001–002, and omits §18. The claim itself is correct: I read 1900 §18(2) on p. 220 (`raw/i-30825-004.jpg`), "within twelve months of such registration". (Its margin note says "six months"; the body text governs.)
- Smallest fix: add `[P01]` to that sentence and add "§18, p. 220, image i-30825-004" to the P01 locator in both source files.

**R3 (MINOR) — The Regina English extract is not independent of the handout, and this is not disclosed.**
- Locator: `en.md` §4.1 ("The stopping point alone cannot identify a source...") and §6 "Searches and gaps"; `sources.yaml`/`sources.md` M03.
- Evidence: M03 Document 14 (from PDF p. 15) shares long word-for-word runs with M01, including the 1885 preamble and §1 (74 tokens), 1903 (d) with the same cut at "master" (64 tokens), and 1923 passages with matching cuts. Both read "unless the context other requires", where the asian.ca transcription of the 1885 Act (checked 2026-12-29; not an original print) reads "otherwise". METHODOLOGY §3.3 requires an independence check.
- Effect: the narrow conclusion survives, because the French Regina text takes official French wording and still stops at *maître*. But the shared English endpoint is one selection, not two witnesses.
- Smallest fix: after the Regina sentence in §4.1 add: "The Regina English extract repeats wording, cuts and a copying slip found in the handout, so the two English extracts should be treated as one selection." Add the same note to M03.

No other change is required for `PASS`. Any edit beyond R1–R3 needs its own check.

### Advisory only (not required)
- P05 and P09 carry bare Internet Archive identifiers. Their ARKs are `ark:/13960/t9865bj6x` and `ark:/13960/t4nk6600d`. S01 has ISBN/OCLC and no snapshot of the online copy (METHODOLOGY §3.2 lists ARK, DOI, IIIF, HathiTrust or a snapshot); the Wayback service was offline when I tried.
- The OCR of P21 Appendix I, which continues through 1904–1906, shows no Chinese Immigration amending act in those years. This narrows, but does not close, the gap the draft states honestly.
- C05 is labelled `DIRECT-PRIMARY` for a late recollection in a teaching sheet. Its note confines the label to the sheet's contents, and the claim is non-core.
- `en.md` §7 is a pointer to `sources.md`. The Stage 6 PDFs must carry the full bibliography, and a French edition is needed under AGENTS §2.

## 3. Source-by-Source Verification Matrix

All 39 canonical and snapshot URLs answered HTTP 200 or 206 to a ranged request on 2026-12-29 (a response shows reachability, not content). "Live = raw" means a fresh download had the same SHA-256 (prefix) as the `raw/` file.

| ID | Exists | Metadata | Locator supports | License safe | Opened and notes |
| :-- | :--: | :--: | :--: | :--: | :-- |
| P01 | YES | YES | YES, but see R2 | YES | images 001, 002 (live=raw for 002), 004 |
| P02 | YES | YES | YES | YES | image i-30833-002 (live=raw); gallery captions say Chap. 35, page says 32 |
| P03 | YES | YES | YES | YES | images 001–004 (001–003 live=raw) |
| P04 | YES | YES | YES | YES | images 001–003 (all live=raw) |
| P05 | YES | YES (15 May 1902) | YES | YES | raw PDF p. 163, p. 67 |
| P06 | YES | YES | YES | YES | i-30830-001 (live=raw) |
| P07 | YES | YES | YES | YES | i-33476-001 (live=raw) |
| P08 | YES | YES | YES | YES | quote sheet (live=raw), both pages of text |
| P09 | YES | YES | YES | YES | raw PDF p. 179, p. 107 |
| P10 | YES | YES (ARK matches) | YES | YES | raw images 463–466, 470 (date confirmed "April 3, 1903" at enlargement) |
| P11 | YES | YES | YES | YES | raw images 1293, 1295–1298 |
| P12 | YES | YES | YES | YES | raw pp. 226, 227, 246 |
| P13 | YES | YES | YES | YES | raw pp. 226, 227, 246 |
| P14 | YES | YES | YES | YES | raw p. 359 |
| P15 | YES | YES | YES | YES | raw p. 359 |
| P16 | YES | YES | YES | YES | raw p. 435 |
| P17 | YES | YES | YES | YES | raw pp. 480–481 |
| P18 | YES | YES (volume imprint 1906; instruments 1907) | YES | YES | raw title leaf, pp. ix–xv as PDF 15–21 (title, ix, x, xi, xii, xiii, xiv, xv) |
| P19 | YES | YES | YES | YES | raw title leaf and all of pp. 1735–1742 |
| P20 | YES | YES | YES | YES | raw title leaf, pp. 2941, 2956 |
| P21 | YES | YES | YES | YES | raw title leaf, errata, pp. 2961, 2995, 3001, 3071 |
| P22 | YES | YES | YES | YES | raw pp. 333–334 |
| P23 | YES | YES | YES | YES | raw pp. 191–193 |
| S01 | YES | YES (LSI record) | YES for p. 56; see R1 | YES (citation only) | chapter PDF (live=raw), text of p. 56 and notes 12–13 |
| M01 | YES | YES (6 pp.) | YES | YES (short excerpts) | PDF live=raw; text and p. 3 rendered |
| M02 | YES | YES (11 pp.) | YES | YES | PDF live=raw; pp. 5, 6 rendered; text of directions and scenarios |
| M03 | YES | YES | YES; see R3 | YES | PDF live=raw; p. 16 rendered |
| M04 | YES | YES | YES | YES | PDF live=raw; p. 16 rendered |

**Limits of access.** For P10–P17 I compared the `raw/` page images only and did not retrieve page images from parl.canadiana.ca (the draft records a restriction there; the volume URLs did answer). For P05, P09 and P18–P23 the page images are from `raw/`; I did not compare them pixel for pixel with the live PDFs. I downloaded Internet Archive OCR text of RSC volumes I, II and IV for searching. `raw/` files not tied to a cited locator above were not all opened.

## 4. Quotation Audit

Compared with page images (PDF text plus rendering for teaching files), not OCR alone.

| Quotation (where used) | Source | Match |
| :-- | :-- | :--: |
| "the person paying the same" (en §4.1, translations) | P03 p. 106 | YES |
| "pourra être remboursé à celui qui l’aura payé," (en §4.1, translations) | P04 p. 106 | YES |
| "à la personne payant la personne chinoise," (en §4.1, translations) | M02 p. 6 | YES |
| "preuve satisfaisante" (en §4.1, translations) | P04 p. 107 | YES |
| "et les enfants de la dite femme ... que leur père." (en §4.2, translations) | P02 p. 223 | YES |
| "the children of the said wife and husband ... as the father." (en §4.2, translations) | P03 p. 107; also P01 p. 217, P09 p. 107 | YES |
| "réputée appartenir à la même nationalité que son mari." (en §4.2, translations) | P04 p. 107 | YES |
| "cinq cents piastres" / "cinq cent dollars" | P04 p. 106 / M02 p. 6 | YES |
| "domestique ou serviteur" / "assistant personnel ou le servant" | P04 / M02 | YES |
| "voyageant en Canada" / "en visite au Canada" | P04 / M02 | YES |
| "réputée appartenir", "mari" / "considérée", "époux" | P02 p. 223 / M02 p. 5 | YES |
| *maître*, *capitaine*, *conducteur* | P04 pp. 105, 107 | YES |
| Title of the French lesson (sources) | M02 p. 1 | YES |

No homoglyphs and no private or internal paths found in `drafts/`. English renderings of the French are faithful and are marked as editorial.

## 5. Claim-by-Claim Audit

| Claim | Supported | Translation | Counter-evidence | Recommended status | Notes |
| :-- | :--: | :--: | :--: | :-- | :-- |
| C01 | YES | N/A | YES | verified | dates, amounts, repeal list and 1902 §24 read on scans |
| C02 (core) | YES | YES | YES | verified after R3 | 1903 (d) read in full in both prints; R2 concerns the related §18 sentence |
| C03 (core) | YES | YES | YES | verified | one French copy only, as disclosed |
| C04 | YES | YES | YES | verified | 1887 both languages |
| C05 | YES | N/A | YES | verified | see advisory |
| C06 (core) | YES | YES | YES | verified | bill p. 2 line 33 / French line 41; 18, 23 June; 3 July |
| C07 | YES | YES | YES | verified | both debate reports show the stated sequence |
| C08 | YES | N/A | YES | verified | first print $500/$100/$500/$100; passed print and Acts $500/$200/$500/$500 |
| C09 (core) | YES | N/A | YES | verified | whole chapter, schedule ditto mark, appendices, 1907 and 1908 amendments read |

In this table, "verified" means eligible for `ai-independently-verified` once R1–R3 pass the diff check; nothing is upgraded before that. The comparison table's rows agree with these readings.

## 6. Adversarial Counter-Evidence and Prior Work

- Web searches in English (French version, omission, attendant refund, Senate amendment), French (RSC 1906 c. 95 wording; the 1903 nationality sentence) and Chinese (1903 Act, head tax, attendant refund, wives of foreigners, children's nationality) found no text or study addressing the French omission or defeating the findings.
- Internet Archive title searches for the French revision and French 1903 annual volume found no c. 95 and no second French impression, only criminal-law selections for the revision. This agrees with the draft's stated gap. It does not show none exists.
- The Regina French extract was tested as a competing explanation for the endpoint (R3). The draft treats a printing or drafting difference as open and attributes no motive or effect; the steelman is fair.
- Search was time-limited. Monograph, thesis, paywalled, newspaper and association records were not searched; novelty is not established, and the draft says so.

## 7. Calibration, Copyright, Ethics and Tone

- **Finding Type C:** YES. It compares parallel language versions and teaching renderings.
- **Tier `DIRECT-PRIMARY`:** YES for all core claims, scoped to what the prints say.
- **Affected side:** YES, narrowly. One recollection (P08), used for no core finding; the limits and searches are disclosed.
- **No `abstract_only`/`metadata_only` source:** YES.
- **Project status and tier equal the weakest core claim:** YES (`author-claimed` now).
- **Claims not stronger than sources:** YES, subject to R1–R3.
- **No copyrighted full text or unlicensed media in `drafts/`:** YES.
- **Living persons and cultural sensitivity:** no concern found.
- **Calm, non-polemical tone:** YES.
- **AI-research and non-author-verified notice:** YES, in README and manuscript.
- **Not checkable from these inputs:** the Stage 4 internal `CLEAN PASS`, the repository scripts, and Stage 6 builds. The draft's account of its own searches is taken as a record, not independently reproduced.

## Appendix: intake SHA-256 manifest

```
5d0d507e3155859e4b289573e0998a38e8e528dafcb2345798de53bd8650aeb8  AGENTS.md
99e48810a1bb0689eb7ddec1eb3405fcaad2ba06fdc3eeed0afc873dc4d6f4b4  METHODOLOGY.md
47899ae15e9a221d7ff0946b572ca288e050ad4480e03f91a4e35a492c3130d3  WORKFLOW.md
bb926a9caba28b18ccac72990943c169352eb52da03d4fb13f9edadc4ed4fd08  drafts/README.md
fa60502dfd6d273fcff4e41182614ed648eba770712bade3c42dd46186cae705  drafts/claims.yaml
f07bb128328ce29c3bab19e18150b18721caecadcd7b113fbbe2d30cc768619b  drafts/evidence/ATTRIBUTION.md
ab5db5f5a1fe2323293f4147538ee0cabedc0a5389fcc3944e25cbf11b178a43  drafts/evidence/section-six.csv
c15727b76034287e9bee2cf1f96851399a6ac5920331790c0d167f89dc7c2646  drafts/manuscripts/en.md
7f0ad07a4ac6319ae2b21dbb918ec5bf78c84a33a8db3ca0e0fc047fc594c405  drafts/meta.yaml
bc0c44b5711f7230162452a8299cfe14a64bc78368098e79ca849204083b9bee  drafts/sources.md
2b5ce6f272f73d297b0cf87d465c55d94bb3a36343675d46409de2d177a4862d  drafts/sources.yaml
603a313d18eade53bc07beb4f6defd3fc54c46fc212afaae7e44d25b6c9284bf  drafts/translations/P01.md
48a1ecc8ae2b8d268ceb1aed9e84c6303f20d9e6957e7d09977208fb5d6b686d  raw/act00-fr.html
4dbf8ed22324207ca040819a2695ad1eaeed50302d884083024a1528223d63a1  raw/act00-fr.xml
1206ac6c6d9a79be12e0c2ed6bb998696efe4127744de897470cb595ae4f651d  raw/act00.html
022f72885cee2236d196d5904d61b4bc70c19135abfe0a9e6ebf5223c6bcfacc  raw/act00.xml
313dff88c136f7372f7c757881f7be083925b643e89349740f561dde281667e1  raw/act03-fr.html
36ea5d37b76407833f27b655f95789f27b15a5a5be40797425e59ac60b2218a2  raw/act03-fr.xml
cb3b8c0a1924a2b3a7c07589248efd22f199c997ea5ec0a5d9fa50e62ee2398c  raw/act03.html
5f8cdce34c94407f2435a1c5800051b1c017e93ab3d5c7dc8dcda516b11c31e4  raw/act03.xml
d464f300e2a3bb8973d378a95964bcf67a3e7bea023a29c2cc021ab9b1154033  raw/act87-fr.html
6d157571fbf45645f169eaa7e997a3b6ad86a7b0130c2d88bcf3ffaa8871aff0  raw/act87-fr.xml
e18ab78dd8d08c280b88b225cb48b8280a0fcec0b541a3b09d1dcb3a2fec58fb  raw/act87.html
5a4de52dc9060dbc92f241bd2f78f62ef9c7c54da75eb2e31a0d4c6789e5ae18  raw/act87.xml
4a8569c7fbcb51ebf4eb2d0c1ebc347fc846b53d799a16ee278d66b3202c6e99  raw/acts02-pdf161-167.txt
b6b579deff13b95042f9aa26ce75ada446f53f64c3bc8d8d44044c456d5eab48  raw/acts02.pdf
82c5481b49d85f3d31a63084be243fb2d8f43adca50b9c499b74bf5dc737c39e  raw/acts03-pdf177-183.txt
bbccd2d0f0f73a307e5a978fd618511eb18ffe693b7a3c91810dae4049701760  raw/acts03.pdf
37426e5a38d915a5b05a079d4691b717348197a4e47693db55a2e4ecce66f7fd  raw/acts07-pdf475.jpg
7e0d9535d040437e18dc85de4baf60f0134ab268167d27e3d5b85eac8047d8cd  raw/acts07-pdf476.jpg
029e6774a5d942c18c3f1fd40e3d041f21e36e7c8d3cf706f60a5a26d3c2c323  raw/acts08-pdf457.jpg
168c367b3a30a2511e0088caff1052656186de59f9e6aca9c69488022480039a  raw/acts08-pdf458.jpg
ef00d9ecafaa933ff98117afe9fd7916fb05181aec6b4e11b82adb0fbfac1472  raw/acts08-pdf459.jpg
d25bf771761421f5b6fcb6b3494d57c7b257dc70aaedd1660420c981afef64bc  raw/h03-bills-s.html
40709abccd04b1365f82cad555c45e05bc84fccf2738967853244b0de4ebdcce  raw/h03-bills.html
855501b53e56bc1e12cc854966b8269db0e57de6fc18ce8fde54863d0f4ac1e2  raw/h03-cfj.html
179090e8c3ea43f24058275de8503fa7b89b586c19c4769c62161d182ba5a997  raw/h03-cj.html
8815609d33e46c4651b393957b8bd3e20df4efee10eb93efac0e3403c3095c97  raw/h03-sen-en.html
834b918aa6b7a2b9f7545fed77a19f25810129060c1d82b596fc59f2242be6e6  raw/h03-sen-fr.html
732e382caba60ddcaccfd21b13ee0fa80e77f9578881ebbf748e9e7c6ceb39aa  raw/h03-sfj.html
e97a22ef3a48a00b5859d55a1eeca8a6206bcf26eab44ce84edf707d355ecc6c  raw/h03-sj.html
9831a97836b492961971b805b89960d9c7bdbc335d9596e4626503957bfadcc8  raw/i-30825-001.jpg
aba96ab3544945814966964d81037d626744d1b1e3beb29ba9a015129fb75ea4  raw/i-30825-002.jpg
d83050acbaa6d6dc2f299024237e42455fb6a230f5dcad0eb50b975322048906  raw/i-30825-002.ocr-eng.txt
8c5dd1e62a285fbe67fe8bd7908b256d1906e79f4759ea9bd1d402c543df6535  raw/i-30825-003.jpg
5a9cdf3f31a20e99e323f4b9d6ed5d2b228ca375e679bdd7a625c7435b95d20a  raw/i-30825-004.jpg
a0be8dbf43d2b667c652701845983786c863e87bf44412b9323571c90609ff8e  raw/i-30828-001.jpg
4f35112301b61bf6a5f63096f99fcdc0e32f6c968c2147253bce871e541d76d4  raw/i-30828-002.jpg
7bb628e3f1f1340bc94da2c208b7734f54382949ef6010b626ebd6b71a14f9bb  raw/i-30828-002.ocr-eng.txt
605d06d6bea899a3bc6af9cc5796289ce698eee2ed387e1354c277c124bab7aa  raw/i-30828-003.jpg
7ed60847b1f5d31fe62095695b1776b538a65ae81dd663b9e41cf741da368291  raw/i-30828-004.jpg
b616dd5560e432bf0b2cf190650369078b0119f6942cfc85cf8711f23f17fe23  raw/i-30828-005.jpg
32a17413711d02a7caeafac685f0be551a43eb8ba9af87c0388ca2ebfc8c8a14  raw/i-30830-001.jpg
7a774e22afd0a9bad0db203ecf7d4051c6c279200e8f027fb8700ec12f9f0bfd  raw/i-30833-001.jpg
abad8cff276d2579f80c3bacda6633b89e95aaa27a958b1f58baf85638e898fc  raw/i-30833-002.jpg
98e281f4f55c65ef41e0e0912ed833264251bdbca1bb4c0cb2f7bba480cca6af  raw/i-30833-002.ocr-eng.txt
906e1b54999e4fe484e82dd578dc16456121f132809b57abbc74754bfe912d14  raw/i-30833-003.jpg
1963c218306a5b6b350d71ad476ad16a188de1a7a87b3763c8ed0fd3ab800f66  raw/i-30833-004.jpg
981bca150357c630291444541f16e60d962166d8ed653f7dca82d95c6b3b97e2  raw/i-30833-005.jpg
1ca838da422fd9798fcb44963bc9fd653e80a20fec74b4025bd8923a38ab468b  raw/i-33325-001.jpg
e441885088b03d8c5568558d06f8500439c582be6bf160035334a5e4fdc46486  raw/i-33325-002.jpg
bef35047c6976bb054226b9fd85ad988ca772f808abd5708768e91aabc04a44b  raw/i-33325-002.ocr-eng.txt
521b5a3a5c4c91bde973bcab37d1959f43fffa0c74fa5bcf7c7a02c4ee10f056  raw/i-33325-003.jpg
0b3bf676af2db12e2759d351e41c6a2ee24fb3e2158545d41a26ea9d4f66d023  raw/i-33325-004.jpg
b4fd959e9d9401d9c86791368949de70aa208e907e7a5859229abb8f239107eb  raw/i-33476-001.jpg
6c703e6675ddd859356afb76abfa31e7c0e841292ca9cd0705a73279a64b256f  raw/loc-h03-bills-1293.jpg
2e07a6aa3af9f7b7726fb4f1ec1c235c97c663fc5d72fd204004ddc96298d982  raw/loc-h03-bills-1294.jpg
cafec9e910e109ee7a65b75cb1db3c708a06190ef3edb01f2e27bc12f49253f9  raw/loc-h03-bills-1295.jpg
2cee118d2aa563b2f9791b7d04fb4cfe6356cae49ffcd3886c6b2d61e0532fda  raw/loc-h03-bills-1296.jpg
8f50b1f5482db335c57745178aa7a02631997cf6eb6dee96dd6dd46532ddb1ee  raw/loc-h03-bills-1297.jpg
4a43ed578c6e692f8b97bfda174aecc76e82a7a22b7e9c22db6e89c92b361cec  raw/loc-h03-bills-1298.jpg
43994b8d684fac94adc6fc85e72a65420fea42c21fa7209a464bd88cc16d71a6  raw/loc-h03-bills-1299.jpg
a3fa00f6e106e3b8f86853cc5c56e5ed82beeab224b69492962c708f05952e09  raw/loc-h03-bills-1300.jpg
df51cbbd8c440f4c4a4e54defda707d4bbf64686306644340c4687a3f6bf561b  raw/loc-h03-bills-1301.jpg
ab90f75ecddadf0f85e3edf5a25307c878815c71bb2c2dad3cdddf0e1b7bb835  raw/loc-h03-bills-s-463.jpg
d6226672cc7343d3de0ebd4effb65306f1a64fb3d16fc1461be1e7dafa284cbb  raw/loc-h03-bills-s-464.jpg
48b62e9a07bd90e21cc155f8a6221a804c2013ebf1e3a5fbe4cb2ebd8f2ebc18  raw/loc-h03-bills-s-465.jpg
48bd86586a18cc18f4573ffc758c2c57762935e7bd89c21d74ce4a66f26f1174  raw/loc-h03-bills-s-466.jpg
9caa016f599e60f8d904668355e27f45d5836edf2394dde074ec39b7ede3dd0c  raw/loc-h03-bills-s-467.jpg
6564d585e0beb55ca7101c33da96e106a8f4a98b40b5239cc37ffc2531d7ae73  raw/loc-h03-bills-s-468.jpg
75690cd49688bd57d4f49b0cbfca640e3a7a26b436ee23fd3dde9479b0ed7243  raw/loc-h03-bills-s-469.jpg
475881edcc680c3048e467ab40dfbf22e81de0702501caa206cbd27d879c1ebe  raw/loc-h03-bills-s-470.jpg
2a562af80a44d0e2440aacdce769da181d1898a02a3a24556dfb647429f993dd  raw/loc-h03-cfj-370.jpg
d42f0ce52c2071be15974ff8000df674eb997c140377c380505f65571166d422  raw/loc-h03-cfj-371.jpg
43b97aee4ed92c640188a5cf10b84ea2241a307628318db17e1abc50d830a211  raw/loc-h03-cfj-372.jpg
a3abab74aead9f6a8e315f8841a627d1c4757b6b7fd7416fecd158573a94d796  raw/loc-h03-cj-370.jpg
3ca6518df1e18f8e948ef6640801ab30105940c45403f8ffb8755db1ff58ee83  raw/loc-h03-cj-371.jpg
7e541a67b5ac6bd6a75587343c75ec8deaf8e5c87aca1879281b278097efce46  raw/loc-h03-cj-372.jpg
c3402b8e9e96122dbc90b36c9c1e219a96fac19b9c2aa3c116f7c9e1a783f736  raw/loc-h03-sen-en-437.jpg
aad0c47d61128aebffc9dfb4de6f0a19650a0682e002f1e21273aa1ce4a4ed92  raw/loc-h03-sen-en-438.jpg
66f9b4d1691e24f3fb1d45a11d75252a085ed69d44775be1f6018d30037b6ce5  raw/loc-h03-sen-en-439.jpg
960c762ff44323d767784bea163499d8ade3792aafd560681a15414567028ac6  raw/loc-h03-sen-fr-482.jpg
1da7efa8f1f9bd62b4410a9124bbe9815bb4278c7a10515d52f8c657d29f9874  raw/loc-h03-sen-fr-483.jpg
159fe2826a747ca5d32ca4e91f735d4caaf8104aa0b396f5e586c211cb2f8450  raw/loc-h03-sen-fr-484.jpg
eee2ff89b3ba6c8065a134b844f18736e00dfd6a5a09f69cea0fd1c5fc0a772f  raw/loc-h03-sen-fr-485.jpg
e26d163346b8a2f1cb2466d4fc1391136733d9c34270aafc5c2fedc9f69c7f79  raw/loc-h03-sfj-222.jpg
bddab9ca96e3eddd866b28a621e39995852138dd91ae12e8ee6a9dc49b112610  raw/loc-h03-sfj-223.jpg
8389cbf902a4b671580d65e4039d7d621965cd8d1ffe490a8eb19cef4b793cb8  raw/loc-h03-sfj-224.jpg
c3674ddc70a9ec4f31034d23af1980fdad63a1fd07427a80730f41e38c865f05  raw/loc-h03-sfj-225.jpg
53ecea72875dc01216a55f6dc8b6cbe35fa50e9e613e185e5adbd51b23ea42d3  raw/loc-h03-sfj-242.jpg
e55544b1a044b58c49d4033a01235fce4dc6e94436e547122921d61e86472b5b  raw/loc-h03-sfj-243.jpg
22791eff1017c35eba8c63bfd96db09757a18a3a0eb90231b5d9359a0ec9e6b8  raw/loc-h03-sfj-244.jpg
1fe4bd8367374e90502785c1f1d223db7b2a1b9226d5856ad7c76f51ec17dcc3  raw/loc-h03-sj-225.jpg
8d213ccf70568a6853f4c642d834c4bf4c225c1844faca40987a639b29416295  raw/loc-h03-sj-226.jpg
344197d9df47df32ccb4fdceb561873ea36222501a7d943369f2052e9bd98edb  raw/loc-h03-sj-227.jpg
6b08522e20cebbf59d444fd53ffdb2afe88b35eb200b429d11b8d16b570005a8  raw/loc-h03-sj-228.jpg
b337ac87464723798e2efba7c5a856db2c22be8399d555af26733f7d45227c7b  raw/loc-h03-sj-245.jpg
ddf2f45328c3d6cda28acf1ad0ea9b3f74e2faf302d9204f673de52eda37f9c5  raw/loc-h03-sj-246.jpg
6f728c0fe921a627f002039c955200890d7e9f9e53043980e58da442e552c257  raw/loc-h03-sj-247.jpg
dee112704a864754af7745cf09d3891c14377e010e2e7b0b1ce74ddf6761e57f  raw/mhso-fr.pdf
772830d89fc513303e263ea14ddc0e61edf449bbf9fb6e9ace69029aff805aa3  raw/mhso-fr.txt
c847a468c0377e3b26f64b06a3fab848151e5b4a2cbe0e8b30331791b47dc0d1  raw/mhso.pdf
8c3f643e8ff971c9226ed24cc2b0c9e926b701b527ada3ab5baedd17ba2736c7  raw/mhso.txt
bd74830c1e620e70abe87a11dba43f2ecefc9cb53ec9daea5b1e43f387e871d5  raw/quote1885.pdf
1c496697423e89939ad9087203e08f3a26817a63b37d0b27871930889639d535  raw/quote1885.txt
fe77fcd8c7d94bbfa2c42b2fd61f8e9d9148cba12ad072b572a13a2c38ef62ae  raw/regina-en.pdf
bee48e43a44e7c6cb2b71227829fec84032e6cd2b051f602bc2f9d0fafecb880  raw/regina-fr.pdf
80a34e7086978cccbe75a66515dd0a43e8786cb976c3e3d650cb7b2470480c4d  raw/rsc1-pdf15.jpg
58ef2b60b717f10055887c65a9a5251768d6f59128420bbe311451d8187d55a8  raw/rsc1-pdf16.jpg
0840cec4cbaa8c372ea699e6eb39c52fb431065ac2304a74fb51c2cf8dfbeed5  raw/rsc1-pdf17.jpg
e5c7cd6fe0f1b6d7e748ab617abf06a353474d61ba60421911528e5726e7c7ad  raw/rsc1-pdf18.jpg
9e18754edea676ffeddae3bd8e8454721940dc687d8c6f811744b10c98bb1e8d  raw/rsc1-pdf19.jpg
569d1f80b6fcadbac2291a234bcfe8103a4257efc6b4efedda1d1145b5833aa4  raw/rsc1-pdf20.jpg
23b3a2f1c32d4b9f8966e144eaeb8626131caff88f4c42f754d8a42e9035c72a  raw/rsc1-pdf21.jpg
ff8e1fb0683a93698f4e7b4c9386fa99143cbb75d9e95f95361923ff76aa3cc1  raw/rsc1-pdf7.jpg
c6d800f99fa840119704151502de8b456caa852d863eb1d1bfd6ef72d46aad22  raw/rsc2-pdf7.jpg
c12dc2f8d91bda0f9a68565e37263507d164c2cf9ca43c2df2e4a075f58e35ed  raw/rsc2-pdf853.jpg
d10161d5e0846d5011e0cdb9e00ab3aa3fd870e96dc087de2551ed0d50173a63  raw/rsc2-pdf854.jpg
e6795dfe4514627ec401b5b163eeb8ea86861eaed6f9076b133881aafc3a0350  raw/rsc2-pdf855.jpg
7e49df4013106556c430a8f80f5c847c32f6f98993192bf50f7fd3247d2b5c68  raw/rsc2-pdf856.jpg
c60b6df79904207e1b197313fdf32edb9d90af58276c1b9442f919a963edd88b  raw/rsc2-pdf857.jpg
e7159df5630aa67ca6ae04d4151f1c098a1db21b90f246fcba0f2b3770619f85  raw/rsc2-pdf858.jpg
5764ca8645dd6ecf7007c0edb4c9f42aa32ac31aea9d16a6292bfd9edf5f9d81  raw/rsc2-pdf859.jpg
892e1810aa0270b0042d6e9330e2ca7c951a4f11ebabb1f54ce4ca9c034ea9f7  raw/rsc2-pdf860.jpg
31b29f99b93341a7ce2c0ad3bc3a24021d323d1ab4397ecf64c14da268bd73a4  raw/rsc3-pdf1081.jpg
a13e5a0aa61a6a482ab41dffaefc160a4603b05f38e84d6a7fa6989c641e0690  raw/rsc3-pdf1096.jpg
cd64436ce55118bbf1cdc848d884b6471dc9513776e336d3b9ed31d19c4ec210  raw/rsc3-pdf7.jpg
a7aacd10982b22deb6c7e511bf479d326269cad59926cd673e2a48a803d21281  raw/rsc4-pdf11.jpg
c253e5191fbf59fda58671112c2d47c2ae9dac5af9fe42f3e84c40a02271062d  raw/rsc4-pdf123.jpg
4e877712332391089f145092cdd5b9278caebe50ee56b9e7810886c171a1d2b3  raw/rsc4-pdf13.jpg
80b131f84df5e6e8512fd56a1801c26b980b8d846dbd599dc0a92ac7c6ebc859  raw/rsc4-pdf47.jpg
3f7b34fdae4388bd1230dc395faaa7e8c5675020bd2a589780d8c0da1af82bb4  raw/rsc4-pdf53.jpg
c78b2551b3db06b20d75acc0ceb447dd099225c1e3c6802499b747380c6d0951  raw/rsc4-pdf7.jpg
7f978f92014f85ef67da0fb58149f2446baaa98c64cb551f6621c25a6d75d179  raw/womenstudy.pdf
c5f2f40ca56bfef852ebee3a83a59bef79c0c6bb2992e244a8f8f26235577bc6  raw/womenstudy.txt
ad669e23845e2e42c1b6d9e079821cfea8b548d8fb33a29e3d60c28f8258afc4  templates/workspace/VERIFICATION_REPORT.md
```

**Verdict before revisions:** PASS WITH MINOR REVISIONS

## Re-check of minor revisions

Version 0.2.2, checked 2026-12-29 by the same verifier. The drafting model (OpenAI Codex, as reported by the coordinator) applied the fixes.

**Scope of the diff.** My own `diff -r` of `drafts/` against `drafts_revised/` has the same changed lines as `RECHECK.diff`. Four files differ: `manuscripts/en.md`, `meta.yaml`, `sources.md` and `sources.yaml`. The changes are R1, R2, R3 and the version number 0.2.1 to 0.2.2, with nothing else. The three YAML files parse. The original inputs still match the intake manifest.

| Item | Change | Check | Result |
| :-- | :-- | :-- | :--: |
| R1 | §2 now names the 1887 tax exemption for a woman of Chinese origin whose husband was not of Chinese origin | Agrees with S01 p. 56, which concerns that exemption | Closed |
| R2 | `[P01]` added in §4.1; "§18, p. 220, image i-30825-004" added to P01 in both source files | §18(2) is on p. 220 of that image. A fresh Pier 21 download is byte-identical to `raw/`, and the 1900 gallery file lists the image | Closed |
| R3 | One sentence added to §4.1 and to the M03 notes in both source files | The shared wording and cuts were verified in section 2 above; "context other requires" is in both M01 and M03 | Closed |
| Version | 0.2.2 | Matches the request | Closed |

**The copying slip in R3 is confirmed.** The original 1885 print (48-49 Vict. c. 71, §1, p. 208) reads "unless the context otherwise requires". I read it on the Pier 21 scan, https://pier21.ca/sites/default/files/2021-02/i-30824-002.jpg (SHA-256 `5897956bed713acbf6afee75a8a964356eb737ae372818a59333d433732c9f77`, retrieved 2026-12-29). The handout and the Regina collection both read "other". This replaces the reliance on the asian.ca transcription in section 2.

**Status.** C01–C09, including core claims C02, C03, C06 and C09, are eligible for `ai-independently-verified`, with confidence tier `DIRECT-PRIMARY`. The advisory items in section 2 remain optional; changing them now would need another check. Only status fields, dates and audit notes may change after this verdict.

SHA-256 of the re-checked files and the supplied diff:

```
3485f36103a8658661e1a3351db1f8d35a07b7678c7b33f522b85924361ac0d3  RECHECK.diff
bb926a9caba28b18ccac72990943c169352eb52da03d4fb13f9edadc4ed4fd08  drafts_revised/README.md
fa60502dfd6d273fcff4e41182614ed648eba770712bade3c42dd46186cae705  drafts_revised/claims.yaml
f07bb128328ce29c3bab19e18150b18721caecadcd7b113fbbe2d30cc768619b  drafts_revised/evidence/ATTRIBUTION.md
ab5db5f5a1fe2323293f4147538ee0cabedc0a5389fcc3944e25cbf11b178a43  drafts_revised/evidence/section-six.csv
1eb150e24270704c7e316db3afe4f7604e8085207b31195d8892dfdaf8921fc2  drafts_revised/manuscripts/en.md
36cd9fa36ca6f0a41e3704a2e0da88a6f779a1da52e5482d873e3ce23f44b85d  drafts_revised/meta.yaml
791dd8dbe582975b84579e09c136814559ddfb861198b1c6d37df73f1512c383  drafts_revised/sources.md
df5e849299e919b978f4ed0d3de3088579664aead6c5baa0d637f78860e11d42  drafts_revised/sources.yaml
603a313d18eade53bc07beb4f6defd3fc54c46fc212afaae7e44d25b6c9284bf  drafts_revised/translations/P01.md
```

**Final Verdict:** `PASS`
