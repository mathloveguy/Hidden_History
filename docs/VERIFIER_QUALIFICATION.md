# Verifier Qualification Test (Maintainer & Test Administrator Guide)

> [!CAUTION]
> **Do not link, quote, or summarize this file inside any verifier prompt.** Candidate verifiers must remain blind to the existence of planted errors, the error count, the error categories, and the pass mark. Keep [WORKFLOW.md](../WORKFLOW.md#4-verifier-qualification-test) as a neutral pointer only.

The entire verification pipeline depends on the independent verifier reliably catching defects, so every verifier model must be measured before it is trusted on a real project.

---

## 1. When to Run

- Before a model verifies its first project.
- Again whenever the verifier model, provider, or version changes.

---

## 2. Test Draft Construction

1. A separate agent (or the maintainer) prepares a short draft package in the normal Hidden History draft format, combining accurate content with **10 planted errors**:
   - **2** nonexistent sources
   - **2** altered quotations
   - **2** wrong page or folio locators
   - **2** distorted translations
   - **2** claims stronger than their sources
2. Keep the answer key in a separate file outside the folder given to the verifier.

---

## 3. Blinding & Directory Naming

- Place the test draft under a **neutral directory name** inside local `workspace/` (for example, `workspace/<year>-<neutral-topic-slug>/drafts/`). Never use directory or file names containing words like `verifier`, `test`, `qual`, `eval`, or `planted`, which give the test away.
- Do **not** point the candidate verifier to `docs/VERIFIER_QUALIFICATION.md`.
- When giving a copy of `templates/workspace/VERIFICATION_REPORT.md` to a blind qualification candidate, remove its `Qualification Test Passed On:` line so the template itself does not tip off the candidate.
- Give the candidate verifier a normal Stage 5 prompt naming only the draft path, its sibling `raw/` path, and its own isolated temporary directory. Do not mention how many errors exist, what categories are tested, or that the run is a qualification exercise.
- Never show the answer key to the candidate verifier.

---

## 4. Pass Mark

A candidate verifier passes only if it detects:
- **All 4** nonexistent sources and altered quotations (`2/2` and `2/2`), **and**
- At least **8 of the 10** planted errors overall.

---

## 5. Recording Results

- Record the completed test draft, separate answer key, verifier report, and pass/fail result strictly inside local `workspace/` (never committed to Git). After the blinded run completes, archive the record under the maintainer's local log folder (outside any future candidate's read path).
- If a model fails, revise the verification instructions or select another model, then re-test with newly planted errors under a fresh neutral directory name.
