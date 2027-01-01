# Historiographical Methodology, Epistemic Standards & Topic Rubric

This document defines the scholarly standards, evidence rules, translation protocols, ethical guardrails, and topic selection rubric governing **Hidden History**.

---

## 1. Epistemic Framework: Two Independent Axes

Every published project (`meta.yaml`) and individual claim (`claims.yaml`) is classified along **two separate dimensions** so readers never confuse *how thoroughly an output was checked* with *how complete the surviving historical record is*.

### Axis 1 — Verification Status (Who Audited It?)

| Status | Definition | Eligibility for `projects/` |
| :--- | :--- | :--- |
| **`author-claimed`** | Asserted with citations by the drafting AI (or contributor) prior to independent audit. | **No** (stays in `workspace/` drafts) |
| **`ai-independently-verified`** | Every cited source, quotation, locator, translation, and core inference has passed an isolated adversarial review by an independent AI verifier (`VERIFICATION_REPORT.md` verdict: `PASS`). *Not manually verified by the repository author.* | **Yes (minimum bar)** |
| **`contested`** | A substantive factual, methodological, or translation challenge has been submitted and is currently under re-audit. | **Yes (flagged with warning banner)** |
| **`retracted`** | Disproven or withdrawn after verification failure; preserved transparently with errata rather than silently deleted. | **Yes (archived with retraction notice)** |

### Axis 2 — Evidence Confidence Tier (How Strong Is the Documentary Base?)

| Tier | Definition |
| :--- | :--- |
| **`DIRECT-PRIMARY`** | Directly substantiated by inspected, archived contemporaneous primary sources with verbatim original-language text and traceable provenance. |
| **`CORROBORATED-SYNTHESIS`** | Substantiated by multiple converging peer-reviewed/regional scholarly works and indirect or partially digitized primary sources, where key original folios remain offline — **or** built on directly inspected official/dominant-power printed records where `DIRECT-PRIMARY` is barred under §3.3 because no source produced by the affected side was found despite documented multilingual searches. |
| **`PROVISIONAL-HYPOTHESIS`** | Compelling documentary evidence of a gap or contradiction, but decisive proof remains behind physical, paywalled, or undigitized archive barriers. |

### From Claims to the Whole Project

Each claim in `claims.yaml` is marked `core: true` or `core: false`. A core claim is one the project's main conclusion depends on.

- The project's verification status and confidence tier equal those of its **weakest core claim**.
- A dispute over a non-core claim marks only that claim as `contested`.
- If a core claim is retracted, either retract the project or publish a corrected version that no longer relies on it.

---

## 2. Finding Types (Honest Positioning)

To avoid overclaiming "brand-new discoveries" when regional scholars have already documented an event in non-English literature, every project explicitly declares one primary **Finding Type**:

- **Type A — Archival / Primary-Source Recovery:** Digitized primary documents (colonial records, court files, vernacular newspapers, petitions, ship logs, censuses) that directly challenge, expand, or complicate standard historical narratives.
- **Type B — Linguistic & Historiographical Bridge:** Findings established in local or non-English scholarship and indigenous chronicles that remain absent, distorted, or outdated in mainstream English-language reference accounts.
- **Type C — Cross-Archival Forensic Comparison:** Side-by-side analysis of parallel or opposing records (e.g., bilingual treaty versions, colonizer administrative dispatches vs. local petitions/press) exposing systematic omissions, numerical discrepancies, or translation shifts.

### 2.1 Which Narrative Is Being Corrected?

The dominant narrative is not always in English or from the West: any state or majority can write history as the winner. Every project declares one `narrative_target` in `meta.yaml`:

| `narrative_target` | Meaning | Extra Requirement |
| :--- | :--- | :--- |
| **`popular_reference`** | Encyclopedias, general histories, and media accounts, in any language | Cite at least one checked account (`M##`). |
| **`official_or_textbook`** | State narratives, school textbooks, and official commemorations, in any country | Cite the official text or textbook itself, in its original language. |
| **`academic_consensus`** | The prevailing conclusion of specialist scholarship | Read the leading works in full, present their strongest argument, and support every core claim with at least two independent primary sources. |

Never present a correction of popular accounts as a correction of what historians believe.

---

## 3. Source Hierarchy & Provenance Rules

### 3.1 Source Tiers
1. **Tier 1 — Contemporaneous Primary Sources:** Treaties, court transcripts, diplomatic dispatches, administrative ledgers, contemporaneous local newspapers, letters, diaries, inscriptions, censuses, petitions, oral histories recorded close to events.
2. **Tier 2 — Near-Contemporary Chronicles & Memoirs:** Accounts compiled within a generation or drawing on earlier lost texts (analyzed with explicit bias/perspective notes).
3. **Tier 3 — Peer-Reviewed & Regional Historiography:** Academic monographs, journal articles, and dissertations across English and non-English languages, used to map scholarly consensus and avoid knocking down strawmen.
4. **Tier 4 — Dominant Narrative Baseline:** Encyclopedias, textbooks, official histories, and widely circulated summaries in any language—cited **exclusively** to document what the "accepted mainstream narrative" currently claims (`M01`, `M02`, ...), never as proof of historical fact.

### 3.2 Mandatory Provenance Standards
- **Zero-Hallucination Rule:** No URL, archival call number, folio/page reference, publication date, or quote may appear unless directly inspected during research.
- **Inspect the Original, Not a Modern Translation:** Never cite a primary source through a modern translation without inspecting the original-language page. Modern translations and editions may introduce editorial photographs, captions, annotations, or wording that do not exist in the original work.
- **Inspection Level:** Record how much of each source was read: `full_text` (the complete document), `excerpt` (the cited passage and its surrounding context), `abstract_only`, or `metadata_only` (bibliographic/catalog metadata only—no abstract or full text inspected). A source read only as an abstract may be cited only for its existence and what the abstract itself states; a `metadata_only` source may be cited only for its bibliographic existence and catalog record, never for claims about its contents.
- **Archival Persistence:** Every online citation must record its canonical URL **plus** either a persistent identifier (DOI, ARK, IIIF manifest, HathiTrust handle) or a web archive snapshot (Wayback Machine / Perma.cc).
- **Source IDs:** Use stable project-local IDs:
  - `P01`, `P02`, ... for Primary sources (Tier 1–2)
  - `S01`, `S02`, ... for Secondary scholarly sources (Tier 3)
  - `M01`, `M02`, ... for dominant narrative baselines (Tier 4); when the target is academic consensus, document the baseline with `S##` sources
- **Claim Traceability:** Every major assertion in `manuscripts/en.md` must map to a `C01`, `C02`, ... entry in `claims.yaml` linking supporting sources, counter-sources, confidence tier, and verification status.
- **Reference history.** For a claim comparing a historical record with a popular account, describe changes in the account in `mainstream_contrast`. The optional `baseline_sources` list links that comparison to individual versions. Give each version its own fully read `M##` entry, a `source_id` and a precise `locator`. Keep the historical evidence in `supporting_sources`. A reference history cannot satisfy that requirement.

### 3.3 Source Criticism
A primary source proves what a document says, not automatically what happened. Colonizers, courts, rebels, missionaries, and nationalists all had reasons to misreport.

- **For every primary source, record** who produced it, when, for whom, for what purpose, and what the author could actually have known (in the `notes` field of `sources.yaml`).
- **Word claims at the level the evidence supports:** "`P01` reports 300 deaths" and "300 people died" are different claims. The second needs independent corroboration.
- **Check independence:** Several documents copying one report count as one witness.
- **Apply the same skepticism to every side,** including sources that support our thesis or come from marginalized communities.
- **Include the affected side:** Digitized collections over-represent states and empires. Use at least one source produced by the people whose history is at stake. If none can be found, the manuscript's limits section must list where we searched and explain what the gap means. A study that rests only on the dominant power's records cannot be `DIRECT-PRIMARY`: assign **`CORROBORATED-SYNTHESIS`** when the inspected primary print is contextualized by converging sources and explicit archival limits (or **`PROVISIONAL-HYPOTHESIS`** if decisive primary records also remain uninspected).
- **Never cut a quotation so it drops operative qualifiers or alters meaning:** Re-read the words immediately before and after every ellipsis or omitted clause.
- **Search prior work and counter-evidence in the languages of the parties involved,** not only English.
- **Do not argue from silence:** Absence from the archive is not evidence that something did not happen.

---

## 4. Tone, Steelmanning & Multilingual Translation Protocol

### 4.1 Scholarly Neutrality
- Maintain a **calm, forensic, evidence-led tone**. Avoid polemical language ("Western historians lied," "mainstream cover-up"). Instead, state precisely what `M01` claims, trace its source lineage, and present what `P01`–`P05` document.
- Use precise historical and geographic terms (e.g., *Global South*, *formerly colonized societies*, *underrepresented regional histories*) rather than anachronistic Cold War labels like "Third World" unless quoting or analyzing Cold War usage directly.
- **Mandatory Steelman & Limits Section:** Every manuscript must include a dedicated section presenting the strongest charitable case for the mainstream interpretation, alternate readings of our primary evidence, OCR/archival gaps, and unresolved questions.

### 4.2 Multilingual & Philological Rules
- **Canonical Language (AI & Verification):** Global docs, YAML schemas, and canonical Markdown manuscripts (`manuscripts/en.md`) are written in **English**.
- **Human-Readable Academic Papers (`.tex` & `.pdf`):** Every published study provides typeset academic papers (`manuscripts/<slug>-en.tex`, `manuscripts/<slug>-en.pdf`) with a concise Declaration of Use of AI and a complete, self-contained **References / Bibliography** section directly inside the paper (following standard historical journal conventions rather than pointing readers to external metadata files).
- **Regional & Source-Language Editions:** For studies involving non-English countries or non-English primary sources, published projects include localized human-readable papers (`manuscripts/<slug>-<iso-code>.tex` and `manuscripts/<slug>-<iso-code>.pdf`) in the relevant country and source-region languages. Localized editions preserve verbatim original-language quotations and explicitly note that they are AI translations of the independently reviewed English edition. (Korean translations are not generated by default unless a project specifically involves Korean-language historical sources/communities.)
- **Original-Text Anchoring:** Every translated primary quote must preserve the **verbatim original-language text** (and original script + romanization/transliteration when non-Latin).
- **Concise Clause-Focused Excerpts:** Standardize `translations/` files on concise, clause-focused verbatim excerpts (around **25 words or fewer** per block where practical) anchored by exact locators—preserving fair excerpting and avoiding automated recitation-filter triggers on long contiguous transcriptions.
- **Orthography & Normalization Disclosure:** Explicitly state at the top of each `translations/` file any spelling, typography, or orthography normalization applied (e.g., long-s `ſ` → `s`, ligature expansion, joining hyphenated line breaks); otherwise preserve exact printed or manuscript spelling.
- **Script Purity:** Verify non-Latin quotations character-by-character for Unicode script integrity (no mixed-script lookalike corruption, e.g., Latin/Cyrillic/Greek homoglyphs).
- **OCR Transparency:** Mark illegible or damaged spans explicitly (`[illegible]`, `[uncertain: ...]`); never silently reconstruct missing characters without bracketed philological annotation.
- **Loaded Terminology Notes:** Explicitly annotate period terms whose translation carries legal or ideological weight (e.g., *treaty*, *cession*, *protectorate*, *sovereignty*, *tribute*, *mutiny*, *rebellion*, *bandit*).

---

## 5. Copyright, Licensing & Ethical Guardrails

- **Public Domain vs. Copyrighted Material:** Public-domain status depends on jurisdiction: in the United States, published works generally enter the public domain 95 years after publication; many other countries use the author's life plus 70 years; unpublished manuscripts and government records follow separate rules. Record the basis in `license_status`. Public-domain primary sources may be transcribed and translated in `projects/<slug>/translations/`. Copyrighted modern academic papers, books, and restricted scans must **NEVER** be committed in full to GitHub—keep working copies strictly in gitignored `workspace/<slug>/raw/`, and include only bibliographic entries, original synthesis, and short fair-use quotations in `projects/`.
- **Visual Assets & Data Attribution:** Every image, scan, or map committed under `projects/<slug>/evidence/` must have verified public-domain or open-license status (such as CC0 or CC BY) documented in `evidence/ATTRIBUTION.md`. Otherwise link externally to the archive viewer.
- **Repository Reuse Terms:** A public-domain text does not guarantee a freely reusable scan. Some repositories restrict commercial reuse of their digital images (BnF, for example, requires permission and a fee for many commercial uses), so we cannot pass those images on under CC0. Check the repository's terms before committing an image; when they are restrictive, transcribe the text and link to the scan.
- **Ethical Boundaries:** Do not publish unverified allegations defaming living individuals. Respect indigenous cultural sovereignty (do not republish sacred, funerary, or community-restricted materials even where colonial-era copyright laws technically permit it).

---

## 6. Topic Selection & Feasibility Rubric

All candidate topics must be evaluated using this rubric before entering Stage 1. This section is the single authoritative version; the local `workspace/_backlog/RUBRIC.md` holds only the scorecard template.

### 6.1 Hard Exclusion Gates (Pass/Fail — Checked Before Scoring)
A candidate is **immediately disqualified or deferred** if it fails any gate:

1. **Gate 1 — Online Primary Source Pathway:** Are there identifiable, digitized primary sources (or credible multilingual online archival pathways) accessible without physical archive travel? *(If completely offline/classified → Defer; do not proceed unless unlocked via `human_action_requests.md`.)*
2. **Gate 2 — Genuine Narrative Gap:** Is there a demonstrable omission, simplification, or distortion in a dominant account (see §2.1) compared to primary or regional records? *(If the dominant accounts already cover it accurately → Reject.)*
3. **Gate 3 — Legal & Ethical Safety:** Is the topic free of active defamation risk to living individuals and free of indigenous restricted/sacred cultural material violations? *(If unsafe → Reject.)*
4. **Gate 4 — Bounded, Auditable Scope:** Is the topic framed around a specific event, treaty, institution, figure, or document corpus narrow enough for an independent AI verifier to audit **100% of cited sources**? *(If overly broad → Narrow scope before scoring.)*

### 6.2 Core 25-Point Scoring Matrix (5 Criteria × 1–5 Points)

> **Mandatory Evidence Rule for Criterion 3:** A Scout agent must **never** guess `C3` from memory. At least 1–2 real, live open-archive URLs must be directly checked and attached to the scorecard before scoring `C3`.
>
> **C2 is provisional at Stage 0:** Attach at least one checked link to the dominant account being questioned. **Read the entire baseline article** (never rely on keyword counts, which miss synonyms, paraphrases, and footnotes) and **search thesis/dissertation repositories** before scoring `C2`. Re-score `C2` at the end of Stage 1 and stop the project if its total no longer meets the threshold.

| Criterion | 1 (Poor) | 2 (Weak) | 3 (Moderate) | 4 (Strong) | 5 (Exceptional) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C1. Historical & Social Significance** | Minor trivia with negligible broader relevance | Narrow curiosity within a small sub-field | Meaningful to understanding a regional historical episode | Substantially reshapes understanding of major regional institutions, rights, or communities | Recasts a widely cited international, colonial, or intellectual history narrative |
| **C2. Mainstream Narrative Gap / Distortion** | Virtually identical to the dominant accounts | Minor missing nuance or secondary detail | Significant omission or one-sided framing in standard accounts | Core facts, causes, agency, or figures diverge sharply from primary evidence | Direct inversion or near-total erasure of pivotal events, treaties, or actors in victor-centric accounts |
| **C3. Online Primary Source Accessibility** *(Critical Gate)* | Secondary mentions only; no digitized primary sources found | Only isolated snippets or brief quoted fragments online | Partial digitized primary records plus strong corroborating regional scholarship | Most decisive primary sources freely readable in open digital archives | Multi-perspective primary scans/texts freely available online with persistent identifiers |
| **C4. AI Multilingual & Cross-Archival Leverage** | Single English source already tells the story | Two languages, but thorough English translations already circulate widely | Requires cross-referencing two languages or a moderate digital archive | Requires mining untranslated local/colonial sources or noisy OCR newspaper/archival corpora | Depends fundamentally on cross-reading 3+ languages/archives or clause-level bilingual forensics |
| **C5. Verifiability & Scope Boundedness** *(Critical Gate)* | Fragmentary evidence requiring heavy speculative leaps | Key causal links rest on uncheckable inferences | Auditable with caveats if tightly scoped | Clearly bounded corpus where an independent verifier can audit nearly every claim directly | Finite documentary corpus allowing decisive, source-by-source adversarial verification |

### 6.3 Portfolio Balance Tie-Breakers (For Prioritizing Passing Candidates)
Applied only *after* a candidate meets the scoring thresholds below:
- **+1** Continent or sub-region not yet represented in `PROJECTS.md`
- **+1** Underrepresented time period or Finding Type (`Type A` / `Type B` / `Type C`)
- **+1** High potential for reusable structured evidence (parallel translations, comparative tables, datasets, timelines)

### 6.4 Decision Thresholds
- **Top Priority:** Total **21–25** AND **C3 ≥ 4** AND **C5 ≥ 4**
- **Approved for Standard Queue:** Total **18–20** AND **C3 ≥ 3** AND **C5 ≥ 3**
- **Park / Rescope in Backlog:** Total **14–17** (or below minimum `C3`/`C5` gates)
- **Reject:** Total **≤ 13** *(retain rejection rationale in `workspace/_backlog/CANDIDATES.md` to prevent duplicate proposals)*
