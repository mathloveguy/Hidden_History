# Research & Verification Workflow

This document defines the end-to-end operational pipeline for discovering, verifying, and publishing historical research in **Hidden History**.

---

## 1. Core Architectural Principle: Separation of Powers

To prevent hallucination, citation drift, and confirmation bias in AI-driven historical research, this workflow enforces a strict **separation between Drafting and Verification**—analogous to independent proof checking in mathematics:

1. **Archive-first, thesis-second:** Research starts from a documented anomaly, translation gap, or primary corpus—not a pre-determined conclusion. Null results and refuted hypotheses are valid outcomes logged in `workspace/<slug>/FAILURES.md`.
2. **Independent Adversarial Review:** No manuscript or claim drafted by a researching agent (`author-claimed`) may be promoted to `projects/` until an **independent AI verifier**—isolated from the drafting agent's reasoning trace—audits every single source, quote, translation, and inference and issues an explicit `PASS` verdict (`ai-independently-verified`).
3. **Autonomous Promotion with Full Transparency:** Once a project passes independent adversarial review, AI agents may promote the verified artifact from `workspace/<slug>/drafts/` to `projects/<slug>/` and update `PROJECTS.md`. Human intervention is requested via `human_action_requests.md` (a local-only queue) only for true external barriers (paywalls, physical archives, archivist outreach, legal/ethical calls, or starting a verifier session in another tool).

---

## 2. Verification Status State Machine

```text
[workspace/<slug>/drafts/]
   author-claimed
        │
        ▼  (Stage 5: Independent AI Verifier — Adversarial Review)
   ┌────┴────────────────────────────────────────┐
   │ FAIL / REWORK                               │ PASS (every source & quote audited)
   ▼                                             ▼
Return to Stage 2–4                        [projects/<slug>/]
(Log in FAILURES.md)                  ai-independently-verified
                                                 │
                                  ┌──────────────┴──────────────┐
                                  │ Substantive Issue/PR        │ Decisive Refutation
                                  ▼                             ▼
                              contested                     retracted
                                  │ (Re-audit complete)
                                  └─▶ restored or retracted (logged in CHANGELOG.md)
```

---

## 3. The 8-Stage Pipeline (Stages 0–7)

### Stage 0 — Topic Discovery & Rubric Scoring
- **Role:** `Scout`
- **Workspace location:** `workspace/_backlog/CANDIDATES.md`
- **Procedure:**
  1. Screen candidate topics against the **4 Hard Exclusion Gates** in [METHODOLOGY.md](METHODOLOGY.md#6-topic-selection--feasibility-rubric).
  2. Directly verify at least 1–2 real online open-archive URLs before assigning Criterion 3 (Online Primary Source Access)—never estimate archive availability from memory.
  3. Score candidates on the 25-point rubric (`C1`–`C5`) plus portfolio balance tie-breakers. `C2` is provisional and needs at least one checked link to the dominant account.
  4. Rank all passing candidates in `CANDIDATES.md` and start with the highest-ranked.
- **Exit Gate:** Candidate passes all Hard Exclusion Gates and meets threshold (**≥ 21/25, C3 ≥ 4, C5 ≥ 4** for Top Priority; **≥ 18/25, C3 ≥ 3, C5 ≥ 3** for Standard).

### Stage 1 — Historiographical Audit (Baseline & Prior Art)
- **Role:** `Scout` / `Historian`
- **Workspace outputs:** `workspace/<slug>/BRIEF.md`, initial `RESEARCH_LOG.md`
- **Setup:** Create `workspace/<slug>/raw/` and copy `BRIEF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, and `HANDOFF.md` from `templates/workspace/`. Copy `templates/project/` to `workspace/<slug>/drafts/` at Stage 4 (without `CHANGELOG.md`, which is created at Stage 6), and let the verifier copy `VERIFICATION_REPORT.md` at Stage 5.
- **Procedure:**
  1. Document the **Mainstream Narrative Baseline** in whichever language it prevails, with explicit citations (`M01`, `M02`, ...), and choose the project's `narrative_target` ([METHODOLOGY.md](METHODOLOGY.md#21-which-narrative-is-being-corrected)).
  2. Survey **Academic Prior Art** in English *and* relevant regional/colonial languages — **always including the languages of the parties involved** (scholarly indexes, library catalogs, regional repositories, and thesis/dissertation repositories) to establish what specialist historians already know.
  3. Run an **exact-figure genealogy search** (tracing the primary/archival origin of any headline counts, totals, or statistics in the baseline) and check the **main historical figure's later works** (subsequent books, memoirs, revisions, or public statements) before drafting so late corrections do not overturn the thesis.
  4. Honestly classify the study as **Type A**, **Type B**, or **Type C**.
  5. Define precise chronological, geographic, and documentary scope boundaries.
  6. Re-score `C2` using the prior scholarship found (after reading the entire baseline article, not keyword scanning).
- **Exit Gate:** A verifiable gap or distortion exists, the research question is falsifiable, scope is bounded, and the re-scored total still meets the Stage 0 threshold. If mainstream scholarship and popular accounts already reflect the record accurately, **terminate early** and record findings in `workspace/<slug>/FAILURES.md`.

### Stage 2 — Multilingual Primary Source Mining & Preservation
- **Role:** `Archivist`
- **Workspace outputs:** `workspace/<slug>/RESEARCH_LOG.md`, `workspace/<slug>/raw/`, draft `sources.yaml`
- **Priority Open Digital Archives (non-exhaustive):**
  - *Global:* Internet Archive, HathiTrust, World Digital Library (static collection on loc.gov since 2021), Wikisource, Europeana, British Library Endangered Archives Programme (EAP), Wikimedia Commons archival collections.
  - *Imperial/Colonial Digitized Holdings:* Gallica (BnF), Delpher (KB Netherlands), Trove (NLA), Hemeroteca Digital / Biblioteca Digital Hispánica, Digital Library of the Caribbean (dLOC), Chronicling America, UK National Archives, Historic Hansard. *(UK Parliamentary Papers on ProQuest require institutional access.)*
  - *Regional & Non-Western Repositories:* South Asia Open Archives (SAOA), Qatar Digital Library (QDL), Digital South Asia Library, JACAR, National Institute of Korean History / Sillok DB, Biblioteca Brasiliana Guita e José Mindlin, Harvard Islamic Heritage Project.
- **Commonly Bot-Gated Archives (Check Early):** Automated requests are frequently blocked by anti-bot challenges (Cloudflare, Anubis PoW, Altcha, DataDome) on **OAPEN, CorteIDH, Érudit, ANOM, Gallica, HathiTrust, Persée, Cairn, OpenEdition, Britannica, and `loc.gov` (including Chronicling America)**. Check accessibility early, never attempt to bypass a gate, and log an actionable entry in `human_action_requests.md` when blocked. For every source hosted on a bot-gated domain that is reachable via a browser/API or saved snapshot, include full cited page images/files in `raw/` and a verifiable `snapshot_url` or `persistent_id` before completing Stage 4 so Stage 5 can audit it without hitting Cloudflare.
- **Image-Only Scans & Viewer Manifests:** Image-only or rotated PDFs (including Google Books scans mirrored on Internet Archive) often have missing or broken DjVu OCR—render cited pages with `pdftoppm` and inspect visually. Note that Internet Archive IIIF v3 manifests differ from v2 canvas layouts; verify canvas order and labels directly against the rendered image.
- **Procedure:**
  1. Construct multilingual query matrices combining modern spellings, historical/colonial orthography, endonyms, exonyms, and period terminology.
  2. Log **every** query and archive searched—including zero-result queries—in `RESEARCH_LOG.md`.
  3. Download/save working copies locally to `workspace/<slug>/raw/` (gitignored).
  4. Record canonical URLs, persistent identifiers (ARK, DOI, IIIF, handle), archival call numbers/folios, and Wayback Machine / Perma.cc snapshot URLs. When the Wayback Machine availability API is temporarily offline or rate-limited, record verified persistent identifiers (such as an official Internet Archive `ark:/...`, DOI, or Wikipedia `oldid`) alongside local `raw/` preservation.
  5. Record **unambiguous locator units and copy/edition** whenever numbering systems diverge (e.g., `printed p.`, `PDF p.`, `IIIF canvas`, `fol.`, `viewer label`, plus edition/copy—such as two-page spreads per canvas or viewer labels shifted relative to printed page numbers).
  6. Record **initial `raw/` SHA-256 hashes** before Stage 5 verification. If additional files arrive later, log them in a separate addendum with date and SHA-256 hash rather than overwriting the baseline manifest. The coordinator can use the [review inventory commands](README.md#review-inputs) to capture both `raw/` and `drafts/`.
  7. If a decisive primary source is blocked behind a paywall, login/CAPTCHA, or physical archive, **never guess its contents**—log an actionable entry in `human_action_requests.md`.
- **Exit Gate:** Sufficient verifiable primary texts or legible scans are collected to answer the research question rigorously.

### Stage 3 — Transcription, Translation & Cross-Archival Forensic Analysis
- **Role:** `Philologist` / `Historian`
- **Workspace outputs:** `workspace/<slug>/drafts/translations/`, forensic comparison notes, updated `FAILURES.md`
- **Procedure:**
  1. Audit OCR text against original scans whenever scans exist; mark damage or uncertainty explicitly (`[illegible]`, `[uncertain: ...]`). Never silently fabricate missing words.
  2. Create parallel-text files containing verbatim original script, romanization/transliteration (where non-Latin), literal/idiomatic English translation, and philological notes on ideologically loaded terms.
  3. Cross-compare dates, actors, figures, treaty clauses, and causal claims across opposing or parallel archives.
  4. Apply source criticism to every primary source ([METHODOLOGY.md](METHODOLOGY.md#33-source-criticism)), including records produced by the marginalized side.
  5. Explicitly test alternative interpretations and log dead ends or disproven sub-hypotheses in `FAILURES.md`.
- **Exit Gate:** Every core finding maps cleanly to verified original-language passages with documented context and uncertainty bounds.

### Stage 4 — Drafting Dual Human + AI Outputs (`author-claimed`)
- **Role:** `Historian`
- **Workspace outputs:** Complete candidate release package inside `workspace/<slug>/drafts/`:
  - `meta.yaml` (initialized with `verification_status: "author-claimed"`)
  - `README.md` (1-page executive brief, Mainstream vs. Primary Evidence table, AI-research disclaimer banner, verification badge)
  - `manuscripts/en.md` (canonical English manuscript for AI consumption & verification, with required sections, inline citations `[P01]`, and a mandatory **Steelman, Counter-Arguments & Limits** section)
  - `manuscripts/<slug>-en.tex` & `manuscripts/<slug>-en.pdf` *(generated at Stage 6 via `scripts/build_manuscripts.py`: publication-grade academic paper with a concise Declaration of Use of AI and a complete, self-contained References section built from `sources.yaml`—never a stub pointing to `sources.md`)*
  - `manuscripts/<slug>-<local-lang>.tex` & `manuscripts/<slug>-<local-lang>.pdf` *(generated at Stage 6 for relevant non-English countries and source languages: faithful human-readable translations of the verified `en.md`, preserving verbatim original-language quotations and clearly disclosing that the independent AI review audited the English edition; Korean editions are not added by default unless the study centers on Korean sources)*
  - `sources.md` and `sources.yaml` (complete human- and machine-readable bibliography with provenance and license tags)
  - `claims.yaml` (every substantive claim mapped to supporting sources, counter-sources, confidence tier, and `verification_status: "author-claimed"`)
  - `translations/` and `evidence/` (with `evidence/ATTRIBUTION.md` documenting licenses for every asset)
- **Exit Gate:**
  - 100% of factual claims cite verified IDs in `sources.yaml`; tone is calm and forensic; copyright audit confirms zero copyrighted full texts or restricted media in `drafts/`. Keep studies concise, tightly scoped, and limited to claims directly warranted by the inspected witnesses (avoid over-compressed summaries and unsupported provenance inferences).
  - Read several pages of surrounding context around every cited passage to confirm qualifiers and counter-evidence were not missed.
  - Perform an **independent letter-by-letter scan check** (by an agent or step other than the initial transcriber) comparing every primary quotation against its original scan/page, with any spelling or orthography normalization explicitly disclosed in `translations/`.
  - Put every sentence about review status in `README.md` and `manuscripts/*.md` on a line that contains `AI-Based Research Notice`, `Verification Status` or `author-claimed`, and keep status wording out of `meta.yaml` `summary`. The post-`PASS` parity check rejects edits to other lines.
  - Run `python3 scripts/check_quotes.py workspace/<slug>/drafts` (inspecting every `FUZZY` and `UNMATCHED` item against `raw/` or the original scan) and `python3 scripts/validate_project.py workspace/<slug>/drafts --mode draft --check-git` cleanly before requesting Stage 5.
  - **Isolated Internal Adversarial Review Loop (mandatory pre-flight, before Stage 5):** Run a **separate internal reviewer session** given **ONLY** `drafts/`, `raw/`, and live source URLs — **never** `BRIEF.md`, `HANDOFF.md`, `RESEARCH_LOG.md`, `FAILURES.md`, `REWORK.md`, `QUOTE_LEDGER.md`, any prior `VERIFICATION_REPORT*.md`, or drafting rationale. Run at least one **early cross-company read-only internal review (Round 1 or 2)** rather than relying solely on same-company loops. Keep that cross-company internal reviewer strictly read-only (reporting defects in `INTERNAL_REVIEW_r<N>.md` without editing `drafts/` or supplying replacement wording), while the drafting side applies all revisions; a read-only internal reviewer does not enter `ai_provenance.drafting_models` and does not consume Stage 5 eligibility on a 2-company study. The reviewer records findings in `workspace/<slug>/INTERNAL_REVIEW_r<N>.md` against this checklist:
    1. Re-read the source text **immediately before and after every ellipsis, cut, or omitted clause** (catch altered meaning, dropped operative clauses, silent splicing).
    2. Verify every quotation letter-by-letter against rendered scans/HTML/JSON, including Unicode script integrity for non-Latin scripts (zero mixed-script corruption).
    3. Actively search for omitted counter-evidence, competing interpretations, and prior work **in the languages of the parties involved**, explicitly asking *"Has this already been said, and does any cited document say otherwise?"* (checking adjacent newspaper dates/issues as well); confirm `metadata_only` / `abstract_only` sources are never cited for uninspected content.
    4. Recompute all arithmetic, counts, tables, and denominators; confirm zero internal/gitignored path leaks (`raw/`, `workspace/`, `QUOTE_LEDGER.md`, `FAILURES.md`, `VERIFICATION_REPORT.r1.md`) inside `drafts/`.
    5. Quote short sentences in full, or explicitly disclose every omitted clause, condition, or category; check against the full paragraph scan.
    6. Check every contrast claim against the **full** saved baseline article; never misstate what the mainstream source mentions or omits.
    7. On every cited page, check footnotes, table headers/columns, edition years, adjacent concessions, and **the covering letter or transmitting document that introduces any cited table**.
    8. Confirm `drafts/` contains no stale version or rework-history notes (e.g., `v0.1.0` remarks) that could leak prior-round context to an isolated verifier.
    9. Confirm `meta.yaml` `ai_provenance.drafting_models` lists **every** model that drafted or reworked the package, including each rework/revision model.
  - **Review scope:** Record where you checked quotation boundaries, material counter-evidence and shared sources. The [context option](README.md#inspect-a-quotation-in-context) can locate passages in saved text. Inspect the actual cited pages. A check limited to revised passages should identify its scope. Only a review covering the full checklist on the final inputs can close the loop.
  - **Loop until clean:** If ANY `CRITICAL`, `MAJOR`, or `MINOR` defect is found, fix all of them in a single cohesive pass (verifying every page/line before re-submitting to avoid multi-round single-item churn) and re-run the isolated review (`INTERNAL_REVIEW_r<N+1>.md`) until the reviewer reports **zero open defects** (`CLEAN PASS`). Only then may Stage 5 be requested.
  - **Invariant:** This loop is pre-flight QA only. It NEVER replaces cross-company Stage 5 verification, NEVER upgrades `verification_status` from `author-claimed`, and NEVER authorizes promotion to `projects/`.

### Stage 5 — Independent Adversarial Verification (Mandatory Gate)
- **Role:** `Independent Verifier`
- **Entry Precondition:** The Stage 4 internal review loop has ended in `CLEAN PASS` (latest `INTERNAL_REVIEW_r<N>.md` with zero open defects). It does not substitute for this stage.
- **Isolation Rule:** Must execute in a **separate session** that did NOT draft the manuscript and does NOT inherit the drafter's persuasive commentary. The verifier receives only the `drafts/` package, the `raw/` files, and live source URLs. When running verifiers in parallel, give **each verifier its own temporary folder/scratchpad** so working files are never overwritten. The verifier must run a model from a **different company** than every drafting model, because models from one company tend to share the same errors. Record all models in the verification report and `meta.yaml`; the verifier confirms cross-company independence against every model in `ai_provenance.drafting_models`. `raw/` was collected by the drafting side, so check it against the live source wherever one is reachable. Record the initial `raw/` SHA-256 hashes inspected at review start; list any files added mid-review separately and note which pages the verifier actually inspected.
- **Keep a Verifier Available:** Before giving any drafting, rework or collection task to a model, check that at least one company outside the resulting `ai_provenance.drafting_models` list can still verify the study. A study that lists every available company cannot pass this stage without a maintainer decision. (A strictly read-only Stage 4 internal review that never edits `drafts/` or supplies draft prose does not add that reviewer to `drafting_models`, though reserving an untouched 3rd company for Stage 5 is still preferred when available.)
- **Starting the Verifier:** A command-line client for another company's model installed on the maintainer's machine may be used. Prepare an isolated temporary folder using `python3 scripts/review_inputs.py workspace/<slug> --save ... --prepare ...` (holding only the rule files, the blank report template, `drafts/` and `raw/`), record the exact model, and enforce bounded timeouts (such as `curl --max-time`) on slow remote fetches. If the current tool cannot run a suitable model, log an entry in `human_action_requests.md` with a ready-to-paste verifier prompt, then stop. The prompt names only the paths to audit and contains no argument for the thesis.
- **Audit Mandate (Every Source Checked):**
  1. **100% Source & Locator Audit:** Confirm every single entry in `sources.yaml` exists, matches bibliographic metadata, and supports the text cited at the stated page/folio/article.
  2. **Verbatim Quotation Audit:** Verify original-language quotes character-for-character against `raw/` or live archival scans/texts. Any fabricated, altered, or stitched quote triggers an automatic **`FAIL`**.
  3. **Translation Integrity Audit:** Inspect key translations for ideological spin, anachronism, omitted qualifiers, or over-interpretation.
  4. **Adversarial Counter-Evidence Search:** Actively attempt to falsify the thesis by searching for mainstream rebuttals, later archival discoveries, or alternate scholarly interpretations.
  5. **Epistemic Calibration Audit:** Confirm `finding_type` (A/B/C) and `confidence_tier` are conservative and accurately scoped.
  6. **Copyright, Ethics & Tone Audit:** Confirm no copyrighted full texts or unlicensed media are staged, no living-person defamation risks exist, and tone remains scholarly and non-polemical.
- **Output:** `workspace/<slug>/VERIFICATION_REPORT.r<N>.<model-slug>.md` (round number and verifier model; never open or overwrite an earlier round's file). When the round closes, the coordinator copies the latest round's report to `VERIFICATION_REPORT.md`. The report ends in one explicit verdict:
  - Compare the latest copy byte for byte with the round just closed, including after a failed review. For example, run `cmp "$round_report" "$study/VERIFICATION_REPORT.md"` with the paths to the numbered report and the study directory. Record the verdict and next action in the handoff.
  - **`PASS`** → Eligible for `ai-independently-verified` status and Stage 6 promotion.
  - **`PASS WITH MINOR REVISIONS`** → Drafter applies bounded fixes; verifier re-checks the exact diff before granting `PASS`. Having a model from any company *other than* the verifier's apply those bounded fixes (recorded in `ai_provenance.drafting_models`) keeps the same verifier eligible without triggering the maintainer exception.
  - **Maintainer exception for minor revisions (2026-12-27):** the coordinating session may apply these bounded fixes itself, even when it shares a company with the verifier. The verifier still re-checks the exact diff. Record the editor in `meta.yaml` `ai_provenance.minor_revision_models` (not `drafting_models`), and say in the public AI notice and `CHANGELOG.md` that those fixes did not get a cross-company check. Anything beyond the verdict's bounded items, and every `FAIL`, stays outside this exception.
  - **`FAIL / REWORK`** → Blocked from `projects/`; return to Stage 2, 3, or 4 and log defects in `FAILURES.md`.
- **No Verdict Shopping:** `VERIFICATION_REPORT.md` holds the latest round. Rename earlier rounds to `VERIFICATION_REPORT.r<N>.md` and never delete them. Do not re-verify an unchanged draft. Distinguish **silent substantive distortion or fabrication** (altered meaning, figures, attribution, or invented wording) from **accidental single-character copying slips** (isolated typos that leave meaning, figures, and argument unchanged): **both still trigger `FAIL`** until corrected and re-verified, so no unfixed altered quote is ever promoted. After two `FAIL` verdicts, ask the maintainer through `human_action_requests.md` whether to narrow the scope, stop, or—*only* when the failures involved only accidental single-character copying slips and every core claim remains intact—authorize a **targeted 3rd verification** of the corrected passages and diff.

### Stage 6 — Promotion to `projects/` & Catalog Sync
- **Precondition:** `workspace/<slug>/VERIFICATION_REPORT.md` contains an unambiguous **`PASS`** verdict.
- **Procedure:**
  1. Update the status from `author-claimed` to `ai-independently-verified` in `meta.yaml`, `claims.yaml`, `README.md`, and every `manuscripts/*.md` (recording `last_verified` date and verifier audit summary). Change only status fields, dates, and audit notes; any other edit after `PASS` goes back to the verifier as a diff. Claims that could not be fully verified must already have been removed, or reframed as open questions labeled `PROVISIONAL-HYPOTHESIS`, before `PASS` was issued.
  2. Copy the sanitized release package from `workspace/<slug>/drafts/` to `projects/<slug>/`.
  3. Copy the final `VERIFICATION_REPORT.md` to `projects/<slug>/` byte for byte. The local `--compare-draft` check reads the original report beside `drafts/`. Preserve a report that repeats its bulleted header verdict (`- **Final Verdict:** PASS`) verbatim as an unbulleted closing line (`**Final Verdict:** PASS` with no `"- "` list marker). Conflicting verdicts block publication.
  4. Build human-readable academic papers (`manuscripts/<slug>-en.tex`, `manuscripts/<slug>-en.pdf`) with a complete self-contained bibliography via `python3 scripts/build_manuscripts.py projects/<slug>`. For studies involving non-English countries or source languages, prepare faithful localized editions (`manuscripts/<slug>-<iso-code>.tex`, `manuscripts/<slug>-<iso-code>.pdf`) preserving original-language quotations and disclosing that independent AI review audited the English edition, and update `meta.yaml` `languages.manuscripts` and `README.md` edition links accordingly. Keep `manuscripts/*.md` in English for AI consumption.
     - **Localized pre-build and review rules:** Before running `build_manuscripts.py --source-md ... --source-lang <iso>`, update the private localized Markdown's `Verification Status` and AI notice to verified wording (avoiding non-bullet bold metadata/notices, non-standard `References` headings, or fullwidth `（C01）` claim tags), have a **second model** compare each localized translation against `en.md` before release, and run builds sequentially (`--jobs 1`) with bounded timeouts when working on synced folders such as Google Drive.
     - **README editions format (`validate_project.py --compare-draft` requirement):** When adding paper links to `projects/<slug>/README.md` after `PASS`, use this exact heading, intro line, and bullet format:
       ```markdown
       ## Academic Paper Editions (PDF & LaTeX)

       Human-readable typeset papers with a complete self-contained References section (canonical English Markdown for AI consumption remains in [manuscripts/en.md](manuscripts/en.md)):

       - **English (`en`):** [manuscripts/<slug>-en.pdf](manuscripts/<slug>-en.pdf) · [manuscripts/<slug>-en.tex](manuscripts/<slug>-en.tex) *(canonical verified edition)*
       - **<LanguageName> (`<lang>`):** [manuscripts/<slug>-<lang>.pdf](manuscripts/<slug>-<lang>.pdf) · [manuscripts/<slug>-<lang>.tex](manuscripts/<slug>-<lang>.tex) *(AI translation of the verified English edition; primary-source quotes preserved verbatim)*
       ```
     - Compile each edition before promotion. The builder rejects a missing final XeLaTeX log or any missing glyph. Correct the font or typesetting and rebuild the affected edition. Inspect the resulting pages for clipping and misplaced text.
  5. Create `projects/<slug>/CHANGELOG.md` (`v1.0.0`) summarizing the independent adversarial audit outcome, date, known archival limits, and the number of earlier `FAIL` rounds with their reasons.
  6. Update root [PROJECTS.md](PROJECTS.md) (and [README.md](README.md) Featured Projects when appropriate).
     - Write a summary under the study heading in the existing format. Run `python3 scripts/build_catalog.py --write`, review the region and era, then confirm `python3 scripts/build_catalog.py --check` succeeds. If a study introduces a new country missing from `reader/geography.json`, follow [reader/GEOGRAPHY.md](reader/GEOGRAPHY.md) (installing `pyshp` and `shapely` if needed) to refresh the atlas coordinates first.
  7. Run pre-commit safety checks:
     - Run `python3 scripts/validate_project.py projects/<slug> --mode published --compare-draft workspace/<slug>/drafts --check-git` and confirm zero errors (verifies YAML syntax, citation resolution, report gate, cross-company provenance, post-`PASS` parity, `.tex`/`.pdf` paper builds, and git isolation).
     - Verify `git status` shows **zero** files from `workspace/` or `plans/`, and not `human_action_requests.md`.
  8. Commit and push without asking for approval when the verdict is `PASS`, every check above succeeds, and no `BLOCKING` human action request is open for the project. Otherwise, do not push. (Then report the promotion summary + any non-blocking follow-ups logged in `human_action_requests.md`).

### Stage 7 — Maintenance & Errata
- External historians, archivists, and readers may audit published studies via GitHub Issues/PRs (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- **Maintenance check:** Work happens in irregular bursts, so there is no fixed schedule. At the start of a session, read the last check date in `workspace/MAINTENANCE.md`. If at least one project is published and the last check was more than 30 days ago (or never happened), check open GitHub Issues and all source links (use `curl` if Python `urllib` hits local TLS certificate errors; for `web.archive.org`, use HTTPS and space requests about 12 s apart before declaring a snapshot dead; use repository-relative paths in commands that touch the network), then record the date and results there.
- Credible disputes found during a check shift the affected claim or project to `contested` until re-audited; confirmed refutations transition status to `retracted` with transparent errata preserved in `CHANGELOG.md`.

---

## 4. Session Continuity & Handoff Standards

Every active project under `workspace/<slug>/` must maintain:
- **`HANDOFF.md`**: Updated at the end of every working session with current stage, completed milestones, active hypotheses, exact prioritized next 3 actions, and any open `HAR` IDs.
- **`FAILURES.md`**: Append-only ledger of failed searches, inaccessible archives, OCR breakdowns, and refuted hypotheses—never delete entries so future agents do not repeat wasted work.
