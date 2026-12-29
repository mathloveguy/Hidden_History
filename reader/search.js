"use strict";

// Stripping every combining mark would also erase vowel signs in several scripts.
function fold(text) {
  return text.normalize("NFD").replace(/(\p{Script=Latin})\p{M}+/gu, "$1")
    .normalize("NFC").toLowerCase().replace(/['’]/g, "").replace(/ς/g, "σ");
}

function searchTerms(value) {
  return [...new Set(fold(value).split(/\s+/).filter(Boolean))];
}

function passages(study) {
  const {meta, year, sources, claims, excerpts} = study;
  const entries = [];
  function add(page, label, target, ...parts) {
    const text = parts.filter(Boolean).join(" · ").replace(/\s+/g, " ").trim();
    if (text) entries.push({page, label, target, text, folded:fold(text)});
  }
  add("claims", "Study", "h1", year, meta.title, meta.subtitle, meta.summary,
    ...meta.countries_modern, ...meta.tags, ...meta.regions);
  for (const c of claims) {
    add("claims", "Claim " + c.id, '[data-claim="' + c.id + '"]',
      c.statement, c.mainstream_contrast);
  }
  for (const r of sources) {
    add("sources", "Source " + r.id, '[data-source="' + r.id + '"]',
      r.title, r.author_or_issuer, r.repository, r.call_number_or_locator,
      r.persistent_id, r.additional_copy?.repository, r.additional_copy?.locator);
  }

  // A clone keeps these targets after source IDs become citation buttons.
  for (const [page, label] of [
    ...excerpts.map(e => [e.id, e.file.replace(/\.md$/, "") + " · Parallel text"]),
    ["text", "Manuscript"], ["notes", "Bibliography"],
  ]) {
    const doc = document.getElementById(meta.slug + "-" + page).content;
    const title = page === "text" ? doc.querySelector("h1") : null;
    const selector = "h1,h2,h3,h4,h5,h6,p,li,td,th,pre";
    const blocks = doc.querySelectorAll(selector);
    for (const [i, block] of blocks.entries()) {
      if (block === title) continue;
      // A tight list can have a lead-in followed by nested list items.
      // Keep the lead-in but index each nested passage only in its own right.
      let content = block;
      if (block.matches("li") && block.querySelector(selector)) {
        content = block.cloneNode(true);
        content.querySelectorAll(selector).forEach(child => child.remove());
      }
      block.dataset.passage = i;
      add(page, label, '[data-passage="' + i + '"]', content.textContent);
    }
  }
  return entries;
}

// Terms may occur in different passages of the same study. Prefer the most
// complete match, retaining document order among equally good passages.
function searchEntries(entries, terms) {
  const found = new Set();
  const hits = [];
  for (const entry of entries) {
    let score = 0;
    for (const term of terms) {
      if (entry.folded.includes(term)) {
        found.add(term);
        score++;
      }
    }
    if (score) hits.push({entry, score});
  }
  if (found.size !== terms.length) return [];
  return hits.sort((a,b) => b.score - a.score).map(hit => hit.entry);
}

// Offsets can change when folding. Map back only for displayed passages,
// preserving grapheme clusters and never treating study content as markup.
const graphemes = typeof Intl.Segmenter === "function"
  ? new Intl.Segmenter(undefined, {granularity:"grapheme"}) : null;
function markedText(text, terms, clip = false) {
  const fragment = document.createDocumentFragment();
  // A reader on an older browser should still be able to use the index.
  // Leave the original script untouched if safe clipping is unavailable.
  if (!graphemes) {
    fragment.append(text);
    return fragment;
  }
  const pieces = [], offsets = [];
  let key = "";
  for (const {segment} of graphemes.segment(text)) {
    const token = fold(segment);
    for (let j = 0; j < token.length; j++) offsets.push(pieces.length);
    key += token;
    pieces.push(segment);
  }
  const ranges = [];
  for (const term of terms) {
    const pos = key.indexOf(term);
    if (pos >= 0) ranges.push([offsets[pos], offsets[pos + term.length - 1] + 1]);
  }
  ranges.sort((a,b) => a[0] - b[0]);
  const start = clip && ranges.length ? Math.max(0, ranges[0][0]-38) : 0;
  const end = clip ? Math.min(pieces.length, start+122) : pieces.length;
  let cursor = start;
  if (start) fragment.append("…");
  for (const [left, right] of ranges) {
    if (left >= end || right <= cursor) continue;
    if (left > cursor) fragment.append(pieces.slice(cursor,left).join(""));
    cursor = Math.max(cursor,left);
    const mark = document.createElement("mark");
    mark.textContent = pieces.slice(cursor,Math.min(right,end)).join("");
    fragment.append(mark);
    cursor = Math.min(right,end);
  }
  fragment.append(pieces.slice(cursor,end).join("") + (end < pieces.length ? "…" : ""));
  return fragment;
}
