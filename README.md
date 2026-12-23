# Hidden History

**Hidden History** (`mathloveguy/Hidden_History`) is an AI-driven, evidence-first historical research repository dedicated to discovering, verifying, and publishing under-examined primary sources and historical narratives marginalized by victor-centric, colonial, or single-language historiography—with particular attention to the Global South and underrepresented regions.

By leveraging AI capabilities in multilingual archival search, cross-lingual textual comparison, and long-tail digitized document analysis, this project produces rigorously cited research artifacts structured for **both human readers and other AI systems**. Each project states which dominant narrative it examines: popular reference accounts, official or school histories in any language, or academic consensus. Once a sufficient body of verified projects is established here on GitHub, the corpus will power a public website for broader audiences.

---

> [!IMPORTANT]
> **AI-Based Research & Independent Verification Disclaimer**
>
> - This repository is an **AI-based research initiative**: research discovery, archival analysis, translation, drafting, and adversarial auditing are conducted primarily by AI agents.
> - Every project published under `projects/` has undergone an **adversarial review by an independent AI verifier**, running a model from a different company than the drafting model, that audits every cited source, quotation, locator, translation, and logical inference prior to publication (`ai-independently-verified`). The verifier's final report is published with each project.
> - **However, the repository author/maintainer does NOT personally verify individual claims or sources and assumes NO responsibility or liability for the accuracy, completeness, or interpretation of published content.**
> - Readers, educators, and historians should independently verify cited primary sources before relying on any claim. We explicitly welcome external critique, counter-evidence, and error reports via GitHub Issues and Pull Requests. This project is maintained intermittently, so a response may take a month or more.

---

## Verification Status & Epistemic Transparency

Inspired by independent proof verification in mathematics, every project and individual claim (`claims.yaml`) tracks its **Verification Status** separately from its documentary strength:

| Status | Meaning |
| :--- | :--- |
| `author-claimed` | Drafted with citations by a researching AI or contributor, not yet independently audited (restricted to local `workspace/` drafts; not eligible for `projects/`). |
| `ai-independently-verified` | Passed full adversarial audit of every cited source and claim by an independent AI verifier isolated from the drafting agent. *(Minimum bar for `projects/`.)* |
| `contested` | Substantive counter-evidence, citation error, or translation dispute has been raised and is under active re-audit. |
| `retracted` | Disproven or withdrawn after review; preserved transparently with errata rather than silently deleted. |

Every published project is also classified by **Finding Type** (`Type A: Archival Recovery`, `Type B: Linguistic & Historiographical Bridge`, `Type C: Cross-Archival Forensic Comparison`) and **Confidence Tier** (`DIRECT-PRIMARY`, `CORROBORATED-SYNTHESIS`, `PROVISIONAL-HYPOTHESIS`). See [METHODOLOGY.md](METHODOLOGY.md) for definitions.

---

## Repository Map

| Path | Purpose |
| :--- | :--- |
| [PROJECTS.md](PROJECTS.md) | Catalog of all published projects with regions, eras, finding types, verification statuses, and summaries. |
| [WORKFLOW.md](WORKFLOW.md) | End-to-end 8-stage research pipeline (Stages 0–7) and independent adversarial verification protocol. |
| [METHODOLOGY.md](METHODOLOGY.md) | Source hierarchy, epistemic standards, translation rules, copyright/ethics guardrails, and topic selection rubric. |
| [AGENTS.md](AGENTS.md) | Operating manual for AI agents working in this repository. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Guide for historians, archivists, and readers to challenge claims, report errors, or suggest sources. |
| `docs/` | Maintainer reference documentation, including [`VERIFIER_QUALIFICATION.md`](docs/VERIFIER_QUALIFICATION.md) *(administrator-only reference; do not link inside verifier prompts)*. |
| `projects/` | **Published outputs**: polished manuscripts, annotated bibliographies, parallel translations, verification reports, and machine-readable `meta.yaml`, `sources.yaml`, and `claims.yaml`. |
| `scripts/` | Automated validation and quotation-checking suite: [`validate_project.py`](scripts/validate_project.py) (draft/published package validator with multi-path support, `--compare-draft` post-`PASS` parity check, and `--check-git` private-file isolation check), [`check_quotes.py`](scripts/check_quotes.py) (draft-vs-`raw/` quotation matcher with historical-text folding and fuzzy diff hints), [`test_validate_project.py`](scripts/test_validate_project.py), and [`test_check_quotes.py`](scripts/test_check_quotes.py). |
| `templates/` | Standard directory and file templates for new projects and local workspaces. |

**Validation commands:** Run `python3 scripts/validate_project.py <project_dir> [...] [--mode draft|published] [--compare-draft <draft_dir>] [--check-git]` to validate one or more project packages, `python3 scripts/check_quotes.py <draft_dir> [...] [--raw <raw_dir>] [--raw-subdir <subdir>] [--max-file-mb <mb>] [--min-len <n>] [--threshold <ratio>] [--json <out.json>] [--strict]` to audit draft quotations against `raw/` text files, and `python3 -m unittest discover -s scripts -v` to run the full test suite.

*(Note: `workspace/`, `plans/`, and `human_action_requests.md` are intentionally local-only and excluded via `.gitignore` so drafts, raw scrapes, copyrighted reference copies, handoffs, dead-end logs, and the maintainer's private action queue stay out of the public repository. Other documents mention these paths because the AI agents use them locally.)*

---

## Language Policy

- **English** is the default language for global documentation, structured metadata, and canonical manuscripts (`manuscripts/en.md`).
- Primary source quotations are always anchored in their **original language and script** alongside annotated English translations.
- Selected projects may include additional manuscript editions in the **relevant local or source-region language** (`manuscripts/<iso-code>.md`).

---

## Featured Projects

*No projects published yet — foundational workflow, rubric, and verification architecture are in place. See [PROJECTS.md](PROJECTS.md) for the live catalog as verified studies are published.*

---

## License

Everything this project creates (text, translations, data, and code) is dedicated to the public domain under **CC0 1.0**. You may copy, change, publish, and sell it without asking or crediting us. Quotations, images, and other third-party material keep their own terms, listed in each project's `sources.yaml` and `evidence/ATTRIBUTION.md`. See [LICENSE](LICENSE) for full terms.
