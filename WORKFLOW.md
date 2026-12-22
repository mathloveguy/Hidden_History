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
  2. Survey **Academic Prior Art** in English *and* relevant regional/colonial languages (scholarly indexes, library catalogs, regional repositories) to establish what specialist historians already know.
  3. Honestly classify the study as **Type A**, **Type B**, or **Type C**.
  4. Define precise chronological, geographic, and documentary scope boundaries.
  5. Re-score `C2` using the prior scholarship found.
- **Exit Gate:** A verifiable gap or distortion exists, the research question is falsifiable, scope is bounded, and the re-scored total still meets the Stage 0 threshold. If mainstream scholarship and popular accounts already reflect the record accurately, **terminate early** and record findings in `workspace/<slug>/FAILURES.md`.

### Stage 2 — Multilingual Primary Source Mining & Preservation
- **Role:** `Archivist`
- **Workspace outputs:** `workspace/<slug>/RESEARCH_LOG.md`, `workspace/<slug>/raw/`, draft `sources.yaml`
- **Priority Open Digital Archives (non-exhaustive):**
  - *Global:* Internet Archive, HathiTrust, World Digital Library (static collection on loc.gov since 2021), Wikisource, Europeana, British Library Endangered Archives Programme (EAP), Wikimedia Commons archival collections.
  - *Imperial/Colonial Digitized Holdings:* Gallica (BnF), Delpher (KB Netherlands), Trove (NLA), Hemeroteca Digital / Biblioteca Digital Hispánica, Digital Library of the Caribbean (dLOC), Chronicling America, UK National Archives, Historic Hansard. *(UK Parliamentary Papers on ProQuest require institutional access.)*
  - *Regional & Non-Western Repositories:* South Asia Open Archives (SAOA), Qatar Digital Library (QDL), Digital South Asia Library, JACAR, National Institute of Korean History / Sillok DB, Biblioteca Brasiliana Guita e José Mindlin, Harvard Islamic Heritage Project.
- **Procedure:**
  1. Construct multilingual query matrices combining modern spellings, historical/colonial orthography, endonyms, exonyms, and period terminology.
  2. Log **every** query and archive searched—including zero-result queries—in `RESEARCH_LOG.md`.
  3. Download/save working copies locally to `workspace/<slug>/raw/` (gitignored).
  4. Record canonical URLs, persistent identifiers (ARK, DOI, IIIF, handle), archival call numbers/folios, and Wayback Machine / Perma.cc snapshot URLs.
  5. If a decisive primary source is blocked behind a paywall, login/CAPTCHA, or physical archive, **never guess its contents**—log an actionable entry in `human_action_requests.md`.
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
  - `manuscripts/en.md` (canonical English manuscript with required sections, inline citations `[P01]`, and a mandatory **Steelman, Counter-Arguments & Limits** section)
  - `manuscripts/<local-lang>.md` *(optional — only when relevant to source/region communities; Korean editions are not added by default)*
  - `sources.md` and `sources.yaml` (complete human- and machine-readable bibliography with provenance and license tags)
  - `claims.yaml` (every substantive claim mapped to supporting sources, counter-sources, confidence tier, and `verification_status: "author-claimed"`)
  - `translations/` and `evidence/` (with `evidence/ATTRIBUTION.md` documenting licenses for every asset)
- **Exit Gate:** 100% of factual claims cite verified IDs in `sources.yaml`; tone is calm and forensic; copyright audit confirms zero copyrighted full texts or restricted media in `drafts/`.

### Stage 5 — Independent Adversarial Verification (Mandatory Gate)
- **Role:** `Independent Verifier`
- **Isolation Rule:** Must execute in a **separate session** that did NOT draft the manuscript and does NOT inherit the drafter's persuasive commentary. The verifier receives only the `drafts/` package, the `raw/` files, and live source URLs. The verifier must run a model from a **different company** than every drafting model, because models from one company tend to share the same errors. Record all models in `VERIFICATION_REPORT.md` and `meta.yaml`. `raw/` was collected by the drafting side, so check it against the live source wherever one is reachable.
- **Starting the Verifier:** The verifier model must have passed the qualification test in Section 4. If the current tool cannot run a suitable model, log an entry in `human_action_requests.md` with a ready-to-paste verifier prompt, then stop. The prompt names the paths to audit and contains no argument for the thesis.
- **Audit Mandate (Every Source Checked):**
  1. **100% Source & Locator Audit:** Confirm every single entry in `sources.yaml` exists, matches bibliographic metadata, and supports the text cited at the stated page/folio/article.
  2. **Verbatim Quotation Audit:** Verify original-language quotes character-for-character against `raw/` or live archival scans/texts. Any fabricated, altered, or stitched quote triggers an automatic **`FAIL`**.
  3. **Translation Integrity Audit:** Inspect key translations for ideological spin, anachronism, omitted qualifiers, or over-interpretation.
  4. **Adversarial Counter-Evidence Search:** Actively attempt to falsify the thesis by searching for mainstream rebuttals, later archival discoveries, or alternate scholarly interpretations.
  5. **Epistemic Calibration Audit:** Confirm `finding_type` (A/B/C) and `confidence_tier` are conservative and accurately scoped.
  6. **Copyright, Ethics & Tone Audit:** Confirm no copyrighted full texts or unlicensed media are staged, no living-person defamation risks exist, and tone remains scholarly and non-polemical.
- **Output:** `workspace/<slug>/VERIFICATION_REPORT.md` ending in one explicit verdict:
  - **`PASS`** → Eligible for `ai-independently-verified` status and Stage 6 promotion.
  - **`PASS WITH MINOR REVISIONS`** → Drafter applies bounded fixes; verifier re-checks the exact diff before granting `PASS`.
  - **`FAIL / REWORK`** → Blocked from `projects/`; return to Stage 2, 3, or 4 and log defects in `FAILURES.md`.
- **No Verdict Shopping:** `VERIFICATION_REPORT.md` holds the latest round. Rename earlier rounds to `VERIFICATION_REPORT.r<N>.md` and never delete them. Do not re-verify an unchanged draft. After two `FAIL` verdicts, ask the maintainer through `human_action_requests.md` whether to narrow the scope or stop.

### Stage 6 — Promotion to `projects/` & Catalog Sync
- **Precondition:** `workspace/<slug>/VERIFICATION_REPORT.md` contains an unambiguous **`PASS`** verdict.
- **Procedure:**
  1. Update the status from `author-claimed` to `ai-independently-verified` in `meta.yaml`, `claims.yaml`, `README.md`, and every `manuscripts/*.md` (recording `last_verified` date and verifier audit summary). Change only status fields, dates, and audit notes; any other edit after `PASS` goes back to the verifier as a diff. Claims that could not be fully verified must already have been removed, or reframed as open questions labeled `PROVISIONAL-HYPOTHESIS`, before `PASS` was issued.
  2. Copy the sanitized release package from `workspace/<slug>/drafts/` to `projects/<slug>/`.
  3. Copy the final `VERIFICATION_REPORT.md` to `projects/<slug>/` without changing its findings.
  4. Create `projects/<slug>/CHANGELOG.md` (`v1.0.0`) summarizing the independent adversarial audit outcome, date, known archival limits, and the number of earlier `FAIL` rounds with their reasons.
  5. Update root [PROJECTS.md](PROJECTS.md) (and [README.md](README.md) Featured Projects when appropriate).
  6. Run pre-commit safety checks:
     - Verify `git status` shows **zero** files from `workspace/` or `plans/`, and not `human_action_requests.md`.
     - Confirm valid YAML syntax in `meta.yaml`, `sources.yaml`, and `claims.yaml`.
     - Confirm every citation tag in `manuscripts/*.md` exists in `sources.yaml`.
  7. Commit and push without asking for approval when the verdict is `PASS`, every check above succeeds, and no `BLOCKING` human action request is open for the project. Otherwise, do not push. (Then report the promotion summary + any non-blocking follow-ups logged in `human_action_requests.md`).

### Stage 7 — Maintenance & Errata
- External historians, archivists, and readers may audit published studies via GitHub Issues/PRs (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- **Maintenance check:** Work happens in irregular bursts, so there is no fixed schedule. At the start of a session, read the last check date in `workspace/MAINTENANCE.md`. If at least one project is published and the last check was more than 30 days ago (or never happened), check open GitHub Issues and all source links, then record the date and results there.
- Credible disputes found during a check shift the affected claim or project to `contested` until re-audited; confirmed refutations transition status to `retracted` with transparent errata preserved in `CHANGELOG.md`.

---

## 4. Verifier Qualification Test

The whole process depends on the verifier catching errors, so we measure that before trusting it.

1. **When:** Before a model verifies its first project, and again whenever the verifier model or version changes.
2. **Test draft:** A separate agent prepares a short draft package in the normal format, with correct content plus **10 planted errors**: 2 nonexistent sources, 2 altered quotations, 2 wrong page or folio locators, 2 distorted translations, and 2 claims stronger than their sources. It keeps the answer key in a separate file.
3. **Run:** The verifier audits the draft under the normal Stage 5 rules. It is not told how many errors exist or where they are, and it must not see the answer key.
4. **Pass mark:** All 4 nonexistent sources and altered quotations found, and at least 8 of the 10 errors overall.
5. **Record:** Save the draft, answer key, and result in `workspace/_verifier_tests/`. Test drafts never leave `workspace/`. If a model fails, revise the instructions or use another model, then test again with new errors.

---

## 5. Session Continuity & Handoff Standards

Every active project under `workspace/<slug>/` must maintain:
- **`HANDOFF.md`**: Updated at the end of every working session with current stage, completed milestones, active hypotheses, exact prioritized next 3 actions, and any open `HAR` IDs.
- **`FAILURES.md`**: Append-only ledger of failed searches, inaccessible archives, OCR breakdowns, and refuted hypotheses—never delete entries so future agents do not repeat wasted work.
