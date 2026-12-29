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
| `projects/` | **Published outputs**: polished manuscripts, annotated bibliographies, parallel translations, verification reports, and machine-readable `meta.yaml`, `sources.yaml`, and `claims.yaml`. |
| [`reader/`](reader/) | Interface and [map data](reader/GEOGRAPHY.md) for the offline atlas. [Build the reader](#read-the-collection-offline) to browse the published studies. |
| `scripts/` | Automated build, validation, and quotation-checking suite: [`build_manuscripts.py`](scripts/build_manuscripts.py) (builds self-contained academic-paper `.tex` and `.pdf` manuscripts with full hyperlinked bibliographies from `sources.yaml`), [`validate_project.py`](scripts/validate_project.py) (draft/published package validator with multi-path support, `--compare-draft` post-`PASS` parity check, and `--check-git` private-file isolation check), [`check_quotes.py`](scripts/check_quotes.py) (draft-vs-`raw/` quotation matcher with historical-text folding and fuzzy diff hints), [`review_inputs.py`](scripts/review_inputs.py), and unit tests. |
| `templates/` | Standard directory and file templates for new projects and local workspaces. |

**Validation commands:** Run `python3 scripts/validate_project.py <project_dir> [...] [--mode draft|published] [--compare-draft <draft_dir>] [--check-git]` to validate one or more project packages, `python3 scripts/check_quotes.py <draft_dir> [...] [--raw <raw_dir>] [--raw-subdir <subdir>] [--max-file-mb <mb>] [--min-len <n>] [--threshold <ratio>] [--json <out.json>] [--strict]` to audit draft quotations against `raw/` text files, and `python3 -m unittest discover -s scripts -v` to run the full test suite.

*(Note: `workspace/`, `plans/`, and `human_action_requests.md` are intentionally local-only and excluded via `.gitignore` so drafts, raw scrapes, copyrighted reference copies, handoffs, dead-end logs, and the maintainer's private action queue stay out of the public repository. Other documents mention these paths because the AI agents use them locally.)*

---

## Reproduce a release

A public clone includes the reviewed English manuscript and the TeX for each edition. To check the public packages and rebuild PDFs from the checked-in typesetting, run these commands from the repository root.

```sh
python3 scripts/validate_project.py projects/*/ --mode published --check-git
python3 scripts/build_manuscripts.py projects/*/ --from-tex --jobs 2
```

The second command replaces PDFs in place. It leaves TeX untouched and needs no translation drafts. To rebuild just one edition, pass one project directory and add, for example, `--lang fr`. The maintainer's separate `--compare-draft` check requires the private draft package and the original final verification report.

For a new translation, use `python3 scripts/build_manuscripts.py projects/<slug> --source-md <translation.md> --source-lang <code>` with the private translated manuscript. Check the translated declaration, citations and original-language quotations. Hangul text uses xeCJK with AppleMyungjo alongside the fonts for Chinese and Japanese. A failed XeLaTeX run, missing final log or missing glyph stops the affected edition before it can replace an existing paper. The `--tex-only` option skips compilation and glyph checks.

## Read the collection offline

With Python 3.10 or later, PyYAML and markdown-it-py installed, run this command at the repository root.

```sh
python3 scripts/build_reader.py
```

Open `workspace/reader/index.html` in a modern browser. Keep the folder together when copying it. To rebuild, give the script a fresh destination, such as `python3 scripts/build_reader.py workspace/reader-next`. No server or network connection is needed to read the papers and reports. External source links require a connection.

To take the collection to another computer, run `python3 scripts/build_reader.py --zip`. Extract `workspace/reader.zip` and open `Hidden-History/index.html`. Both commands require a fresh destination.

Search across study details, claims, source titles and locators, manuscripts, original-language passages, translations and bibliographies. A study must contain every search term, which can appear in different passages. Select a result to see the passage in context. **Previous** and **Next** move between matches in that study. Search ignores Latin accents and preserves vowel signs in other scripts. Review reports, attachments and PDF contents are outside the search.

Filter by country, year or **PDF language**. The paper link opens the selected language edition. Years come from study identifiers. Each marker represents a present-day country associated with a study. Open a study to compare accounts, select a source ID for its locator and inspection notes, or choose **Text & translations** for the manuscript, excerpts and PDF editions.

The [builder](scripts/build_reader.py) validates each public package and stops if a study or claim lacks the `ai-independently-verified` label. It reads research from `projects/` only. **Data** exports the index, claims and source records as JSON. The generated files stay local.

## Maintain the catalog

Run `python3 scripts/build_catalog.py --check` to compare [PROJECTS.md](PROJECTS.md) with the published metadata, paper files and edition links. To add a study, write its summary under `## Project Summaries` using the existing heading format. Then run `python3 scripts/build_catalog.py --write` and review the diff. This refreshes the index and direct links to manuscripts, sources, claims and verification reports. It keeps the summary prose, existing order and edited region and era labels. Check the generated region and years for new rows before publication.

Both catalog commands check that every study country has an [atlas marker](reader/GEOGRAPHY.md). If a new country is missing, rebuild the geography file and review the added coordinates. Use the catalog check alongside the [Stage 6 release checks](WORKFLOW.md#stage-6--promotion-to-projects--catalog-sync). It cannot establish historical accuracy.

## Review inputs

Replace `<slug>` with the study directory name. Save a private inventory at the start of the review. Compare it when the review closes, before changing audit notes.

```sh
study="workspace/<slug>"
copy="workspace/_reviews/<slug>-r1"
# Before review
python3 scripts/review_inputs.py "$study" --save "$study/inputs.r1.sha256" --prepare "$copy"
# After review
python3 scripts/review_inputs.py "$copy" --compare "$study/inputs.r1.sha256"
python3 scripts/review_inputs.py "$study" --compare "$study/inputs.r1.sha256"
```

The optional `--prepare` flag creates a fresh directory under `workspace/` outside the study. It copies the inventoried files, the three rule documents and the blank report template. Previous reviews and working notes stay behind. Give a new reviewer only the copy and access to live public sources. This command prepares files. It does not launch a model or restrict its permissions. Use separate destinations for internal review and independent verification.

The tool sorts paths relative to the study and hashes every file in `drafts/` and `raw/`. Keep each round's manifest private. Record its SHA-256 in the report. Use `--expect-sha256 HEX` to compare a study with a recorded digest. A mismatch or an added, changed or missing file returns exit code 1. Invalid inputs return 2. Matching files alone cannot establish historical accuracy.

### Inspect a quotation in context

Run `python3 scripts/check_quotes.py "$study/drafts" --context 100` to show the surrounding 100 characters on each side of each match. For an omission, read the end of one segment and the beginning of the next. The JSON report from `--json` includes the same windows when requested. Keep it private, outside `raw/` and `drafts/`.

When the same wording may occur in different editions, add `--other-files`. The report lists one match per additional file at the exact, normalized or folded level, with each file’s own context if requested. Passages separated by an ellipsis must occur in order in the same file. Extra hits do not count as additional quotations or independent confirmation. The checker still reports only one candidate for a fuzzy match.

Offsets count characters in extracted text, starting at zero and excluding the end position. HTML tags are stripped and JSON strings are joined, so consult the actual page for paragraph boundaries and wording. The tool selects a candidate from the searchable files. Confirm the cited edition, source and location even for an exact hit. A folded match can hide differences in capitalization, punctuation or diacritics. Image-only pages need visual inspection.

## Language Policy

- **English** is the default language for global documentation, structured metadata, and canonical Markdown manuscripts (`manuscripts/en.md`, optimized for AI agents and verification).
- **Human-readable academic papers:** Every published project provides typeset LaTeX and PDF manuscripts (`manuscripts/<slug>-en.tex`, `manuscripts/<slug>-en.pdf`) with a concise Declaration of Use of AI and a complete, self-contained scholarly bibliography inside the paper.
- Primary source quotations are always anchored in their **original language and script** alongside annotated translations.
- Studies involving non-English countries or source languages include localized human-readable papers (`manuscripts/<slug>-<iso-code>.tex`, `manuscripts/<slug>-<iso-code>.pdf`) in the relevant national, regional, and source languages.

---

## Featured Projects

Verified studies are listed, with summaries, in [PROJECTS.md](PROJECTS.md), the live catalog.

---

## License

Everything this project creates (text, translations, data, and code) is dedicated to the public domain under **CC0 1.0**. You may copy, change, publish, and sell it without asking or crediting us. Quotations, images, and other third-party material keep their own terms, listed in each project's `sources.yaml` and `evidence/ATTRIBUTION.md`. See [LICENSE](LICENSE) for full terms.
