# Independent Adversarial Verification Report — `1858-atlantic-cable-queen-message`

> **Verifier Isolation Confirmation:** Conducted independently from the drafting agent in a fresh isolated session using only `workspace/1858-atlantic-cable-queen-message/drafts/`, `workspace/1858-atlantic-cable-queen-message/raw/`, and reachable live external source metadata/APIs (without requesting `chroniclingamerica.loc.gov` or `www.loc.gov`, and without bypassing the `403` on `atlantic-cable.com`). Prior verification reports, project notes (`BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`), scripts, other workspace folders, `plans/`, and `human_action_requests.md` were not opened. Scratch crops were written to `/tmp/verify-atlantic-r2-gemini/`.

> **Published with the project:** The final report is copied to `projects/<slug>/`. Do not include private file contents or long copyrighted passages.

- **Round:** 2
- **Audit Date:** 2026-12-24
- **Draft Version Audited:** `v0.1.1` (timestamps in `drafts/`: `2026-12-24 12:29–12:30`)
- **Drafting Model(s):** Anthropic Claude Sonnet 5.6 (`claude-sonnet-5-6`: research, drafting, round 1 revisions)
- **Verifier Model:** Gemini Helium (Medium), Google
- **Final Verdict:** `PASS`

---

## 1. Executive Audit Summary

Version `0.1.1` passes independent adversarial re-verification. All 32 files listed in `raw/SOURCE_FILES.csv` matched their recorded SHA-256 hashes and byte sizes with zero extra files, and all seven sources (`P01`–`P06`, `M01`) were confirmed live via Internet Archive metadata APIs, the Wikipedia revision API, and a Wayback Machine `HEAD` check (200 OK, `application/pdf`). Every quoted passage—including words immediately before and after each `[...]` cut, turned letters, and punctuation under the stated normalisation rules—was checked visually against the page scans (with high-resolution crops in `/tmp/verify-atlantic-r2-gemini/`) and matched character-for-character. Every arithmetic calculation (word rates, elapsed times, and word positions) checked out, the epistemic calibration (`Type C`, `PROVISIONAL-HYPOTHESIS`, `popular_reference`, matching weakest core claim `C04`) is conservative and honest, and prior/alternate interpretations (including the 65–67 minute return-copy hypothesis and the 15h 57m interruption-to-acknowledgement reading) are fairly stated.

---

## 2. Source-by-Source Verification Matrix (100% Coverage Required)

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | What the Verifier Opened (URL / file, date) & Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES (Public Domain, 1858) | Live IA metadata API (`sim_engineer_july-2-december-31-1858_6`, `ark:/13960/t1hj71k4v`, 2026-12-24); visually inspected `P01_p133_c136.jpg`, `P01_p141_c144.jpg`, and crops `P01_p133_letter.jpg`, `P01_p141_leader.jpg`. Leading article confirms "Tuesday last" (17 Aug 1858). |
| `P02` | YES | YES | YES | YES (Public Domain, 1861) | Live IA metadata API (`report-of-the-joint-committee-appointed-by-the-lords-of-the-committee-of-privy-c`, `ark:/13960/s2vpg0crp5q`, 2026-12-24); visually inspected `P02_title_c8.jpg`, `P02_p121_c180.jpg`, `P02_p220_c299.jpg`, `P02_p230_c309.jpg`, `P02_p231_c310.jpg`, `P02_p232_c311.jpg`, `P02_p237_c316.jpg`, and crops `P02_p121_q2550.jpg`, `P02_p232_left_mid.jpg`, `P02_p232_left_mid2.jpg`, `P02_p232_left_bot.jpg`, `P02_p237_cert.jpg`. Certificate dates 4, 6, 7 July 1859 confirmed; Bull undated; `N.W. Irwin` (p. 231) vs `HENRY W. IRVIN` (p. 237) confirmed. |
| `P03` | YES | YES | YES | YES (Public Domain, 1858) | Live IA metadata API (`sim_scientific-american_1858-09-11_14_1`, `ark:/13960/t10q3mg7j`, 2026-12-24); visually inspected `P03_p005_c6.jpg` and crop `P03_midcol.jpg`. Prints `sixty-seven seconds` and `it took about twenty-four hours`. |
| `P04` | YES | YES | YES | YES (Public Domain, 1878) | Live IA metadata API (`transatlanticsu00sawagoog`, `ark:/13960/t1vd70d4x`, 2026-12-24); visually inspected `P04_title_c9.jpg`, `P04_preface_c11.jpg`, `P04_p034_c46.jpg`. Confirms posthumous publication by Harriet Saward, 1878, private circulation. |
| `P05` | YES (via Wayback) | YES | YES | YES (Public Domain, 1858) | Live Wayback Machine `HEAD` check (`https://web.archive.org/web/20170228192138/http://chroniclingamerica.loc.gov/lccn/sn83030213/1858-08-18/ed-1/seq-4.pdf`, HTTP/2 200, `application/pdf`, 2026-12-24); `www.loc.gov` and `chroniclingamerica.loc.gov` not requested per isolation rule. Visually inspected `P05_NYDT_1858-08-18_p4_native150ppi.jpg` and crops `P05_col1_editorial.jpg`, `P05_col4.jpg`, `P05_col4_stjohns.jpg`. |
| `P06` | YES | YES | YES | YES (Public Domain, 1858) | Live IA metadata API (`cihm_68508`, `ark:/13960/t1xd23g58`, 2026-12-24); visually inspected `P06_title_c0.jpg`, `P06_p026_c26.jpg`–`P06_p033_c33.jpg`. Confirmed no reply giving a duration figure on pp. 27–31; right-margin crop limitation accurately disclosed. |
| `M01` | YES | YES | YES | YES (CC BY-SA 4.0, baseline only) | Live Wikipedia API (`revids=1392212204`, `timestamp=2026-12-18T09:20:33Z`, pageid `221374`, 2026-12-24); checked `raw/M01_rev1392212204.txt` for all three cited sections (`First contact`, `Cable is damaged and Whitehouse dismissed`, `Communication speeds`). |

---

## 3. Quotation Audit (100% Coverage Required)

| Quote Location | Source ID & Locator | Compared Against (live scan / live text / `raw/` only) | Character-for-Character Match? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `en.md` §4.1 (`"I have the pleasure to inform you..."`) | `P01`, p. 133 (c136) | `raw/` scan crop (`P01_p133_letter.jpg`) | YES | Exact match. |
| `en.md` §4.1 (`"Immediately afterwards a message from her Majesty the Queen [...], consistiug of ninety-nine words, was received by Newfoundland in sixty-seven minutes."`) | `P01`, p. 133 (c136) | `raw/` scan crop (`P01_p133_letter.jpg`) | YES | Cut omits `to his Excellency the President of the United States`; comma before `consistiug` retained; turned `n` (`consistiug`) explicitly disclosed. |
| `en.md` §4.1 (`"Both messages were repeated back to Valentia..."`) | `P01`, p. 133 (c136) | `raw/` scan crop (`P01_p133_letter.jpg`) | YES | Exact match. |
| `en.md` §4.1 (`"was received at Newfoundland in sixty-seven minutes, that is, one word and a half per minute."`) | `P01`, p. 141 (c144) | `raw/` scan crop (`P01_p141_leader.jpg`) | YES | Exact match. |
| `en.md` §4.4 (`"received in twenty-two minutes"`) | `P01`, p. 133 (c136) | `raw/` scan crop (`P01_p133_letter.jpg`) | YES | Exact clause match (p. 141 repeats `twenty-two minutes`). |
| `en.md` §6.2 (`"despatched yesterday evening"`) | `P01`, p. 133 (c136) | `raw/` scan crop (`P01_p133_letter.jpg`) | YES | Exact match. |
| `en.md` §4.1 (`"less than 1½ words per minute"`) | `P02`, p. 237 (c316) | `raw/` scan (`P02_p237_c316.jpg`) | YES | Exact match. |
| `en.md` §4.2 & `translations/P02.md` (Passages 1–3) | `P02`, p. 232 (c311) | `raw/` scan crops (`P02_p232_left_mid.jpg`, `left_mid2.jpg`, `left_bot.jpg`) | YES | Exact match under stated normalisation (`; : ? !` spacing closed, small caps→caps, hyphens joined). Confirmed `Sent 4.15.` has no A.M./P.M., `Sent——` has no times, `common interests` (6.29 P.M.) vs `common interest` (7.53 A.M.), `Sent 8.5 A.M.—“Now take one.”`, `Sent 8.12 A.M.—“Sent correct. Go faster.”`. |
| `en.md` §4.3 (`"8.10 your time"`) | `P02`, p. 232 (c311) | `raw/` scan (`P02_p232_c311.jpg`) | YES | Right column, 10.25 P.M. entry; exact match. |
| `en.md` §4.3 (`"I cannot say what was the time; but it was 16 hours from the time it was begun till the time it was finished [...]"`; `"and perhaps even more than that."`) | `P02`, p. 121 (c180), Q. 2550 | `raw/` scan (`P02_p121_c180.jpg`) | YES | Space before `;` closed per normalisation; cut removes `, and perhaps even more than that.`, which is immediately quoted in the next sentence. |
| `en.md` §6.1 (`"could not be read"`) | `P02`, p. 231 (c310) | `raw/` scan (`P02_p231_c310.jpg`) | YES | Exact match (`N.W. Irwin on duty in Newfoundland at the time.`). |
| `en.md` §6.1 & §6.3 (`"a faithful and complete record"`, `"I have not had an opportunity to sift..."`, `"there are many explanations necessary to harmonize the respective parts."`) | `P02`, p. 237 (c316) | `raw/` scan & crop (`P02_p237_cert.jpg`) | YES | Exact match. |
| `en.md` §4.3 & §6.3 (`"it took about twenty-four hours"`, `"sixty-seven seconds"`) | `P03`, p. 5 (c6) | `raw/` scan crop (`P03_midcol.jpg`) | YES | Exact match. |
| `en.md` §4.3 (`"The despatch of ninety-eight words from the Queen to President Buchanan occupied sixteen hours in transmission."`) | `P04`, p. 34 (c46) | `raw/` scan (`P04_p034_c46.jpg`) | YES | Exact match. |
| `en.md` §4.2 (`"the part received was sent south, as if it constituted the whole message."`, `"during its reception Valentia desisted sending it, in order to make some slight repairs in the cable."`, `"5 o'clock this morning"`) | `P05`, p. 4, col. 4 | `raw/` scan crop (`P05_col4.jpg`) | YES | Exact match; faint dot after `Through a mistake` noted in `sources.yaml` and excluded by starting after it. |
| `en.md` §4.3 (`"Its transmission occupied some twenty-four hours"`) | `P05`, p. 4, col. 1 | `raw/` scan crop (`P05_col1_editorial.jpg`) | YES | Exact match. |
| `en.md` §4.3 (`"was stopped for several hours to allow of repairs to the cable."`) | `P05`, p. 4, col. 4 | `raw/` scan crop (`P05_col4_stjohns.jpg`) | YES | Exact match. |
| `en.md` §4.1 (`"please say how long it took to send and repeat it."`) | `P06`, p. 26 (c26) | `raw/` scan (`P06_p026_c26.jpg`) | YES | Exact match. |
| `en.md` §6.1 (`"attaining only a speed of 1½ word per minute"`, `"100 words"`, `"about two words per minute"`) | `P06`, p. 32 (c32) | `raw/` scan (`P06_p032_c32.jpg`) | YES | Exact match (`1½ word per minute, or 100 words per hou[r].`). |
| `en.md` §2 & `README.md` (`M01` quotes) | `M01`, rev. `1392212204` | `raw/M01_rev1392212204.txt` | YES | Exact match across all three sections (with wikitext `&nbsp;` normalised to space). |

**Arithmetic Check (independently re-computed in Python):**
- `98 / 0.1 = 980 min = 16h 20m` — exact.
- `99 / 67 = 1.4776 wpm` (~1.48) — exact.
- `99 / 1.5 = 66.0 min`; `1.5 × 60 = 90 wph` (vs. Whitehouse's stated 100 wph, at which `99 / 100 × 60 = 59.4 min`) — exact.
- `38 / 22 = 1.7273 wpm`; `99 / (38/22) = 57.32 min` — exact.
- Single-clock spans: `16 Aug 4.15 pm → 17 Aug 6.48 am = 14h 33m`; `6.48 → 7.53 am = 65m`; `6.48 → 8.12 am = 1h 24m`; `7.53 → 8.05 am = 12m`; `10.10 → 10.20 am = 10m`; `16 Aug 4.15 pm → 17 Aug 8.12 am = 15h 57m`; `11.12 → 11.44 am = 32m`; `11.12 → 11.32 am = 20m`; `12 Aug 3.55 → 4.02 → 4.22 pm = 7m, 20m` — all exact.
- Position in `P02` 6.29 P.M. text (99 words): `"greatest interest."` ends at word 25 (25.3%, ~quarter way through); `"and in renewing"` spans words 85–87 (87.9%, near end) — exact.

---

## 4. Claim-by-Claim Audit (`claims.yaml`)

| Claim ID | Supported by Cited Sources? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` (`core: true`) | YES | N/A (English) | YES | `ai-independently-verified` | `P01` attaches 67 minutes explicitly to reception at Newfoundland and gives no duration for the return repetition. |
| `C02` (`core: true`) | YES | N/A (English) | YES | `ai-independently-verified` | `P02` station diary and `P05` de Sauty telegram corroborate interruption at `"greatest interest"` and completion on 17 August; 5 o'clock vs 6.48 A.M. discrepancy explicitly kept open. |
| `C03` (`core: true`) | YES | N/A (English) | YES | `ai-independently-verified` | Multi-hour delivery supported across `P02`, `P03`, `P04`, `P05`; non-independence of Thomson/Saward and `P01`/`P06` speed figures noted. |
| `C04` (`core: true`) | YES | N/A (English) | YES | `ai-independently-verified` | Appropriately calibrated as `PROVISIONAL-HYPOTHESIS`; clearly separates the diary's 7.53/8.12 entries from the inferential suggestion that 7.53 marks the end of a ~65-minute repetition. |

---

## 5. Adversarial Counter-Evidence Search

Independent web searches were run for `"Queen Victoria" "67 minutes" "Atlantic cable" "16 hours"`, `"1858" "Atlantic cable" "sixty-seven minutes" "16 hours" "Lindley" "Degrees Kelvin"`, and `"Atlantic cable" "1858" "Queen's message" "67 minutes" "confirmation copy" OR "repeated back"`. The search confirmed that popular accounts themselves are split: while English Wikipedia rev. `1392212204` (`M01`) states 67 minutes to Newfoundland and 16 hours back, other popular sources (e.g., a Science Museum blog post surfaced in search) describe the reverse (16 hours out, 67 minutes repeated back). This reinforces the draft's own caution that what the Company's 67 minutes originally timed remains open, and that the draft properly disclaims any claim of priority or exhaustive review of secondary literature (including Lindley 2004, Hunt 1996/2021, and the unopened `atlantic-cable.com` page).

---

## 6. Calibration, Copyright, Ethics & Tone Audit
- **Finding Type (`Type A`/`B`/`C`) Accurate?** YES — `Type C` (cross-archival forensic comparison of Company announcement, station diary, contemporary press, and correspondence).
- **Confidence Tier Conservative & Accurate?** YES — `PROVISIONAL-HYPOTHESIS`, matching the weakest core claim (`C04`).
- **Affected Side's Own Sources Used, or Their Absence Explained?** YES — Both station sides (Valentia / Whitehouse in `P06`, Bull certificate in `P02`; Newfoundland / de Sauty in `P05`, Irvin certificate in `P02`) and British/American contemporary press are represented.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES — All cited sources are `excerpt` or `full_text`; uninspected works (Lindley 2004, Hunt, `atlantic-cable.com`, original station logs) are explicitly listed as not inspected and not cited for content.
- **Project Status and Tier Equal the Weakest Core Claim?** YES — `meta.yaml`, `README.md`, and `manuscripts/en.md` all match `C04` (`PROVISIONAL-HYPOTHESIS`, currently `author-claimed` pending promotion).
- **Source Criticism Applied; Claims Not Stronger Than Their Sources?** YES — Shaffner's competing route, Whitehouse's post-dismissal posture, Saward's posthumous retrospective nature, unstated clock basis, and missing original diaries are all handled rigorously.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES — All primary sources are 19th-century public domain (1858–1878); no images or copyrighted full texts are staged in `drafts/`.
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES — Strictly 19th-century historical figures and events.
- **Tone Calm, Forensic & Non-Polemical?** YES — Notably restrained, careful, and clear about uncertainties.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES — Present in both `README.md` and `manuscripts/en.md`.

---

## 7. Required Revisions / Failure Defects (If Not Clean `PASS`)

None. (Version `0.1.1` is clean for Stage 6 promotion once status fields are updated from `author-claimed` to `ai-independently-verified` per `WORKFLOW.md`.)
