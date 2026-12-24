# Independent Adversarial Verification Report — `1920-haiti-casualty-addition-error`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agents using only `drafts/`, `raw/`, `REVISION_0.2.1.diff`, `VERIFICATION_REPORT.r2.gemini.md`, live external source URLs, `AGENTS.md`, `WORKFLOW.md` (Stage 5), `METHODOLOGY.md`, and `templates/workspace/VERIFICATION_REPORT.md`. No other project notes (`BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`), earlier draft snapshots (`drafts_v*/`, `drafts_pre_*/`), or other folders were opened. All files in `drafts/` and `raw/` were left unchanged. Temporary working files were written only to `/tmp/verify-haiti-r3-gemini/`. Earlier reports (`VERIFICATION_REPORT.r1.md` and `VERIFICATION_REPORT.r2.gemini.md`) were left intact.

> **Published with the project:** Copy only this final passing report to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 3 (targeted revision verification of `v0.2.1` diff against Round 2 `VERIFICATION_REPORT.r2.gemini.md`)
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `0.2.1` (`meta.yaml`: `version: "0.2.1"`, `verification_status: "author-claimed"`)
- **Drafting Model(s):** `Claude Opus 5.6 (Anthropic)` (v0.1.0); `Claude Sonnet 5.6 (claude-sonnet-5-6, Anthropic)` (revisions 0.2.0 and 0.2.1)
- **Verifier Model:** `Gemini Helium (Medium), Google` *(different company from both drafting models)*
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

Version `0.2.1` of `1920-haiti-casualty-addition-error` resolves **every required revision** from Round 2 (`VERIFICATION_REPORT.r2.gemini.md` §7, items 1–5) accurately and transparently. Every single added or modified line in `REVISION_0.2.1.diff`—including the new primary source `P11` (James Weldon Johnson, *Self-Determining Haiti*, 1920) and newly cited/expanded passages in `P01` (pp. 258, 434–435, 508), `P02` (pp. 1600, 1602, 1660, 1669, 1727, 1767–1768), `P09` (p. 347), `P10` (p. 838), `S01`, `S03`, `S04`, and `M01`/`M04`/`M06`—was checked directly against original page scans, `raw/` archives, or live Internet Archive metadata. Every quotation matches character-for-character (including context immediately before and after excerpts), `scripts/validate_project.py drafts --mode draft --check-git` passes with zero warnings, and all claims remain conservatively calibrated (`CORROBORATED-SYNTHESIS`, `Type C`). No blocking defects remain; the draft is eligible for Stage 6 promotion to `projects/` (with draft/rework banners updated only as part of Stage 6 status transition per `AGENTS.md` §6).

---

## 2. Verification of Round 2 Required Revisions (`VERIFICATION_REPORT.r2.gemini.md` §7)

| # | Round 2 Defect / Request | Status in `v0.2.1` | Verifier Check |
| :--- | :--- | :---: | :--- |
| 1 | Uninspected prior-audit citations in `en.md` (`Pressley-Sanon 2014`, `Driever 2016`, two unnamed newspapers, `"our first audit"`) | **APPLIED** | Removed all secondhand summaries and `"our first audit"` wording in `en.md` §2 and §5; `Toni Pressley-Sanon (2014)` and `Steven Driever (2016)` are now listed neutrally under `"Not seen"`. |
| 2 | `S01` transcription-difference note (`sources.yaml`, `sources.md`) | **APPLIED** | Revised note verified directly against `raw/secondary/bunce.html` and `P02, p. 1727` (`n1607.jpg`): confirms `"United States Marines Corps"` vs. `"Marine Corps"`, inserted `"[Not included.]"` after `"October, 1920."`, clipped-margin caveat, and typos `"talleys"` / `"US Ocupation"` in note 257. |
| 3 | `S03` author metadata & unnoted errors (`sources.yaml`, `sources.md`) | **APPLIED** | Verified directly on live IA scans of `DTIC_ADA279730`: `n0` (`MAJ EMILIO T. GONZALEZ, USA`), `n32` (p. 29 note 12: `Princeton University Press`), `n33` (p. 30 bib: `Rutgers University Press`). `sources.yaml` and `sources.md` now record these accurately. |
| 4 | Naval court Finding 1 context (`en.md` §4.3, §5; `claims.yaml` `C03`) | **APPLIED** | Verified on `raw/hearings/inquiryintooccu00conggoog_n442.jpg` (`p. 434`) and live IA `n443` (`p. 435`): includes `"16 other serious acts of violence"` and Finding 2 (`court-martialed, convicted and sentenced`). |
| 5 | Precision & internal-discrepancy notes (`S04`, `P02` p. 1669, `P09` p. 347, `P05` vs `P02` p. 1727, `P01` p. 258 date, `P02` p. 1660 wording, diacritics) | **APPLIED** | All five sub-items applied accurately in `en.md`, `claims.yaml`, and `evidence/key_passages.md`. Draft/rework status notices remain `author-claimed` until Stage 6 promotion, per `WORKFLOW.md` Stage 6. |

---

## 3. Source-by-Source Verification Matrix (21 / 21 Covered)

*Rows marked **Rechecked (R3)** were verified directly in this session; rows marked **Carried over (r2.gemini)** were unchanged by `REVISION_0.2.1.diff` and verified in Round 2.*

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Status & Notes (2026-12-24) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | **Rechecked (R3)** for pp. 258 (`n266`), 434 (`n442`), 435 (`n443`), 508 (`n516`); remainder carried over from `r2.gemini`. Confirmed `"October 24."` (smudged `4`), Finding 1 (`"16 other serious acts of violence"`), Finding 2/3, and all Turner quotes on p. 508. |
| `P02` | YES | YES | YES | YES | **Rechecked (R3)** for pp. 1600 (`n1481`), 1602 (`n1482`), 1660 (`n1540`), 1669 (`n1549`), 1727 (`n1607`), 1767 (`n1645`), 1768 (`n1646`); remainder carried over from `r2.gemini`. Confirmed Turner sworn on p. 1600, `"the day before the first attack"` on p. 1660, `"June, 1915, to June 30"` on p. 1669, `"October 12, 1920"` on p. 1727, Daniels letter `"that 3,000 Haitians have been killed"` on p. 1767, and Catlin quote on p. 1768. |
| `P04` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `P05` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `P06` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `P07` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `P08` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `P09` | YES | YES | YES | YES | **Rechecked (R3)** live IA scan `n370` (p. 347): confirmed `"five and a half years"`, `"gendarmerie d'Haiti"` / `"Gendarmerie d'Haiti"`, and `1,763`. |
| `P10` | YES | YES | YES | YES | **Rechecked (R3)** live IA scan `n867` (p. 838): confirmed full `"It is impossible to determine..."` quote and `"undoubtedly included some non-combatants"`. |
| `P11` | YES | YES | YES | YES | **New in `v0.2.1` — Rechecked (R3)**. IA metadata API (`selfdetermhaiti00johnrich`, HTTP 200): `title: Self-determining Haiti`, `date: c1920`, `creator: ['Johnson, James Weldon, 1871-1938', 'National Association for the Advancement of Colored People']`, `ark:/13960/t6445hz0q`, `NOT_IN_COPYRIGHT`. Visually inspected live IA scans `n0` (cover), `n4` (printed p. 5), `n11` (printed p. 12). Confirmed `"From The Nation of August 25, 1920."` on p. 12 and `"some three thousand Haitian men, women, and children have been shot down by American rifles and machine guns"` on p. 5. |
| `S01` | YES | YES | YES | YES | **Rechecked (R3)** `raw/secondary/bunce.html` vs. `P02, p. 1727`: confirmed `"United States Marines Corps."`, `"[Not included.]"`, `"talleys"`, `"US Ocupation"`, and clipped `"by years was"`. Metadata note now accurate. |
| `S02` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `S03` | YES | YES | YES | YES | **Rechecked (R3)** live IA scans `n0` (DD Form 1473), `n32` (p. 29 note 12), `n33` (p. 30 bib). Author, rank, date, and publisher mismatch all verified. |
| `S04` | YES | YES | YES | YES | **Carried over (r2.gemini)** — `v0.2.1` adds the internal-discrepancy flag (`2,500` on p. 223 vs. `approximately 2,250` on p. 334 n. 3) already confirmed in `r2.gemini`. |
| `M01` | YES | YES | YES | YES | **Rechecked (R3)** `raw/baselines/occupation_1389914233.wiki`: confirmed `"killed several thousand Haitian civilians during the rebellions between 1915 and 1920, though the exact death toll is unknown"`. |
| `M02` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `M03` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `M04` | YES | YES | YES | YES | **Rechecked (R3)** `raw/baselines/october_1920_1385098812.wiki`: confirmed `"and revealed that 3,250 natives were killed by the Marines, some without cause"`. |
| `M05` | YES (snapshot) | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |
| `M06` | YES | YES | YES | YES | **Rechecked (R3)** `raw/baselines/war_crimes_1392074830.wiki`: confirmed `"several thousand Haitians"` in 1915–1920. |
| `M07` | YES | YES | YES | YES | **Carried over (r2.gemini)** — unchanged in `v0.2.1`. |

---

## 4. Quotation Audit (Added / Modified Lines in `v0.2.1`)

*All unchanged quotations from `v0.2.0` are carried over from `VERIFICATION_REPORT.r2.gemini.md` §3.*

| Quote Location | Source ID & Locator | Compared Against | Match? | Context Before/After & Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §1 (L20) | `P02`, p. 1669; `P09`, p. 347; `P02`, p. 1727 | Live IA `n1549`, `n370`; `raw/` `n1607.jpg` | YES | `"June, 1915, to June 30"`, `"five and a half years"`, `"October 12, 1920"` — exact. |
| `en.md` §1 (L24–26) | `M01`, `M04`, `M06` | `raw/baselines/*.wiki` | YES | `"killed several thousand Haitian civilians during the rebellions between 1915 and 1920, though the exact death toll is unknown"` (`M01`), `"several thousand Haitians"` (`M06`), `"and revealed that 3,250 natives were killed by the Marines, some without cause"` (`M04`) — exact. |
| `en.md` §4.3 (L99) | `P10`, p. 838 | Live IA `n867` | YES | `"It is impossible to determine in exact figures the number of Haitians killed in this eighteen months' guerrilla campaign. A fair estimate is about 1,500. The figure includes many reports based on guesses made during combat and not on actual count."` — exact; preceding sentence confirms campaign ended after Benoit's death in May 1920, following sentence notes `"undoubtedly included some non-combatants"`. |
| `en.md` §4.3 (L101) | `P11`, p. 5; `P02`, p. 1767 | Live IA `p11_n4.jpg`, `p02_n1645.jpg` | YES | `"some three thousand Haitian men, women, and children have been shot down by American rifles and machine guns"` (`P11`: preceded by `"why "`, followed by `", it is necessary, among other things..."`); `"that 3,000 Haitians have been killed"` (`P02`, p. 1767, preceded by `"Haitians and "`, followed by `" and some of them..."`) — exact. |
| `en.md` §4.3 (L103) | `P02`, pp. 1660, 1768 | Live IA `n1540`, `n1646` | YES | `"the day before the first attack"` (`p. 1660`); `"impossible for me to state the exact number"`, `"approximately 300 were reported killed"` (`p. 1768`, right margin clipped) — exact. |
| `en.md` §4.3 (L105) | `P01`, pp. 434–435 | `raw/` `n442.jpg`; live IA `n443` | YES | `"16 other serious acts of violence"` (scan prints typo `"prepetrated"` later in sentence, not quoted) — exact. |
| `en.md` §5 (L125) | `P01`, p. 508 | Live IA `n516` | YES | `"Except probably for the first two months, October and November, and they are approximately accurate. You can call the figure of 1,132 accurate"` (followed by `". They were all killed in action, every one of these."`); `"quite a lot"`; `"The corvees existed only at Maissade and Hinche. I think that was after the order of September 1, 1918, forbidding the corvee. I did not take the corvee into consideration before that at all."` — exact. |
| `key_passages.md` §1 (L9) | `P02`, p. 1727 | `raw/` `n1607.jpg` | YES | `"gendarmerie d'Haiti"` (matches `P02` casing and lack of diaeresis). |
| `sources.yaml` `P11` `verified_excerpt_original` | `P11`, p. 5 | Live IA `p11_n4.jpg` | YES | `"some three thousand Haitian men, women, and children have been shot down"` — exact. |

---

## 5. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` *(core)* | YES | N/A | YES | `ai-independently-verified` | **Rechecked (R3)** for `M04` wording and `P02` p. 1669; remainder carried over from `r2.gemini`. |
| `C02` *(core)* | YES | N/A | YES | `ai-independently-verified` | **Rechecked (R3)** for `P02` p. 1669 heading note; remainder carried over from `r2.gemini`. |
| `C03` *(core)* | YES | N/A | YES | `ai-independently-verified` | **Rechecked (R3)** for `P11`, `P02` pp. 1600/1767/1768, `P01` pp. 434–435/508, `S04` internal mismatch, and `M01`/`M06` context. |
| `C04` *(non-core)* | YES | N/A | YES | `ai-independently-verified` | **Rechecked (R3)** for `P01` p. 258 damaged date (`24 October`, before 25 October memo); properly scoped. |
| `C05` *(non-core)* | YES | N/A | YES | `ai-independently-verified` | **Carried over (r2.gemini)** — only diacritic normalization (`Cap-Haïtien`) changed, disclosed in `en.md` §3. |

---

## 6. Adversarial Counter-Evidence Search

No new counter-evidence undermining the thesis surfaced from the `v0.2.1` additions. Adding `P11` (James Weldon Johnson, *Self-Determining Haiti*, 1920) provides useful contemporaneous context for Secretary Daniels's 18 September 1920 letter (`P02, p. 1767`) referencing public claims of `3,000` Haitians killed, while honestly flagging that Johnson's pamphlet is an advocacy text with no source or method stated for the figure in the inspected passages. Round 2's counter-evidence findings (`Driever 2016`, `Pressley-Sanon 2014`, `Schmidt 1971`, `Belleau 2016`, `Castor`, `Bellegarde`, French Wikipedia) remain valid and properly reflected in the manuscript's scope and `"Not seen"` disclosures.

---

## 7. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type (`Type C`) Accurate?** **YES**
- **Confidence Tier Conservative & Accurate?** **YES** (`CORROBORATED-SYNTHESIS`, matching weakest core claim `C03`)
- **Affected Side's Own Sources Used, or Their Absence Explained?** **YES** (`P01` pp. 3, 32–33, `P11`; gaps explicitly disclosed)
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** **YES** (none in `sources.yaml`; unread works removed from prose assertions and listed under `"Not seen"`)
- **Project Status and Tier Equal the Weakest Core Claim?** **YES**
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** **YES**
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** **YES** (`validate_project.py --mode draft --check-git` passed with 0 warnings)
- **Living-Person Defamation / Cultural Sensitivity Clear?** **YES**
- **Tone Calm, Forensic & Non-Polemical?** **YES**
- **AI-Research & Non-Author-Verified Disclaimer Present?** **YES** (update draft/rework status fields only during Stage 6 promotion)

---

## 8. Required Revisions / Failure Defects

None. All Round 2 minor revisions have been accurately applied and verified against primary scans and source files. Eligible for Stage 6 promotion to `projects/1920-haiti-casualty-addition-error/`.
