# Independent Adversarial Verification Report — `1885-berlin-act-articles-34-35`

> **Verifier Isolation Confirmation:** Same verifier as round 1, no drafting role. Evidence came only from `drafts/`, `raw/`, `REVISION.diff` and live external sources. No input file and no round 1 report was edited. Nothing was submitted to any service.

- **Round:** 2
- **Audit Date:** 2026-12-27
- **Draft Version Audited:** `0.2.0`, files dated 2026-12-27 15:06–15:07 (unchanged files earlier)
- **Review Inputs:** 54 files, `shasum -c` 54 OK. Manifest SHA-256 `c6427415012058da10da1771344895e492a05f2f032aa1b1ba8be37a49f9ea7d`. Reverse-applying `REVISION.diff` to a temporary copy and recomputing the manifest reproduces the round 1 manifest hash (`a7582d0b…ffd8`), so `raw/` is unchanged and the diff is the complete change.
- **Drafting Model(s):** `OpenAI GPT-6 (Codex)`
- **Verifier Model:** `Claude Sonnet 5.6 (claude-sonnet-5-6)`, Anthropic

**Scope key:** "Rechecked" means checked again in this round. "Carried" means the content is unchanged and the round 1 result stands. No new page renders were made; the round 1 views of FRUS pp. 170–171 were used with fresh live text.

---

## 1. Executive Audit Summary

All eleven round 1 findings are resolved. The new statements about the Wikipedia revision history, the two French notices and the four office holders match their sources. No quotation was added or altered. Three small defects remain, all introduced or left by the revision; exact replacements are given in §7.

Defect count: **0 critical, 0 major, 3 minor**.

### Round 1 findings

| Finding | Result | Evidence |
| :--- | :--- | :--- |
| M1 reference history | Resolved | Revisions 1351681605 (29 April, no "Article 34"; Herbst, note 41) and 1352953299 (7 May, adds the sentence; notes 47 Minawi pp. 46–7 and 48 Herbst). Stated in `en.md` §2, README and `C01`; `M02`, `M03`, `baseline_sources` added. |
| m1 baseline Article 35 sentence | Resolved | `en.md` §2, README row `C02`, `C02` contrast. |
| m2 "misrepresented" | Resolved | Now "misinterpreted" in `en.md` and `claims.yaml`, as on p. 231. |
| m3 chain of transmission | Resolved | Attributed to Blyden as reported by Lincoln, in §4.3, §6, `C03`, `P02`. |
| m4 significance claim | Resolved | Sentence replaced. |
| m5 offices | Resolved | Checked against the 1892 roster (`S04`). |
| m6 French notices | Resolved | `P05`, `P06` added; "dates only" sentence removed. |
| m7 "essential conditions" | Resolved | §4.1. |
| m8 finding type | Resolved | `Type A` in `meta.yaml`, README, `en.md`. |
| m9 persistence | Resolved | Snapshots for `P02`–`P06` and `S04` opened; each returns 200 and contains the expected passage. |
| m10 unread works | Resolved | §6 names the protocols, Louis, Minawi and Herbst as not read. |

---

## 2. Source-by-Source Verification Matrix

| Source ID | Exists & Accessible? | Metadata Accurate? | Locator Supports Cited Text? | License Safe for `projects/`? | Scope and Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `P01` | YES | YES | YES | YES | Carried. |
| `P02` | YES | YES | YES | YES | Rechecked: new notes, snapshot 20250920135240. |
| `P03` | YES | YES | YES | YES | Rechecked: new notes, snapshot 20250922164234. |
| `P04` | YES | YES | YES | YES | Rechecked: notes, locator, snapshot 20260310091358. |
| `P05` | YES | YES | YES | YES | New. Live d124, p. 170, snapshot 20250926015133. Date, Article 34 and "between the Lahon and the river Cavally" confirmed. |
| `P06` | YES | YES | YES | YES | New. Live d125, p. 171, snapshot 20250921112633. Date, Article 34, further treaties with chiefs confirmed. |
| `S01` | YES | YES | YES | YES (paraphrase only) | Carried, including the unesdoc 403 limit. |
| `S02` | YES | YES | YES | YES | Carried. |
| `S03` | YES | YES | YES | YES (paraphrase only) | Carried. |
| `S04` | YES | YES | YES | YES | New. Live roster and snapshot 20260712115431; updated 14 March 2024. Blaine and Foster, Secretaries of State; Coolidge, France 1892–1893; Lincoln, United Kingdom 1889–1893. |
| `M01` | YES | YES | YES | YES | Rechecked for the new locator and preceding sentence. |
| `M02` | YES | YES | YES | YES | New. Live oldid 1351681605. |
| `M03` | YES | YES | YES | YES | New. Live oldid 1352953299. |

The new sources have no copies in `raw/`; they were checked live. Every citation in `en.md`, README and the translation file resolves to a registered source. The three YAML files parse.

---

## 3. Quotation Audit

| Quote Location | Source | Scope | Match? |
| :--- | :--- | :--- | :---: |
| `en.md` §2, Article 34 sentence | `M01` (introduced in `M03`) | Carried; text unchanged, position rechecked | YES |
| `en.md` §2, "throughout the respective territory" | `M01` | Carried | YES |
| Five French and German excerpts in `translations/P01.md` | `P01` pp. 243–244 | Carried; file unchanged | YES |

The revision adds no quotation. Its new paraphrases of pp. 170–171 and p. 231 are accurate.

---

## 4. Claim-by-Claim Audit (all rechecked)

| Claim ID | Supported? | Translation Accurate? | Counter-Evidence Checked? | Recommended Status | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `C01` | YES | YES | YES | `author-claimed` until §7 is confirmed | History matches both revisions; `M03` note numbers correct. |
| `C02` | YES | YES | YES | as above | Contrast now complete. |
| `C03` | YES | YES | YES | as above | `P05`, `P06` locators correct. |

---

## 5. Adversarial Counter-Evidence Search

Carried from round 1; no new web searches. The open limit stands and is now disclosed in §6 of the manuscript: the protocols and the cited pages of Louis, Minawi and Herbst were not read, by the draft or by me. The textual claim about Articles 34 and 35 does not depend on them.

---

## 6. Calibration, Copyright, Ethics & Tone Audit

- **Finding Type Accurate?** YES — `Type A` (rechecked).
- **Confidence Tier Conservative & Accurate?** YES.
- **Affected Side's Own Sources Used, or Absence Explained?** YES.
- **`abstract_only` / `metadata_only` Sources Cited Only as Allowed?** YES.
- **Project Status and Tier Equal the Weakest Core Claim?** YES.
- **Source Criticism Applied; Claims Not Stronger Than Sources?** YES — `P05` and `P06` are marked as translations of French claims that show neither consent nor title.
- **Zero Copyrighted Full Texts / Unlicensed Media in `drafts/`?** YES (carried).
- **Living-Person Defamation / Cultural Sensitivity Clear?** YES.
- **Tone Calm, Forensic & Non-Polemical?** YES.
- **AI-Research & Non-Author-Verified Disclaimer Present?** YES.
- **Cross-file consistency:** version, finding type, revision dates, offices and locators agree.

---

## 7. Required Revisions

**1. `meta.yaml`: round history inside `drafts/`** (`WORKFLOW.md` Stage 4, checklist item 8).

Old:
```
verification_summary: "Round 1 returned FAIL / REWORK on 0.1.2. Independent review of 0.2.0 is pending."
```
New:
```
verification_summary: "Pending independent AI adversarial review."
```

**2. `sources.md`: four doubled periods introduced by the revision.**

| Old | New |
| :--- | :--- |
| `1145923382 respectively.. Public-domain` | `1145923382 respectively. Public-domain` |
| `first part via PEACHF.. Chapter 2` | `first part via PEACHF. Chapter 2` |
| `via Internet Archive.. Appendix I` | `via Internet Archive. Appendix I` |
| `August 2022, UCL Discovery.. Chapter Six` | `August 2022, UCL Discovery. Chapter Six` |

**3. `manuscripts/en.md` §3: "The instructions" has no antecedent after the rewrite.**

Old:
```
The instructions went to Thomas Jefferson Coolidge, appointed US minister to France, and Robert Todd Lincoln, US minister to the United Kingdom [S04].
```
New:
```
Two of the US documents are instructions, sent to Thomas Jefferson Coolidge, appointed US minister to France, and Robert Todd Lincoln, US minister to the United Kingdom [S04].
```

After these exact replacements, with no other change, the diff should come back for confirmation before `PASS`.

---

*Round 2 outcome on version `0.2.0`: the three minor revisions in §7 were required. The re-check below supersedes it.*

---

## 8. Re-check of the Minor Revisions — 2026-12-27, version `0.2.1`

**Inputs.** 54 files, `shasum -c` 54 OK; manifest SHA-256 `699df26bf8f47d2e4b3313ad8fdbfcdc924a0751db588703c3894f5295fb9dd7`. Reverse-applying `REVISION2.diff` to a temporary copy reproduces the `0.2.0` manifest hash exactly, so the diff is the complete change to `drafts/` and `raw/`. Only the diff and its governing rule in `WORKFLOW.md` Stage 5 were examined.

| §7 item | Result |
| :--- | :--- |
| 1. `meta.yaml` `verification_summary` | Applied exactly. |
| 2. `sources.md`, four doubled periods | Applied exactly; none remain. |
| 3. `en.md` §3 instructions sentence | Applied exactly; `d119` and `d176` are the two instructions. |

Two other changes are in `meta.yaml`: the version moved from `0.2.0` to `0.2.1`, and `ai_provenance.minor_revision_models` was added as the maintainer exception requires. Neither changes a claim, source or wording of the study. The YAML parses. No quotation, locator or claim changed, so §§2–6 stand. `C01`, `C02` and `C03` may move to `ai-independently-verified`.

**Who made and checked these fixes.** The editor recorded in `meta.yaml` is `Claude Sonnet 5.6 (claude-sonnet-5-6)`, Anthropic, the same model as this verifier, in another session. The maintainer exception dated 2026-12-27 in `WORKFLOW.md` Stage 5 allows this. These fixes therefore had no cross-company check. The drafting model remains from a different company than the verifier.

**Conditions on publication (Stage 6).**

1. The exception requires the public AI notices (`README.md`, `manuscripts/en.md`) and `CHANGELOG.md` to say so. The draft notices do not yet. Add this audit note when the notices are updated for the new status: "Minor fixes in version 0.2.1 were made by an Anthropic model, the same company as the verifier, and did not get a cross-company check."
2. `AGENTS.md` §1.4 in the sealed copy still says that every revision model goes in `drafting_models`, which conflicts with the Stage 5 exception. The maintainer should align the two rule files. This is not a defect in the study.

Remaining defects: **0 critical, 0 major, 0 minor**.

---

**Final Verdict:** PASS
