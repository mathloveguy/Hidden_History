# Independent Adversarial Verification Report — `1839-humen-opium-jin-kilograms`

> **Verifier Isolation Confirmation:** I worked in a fresh session using only the sealed drafts, raw corpus and live external sources as evidence. I read no earlier report, review or drafting rationale. I made no changes to the inputs.

- **Round:** 2, Stage 5
- **Audit Date:** 2026-12-27 (Asia/Seoul)
- **Draft Version Audited:** `0.2.1`, intake manifest timestamp 2026-12-27 01:16:10 KST. No separate build timestamp was supplied.
- **Review Inputs:** 9 draft files and 27 raw files. SHA-256 of `INPUT_MANIFEST.sha256` was `76983ae27aabf8bec61ebe7e77c56d167ebc712c95069fdd9c6b798df8a7dc6c`. From the project directory, `shasum -c ../../INPUT_MANIFEST.sha256` verified all 36 at intake and close. No changes or additions to either input tree. External checks used temporary files only. Visual and text coverage follows below.
- **Drafting Model(s):** `Claude Opus 5.5 (Medium), Anthropic`, `Gemini Helium (XHigh), Google`, `Claude Sonnet 5.6 (claude-sonnet-5-6), Anthropic`.
- **Verifier Model:** GPT-6 (Codex), OpenAI. OpenAI differs from both Anthropic entries and the Google entry in `drafts/meta.yaml`. I had no drafting or revision role.

## 1. Executive Audit Summary

The print gives 19,187 chests received and 19,179 destroyed after eight were retained, with 2,119 bags in both counts and 2,376,254 斤 net in the completion report. All ten cited texts were verifiable, including the archived news item, and I found no altered quotation or incorrect calculated result. The English revision history confirms the change and the surviving citation does not supply the new figures. The draft needs bounded corrections to preservation records, source notes, conversion wording and romanization of short Chinese passages before promotion.

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

All inspections below took place on 2026-12-27. Paths in this table are relative to `raw/`. License judgments concern only the material included in the draft. “Partial” in metadata identifies issues detailed in §7.

| Source ID | Exists & accessible? | Metadata accurate? | Locator supports cited text? | License safe for `projects/`? | What I opened and checked |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P01 | Yes | Partial | Yes | Yes | [Commons](https://commons.wikimedia.org/wiki/File:GZDD023004002_%E4%BD%BF%E7%B2%B5%E5%A5%8F%E7%A8%BF%E5%85%AB%E5%8D%B7%E5%85%A9%E5%BB%A3%E5%A5%8F%E7%A8%BF%E5%9B%9B%E5%8D%B7.pdf), [fixed description](https://commons.wikimedia.org/w/index.php?title=File:GZDD023004002_%E4%BD%BF%E7%B2%B5%E5%A5%8F%E7%A8%BF%E5%85%AB%E5%8D%B7%E5%85%A9%E5%BB%A3%E5%A5%8F%E7%A8%BF%E5%9B%9B%E5%8D%B7.pdf&oldid=1281407907), original PDF and `commons_GZDD023004002_meta.json`. Live and local `GZDD023004002.pdf` identical by SHA-256. Visually read PDF 19, 34–35, reprint 445, 460–461, including leaf numbers. Lin, Guangxu 1875–1908, 三山林氏 print, Guangdong library copy, 廣州大典 vol. 184 starting at 427, and 林文忠公政書 乙集 agree. Commons marks the scan PD and watermarked. |
| P07 | Yes | Yes | Yes | Yes | [Document 690](https://www.macaudata.mo/macaubook/book253/html/033001.htm), [2022 capture](https://web.archive.org/web/20220628225227/https://www.macaudata.mo/macaubook/book253/html/033001.htm), `macaudata_doc690.html`. Identical live file and matching captured document text. I read the HTML text and viewed five distinct inline glyph images in the passage on visitors. Heading, Lin and colleagues, 道光十九年五月二十五日, 5 July 1839, closing endorsement and 軍機處録副奏摺 label confirmed. This verifies a transcription. The underlying file copy, compiler and printed edition remain unverified. |
| P04 | Yes | Yes | Yes | Yes | [IA](https://archive.org/details/chinesecommercia00willuoft), metadata and live images n8, n313–314, `ia_williams1856_meta.json`, `williams1856_djvu.txt` front matter and both local JPEGs. Title leaf confirms S. Wells Williams, Canton, fourth edition revised and enlarged, 1856. ARK `ark:/13960/t0rr1s15z`. Visually compared pp. 298–299. Same n313 at different resolution, identical n314 bytes. |
| P08 | Yes | Yes | Yes | Yes | [IA](https://archive.org/details/chineseaccountof00parkrich), metadata, `ia_parker1888_meta.json`, `parker1888_djvu.txt` front matter and `parker1888_n21.jpg`. Visually read live n12 title, n14 preface and n21 p. 6, the last identical to the local image. Shanghai, Kelly & Walsh, 1888, E. H. Parker. Preface identifies Wei Yuan and acknowledges compression and omissions. ARK `ark:/13960/t0ft8kc41`. Both P04 and P08 IA records give US status `NOT_IN_COPYRIGHT`. |
| M01 | Yes | Yes | Yes | Yes | [Revision 1384678454](https://en.wikipedia.org/w/index.php?title=Destruction_of_opium_at_Humen&oldid=1384678454), 2026-11-09 14:48:32 UTC. Text lines 11, 23, 30, 32, 34, 36–37, 52, 121–131. Lead, pledge, tea citation, destruction sentence and note A distinguish the contexts. |
| M02 | Yes | Yes | Yes | Yes | [Revision 1246689948](https://en.wikipedia.org/w/index.php?title=Destruction_of_opium_at_Humen&oldid=1246689948), 2024-09-20 13:37:44 UTC. Line 35 ends with duration and GlobalTimes2009. |
| M03 | Yes | Yes | Yes | Yes | [Revision 1261592748](https://en.wikipedia.org/w/index.php?title=Destruction_of_opium_at_Humen&oldid=1261592748), 2024-12-06 22:34:10 UTC. Line 35 replaces the duration, retains the reference, uses singular `kilogram`. API parent is M02. |
| M07 | Archive yes, origin unverified | Yes | Yes | Yes | [Capture 20131114033733](https://web.archive.org/web/20131114033733/http://news.cultural-china.com/20090604103010.html). Original host failed DNS over HTTPS. Memento timestamp confirmed. Full visible text agrees with `cultural_china_2009_wb.html`. Global Times credit, 4 June 2009, museum article, third body paragraph gives 1,000 tonnes and 23 days. None of the three figures anywhere in the article, with or without commas. Later modern drug seizures are separate. Facts only. |
| M08 | Yes | Partial | Yes | Yes | [Gansu reprint](https://www.cngsda.net/dhsz/39864.jhtml) and `cngsda_39864.html` identical. Full article text and small accompanying photograph inspected. 朱琼臻, posted 8 April 2021, footer credits 中国档案报, 26 March 2021, no. 3657, p. 2. Receipt in 钦差驰粤 收缴鸦片, destruction and net weight in 霸气销烟 大快人心. Print issue and photograph text not independently verified. Facts only. |
| M09 | Yes | Partial | Yes | Yes | [Monthly entry](https://hongkongstory.org/chronicle/archive/1839/06), [annual index](https://hongkongstory.org/chronicle/archive/1839#EV-18390603-01), `hongkongstory_1839_06.html`. Monthly HTML identical. Read the bilingual entry, source pattern and attribution. Entry dated 1839-06-03 runs through June 25. The site credits p. 123 of the 2020 chronology. The entry has no web publication date. Printed page and origin of English rendering unverified. Facts and a unit name only. |

For M01–M03 I opened each revision page and compared the entire [API wikitext and metadata](https://en.wikipedia.org/w/api.php?action=query&format=json&prop=revisions&revids=1246689948%7C1261592748%7C1384678454&rvprop=ids%7Ctimestamp%7Csha1%7Ccontent&rvslots=main&formatversion=2) with `enwp_humen_oldid<revision>.wiki`. All three texts and SHA-1 values agree. All display CC BY-SA 4.0. I read relevant passages as text, including adjacent paragraphs. Both Wayback replays returned HTTP 200 at the stated timestamps over HTTPS, spaced by more than 12 seconds. No access restriction was bypassed.

<details>
<summary>Intake SHA-256 values for all 27 raw files, including unused controls</summary>

```text
bd177ed50fab43c85c2b90beb25c243ef5645f0d445844665ac990cb8ca24355  raw/CorrespondenceRelatingToChina1840.pdf
5a97541bfca015bc3d7b5f5e0a97d875470483cfb758d1d9b4db24926451d54d  raw/GZDD023004002.pdf
94ef16df6cdeb31c3e4c7926d992b990be25ed430e9bc4b15dfe138592b13b03  raw/SHA256SUMS.txt
4fea5ff60bfd3c612ad740de305e37a36d79e4919951996d1bf64547fc773879  raw/bluebook1840_djvu.txt
892399b1f1d38dbb352648bd12483bac0a64c7bc281396a522b2abd3ae004b19  raw/cngsda_39864.html
9a62e609f56f640e70683b767558da5437652193dd580e03955d208ec93479fd  raw/commons_GZDD023004002_meta.json
544c387a86c85567ece1dc2356d2d4c4a7d803a70159ed2458d64a2026740b59  raw/cr8_djvu.txt
4063943def75c22cc39163b357e75eeab634e31f7d93f21a13b2c887e17423c1  raw/cultural_china_2009_wb.html
650c84ca9abec1061b2f586a18203d2c65cf2501b5bb26b447eb459fb066a933  raw/enwp_humen_oldid1246689948.wiki
0d8f52e0d912d9e032ed8100931edadf2d053553a0699e95e496a94d44a6255c  raw/enwp_humen_oldid1261592748.wiki
59ced0b0e8ce418c3afc5ba83ce0541a5942b2309b712b2922ac5e1a72f96920  raw/enwp_humen_oldid1384678454.wiki
d1900f72879a7c9d2815066315fc09277de456c06d25f85d1baa1a32a35e9c49  raw/hongkongstory_1839_06.html
d7712de86040740a4691a499b75ea49380d919b72549cc92a2ffbc41a0a488ea  raw/ia_bluebook1840_meta.json
ecee809cb7f338a57a197e921dbd015ed613b290e8bf770a7eb1a3c715ae9512  raw/ia_cr8_meta.json
995a1b9830dedfeb4eacdcd74b82d71e4a38d478a83e568c81cdffda6522555b  raw/ia_morse1908_meta.json
8a246fe74c2f49c7ea3cd2d6114af3cd0107fdc04a46a2389c94b80dccab7bbc  raw/ia_parker1888_meta.json
f2c07453817b37a576f975b3e8cebb370fc6def7a43017c45a47adec462c4b52  raw/ia_williams1856_meta.json
d39c3d509e3ebff8482d30a616cf47eee9dca85d0491e25c60c613963931d222  raw/jawp_humen_oldid110730092.wiki
362879626c2facdc4996f93135c870cad9451cb2facdacafcc7dc464ccd1b808  raw/macaudata_doc690.html
048ff1f3d7bfdb62fc3e4b231847cd8aedd800679b36dd8294a0e23d2bfdb33e  raw/morse1908_djvu.txt
cfab52aaea3c3da608e8f527356f0268be7ef55d7cfa56f3b5b3eb51d77d3b9e  raw/nlwp_humen_oldid56109510.wiki
b4ac9e3804b9228ef77638fb6b0a0fe9e7dc874e55c4cb7bb7ed31246268fc30  raw/parker1888_djvu.txt
7a056958382bc01fc41d2964a519d1850993e6147e1029e30095806fe5b4a264  raw/parker1888_n21.jpg
373c16314b49ed3b128441ed0133d30a58d037d1f2e29927472439b8f13258c8  raw/williams1856_djvu.txt
bbe5ee9570d784e95aae235d352078ca795a17954b6ffaf43a841bafe31082a1  raw/williams1856_n313_medium.jpg
23859f65ab885c7145f542f5224ae35a3b5552a86fa961743a23deb87934e484  raw/williams1856_n314.jpg
deeab290fbac935611e60d9120137f7e3be7e04114e48a81eff858436698d9d9  raw/zhwp_humen_oldid96191698.wiki
```

</details>

## 3. Quotation Audit (100% Coverage Required)

Line numbers refer to `drafts/manuscripts/en.md` unless specified. Repeated strings in `translations/P01.md`, `sources.yaml` and `claims.yaml` are grouped with their originals. I checked P01 against enlarged page images and P07 against the live transcription, then compared repeated Unicode strings. Both long blocks contain only Han characters.

| Quote location | Source and locator | Compared against | Character match? | Context and translation |
| :--- | :--- | :--- | :--- | :--- |
| 15, 25, 63, 103, 106 | M01 lines 23, 36–37 | Live text and raw | Yes | Complete 93-character sentence, internal total, plural unit and section heading agree. The preceding sentence describes the retreating tide. The reference follows immediately, then a witness comment. Initial capital in §6 is editorial mention of the unit. |
| 31, 33 | M02 and M03 line 35 | Live text and raw | Yes | M02 has `3{{nbsp}}June`, rendered as disclosed. It follows the flushing of residue. M03 follows the ebbing tide with the new figures. The full reference markup matches in all three versions. |
| 40, 51, 105 and C01 note | P01 3.15a, P07 heading, opening and end | Scan and live text | Yes | The heading 會奏銷化煙土一律完竣摺 and archive label match. Between delivery from foreign ships and destruction in Guangdong, the print reads 煙土二萬餘箱 and the transcription 煙土一萬馀箱. The two English glosses preserve the discrepancy. |
| 54–59, 77, translation A lines 8–15, YAML P01 | P01 3.17b–18a | Scan | Yes | All 75 characters. 煙亦可隨同銷化 follows the conditional alternative to sending samples to the capital. The cut retains 現除暫存此八箱外. The leaf turns at 五 / 月. 斯時蕩穢滌瑕 starts ceremonial praise. The 75 pinyin syllables, temporary exclusion, cumulative count, tare, unit and deadline agree. “Apart from these eight chests” is repeated in running case. |
| 70–75, translation B lines 20–27 | P01 2.10a | Scan | Yes | All 39 characters after 一體呈繳 and before 覈之義律原稟. The 39 pinyin syllables correspond in order. English preserves completion, combined receipts, 夷人 and both container types. The status-laden term is glossed. Standardization of carved forms including 清 is disclosed. |
| 75, additional clause | P01 2.10a | Scan | Yes | The extended 覈之…有零 begins just after 袋 and stops before 據該領事等. English correctly attributes the comparison to the officials. The following clause reports the consul and others saying they surrendered everything. See §7 on romanization. |
| 83, 85, YAML P04 | P04 p. 299, first paragraph | Scan | Yes | Opening through “but” joins directly to the standard through “grammes.” Canton variation follows. The range starts after “various authors is” and ends at the abbreviation before a comma and the Peking qualification, reproduced in substance. Stacked fractions read as ⅓ and ¾. Italics omission disclosed. Amoy examples and a foreign-commerce caveat follow. |
| 93–95, YAML P08 | M08 footer and destruction paragraph, M09 June entry, P08 p. 6 | Live text and scan | Yes | 中国档案报 and 斤 agree. M09 has “catties” immediately after the weight. Parker's full YAML sentence and its manuscript tail agree, including “or,” after 20,283. The petition precedes it, supervision of delivery and tea follow. The excerpt concerns surrender. |

Both translated blocks match their parallel files exactly. The glosses for 斤兩, 實 and 銷化 preserve weight, net amount in context and the process described. 銷化 as destruction by dissolving fits the process on 3.15a. No operative qualification was removed. No claim about Wei's exact Chinese wording is warranted by P08, and none is needed to audit Parker's English.

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation accurate? | Counter-evidence checked? | Recommended status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| C01 core | Yes | Yes | Yes | Retain `author-claimed` pending §7 | P01 supplies all three totals and the cutoff. P07 supplies the date correlation and repeats the totals through the same reporting chain. The revision contrast is accurate. |
| C02 core | Yes | Yes | Yes | Retain `author-claimed` pending §7 | P01 distinguishes receipt, retention and disposal. Two chests of each of four kinds were held provisionally. Later disposal remains open. |
| C03 non-core | Yes as an illustration | N/A | Yes | Retain `author-claimed` pending §7 | The two conversions give the same whole tonnes. The CSV uses Williams's printed metric quantity. The conversion is conditional. |

**Recalculation.** I checked all seven CSV rows, the three README comparisons, the attribution table and the duplicate totals in the summary and claims. All ten source IDs resolve. The CSV has one derived row.

- Rows 2–3 give 19,187 chests and 2,119 bags by day 6 of lunar month 4. The simple package count is 21,306, exceeding 20,283 by 1,023. This explains the reported excess numerically without establishing equal mass per bag and chest.
- Rows 4–7 give 4 × 2 = 8, 19,187 − 8 = 19,179, unchanged 2,119 bags and 237 × 10,000 + 6,254 = 2,376,254 jin. Four kinds appear on 17a and again on 17b. The two per kind, eight in all, and their provisional retention appear on 17b. The figures end on 17b and the deadline continues onto 18a. P07's 5/25 = 5 July minus ten days gives 25 June. June 3–25 inclusive is 23 days.
- Row 8 uses 60.474 kg ÷ 100 = 604.74 g per catty. Multiplication gives 1,437.01584396 t, rounding to 1,437.02 t or 1,437 t. Using the modern pound, (400/3) × 0.45359237 = 60.47898267 kg per 100, giving 1,437.13424478 t. The fourth edition postdates 1839 by 17 years. Its full catty is 16 taels, versus the cited 14–15¾ for Canton marketing.
- The kg reading gives 2,376.254 t. At 2,240 lb per long ton, M01's 1,000 and 1,300 give 1,016.0469088 and 1,320.86098144 t. P08 gives factors whose product is 20,283 × 120 = 2,433,960, exceeding 2,376,000 by 57,960.

## 5. Adversarial Counter-Evidence Search

I searched Chinese and English for earlier kilogram wording, competing count conventions, sample retention, dates and metrology. Search terms included `虎门销烟 19187 19179 留八箱 2376254 斤`, `虎門銷煙 二千一百一十九袋`, `姚薇元 鸦片战争史实考 义律`, `Humen 2,376,254 kilograms before:2024-12-06`, `19,187 2,119 catties` and `Canton 1839 catty picul pounds`. External checks below are excerpts unless otherwise stated.

- **Earlier scholarship.** I located [Yao Weiyuan, 鸦片战争史实考, revised text, 1984](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web2476/site/attach/0/%E9%B8%A6%E7%89%87%E6%88%98%E4%BA%89%E5%8F%B2%E5%AE%9E%E8%80%83.pdf#page=44). I checked the title and imprint as text and visually read PDF 44–46, printed pp. 32–34. P. 33 distinguishes the eight retained samples, net jin, completion date and receipt counts. It challenges both the reported surrender total attributed to Wei and uniform 120-jin chests. P. 34 distinguishes varieties from packaging. This supports the narrow reading and supplies a direct prior discussion of the problem in §5. Line 97 discloses that the drafters had not read Yao. My access does not establish what they had seen.
- **Competing counts.** [Christina Miu Bing Cheng, *Indelible Footprints in Macau* (2021), p. 64 n. 43](https://www.researchgate.net/publication/364259542_Indelible_Footprints_in_Macau) uses 19,187 as destroyed with 2,119 bags and 2,376,254 catties, about 1,400 tons. The note points to Chang, whom I could not verify directly. [China News, 24 June 2010, 销毁惹争议](https://www.chinanews.com/gn/news/2010/06-24/2361428.shtml) also combines the higher count with jin. This may be shorthand for the entire confiscation. It cannot override the temporary exclusion in the completion text.
- **Earlier kilogram wording.** A [course StoryMap](https://storymaps.arcgis.com/stories/09f3f1dc295547d8bb4394035d806ed5), text node `n-MjaOMh` on June 3, gives the same three numbers in kilograms and credits Baidu. Embedded modification metadata dates to May 2024. This is evidence of a possible earlier parallel, without a frozen May text or a demonstrated route to Wikipedia. The raw Chinese, Dutch and Japanese revisions, checked against live API hashes, likewise pair the higher count with 斤 (96191698 line 10), pond (56109510 line 31) and kg (110730092 line 34). Chinese line 172 gives a conflicting date and total.
- **Revision history.** I searched the text of all 117 consecutive public revisions from revision 601625307 to M01 via the [revision API](https://en.wikipedia.org/w/api.php?action=query&format=json&prop=revisions&titles=Destruction_of_opium_at_Humen&rvprop=ids%7Ctimestamp%7Ccontent&rvslots=main&rvlimit=40&formatversion=2), following continuation. The 117 IDs form an unbroken parent chain with 106 distinct content hashes. None of the 101 earlier texts contained the three numerals in their comma-separated or plain forms. M03 introduced them. Revision 1372290045 on 31 August 2026 first shows the plural in this sentence. M01 note A itself uses 1.33 lb per catty. The news item supports the start date and duration.
- **Other records.** I visually checked `CorrespondenceRelatingToChina1840.pdf` at PDF 381, printed 375, no. 146 enclosure 21, and PDF 434, no. 153 enclosure 1, against the corresponding OCR passages. The March pledge and translated general receipt both use 20,283 chests. The receipt complicates any equation of British accounting with the Qing inventory. It gives no separate bag count or destruction weight. PDF 378 and 397 were viewed for pagination. The [Chinese Repository, VIII, p. 74](https://archive.org/download/chineserepositor8218unse/page/n19/mode/1up.jpg) reports a forecast of completion by the 23rd. I inspected pp. 74–75 visually (IA n19–20 by printed pagination) and `cr8_djvu.txt` lines 760–1000 in excerpts. A forecast cannot date final completion.
- **Memorial image.** The [National Museum of China entry](https://www.chnmuseum.cn/portals/0/web/zt/fuxing/picture_atc_19.html) confirms the memorial date and total in jin in its description. Its [photograph](https://www.chnmuseum.cn/portals/0/web/zt/fuxing/sto/uploads/hdphoto/images/2009/200909/20090920054827.jpg) visually favors the print's 二萬 opening and detailed count. Resolution precludes a complete diplomatic collation. I did not authenticate the object or examine the physical archive.

Manuscript §6 fairly limits the claim to a reporting chain and an editorial change. The prior examples strengthen its concession that other sources could contain those numbers. They establish neither editorial intent nor the balance used in 1839. I found no evidence here fixing that balance, the samples' ultimate fate or the editor's immediate source.

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding type — Yes.** Type C fits the comparison of parallel records and a dated reference revision. The target is `popular_reference`. There is no priority or consensus claim.
- **Confidence tier — Yes.** `DIRECT-PRIMARY` covers the wording of the memorials as printed and the revisions. The later transmission limits historical inference. C03 is appropriately `PROVISIONAL-HYPOTHESIS`.
- **Affected side — Yes.** Qing officials report their own operation. Their institutional perspective is explicit.
- **Restricted inspection levels — Yes.** No abstract-only or metadata-only work supports a substantive claim. The printed chronology is attributed indirectly.
- **Weakest core claim — Yes.** Both cores and project agree on tier and `author-claimed`. C03 is non-core.
- **Source criticism — Partial.** The narrative recognizes dependence and uncertainty. The YAML notes need the audience and purpose specified by Methodology §3.3.
- **Copyright and assets — Yes.** The draft includes short attributed excerpts, original translations, factual data and calculations. Bibliographic links identify Wikipedia contributors by revision and license. The CSV's CC0 statement covers compilation and arithmetic only. No scans or modern full texts appear in the draft.
- **Living persons and cultural sensitivity — Clear.** No personal accusation or restricted material. The historical epithet is explained.
- **Tone — Yes.** The manuscript allows for a slip and avoids assigning motives.
- **AI notice — Yes.** README and manuscript disclose AI research and lack of author verification. Metadata and claims retain the draft status.

## 7. Required Revisions / Failure Defects

All paths below are relative to `drafts/`. These changes leave the quoted originals, core numbers and historical conclusion intact.

1. **Preservation, `sources.yaml` lines 12, 159 and 177.** Each digest exactly matches the retrieved bytes. None of these values supplies an archived copy or a repository-issued persistent identifier as required by Methodology §3.2. The [IANA URN registry](https://www.iana.org/assignments/urn-namespaces) does not list a `sha1` namespace. Keep the checksums in notes or integrity fields.
   - P01 has `persistent_id: "urn:sha1:300a7f4e0d656c84e989c909ca639a637b74ef26"`. Use the [verified Commons permanent revision](https://commons.wikimedia.org/w/index.php?title=File:GZDD023004002_%E4%BD%BF%E7%B2%B5%E5%A5%8F%E7%A8%BF%E5%85%AB%E5%8D%B7%E5%85%A9%E5%BB%A3%E5%A5%8F%E7%A8%BF%E5%9B%9B%E5%8D%B7.pdf&oldid=1281407907) with the existing GZDD identifier and PDF digest.
   - M08 has `persistent_id: "urn:sha1:171e1e1e413391fde0e7612a7eed2672561b9398"`. The reprint supplies a CMS item number and original newspaper locator. Add a verified snapshot of the reprint or an archival identifier for it.
   - M09 has `persistent_id: "urn:sha1:aa79b5687cab6f125826e3706460f87be7f360a1"`. The page supplies the citation key `EV-18390603-01`. Record its [entry link](https://hongkongstory.org/chronicle/archive/1839#EV-18390603-01) and preserve the bilingual monthly version by verified snapshot or persistent archival ID. The annual index gives only the Chinese entry. The availability service returned no capture for either exact M08 or M09 URL. I did not submit pages for archiving.
2. **Source criticism, `sources.yaml` notes.** Append the missing context to the following exact passages.
   - P01 line 19, “Official report by the officials responsible.” P07 line 37, “Modern transcription; no image of the archival document seen.” P01 3.15a–18a and P07's opening, supervision account and closing petition show officials reporting compliance to the emperor. State in both entries that the officials supervised the work and had an interest in demonstrating completion. Identify P07 as the same report through another transmission.
   - P08 line 75, “Later translation of a Chinese account.” The preface at n14 specifies European readers, adjusted dates, condensation and omissions. Add that context and limit attribution of the mathematical inconsistency to Parker's printed passage.
3. **Original-text anchoring, `manuscripts/en.md` lines 75 and 105, `translations/P01.md` lines 20–27.** The translated extension `覈之義律原稟應繳二萬二百八十三箱之數更溢收一千袋有零` agrees with P01 2.10a. The parallel reading ends at `袋` in the preceding receipt count. Add pinyin for the extension separately, preserving the current cut. Likewise supply readings for the two short translated variants `煙土二萬餘箱` and `煙土一萬馀箱` or describe the difference in paraphrase. Methodology §4.2 requires romanization alongside translated non-Latin primary excerpts.
4. **Conversion scope.** `README.md` line 24 says “the assumed one is the highest”. P04 p. 299 supports this only within the three author valuations. P. 298 also lists special Macao peculs of 148⅕ and 200 lb. Change to “the highest of the three author valuations on p. 299”. In `claims.yaml` line 36, “Only if the 1856 commercial standard reported by Williams (133⅓ lb per 100 catties) is assumed” overstates necessity for a rounded value. Change “Only if” to “If”. Even a hypothetical 604.8 g would give 1,437.1584192 t, also rounding to 1,437 t. The worked example and CSV result stand.

Recheck the exact diff and replacement preservation records before promotion. No input status has been upgraded.

## 8. Dated re-check — 2026-12-27, version 0.2.2

GPT-6 (Codex), OpenAI, rechecked the drafting side's changes in the same isolated session. Claude Sonnet 5.6 (Anthropic) was already listed. Independence is unchanged. Sections 1–7 record the review of 0.2.1. This section supersedes its open findings.

**Integrity.** All 36 files passed the regenerated manifest at intake and close. SHA-256 values were `1852a85242034c3fb5142be303d41780bd451906621c8b96b2335312e4753aa3` for the manifest and `9e4be0c4fadcb5643b784d6ef301c3f03666fa26b007ab800310019e25f7ea2a` for `REVISION.diff`. I reversed every hunk in memory with exact context and line checks. Rehashing the resulting files reproduced the original manifest digest recorded above. Seven draft files changed. Both evidence files and all 27 raw files are unchanged. The only metadata change in `meta.yaml` is the version increment. No unrelated changes appeared.

1. **Preservation and deletions — resolved.** The new P01 link returned Commons revision 1281407907 for GZDD023004002. The live PDF matched the local file byte for byte and its SHA-1 matches the notes. M08 and M09 and their specific publication claims were removed together. All eight remaining IDs agree across the README, manuscript and both source lists. YAML parses, all claim and evidence references resolve, and local links work. The prior-publication statements in README line 24 and manuscript lines 17 and 91 are supported for the completion figures by P07 document 690, already archived in 2022. Its live text again matched the raw HTML. It gives 19,179 chests, 2,119 bags, 2,376,254 jin net and eight retained. The separate 19,187 receipt count remains explicitly supported by the cited P01 print, 2.10a. No claim depends on either deleted source.
2. **Source criticism — resolved.** I visually rechecked P01 PDF 34–35, 3.15a–18a. The daily supervision and petition to the throne agree with P07's opening, inspection passage and close. The new notes reasonably infer an interest in showing completion and identify the common report. Parker's [live preface, n14](https://archive.org/download/chineseaccountof00parkrich/page/n14/mode/1up.jpg) confirms the European audience, date adjustments, condensation and omissions. I rechecked the local p. 6 image. The discrepancy between 20,283 × 120 = 2,433,960 and 2,376,000 is correctly confined to Parker's print.
3. **Romanization and translation — resolved.** On P01 PDF 19, reprint 445, 2.10a, the 26 characters following 袋 and preceding 據該領事等 match the separate addition to translation B and manuscript line 75. All 26 syllables and tones correspond, including 覈 hé, 義律 Yìlǜ and 更 gèng. The English preserves the petition's 20,283 chests and the reported surplus of just over 1,000 bags. The original cut is unchanged. At manuscript line 103, P01 PDF 34, reprint 460, 3.15a confirms 二萬餘 and P07 confirms 一萬馀. Both readings and glosses preserve the numeral difference and the two forms of yú.
4. **Conversion — resolved.** I visually checked Williams pp. 298–299 again. The README limits the maximum to the three valuations on p. 299, where 133⅓ exceeds 126.04 and 114.06 lb. C03 now makes a conditional calculation. The printed metric equivalent gives 1,437.01584396 t and the pound conversion gives approximately 1,437.13424 t. Both round to 1,437 t. The historical standard remains undetermined.

All four findings are closed for 0.2.2. The original evidentiary limits stand. No draft files or status fields were edited.

**Final Verdict:** PASS
