#!/usr/bin/env python3
"""Check quoted passages in Hidden History drafts against saved raw texts.

Compares quotes extracted from manuscripts/*.md, translations/**/*.md,
evidence/*.md, and sources.yaml (verified_excerpt_original) against searchable
text files (.txt, .md, .html, .xml, .json) under raw/.

Match levels:
  EXACT       Verbatim match (HTML/XML tags stripped, JSON strings decoded).
  NORMALIZED  Matches after whitespace, line-end hyphen, soft-hyphen, dash,
              and quote-style normalization only.
  FOLDED      Matches after historical-text folding (long-s, ligatures, ß->ss,
              NFKD diacritic stripping, case, and punctuation). Fraktur/OCR
              confusions are NOT folded here.
  FUZZY       Best similarity >= threshold (uses OCR-confusion seeds only to
              locate candidates; reports real folded similarity + diff hint).
  UNMATCHED   Not found in searchable text files under raw/ (image-only scans
              must still be checked visually).

Advisory mode exits 0 by default; pass --strict to exit 1 on FUZZY/UNMATCHED.
Use --context N to inspect both sides of each hit in the extracted text.
"""

from __future__ import annotations

import argparse
from array import array
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass, field
import difflib
import html
import json
import math
from pathlib import Path
import re
import sys
import unicodedata
from typing import Any

import yaml

SUPPORTED_RAW_EXTS = {".txt", ".md", ".html", ".xml", ".json"}
HTML_XML_EXTS = {".html", ".xml"}
IGNORED_RAW_FILENAMES = {"sha256sums.txt"}

STATUS_ORDER = ["EXACT", "NORMALIZED", "FOLDED", "FUZZY", "UNMATCHED"]
STATUS_RANK = {name: idx for idx, name in enumerate(STATUS_ORDER)}

FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE_RE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1")
BLOCKQUOTE_RE = re.compile(r"^\s*>\s?(.*)$")
ALERT_HEADER_RE = re.compile(r"^\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", re.IGNORECASE)
TRAILING_CITE_RE = re.compile(r"\s*(?:`?\[(?:P|S|M)\d{2,}\b[^\[\]\n]*\]`?\.?\s*)+$")
ELLIPSIS_SPLIT_RE = re.compile(r"\s*(?:\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…)\s*")
MD_LINK_RE = re.compile(r"!?\[([^\[\]\n]*)\]\((?:[^()\n]|\([^()\n]*\))*\)")
EMPHASIS_WRAP_RE = re.compile(r"(\*\*|__|\*)(?=\S)(.+?)(?<=\S)\1")

DOUBLE_QUOTE_RE = re.compile(r'"([^"\n]+)"')
GERMAN_QUOTE_RE = re.compile(r"\u201e([^\u201c\n]+)\u201c")
CURLY_QUOTE_RE = re.compile(r"\u201c([^\u201d\n]+)\u201d")
GUILLEMET_RE = re.compile(r"\u00ab([^\u00bb\n]+)\u00bb")

SCRIPT_STYLE_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.IGNORECASE | re.DOTALL)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
INLINE_TAG_RE = re.compile(
    r"</?(?:em|i|b|strong|span|hi|sup|sub|u|font|a|small|abbr|mark)\b[^>]*>",
    re.IGNORECASE,
)
ANY_TAG_RE = re.compile(r"<[^>]+>")

QUOTE_CHAR_DICT: dict[str, str] = {
    "\u2018": "'",
    "\u2019": "'",
    "\u201a": "'",
    "\u201b": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u201e": '"',
    "\u201f": '"',
    "\u00ab": '"',
    "\u00bb": '"',
    "\u2010": "-",
    "\u2011": "-",
    "\u2012": "-",
    "\u2013": "-",
    "\u2014": "-",
    "\u2015": "-",
    "\u2212": "-",
    "\u00a0": " ",
    "\u2002": " ",
    "\u2003": " ",
    "\u2007": " ",
    "\u2009": " ",
    "\u202f": " ",
    "\u200b": "",
    "\ufeff": "",
}

HISTORICAL_FOLD_MAP: dict[str, str] = {
    "\u017f": "s",  # ſ long s
    "\u00df": "ss",  # ß
    "\u1e9e": "ss",  # ẞ
    "\ufb00": "ff",  # ﬀ
    "\ufb01": "fi",  # ﬁ
    "\ufb02": "fl",  # ﬂ
    "\ufb03": "ffi",  # ﬃ
    "\ufb04": "ffl",  # ﬄ
    "\ufb05": "st",  # ﬅ
    "\ufb06": "st",  # ﬆ
    "\u0153": "oe",  # œ
    "\u0152": "oe",  # Œ
    "\u00e6": "ae",  # æ
    "\u00c6": "ae",  # Æ
    "\u0133": "ij",  # ĳ
    "\u0132": "ij",  # Ĳ
    "\u00f8": "o",  # ø
    "\u00d8": "o",  # Ø
    "\u0142": "l",  # ł
    "\u0141": "l",  # Ł
    "\u0111": "d",  # đ
    "\u0110": "d",  # Đ
}

# Used ONLY for locating candidate windows in FUZZY mode — never in FOLDED matching.
OCR_SINGLE_DICT: dict[str, str] = {
    "f": "s",
    "t": "s",
    "l": "i",
    "1": "i",
    "0": "o",
    "c": "e",
    "n": "u",
    "h": "b",
}
OCR_MULTI_RULES: tuple[tuple[str, str], ...] = (
    ("rn", "m"),
    ("vv", "w"),
    ("cl", "d"),
    ("ii", "u"),
)
OCR_MULTI_LEADS = frozenset("rvci")

HYPHEN_BOUNDARY_CHARS = "-\u00ac\u00ad\u2010\u2011\u2012\u2013\u2014\u2015\u2212"
QUOTE_TRANS_TABLE = str.maketrans(QUOTE_CHAR_DICT)
SOFT_HYPHEN_RE = re.compile(r"\u00ad[ \t\r\n]*")
LINE_HYPHEN_RE = re.compile(r"[-\u00ac][ \t]*[\r\n][ \t\r\n]*")
ASCII_FOLD_DICT: dict[int, str] = {
    i: (chr(i).lower() if chr(i).isalnum() else " ") for i in range(128)
}
_NON_ASCII_FOLD_CACHE: dict[int, str] = {}

OCR_FAST_MAP: dict[str, str] = {
    "rn": "m",
    "vv": "w",
    "cl": "d",
    "ii": "u",
    **OCR_SINGLE_DICT,
}
OCR_FAST_RE = re.compile(r"rn|vv|cl|ii|[ftl10cnh]")

UNMATCHED_NOTE = (
    "Not found in searchable text files under raw/; "
    "image-only scans must still be checked visually."
)


@dataclass
class QuoteOccurrence:
    source_file: str
    location: str
    kind: str  # "blockquote", "inline", "sources.yaml"
    text: str
    parent_bq_id: int | None = None
    bq_id: int | None = None


@dataclass
class RawDoc:
    rel_path: str
    exact: str
    norm: str
    folded: str
    folded_compact: str
    _chunk_exact_spans: list[tuple[int, int]] = field(default_factory=list)
    _chunk_norm_s: list[int] = field(default_factory=list)
    _chunk_norm_e: list[int] = field(default_factory=list)
    _chunk_fold_s: list[int] = field(default_factory=list)
    _chunk_fold_e: list[int] = field(default_factory=list)
    _chunk_comp_s: list[int] = field(default_factory=list)
    _chunk_comp_e: list[int] = field(default_factory=list)
    _chunk_norm_idx: list[int] = field(default_factory=list)
    _chunk_fold_idx: list[int] = field(default_factory=list)
    _chunk_comp_idx: list[int] = field(default_factory=list)
    _ocr_compact: str | None = None
    _ocr_chunk_comp_s: list[int] = field(default_factory=list)
    _ocr_chunk_comp_e: list[int] = field(default_factory=list)
    _ocr_chunk_ocr_s: list[int] = field(default_factory=list)
    _norm_map: array | None = None
    _folded_map: array | None = None
    _compact_map: array | None = None
    _ocr_map: array | None = None
    words: list[tuple[str, int, int]] = field(default_factory=list)  # (word, f_start, f_end)
    _words_ready: bool = False

    @property
    def norm_map(self) -> array:
        if self._norm_map is None:
            norm, nmap = normalize_with_map(self.exact)
            self._norm_map = nmap
            if norm != self.norm:
                self.norm = norm
        return self._norm_map

    @property
    def folded_map(self) -> array:
        if self._folded_map is None:
            folded, fmap = fold_with_map(self.norm, self.norm_map)
            self._folded_map = fmap
            if folded != self.folded:
                self.folded = folded
        return self._folded_map

    @property
    def compact_map(self) -> array:
        if self._compact_map is None:
            fc, cmap = compact_with_map(self.folded, self.folded_map)
            self._compact_map = cmap
            if fc != self.folded_compact:
                self.folded_compact = fc
        return self._compact_map

    def _ensure_ocr_chunks(self) -> str:
        if self._ocr_compact is not None:
            return self._ocr_compact
        fc = self.folded_compact
        n = len(fc)
        if n == 0:
            self._ocr_compact = ""
            return ""
        step = 2048
        parts: list[str] = []
        comp_s: list[int] = []
        comp_e: list[int] = []
        ocr_s: list[int] = []
        pos = 0
        ocr_pos = 0
        while pos < n:
            end = min(n, pos + step)
            # Never split inside a multi-char OCR rule (rn, vv, cl, ii).
            while end < n and fc[end - 1] in OCR_MULTI_LEADS:
                end += 1
            chunk_ocr = fast_ocr_compact(fc[pos:end])
            comp_s.append(pos)
            comp_e.append(end)
            ocr_s.append(ocr_pos)
            parts.append(chunk_ocr)
            ocr_pos += len(chunk_ocr)
            pos = end
        self._ocr_chunk_comp_s = comp_s
        self._ocr_chunk_comp_e = comp_e
        self._ocr_chunk_ocr_s = ocr_s
        self._ocr_compact = "".join(parts)
        return self._ocr_compact

    @property
    def ocr_compact(self) -> str:
        return self._ensure_ocr_chunks()

    @property
    def ocr_map(self) -> array:
        if self._ocr_map is None:
            oc, omap = ocr_compact_with_map(self.folded_compact)
            self._ocr_map = omap
            if oc != self._ocr_compact:
                self._ocr_compact = oc
        return self._ocr_map

    def ocr_pos_to_folded_pos(self, ocr_pos: int) -> int:
        """Map an index in ocr_compact to folded in O(log chunks) without full-doc arrays."""
        oc = self._ensure_ocr_chunks()
        if not oc or not self.folded:
            return 0
        ocr_pos = max(0, min(ocr_pos, len(oc) - 1))
        if self._ocr_map is not None:
            fc_pos = self._ocr_map[ocr_pos]
        else:
            ci = bisect_right(self._ocr_chunk_ocr_s, ocr_pos) - 1
            cs = self._ocr_chunk_comp_s[ci]
            ce = self._ocr_chunk_comp_e[ci]
            os = self._ocr_chunk_ocr_s[ci]
            _, cmap = ocr_compact_with_map(self.folded_compact[cs:ce])
            fc_pos = cs + cmap[min(ocr_pos - os, len(cmap) - 1)]
        if self._chunk_comp_s:
            ci = bisect_right(self._chunk_comp_s, fc_pos) - 1
            fc_off = fc_pos - self._chunk_comp_s[ci]
            f_start = self._chunk_fold_s[ci]
            f_end = self._chunk_fold_e[ci]
            chunk_f = self.folded[f_start:f_end]
            seen = 0
            for idx, ch in enumerate(chunk_f):
                if ch != " ":
                    if seen == fc_off:
                        return f_start + idx
                    seen += 1
            return f_end
        return _compact_pos_to_folded_pos(self, fc_pos)

    def map_span_to_exact(self, kind: str, start: int, end: int) -> tuple[int, int]:
        """Map a [start, end) span in norm/folded/folded_compact to exact [raw_s, raw_e)."""
        if not self.exact or start >= end:
            return 0, 0
        if kind == "norm":
            starts, ends, c_idxs = self._chunk_norm_s, self._chunk_norm_e, self._chunk_norm_idx
            cached_map = self._norm_map
        elif kind == "folded":
            starts, ends, c_idxs = self._chunk_fold_s, self._chunk_fold_e, self._chunk_fold_idx
            cached_map = self._folded_map
        elif kind == "compact":
            starts, ends, c_idxs = self._chunk_comp_s, self._chunk_comp_e, self._chunk_comp_idx
            cached_map = self._compact_map
        else:
            raise ValueError(f"Unknown span kind: {kind!r}")

        if cached_map is not None or not starts:
            if kind == "norm":
                omap = self.norm_map
            elif kind == "folded":
                omap = self.folded_map
            else:
                omap = self.compact_map
            if len(omap) == 0:
                return 0, 0
            s = max(0, min(start, len(omap) - 1))
            e = max(s, min(end - 1, len(omap) - 1))
            return omap[s], min(len(self.exact), omap[e] + 1)

        s_pos = max(0, start)
        e_pos = max(s_pos, end - 1)
        ci_s = max(0, bisect_right(starts, s_pos) - 1)
        ci_e = max(0, bisect_right(starts, e_pos) - 1)
        # Clamp if s_pos/e_pos falls on the single space separator between chunks.
        while ci_s + 1 < len(starts) and s_pos >= ends[ci_s] and s_pos < starts[ci_s + 1]:
            s_pos = max(0, ends[ci_s] - 1)
            break
        while ci_e + 1 < len(starts) and e_pos >= ends[ci_e] and e_pos < starts[ci_e + 1]:
            e_pos = max(0, ends[ci_e] - 1)
            break

        def _local_exact(ci: int, global_pos: int) -> int:
            es, ee = self._chunk_exact_spans[c_idxs[ci]]
            chunk_exact = self.exact[es:ee]
            local_off = max(0, min(global_pos - starts[ci], max(0, ends[ci] - starts[ci] - 1)))
            if kind == "norm":
                _, lmap = normalize_with_map(chunk_exact)
            elif kind == "folded":
                cn, cnm = normalize_with_map(chunk_exact)
                _, lmap = fold_with_map(cn, cnm)
            else:
                cn, cnm = normalize_with_map(chunk_exact)
                cf, cfm = fold_with_map(cn, cnm)
                _, lmap = compact_with_map(cf, cfm)
            if len(lmap) == 0:
                return es
            return es + lmap[min(local_off, len(lmap) - 1)]

        raw_s = _local_exact(ci_s, s_pos)
        raw_e = min(len(self.exact), _local_exact(ci_e, e_pos) + 1)
        return raw_s, raw_e

    def ensure_words(self) -> list[tuple[str, int, int]]:
        if not self._words_ready:
            if not self.folded:
                self.words = []
            else:
                words: list[tuple[str, int, int]] = []
                pos = 0
                for w in self.folded.split(" "):
                    if w:
                        end = pos + len(w)
                        words.append((w, pos, end))
                        pos = end + 1
                self.words = words
            self._words_ready = True
        return self.words


@dataclass
class CorpusIndex:
    docs: list[RawDoc]
    word_docs: dict[str, list[int]]
    ocr_word_docs: dict[str, list[int]]
    ocr_to_raw_words: dict[str, list[str]] = field(default_factory=dict)
    raw_files_skipped: int = 0


@dataclass
class MatchResult:
    status: str
    source_file: str
    location: str
    quote: str
    matched_file: str | None = None
    similarity: float | None = None
    matched_snippet: str | None = None
    diff_hint: str | None = None
    note: str | None = None
    locations: list[str] = field(default_factory=list)
    context: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "source_file": self.source_file,
            "location": self.location,
            "locations": self.locations,
            "quote": self.quote,
            "matched_file": self.matched_file,
            "similarity": round(self.similarity, 4) if self.similarity is not None else None,
            "matched_snippet": self.matched_snippet,
            "diff_hint": self.diff_hint,
            "note": self.note,
            **({"context": self.context} if self.context else {}),
        }


def strip_fenced_code_blocks(text: str) -> str:
    """Replace fenced code blocks with blank lines to preserve line numbers."""
    out_lines: list[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines():
        if fence_char is None:
            m = FENCE_OPEN_RE.match(line)
            if m:
                marker, rest = m.group(1), m.group(2)
                if not (marker[0] == "`" and "`" in rest):
                    fence_char = marker[0]
                    fence_len = len(marker)
                    out_lines.append("")
                    continue
            out_lines.append(line)
        else:
            if re.match(rf"^\s{{0,3}}{re.escape(fence_char)}{{{fence_len},}}\s*$", line):
                fence_char = None
                fence_len = 0
            out_lines.append("")
    return "\n".join(out_lines)


def mask_inline_code(line: str) -> str:
    """Replace inline code spans with spaces so quoted code literals are skipped."""
    return INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line)


def strip_markdown_decorations(text: str) -> str:
    """Gently unwrap links, emphasis, and trailing citation tags for comparison."""
    text = MD_LINK_RE.sub(r"\1", text)
    text = TRAILING_CITE_RE.sub("", text)
    text = EMPHASIS_WRAP_RE.sub(r"\2", text)
    return text.strip()


def _extract_inline_quotes(
    line: str,
    rel_file: str,
    lineno: int,
    min_len: int,
    parent_bq_id: int | None = None,
) -> list[QuoteOccurrence]:
    cleaned = mask_inline_code(line)
    # Remove link URLs/titles so attribute quotes aren't treated as historical citations.
    cleaned = MD_LINK_RE.sub(r"\1", cleaned)
    found: list[QuoteOccurrence] = []
    # Extract and mask German „...“ quotes first so their closing “ cannot pair
    # with a following English “...” quote on the same line.
    for pattern in (GERMAN_QUOTE_RE, CURLY_QUOTE_RE, GUILLEMET_RE, DOUBLE_QUOTE_RE):
        def _consume(m: re.Match[str], _pat: re.Pattern[str] = pattern) -> str:
            q = m.group(1).strip()
            if len(q) >= min_len:
                found.append(
                    QuoteOccurrence(
                        source_file=rel_file,
                        location=f"{rel_file}:{lineno}",
                        kind="inline",
                        text=q,
                        parent_bq_id=parent_bq_id,
                    )
                )
            return " " * len(m.group(0))

        cleaned = pattern.sub(_consume, cleaned)
    return found


def extract_quotes_from_markdown(
    md_path: Path, draft_dir: Path, min_len: int
) -> list[QuoteOccurrence]:
    rel = md_path.relative_to(draft_dir).as_posix()
    raw_text = md_path.read_text(encoding="utf-8", errors="replace")
    text = strip_fenced_code_blocks(raw_text)
    lines = text.splitlines()

    occurrences: list[QuoteOccurrence] = []
    bq_lines: list[tuple[int, str]] = []
    in_alert_bq = False
    next_bq_id = 1

    def flush_bq() -> None:
        nonlocal bq_lines, in_alert_bq, next_bq_id
        if not bq_lines:
            in_alert_bq = False
            return
        if in_alert_bq:
            bq_lines = []
            in_alert_bq = False
            return
        start_line = bq_lines[0][0]
        end_line = bq_lines[-1][0]
        loc = f"{rel}:{start_line}" if start_line == end_line else f"{rel}:{start_line}-{end_line}"
        joined = " ".join(part.strip() for _, part in bq_lines if part.strip())
        joined = strip_markdown_decorations(joined)
        if (
            len(joined) >= 2
            and (joined[0], joined[-1])
            in {('"', '"'), ("\u201c", "\u201d"), ("\u201e", "\u201c"), ("\u00ab", "\u00bb")}
        ):
            joined = joined[1:-1].strip()
        cur_id: int | None = None
        if len(joined) >= min_len:
            cur_id = next_bq_id
            next_bq_id += 1
            occurrences.append(
                QuoteOccurrence(
                    source_file=rel,
                    location=loc,
                    kind="blockquote",
                    text=joined,
                    bq_id=cur_id,
                )
            )
        # Also collect nested inline quotes inside blockquotes (suppressed later
        # if the enclosing blockquote itself matches EXACT/NORMALIZED/FOLDED).
        for ln, content in bq_lines:
            for inline_occ in _extract_inline_quotes(content, rel, ln, min_len, parent_bq_id=cur_id):
                if cur_id is not None and inline_occ.text == joined:
                    continue
                occurrences.append(inline_occ)
        bq_lines = []
        in_alert_bq = False

    for idx, line in enumerate(lines, start=1):
        m = BLOCKQUOTE_RE.match(line)
        if m:
            body = m.group(1)
            if not bq_lines and ALERT_HEADER_RE.match(body.strip()):
                in_alert_bq = True
                bq_lines.append((idx, ""))
                continue
            if not body.strip():
                # Blank `>` line separates distinct quoted paragraphs inside a block.
                was_alert = in_alert_bq
                flush_bq()
                in_alert_bq = was_alert
                continue
            bq_lines.append((idx, body))
        else:
            flush_bq()
            occurrences.extend(_extract_inline_quotes(line, rel, idx, min_len))
    flush_bq()
    return occurrences


def _walk_verified_excerpts(obj: Any, source_id: str | None = None) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    if isinstance(obj, dict):
        cur_id = source_id
        if isinstance(obj.get("id"), str) and obj["id"].strip():
            cur_id = obj["id"].strip()
        for key, value in obj.items():
            if key == "verified_excerpt_original":
                label = cur_id or "sources.yaml"
                if isinstance(value, str) and value.strip():
                    found.append((label, value.strip()))
                elif isinstance(value, list):
                    for item in value:
                        if isinstance(item, str) and item.strip():
                            found.append((label, item.strip()))
            else:
                found.extend(_walk_verified_excerpts(value, cur_id))
    elif isinstance(obj, list):
        for item in obj:
            found.extend(_walk_verified_excerpts(item, source_id))
    return found


def extract_quotes_from_sources_yaml(
    sources_path: Path, draft_dir: Path, min_len: int
) -> list[QuoteOccurrence]:
    if not sources_path.exists():
        return []
    rel = sources_path.relative_to(draft_dir).as_posix()
    try:
        data = yaml.safe_load(sources_path.read_text(encoding="utf-8", errors="replace"))
    except yaml.YAMLError as exc:
        print(f"Warning: could not parse {sources_path}: {exc}", file=sys.stderr)
        return []
    results: list[QuoteOccurrence] = []
    for label, excerpt in _walk_verified_excerpts(data):
        if len(excerpt) >= min_len:
            results.append(
                QuoteOccurrence(
                    source_file=rel,
                    location=f"{rel} [{label}]",
                    kind="sources.yaml",
                    text=excerpt,
                )
            )
    return results


def collect_draft_quotes(draft_dir: Path, min_len: int) -> list[QuoteOccurrence]:
    occurrences: list[QuoteOccurrence] = []
    candidates: list[Path] = []
    manuscripts_dir = draft_dir / "manuscripts"
    if manuscripts_dir.is_dir():
        candidates.extend(sorted(manuscripts_dir.glob("*.md")))
    translations_dir = draft_dir / "translations"
    if translations_dir.is_dir():
        candidates.extend(sorted(translations_dir.rglob("*.md")))
    evidence_dir = draft_dir / "evidence"
    if evidence_dir.is_dir():
        candidates.extend(sorted(evidence_dir.glob("*.md")))

    for md_path in candidates:
        occurrences.extend(extract_quotes_from_markdown(md_path, draft_dir, min_len))
    occurrences.extend(extract_quotes_from_sources_yaml(draft_dir / "sources.yaml", draft_dir, min_len))
    return occurrences


def strip_html_xml(raw: str) -> str:
    text = HTML_COMMENT_RE.sub(" ", raw)
    text = SCRIPT_STYLE_RE.sub(" ", text)
    text = INLINE_TAG_RE.sub("", text)
    text = ANY_TAG_RE.sub(" ", text)
    return html.unescape(text)


def _collect_json_strings(obj: Any, out: list[str]) -> None:
    if isinstance(obj, str):
        if obj.strip():
            out.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            _collect_json_strings(item, out)
    elif isinstance(obj, dict):
        for value in obj.values():
            _collect_json_strings(value, out)


def load_raw_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    ext = path.suffix.lower()
    if ext in HTML_XML_EXTS:
        return strip_html_xml(raw)
    if ext == ".json":
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return raw
        parts: list[str] = []
        _collect_json_strings(data, parts)
        return "\n".join(parts)
    return raw


def normalize_with_map(text: str) -> tuple[str, array]:
    """Normalize whitespace, line-end hyphens, soft hyphens, dashes, and quotes.

    Preserves letter case, diacritics, long-s, and ligatures so NORMALIZED
    remains distinct from FOLDED.
    """
    n = len(text)
    out_chars: list[str] = []
    out_map = array("I")
    i = 0
    prev_space = True  # strips leading whitespace

    while i < n:
        ch = text[i]
        # Fast path for common ASCII non-whitespace, non-hyphen characters.
        if ch <= "~" and ch > " " and ch != "-":
            out_chars.append(ch)
            out_map.append(i)
            prev_space = False
            i += 1
            continue

        # Drop soft hyphen (and optional line-break whitespace right after it).
        if ch == "\u00ad":
            i += 1
            while i < n and text[i] in " \t\r\n":
                i += 1
            continue

        # Normalize quote/dash/space characters.
        mapped = QUOTE_CHAR_DICT.get(ch, ch)
        if mapped == "":
            i += 1
            continue

        # De-hyphenate ONLY broken line-end word hyphens (preserves suspended
        # inline hyphens such as "Ein- und Ausfuhr"):
        #   "word-\nnext" -> "wordnext"
        #   "word¬\nnext" -> "wordnext"
        if mapped in {"-", "\u00ac"} and out_chars and out_chars[-1].isalpha():
            j = i + 1
            saw_newline = False
            while j < n and text[j] in " \t\r\n\u00a0":
                if text[j] in "\r\n":
                    saw_newline = True
                j += 1
            if saw_newline and j < n and text[j].isalpha():
                i = j
                continue

        if mapped == " " or mapped.isspace():
            if not prev_space:
                out_chars.append(" ")
                out_map.append(i)
                prev_space = True
            i += 1
            continue

        out_chars.append(mapped)
        out_map.append(i)
        prev_space = False
        i += 1

    if out_chars and out_chars[-1] == " ":
        out_chars.pop()
        out_map.pop()
    return "".join(out_chars), out_map


def fold_with_map(norm_text: str, norm_map: array) -> tuple[str, array]:
    """Fold long-s, ligatures, ß->ss, diacritics (NFKD), case, and punctuation."""
    out_chars: list[str] = []
    out_map = array("I")
    prev_space = True

    append_char = out_chars.append
    append_map = out_map.append
    for idx, ch in enumerate(norm_text):
        src_pos = norm_map[idx]
        if ch.isascii():
            if ch.isalnum():
                append_char(ch.lower())
                append_map(src_pos)
                prev_space = False
            elif not prev_space:
                append_char(" ")
                append_map(src_pos)
                prev_space = True
            continue
        if ch in HISTORICAL_FOLD_MAP:
            repl = HISTORICAL_FOLD_MAP[ch]
        else:
            decomp = unicodedata.normalize("NFKD", ch.lower())
            repl = "".join(c for c in decomp if not unicodedata.combining(c))
        for rc in repl:
            if rc.isalnum():
                append_char(rc)
                append_map(src_pos)
                prev_space = False
            elif not prev_space:
                append_char(" ")
                append_map(src_pos)
                prev_space = True

    if out_chars and out_chars[-1] == " ":
        out_chars.pop()
        out_map.pop()
    return "".join(out_chars), out_map


def compact_with_map(folded: str, folded_map: array) -> tuple[str, array]:
    chars: list[str] = []
    cmap = array("I")
    for idx, ch in enumerate(folded):
        if ch != " ":
            chars.append(ch)
            cmap.append(folded_map[idx])
    return "".join(chars), cmap


def ocr_compact_with_map(folded_compact: str) -> tuple[str, array]:
    """Apply Fraktur/OCR confusion folding strictly for fuzzy candidate seeding."""
    n = len(folded_compact)
    out: list[str] = []
    omap = array("I")
    append_out = out.append
    append_map = omap.append
    get_single = OCR_SINGLE_DICT.get
    i = 0
    while i < n:
        ch = folded_compact[i]
        if ch in OCR_MULTI_LEADS:
            matched = False
            for src, dst in OCR_MULTI_RULES:
                if folded_compact.startswith(src, i):
                    append_out(dst)
                    append_map(i)
                    i += len(src)
                    matched = True
                    break
            if matched:
                continue
        append_out(get_single(ch, ch))
        append_map(i)
        i += 1
    return "".join(out), omap


def fast_ocr_compact(folded_compact: str) -> str:
    """Fast C-level equivalent of ocr_compact_with_map(folded_compact)[0]."""
    return OCR_FAST_RE.sub(lambda m: OCR_FAST_MAP[m.group(0)], folded_compact)


def _fold_non_ascii_char(ch: str) -> str:
    if ch in HISTORICAL_FOLD_MAP:
        repl = HISTORICAL_FOLD_MAP[ch]
    else:
        decomp = unicodedata.normalize("NFKD", ch.lower())
        repl = "".join(c for c in decomp if not unicodedata.combining(c))
    return "".join(rc if rc.isalnum() else " " for rc in repl)


def normalize_text(text: str) -> str:
    """Fast C-level equivalent of normalize_with_map(text)[0]."""
    if "\u00ad" in text:
        text = SOFT_HYPHEN_RE.sub("", text)
    text = text.translate(QUOTE_TRANS_TABLE)
    if "\n" in text or "\r" in text:
        n = len(text)

        def _dehyph(match: re.Match[str]) -> str:
            s, e = match.span()
            if s > 0 and text[s - 1].isalpha() and e < n and text[e].isalpha():
                return ""
            return match.group(0)

        text = LINE_HYPHEN_RE.sub(_dehyph, text)
    return " ".join(text.split())


def fold_norm_text(norm_text: str) -> str:
    """Fast C-level equivalent of fold_with_map(norm_text, norm_map)[0]."""
    if norm_text.isascii():
        return " ".join(norm_text.translate(ASCII_FOLD_DICT).split())
    extra: dict[int, str] = {}
    for ch in set(norm_text):
        code = ord(ch)
        if code >= 128:
            repl = _NON_ASCII_FOLD_CACHE.get(code)
            if repl is None:
                repl = _fold_non_ascii_char(ch)
                _NON_ASCII_FOLD_CACHE[code] = repl
            extra[code] = repl
    if not extra:
        return " ".join(norm_text.translate(ASCII_FOLD_DICT).split())
    table = dict(ASCII_FOLD_DICT)
    table.update(extra)
    return " ".join(norm_text.translate(table).split())


def fold_text(text: str) -> str:
    return fold_norm_text(normalize_text(text))


def _iter_raw_files(
    raw_dir: Path,
    raw_subdirs: list[str] | None = None,
    max_file_mb: float | None = None,
) -> tuple[list[Path], int]:
    """Return sorted searchable raw file paths and count of files skipped by max_file_mb."""
    base = raw_dir.resolve()
    if raw_subdirs:
        roots: list[Path] = []
        for sub in raw_subdirs:
            cand = (base / sub).resolve()
            if cand != base and base not in cand.parents:
                raise ValueError(f"--raw-subdir escapes raw directory: {sub!r}")
            if not cand.is_dir():
                raise FileNotFoundError(f"--raw-subdir not found under raw/: {sub!r}")
            roots.append(cand)
    else:
        roots = [base]

    max_bytes = None if max_file_mb is None else int(max_file_mb * 1024 * 1024)
    seen: set[Path] = set()
    files: list[Path] = []
    skipped = 0
    for root in roots:
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            if path.suffix.lower() not in SUPPORTED_RAW_EXTS:
                continue
            if path.name.lower() in IGNORED_RAW_FILENAMES:
                continue
            resolved = path.resolve()
            if base not in resolved.parents:
                print(
                    f"Warning: skipping raw file whose resolved path escapes raw/: {path}",
                    file=sys.stderr,
                )
                continue
            if resolved in seen:
                continue
            seen.add(resolved)
            if max_bytes is not None and path.stat().st_size > max_bytes:
                skipped += 1
                continue
            files.append(path)
    files.sort()
    return files, skipped


def _split_clean_chunks(text: str, target_size: int = 32768) -> list[tuple[int, int]]:
    """Split text at whitespace boundaries that never interact with normalization."""
    n = len(text)
    if n == 0:
        return []
    spans: list[tuple[int, int]] = []
    pos = 0
    while pos < n:
        end = min(n, pos + target_size)
        if end < n:
            # Find a clean boundary: whitespace at end-1, non-space non-hyphen at end,
            # and preceding non-whitespace char is not a line-end/soft hyphen.
            found = -1
            hi = min(n, end + 8192)
            for i in range(end, hi):
                if (
                    text[i - 1].isspace()
                    and not text[i].isspace()
                    and text[i] not in HYPHEN_BOUNDARY_CHARS
                ):
                    j = i - 1
                    while j > pos and text[j].isspace():
                        j -= 1
                    if j >= pos and text[j] in HYPHEN_BOUNDARY_CHARS:
                        continue
                    found = i
                    break
            end = found if found != -1 else n
        spans.append((pos, end))
        pos = end
    return spans


def _build_raw_doc(rel_path: str, exact: str) -> RawDoc:
    spans = _split_clean_chunks(exact)
    if not spans:
        return RawDoc(rel_path=rel_path, exact=exact, norm="", folded="", folded_compact="")

    norm_parts: list[str] = []
    fold_parts: list[str] = []
    comp_parts: list[str] = []
    norm_s: list[int] = []
    norm_e: list[int] = []
    norm_idx: list[int] = []
    fold_s: list[int] = []
    fold_e: list[int] = []
    fold_idx: list[int] = []
    comp_s: list[int] = []
    comp_e: list[int] = []
    comp_idx: list[int] = []

    np = 0
    fp = 0
    cp = 0
    for ci, (es, ee) in enumerate(spans):
        chunk = exact[es:ee]
        cn = normalize_text(chunk)
        if cn:
            norm_s.append(np)
            np += len(cn)
            norm_e.append(np)
            norm_idx.append(ci)
            norm_parts.append(cn)
            np += 1  # single joining space
        cf = fold_norm_text(cn) if cn else ""
        if cf:
            fold_s.append(fp)
            fp += len(cf)
            fold_e.append(fp)
            fold_idx.append(ci)
            fold_parts.append(cf)
            fp += 1
        cc = cf.replace(" ", "") if cf else ""
        if cc:
            comp_s.append(cp)
            cp += len(cc)
            comp_e.append(cp)
            comp_idx.append(ci)
            comp_parts.append(cc)

    return RawDoc(
        rel_path=rel_path,
        exact=exact,
        norm=" ".join(norm_parts),
        folded=" ".join(fold_parts),
        folded_compact="".join(comp_parts),
        _chunk_exact_spans=spans,
        _chunk_norm_s=norm_s,
        _chunk_norm_e=norm_e,
        _chunk_fold_s=fold_s,
        _chunk_fold_e=fold_e,
        _chunk_comp_s=comp_s,
        _chunk_comp_e=comp_e,
        _chunk_norm_idx=norm_idx,
        _chunk_fold_idx=fold_idx,
        _chunk_comp_idx=comp_idx,
    )


def build_raw_index(
    raw_dir: Path,
    raw_subdirs: list[str] | None = None,
    max_file_mb: float | None = None,
) -> list[RawDoc]:
    base = raw_dir.resolve()
    files, _ = _iter_raw_files(base, raw_subdirs=raw_subdirs, max_file_mb=max_file_mb)
    docs: list[RawDoc] = []
    for path in files:
        exact = load_raw_text(path)
        docs.append(_build_raw_doc(path.relative_to(base).as_posix(), exact))
    return docs


def build_corpus_index(
    docs: list[RawDoc],
    raw_files_skipped: int = 0,
) -> CorpusIndex:
    word_docs: dict[str, list[int]] = defaultdict(list)
    for di, doc in enumerate(docs):
        if not doc.folded:
            continue
        wset = set(doc.folded.split(" "))
        for w in wset:
            if w:
                word_docs[w].append(di)

    ocr_word_docs_sets: dict[str, set[int]] = defaultdict(set)
    ocr_to_raw_words: dict[str, list[str]] = defaultdict(list)
    for w, doc_ids in word_docs.items():
        ow = fast_ocr_compact(w)
        ocr_word_docs_sets[ow].update(doc_ids)
        ocr_to_raw_words[ow].append(w)
    ocr_word_docs = {ow: sorted(ids) for ow, ids in ocr_word_docs_sets.items()}

    return CorpusIndex(
        docs=docs,
        word_docs=dict(word_docs),
        ocr_word_docs=ocr_word_docs,
        ocr_to_raw_words=dict(ocr_to_raw_words),
        raw_files_skipped=raw_files_skipped,
    )


def _slice_exact_snippet(doc: RawDoc, raw_s: int, raw_e: int) -> str:
    if not doc.exact or raw_s >= raw_e:
        return ""
    snippet = re.sub(r"\s+", " ", doc.exact[raw_s:raw_e]).strip()
    return snippet[:240] + ("..." if len(snippet) > 240 else "")


def _slice_snippet(doc: RawDoc, start: int, end: int, offset_map: array) -> str:
    if not doc.exact or len(offset_map) == 0 or start >= end:
        return ""
    s = max(0, min(start, len(offset_map) - 1))
    e = max(s, min(end - 1, len(offset_map) - 1))
    raw_s = offset_map[s]
    raw_e = min(len(doc.exact), offset_map[e] + 1)
    return _slice_exact_snippet(doc, raw_s, raw_e)


def _context_window(text: str, start: int, end: int, width: int) -> dict[str, Any]:
    """Keep offsets in extracted text, even for normalized or folded matches."""
    return {
        "start": start, "end": end,
        "before": text[max(0, start - width):start],
        "match": text[start:end] if end - start <= 240 else text[start:start + 120] + "…" + text[end - 120:end],
        "truncated": end - start > 240,
        "after": text[end:end + width],
    }


def format_diff_hint(raw_folded: str, quote_folded: str, max_items: int = 5) -> str:
    """Summarize character-level differences between matched raw text and quote."""
    sm = difflib.SequenceMatcher(None, raw_folded, quote_folded, autojunk=False)
    hints: list[str] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        r_part = raw_folded[i1:i2]
        q_part = quote_folded[j1:j2]
        if tag == "replace":
            hints.append(f"raw '{r_part}' vs quote '{q_part}'")
        elif tag == "delete":
            hints.append(f"missing in quote: '{r_part}'")
        elif tag == "insert":
            hints.append(f"extra in quote: '{q_part}'")
    if not hints:
        return ""
    if len(hints) > max_items:
        shown = "; ".join(hints[:max_items])
        return f"{shown}; ... (+{len(hints) - max_items} more)"
    return "; ".join(hints)


def _find_exact_or_folded_in_doc(
    doc: RawDoc,
    q_exact: str,
    q_norm: str,
    q_folded: str,
    min_pos: int = 0,
) -> tuple[str, int, int, str] | None:
    """Return (status, exact_start, exact_end, snippet) if matched in doc."""
    idx = doc.exact.find(q_exact, min_pos)
    if idx != -1:
        end = idx + len(q_exact)
        snippet = re.sub(r"\s+", " ", doc.exact[idx:end]).strip()
        return ("EXACT", idx, end, snippet[:240] + ("..." if len(snippet) > 240 else ""))

    if q_norm:
        pos = 0
        while True:
            idx = doc.norm.find(q_norm, pos)
            if idx == -1:
                break
            end_idx = idx + len(q_norm)
            raw_s, raw_e = doc.map_span_to_exact("norm", idx, end_idx)
            if raw_s >= min_pos:
                return ("NORMALIZED", raw_s, raw_e, _slice_exact_snippet(doc, raw_s, raw_e))
            pos = idx + 1

    if q_folded:
        pos = 0
        while True:
            idx = doc.folded.find(q_folded, pos)
            if idx == -1:
                break
            end_idx = idx + len(q_folded)
            raw_s, raw_e = doc.map_span_to_exact("folded", idx, end_idx)
            if raw_s >= min_pos:
                return ("FOLDED", raw_s, raw_e, _slice_exact_snippet(doc, raw_s, raw_e))
            pos = idx + 1

    return None


def _seed_positions_for_text(
    needle: str,
    haystack: str,
    k: int,
    stride: int,
    max_hits_per_kmer: int = 25,
    max_buckets: int = 5,
    min_bucket_hits: int = 1,
    return_counts: bool = False,
) -> list[int] | list[tuple[int, int]]:
    if len(needle) < k or not haystack:
        return []
    bucket_size = max(8, len(needle) // 5)
    buckets: Counter[int] = Counter()
    for i in range(0, len(needle) - k + 1, stride):
        gram = needle[i : i + k]
        pos = haystack.find(gram)
        hits = 0
        while pos != -1 and hits < max_hits_per_kmer:
            diag = pos - i
            buckets[diag // bucket_size] += 1
            pos = haystack.find(gram, pos + 1)
            hits += 1
    if not buckets:
        return []
    top = buckets.most_common(max_buckets)
    filtered = [(b * bucket_size, cnt) for b, cnt in top if cnt >= min_bucket_hits]
    if return_counts:
        return filtered if filtered else [(b * bucket_size, cnt) for b, cnt in top[:3]]
    if filtered:
        return [pos for pos, _ in filtered]
    return [b * bucket_size for b, _ in top[:3]]


def _char_overlap_upper_bound(cand: str, q_counts: Counter[str], q_len: int) -> float:
    """Fast admissible upper bound on SequenceMatcher.ratio() against any substring of cand."""
    if not cand or q_len == 0:
        return 0.0
    c_counts = Counter(cand)
    overlap = sum(min(c_counts[ch], q_cnt) for ch, q_cnt in q_counts.items())
    return (2.0 * overlap) / (overlap + q_len)


def _bigram_overlap_upper_bound_ok(
    cand: str, q_bigrams: Counter[str], q_len: int, min_ratio: float
) -> bool:
    """Exact admissible pruning bound using character bigram multiset overlap.

    For any substring s of cand with SequenceMatcher matched chars M and blocks B:
    if 2*M/(L+|s|) >= r, then M >= r*L/(2-r) and B <= 1 + 2*M*(1/r - 1). Since each
    block of length k yields k-1 disjoint matching bigrams, bigram overlap >= M - B
    >= M*(3 - 2/r) - 1. Only applies when r > 2/3.
    """
    if min_ratio <= 0.68 or q_len < 20 or len(cand) < 2:
        return True
    m_min = (min_ratio * q_len) / (2.0 - min_ratio)
    req_bigrams = m_min * (3.0 - 2.0 / min_ratio) - 1.5
    if req_bigrams <= 0:
        return True
    c_bigrams = Counter(cand[i : i + 2] for i in range(len(cand) - 1))
    overlap = 0
    for bg, q_cnt in q_bigrams.items():
        c_cnt = c_bigrams.get(bg, 0)
        if c_cnt:
            overlap += q_cnt if q_cnt < c_cnt else c_cnt
            if overlap >= req_bigrams:
                return True
    return False


def _refine_window(
    haystack: str,
    q_folded: str,
    q_counts: Counter[str],
    center_start: int,
    sm: difflib.SequenceMatcher[str],
    min_ratio: float,
    q_bigrams: Counter[str] | None = None,
) -> tuple[float, int, int, str]:
    q_len = len(q_folded)
    pad = max(14, q_len // 4 + 6)
    w_start = max(0, center_start - pad)
    w_end = min(len(haystack), center_start + q_len + pad)
    window = haystack[w_start:w_end]
    if _char_overlap_upper_bound(window, q_counts, q_len) < min_ratio:
        return 0.0, w_start, w_end, ""
    if q_bigrams is not None and not _bigram_overlap_upper_bound_ok(
        window, q_bigrams, q_len, min_ratio
    ):
        return 0.0, w_start, w_end, ""

    sm.set_seq1(window)
    blocks = [b for b in sm.get_matching_blocks() if b.size > 0]
    if not blocks:
        return 0.0, w_start, w_end, ""

    first, last = blocks[0], blocks[-1]
    est_s = max(0, first.a - first.b)
    est_e = min(len(window), last.a + last.size + (q_len - (last.b + last.size)))
    while est_s > 0 and window[est_s - 1] != " " and (first.a - est_s) <= 4:
        est_s -= 1
    while est_e < len(window) and window[est_e] != " " and (est_e - (last.a + last.size)) <= 4:
        est_e += 1
    while est_s < est_e and window[est_s] == " ":
        est_s += 1
    while est_e > est_s and window[est_e - 1] == " ":
        est_e -= 1

    refined = window[est_s:est_e]
    sm.set_seq1(refined)
    if sm.quick_ratio() < min_ratio:
        return 0.0, w_start + est_s, w_start + est_e, ""
    ratio = sm.ratio()
    return ratio, w_start + est_s, w_start + est_e, refined


def _compact_pos_to_folded_pos(doc: RawDoc, compact_pos: int) -> int:
    """Map an index in folded_compact approximately to folded via exact offset."""
    if not doc.compact_map or not doc.folded_map:
        return 0
    c_idx = max(0, min(compact_pos, len(doc.compact_map) - 1))
    target_exact = doc.compact_map[c_idx]
    lo, hi = 0, len(doc.folded_map) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if doc.folded_map[mid] < target_exact:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _dedupe_scored_positions(
    items: list[tuple[int, int]], min_sep: int
) -> list[tuple[int, int]]:
    """Deduplicate (pos, hits) keeping the highest hit count within min_sep."""
    if not items:
        return []
    kept: list[tuple[int, int]] = []
    for pos, hits in sorted(items, key=lambda pair: (-pair[1], pair[0])):
        if all(abs(pos - kp) >= min_sep for kp, _ in kept):
            kept.append((pos, hits))
    return kept


def _exact_candidate_doc_indices(
    q_words: list[str], docs: list[RawDoc], index: CorpusIndex | None
) -> list[int]:
    """Return doc indices that can possibly contain q_exact/q_norm/q_folded."""
    if index is None or len(q_words) < 3:
        return list(range(len(docs)))
    # Only interior words are guaranteed to be standalone whitespace-delimited tokens.
    interior = list(dict.fromkeys(q_words[1:-1]))
    postings = [index.word_docs.get(w) for w in interior]
    if any(p is None for p in postings):
        return []
    postings_nonnull = [p for p in postings if p is not None]
    postings_nonnull.sort(key=len)
    cands = set(postings_nonnull[0])
    for p in postings_nonnull[1:]:
        cands.intersection_update(p)
        if not cands:
            return []
    return sorted(cands)


def _fuzzy_candidate_docs(
    q_folded: str,
    q_words: list[str],
    docs: list[RawDoc],
    index: CorpusIndex | None,
) -> list[tuple[int, float]]:
    """Rank and filter candidate (doc_idx, score) pairs for FUZZY search."""
    if index is None or len(q_words) < 3:
        return [(i, 0.0) for i in range(len(docs))]

    q_ocr_counts: Counter[str] = Counter(fast_ocr_compact(w) for w in q_words if w)
    total_chars = sum(len(w) * cnt for w, cnt in q_ocr_counts.items())
    if total_chars == 0:
        return [(i, 0.0) for i in range(len(docs))]

    n_docs = len(docs)
    matched_chars: Counter[int] = Counter()
    idf_matched: defaultdict[int, float] = defaultdict(float)
    total_idf_weight = 0.0
    for ow, cnt in q_ocr_counts.items():
        posting = index.ocr_word_docs.get(ow)
        # Weight by char-length * IDF so stopwords (e.g. "de", "la", "the") cannot
        # drag dozens of unrelated volumes into FUZZY scanning.
        df = len(posting) if posting else 0
        idf = math.log((n_docs + 1.0) / (df + 0.5))
        w_idf = len(ow) * cnt * max(0.05, idf)
        total_idf_weight += w_idf
        if not posting:
            continue
        wlen = len(ow) * cnt
        for di in posting:
            matched_chars[di] += wlen
            idf_matched[di] += w_idf

    if not matched_chars or total_idf_weight <= 0.0:
        return [(i, 0.0) for i in range(len(docs))] if len(q_words) < 6 else []
    min_chars = 0.25 * total_chars
    min_idf = 0.22 * total_idf_weight
    ranked = [
        (di, idf_matched[di])
        for di, mc in matched_chars.items()
        if mc >= min_chars and idf_matched[di] >= min_idf
    ]
    if not ranked:
        # Keep top few docs under severe OCR corruption so near-misses remain visible.
        ranked = sorted(((di, idf_matched[di]) for di in matched_chars), key=lambda x: (-x[1], x[0]))[:3]
    else:
        ranked.sort(key=lambda x: (-x[1], x[0]))
        if len(ranked) > 15:
            ranked = ranked[:15]
    return ranked


def _find_whole_word(text: str, word: str) -> int:
    """Return index of first space-delimited occurrence of word in folded text, or -1."""
    w_len = len(word)
    t_len = len(text)
    pos = text.find(word)
    while pos != -1:
        left_ok = pos == 0 or text[pos - 1] == " "
        right_ok = pos + w_len == t_len or text[pos + w_len] == " "
        if left_ok and right_ok:
            return pos
        pos = text.find(word, pos + 1)
    return -1


def _best_fuzzy_across_docs(
    docs: list[RawDoc],
    q_folded: str,
    q_compact: str,
    q_counts: Counter[str],
    sm: difflib.SequenceMatcher[str],
    floor_ratio: float = 0.45,
    index: CorpusIndex | None = None,
) -> tuple[float, RawDoc | None, int, int, str]:
    """Find best fuzzy match across docs; similarity is always scored on folded text."""
    if not q_folded or not docs:
        return 0.0, None, 0, 0, ""

    qlen = len(q_folded)
    q_words = q_folded.split(" ") if q_folded else []
    q_bigrams = (
        Counter(q_folded[i : i + 2] for i in range(qlen - 1))
        if qlen >= 20
        else None
    )
    min_hits = 2 if qlen >= 25 else 1
    q_ocr = fast_ocr_compact(q_compact) if qlen >= 10 else ""
    min_sep = max(10, qlen // 5)

    cand_docs = _fuzzy_candidate_docs(q_folded, q_words, docs, index)
    doc_score_map = dict(cand_docs)

    strong_windows: list[tuple[int, float, int, int]] = []  # (hits, doc_score, doc_idx, pos)
    weak_windows: list[tuple[int, float, int, int]] = []

    refined_keys: set[tuple[int, int]] = set()
    if qlen >= 16:
        k = min(10, max(5, qlen // 5))
        # Cap seed probes at ~20 evenly spaced k-mers on long quotes.
        stride = max(2, k // 2, qlen // 20)
        k_ocr = min(10, max(5, len(q_ocr) // 5))
        stride_ocr = max(2, k_ocr // 2, len(q_ocr) // 20)
        best_ratio = 0.0
        best_doc: RawDoc | None = None
        best_s = 0
        best_e = 0
        best_refined = ""
        cur_floor = floor_ratio
        top_dscore = cand_docs[0][1] if cand_docs else 0.0
        # Evaluate top-ranked docs first; allow early stop only on near-exact hits (>= 0.99)
        # so multi-edition corpora always surface the highest-similarity witness.
        for doc_rank, (di, dscore) in enumerate(cand_docs):
            if (
                doc_rank >= 1
                and best_ratio >= 0.99
                and top_dscore > 0
                and dscore < 0.60 * top_dscore
            ):
                break
            doc = docs[di]
            if not doc.folded:
                continue
            scored: list[tuple[int, int]] = []
            for pos, cnt in _seed_positions_for_text(
                q_folded,
                doc.folded,
                k,
                stride,
                max_buckets=5,
                min_bucket_hits=min_hits,
                return_counts=True,
            ):
                scored.append((pos, cnt))
            ocr_hits = _seed_positions_for_text(
                q_ocr,
                doc.ocr_compact,
                k_ocr,
                stride_ocr,
                max_buckets=5,
                min_bucket_hits=min_hits,
                return_counts=True,
            )
            for ocr_pos, cnt in ocr_hits:
                scored.append((doc.ocr_pos_to_folded_pos(ocr_pos), cnt))
            doc_deduped = _dedupe_scored_positions(scored, min_sep=min_sep)
            doc_strong = [(pos, cnt) for pos, cnt in doc_deduped if cnt >= min_hits]
            if doc_strong:
                for pos, cnt in doc_strong:
                    strong_windows.append((cnt, dscore, di, pos))
                # Refine immediately on high-scoring top docs so cur_floor jumps before seeding weaker docs.
                if doc_rank < 3:
                    for _pos, _cnt in doc_strong[:3]:
                        refined_keys.add((di, _pos))
                        ratio, s, e, refined = _refine_window(
                            doc.folded,
                            q_folded,
                            q_counts,
                            _pos,
                            sm,
                            cur_floor,
                            q_bigrams=q_bigrams,
                        )
                        if ratio > best_ratio:
                            best_ratio = ratio
                            best_doc = doc
                            best_s = s
                            best_e = e
                            best_refined = refined
                            cur_floor = max(cur_floor, ratio)
            else:
                for pos, cnt in doc_deduped:
                    weak_windows.append((cnt, dscore, di, pos))
    else:
        best_ratio = 0.0
        best_doc = None
        best_s = 0
        best_e = 0
        best_refined = ""
        cur_floor = floor_ratio

    windows = strong_windows if strong_windows else weak_windows
    if not windows and qlen >= 10:
        for di, dscore in cand_docs:
            doc = docs[di]
            if not doc.folded:
                continue
            scored = list(
                _seed_positions_for_text(
                    q_folded, doc.folded, 4, 2, max_buckets=5, return_counts=True
                )
            )
            ocr_hits = _seed_positions_for_text(
                q_ocr, doc.ocr_compact, 4, 2, max_buckets=5, return_counts=True
            )
            for ocr_pos, cnt in ocr_hits:
                scored.append((doc.ocr_pos_to_folded_pos(ocr_pos), cnt))
            for pos, cnt in _dedupe_scored_positions(scored, min_sep=min_sep):
                windows.append((cnt, dscore, di, pos))

    windows.sort(key=lambda item: (-item[0], -item[1], item[2], item[3]))

    # Evaluate highest-seed-hit windows first so cur_floor jumps immediately on strong hits.
    for _hits, _dscore, di, c_start in windows:
        if (di, c_start) in refined_keys:
            continue
        doc = docs[di]
        ratio, s, e, refined = _refine_window(
            doc.folded, q_folded, q_counts, c_start, sm, cur_floor, q_bigrams=q_bigrams
        )
        if ratio > best_ratio:
            best_ratio = ratio
            best_doc = doc
            best_s = s
            best_e = e
            best_refined = refined
            cur_floor = max(cur_floor, ratio)

    # Short-quote token/word-window scan guarantees recall for 1-letter slips
    # such as "usado" vs "usudo" or "manohitra" vs "mifanohitra".
    span_n = len(q_words)
    if (span_n <= 3 or (not windows and qlen <= 32)) and best_ratio < 0.999:
        min_chars = max(1, qlen - max(3, qlen // 3))
        max_chars = qlen + max(3, qlen // 3)
        if span_n == 1 and index is not None:
            for cand, posting in index.word_docs.items():
                w_len = len(cand)
                if w_len < min_chars or w_len > max_chars:
                    continue
                if _char_overlap_upper_bound(cand, q_counts, qlen) < cur_floor:
                    continue
                sm.set_seq1(cand)
                if sm.quick_ratio() < cur_floor:
                    continue
                ratio = sm.ratio()
                if ratio > best_ratio:
                    doc = docs[posting[0]]
                    w_pos = _find_whole_word(doc.folded, cand)
                    if w_pos != -1:
                        best_ratio = ratio
                        best_doc = doc
                        best_s = w_pos
                        best_e = w_pos + w_len
                        best_refined = cand
                        cur_floor = max(cur_floor, ratio)
        elif index is not None and span_n >= 2:
            # Word-anchored scan for 2-3 word quotes: only inspect spans containing
            # at least one exact or OCR-folded token from the quote (avoids scanning
            # millions of unrelated word tuples across large corpora).
            q_ocr_words = {fast_ocr_compact(w) for w in q_words if w}
            long_ocr_words = {ow for ow in q_ocr_words if len(ow) >= 3}
            anchor_words = long_ocr_words if long_ocr_words else q_ocr_words
            anchor_raw_words: set[str] = set(q_words)
            anchor_docs: Counter[int] = Counter()
            for ow in anchor_words:
                posting = index.ocr_word_docs.get(ow)
                if posting:
                    anchor_raw_words.update(index.ocr_to_raw_words.get(ow, ()))
                    for di in posting:
                        anchor_docs[di] += 1
            if anchor_docs:
                # Prefer docs matching the most quote tokens first. When >12 docs
                # tie across the cutoff (e.g. a common stopword plus a typo'd word),
                # break ties using n-grams from unmatched tokens (or the quote).
                ranked_items = anchor_docs.most_common()
                if len(ranked_items) > 12 and ranked_items[11][1] == ranked_items[12][1]:
                    cutoff_cnt = ranked_items[11][1]
                    unmatched_words = [
                        w
                        for w in q_words
                        if w and fast_ocr_compact(w) not in index.ocr_word_docs
                    ]
                    if unmatched_words:
                        tie_grams = [
                            w[i : i + 3] if len(w) >= 3 else w
                            for w in unmatched_words
                            for i in range(max(1, len(w) - 2))
                        ]
                    else:
                        tie_grams = [
                            q_folded[i : i + 3] for i in range(max(1, qlen - 2))
                        ]
                    tie_grams = list(dict.fromkeys(tie_grams))[:24]
                    gram_scores: dict[int, int] = {
                        di: (
                            sum(1 for g in tie_grams if g in docs[di].folded)
                            if docs[di].folded
                            else 0
                        )
                        for di, cnt in ranked_items
                        if cnt == cutoff_cnt
                    }
                    ranked_items.sort(
                        key=lambda item: (
                            -item[1],
                            -gram_scores.get(item[0], 0),
                            -doc_score_map.get(item[0], 0.0),
                            item[0],
                        )
                    )
                anchor_doc_list = [di for di, _ in ranked_items[:12]]
                seen_spans: set[str] = set()
                for di in anchor_doc_list:
                    doc = docs[di]
                    if not doc.folded:
                        continue
                    words = doc.ensure_words()
                    n_words = len(words)
                    checked_idx: set[int] = set()
                    for wi, (w_tok, _ws, _we) in enumerate(words):
                        if w_tok not in anchor_raw_words:
                            continue
                        lo = max(0, wi - span_n + 1)
                        hi = min(n_words - span_n, wi)
                        for idx in range(lo, hi + 1):
                            if idx in checked_idx:
                                continue
                            checked_idx.add(idx)
                            w_start = words[idx][1]
                            w_end = words[idx + span_n - 1][2]
                            w_len = w_end - w_start
                            if w_len < min_chars or w_len > max_chars:
                                continue
                            cand = doc.folded[w_start:w_end]
                            if cand in seen_spans:
                                continue
                            seen_spans.add(cand)
                            if _char_overlap_upper_bound(cand, q_counts, qlen) < cur_floor:
                                continue
                            sm.set_seq1(cand)
                            if sm.quick_ratio() < cur_floor:
                                continue
                            ratio = sm.ratio()
                            if ratio > best_ratio:
                                best_ratio = ratio
                                best_doc = doc
                                best_s = w_start
                                best_e = w_end
                                best_refined = cand
                                cur_floor = max(cur_floor, ratio)
            else:
                # Fallback when every word in the 2-3 word quote had a non-OCR typo.
                grams = [q_folded[i : i + 3] for i in range(0, max(1, qlen - 2), 3)]
                scan_indices = (
                    [
                        di
                        for di, _ in cand_docs
                        if docs[di].folded and any(g in docs[di].folded for g in grams)
                    ]
                    if qlen >= 8
                    else [di for di, _ in cand_docs]
                )
                for di in scan_indices:
                    doc = docs[di]
                    words = doc.ensure_words()
                    for idx in range(0, len(words) - span_n + 1):
                        w_start = words[idx][1]
                        w_end = words[idx + span_n - 1][2]
                        w_len = w_end - w_start
                        if w_len < min_chars or w_len > max_chars:
                            continue
                        cand = doc.folded[w_start:w_end]
                        if _char_overlap_upper_bound(cand, q_counts, qlen) < cur_floor:
                            continue
                        sm.set_seq1(cand)
                        if sm.quick_ratio() < cur_floor:
                            continue
                        ratio = sm.ratio()
                        if ratio > best_ratio:
                            best_ratio = ratio
                            best_doc = doc
                            best_s = w_start
                            best_e = w_end
                            best_refined = cand
                            cur_floor = max(cur_floor, ratio)
        else:
            # No corpus index (single-doc caller) or 1-word fallback.
            if qlen >= 8:
                grams = [q_folded[i : i + 3] for i in range(0, qlen - 2, 3)]
                scan_indices = [
                    di
                    for di, _ in cand_docs
                    if docs[di].folded and any(g in docs[di].folded for g in grams)
                ]
            else:
                scan_indices = [di for di, _ in cand_docs]
            for di in scan_indices:
                doc = docs[di]
                words = doc.ensure_words()
                for idx in range(0, len(words) - span_n + 1):
                    w_start = words[idx][1]
                    w_end = words[idx + span_n - 1][2]
                    w_len = w_end - w_start
                    if w_len < min_chars or w_len > max_chars:
                        continue
                    cand = doc.folded[w_start:w_end]
                    if _char_overlap_upper_bound(cand, q_counts, qlen) < cur_floor:
                        continue
                    sm.set_seq1(cand)
                    if sm.quick_ratio() < cur_floor:
                        continue
                    ratio = sm.ratio()
                    if ratio > best_ratio:
                        best_ratio = ratio
                        best_doc = doc
                        best_s = w_start
                        best_e = w_end
                        best_refined = cand
                        cur_floor = max(cur_floor, ratio)

    return best_ratio, best_doc, best_s, best_e, best_refined


def best_fuzzy_in_doc(
    doc: RawDoc,
    q_folded: str,
    q_compact: str,
    q_counts: Counter[str],
    sm: difflib.SequenceMatcher[str],
    floor_ratio: float = 0.45,
) -> tuple[float, int, int, str]:
    """Find best fuzzy match in doc; similarity is always scored on folded text."""
    ratio, _doc, s, e, refined = _best_fuzzy_across_docs(
        [doc], q_folded, q_compact, q_counts, sm, floor_ratio=floor_ratio, index=None
    )
    return ratio, s, e, refined


def match_quote_text(
    quote: str,
    docs: list[RawDoc],
    threshold: float,
    index: CorpusIndex | None = None,
    *,
    spans: list[tuple[int, int]] | None = None,
) -> tuple[str, str | None, float | None, str | None, str | None, str | None]:
    """Match a single quote string against raw docs.

    Returns (status, matched_file, similarity, matched_snippet, diff_hint, note).
    If supplied, spans receives half-open offsets for the winning hit only.
    """
    if spans is None:
        spans = []
    else:
        spans.clear()
    q_exact = quote.strip()
    q_norm = normalize_text(q_exact)
    q_folded = fold_norm_text(q_norm)
    q_compact = q_folded.replace(" ", "")

    if not docs or not q_folded:
        return ("UNMATCHED", None, None, None, None, UNMATCHED_NOTE)

    q_words = q_folded.split(" ")
    exact_cand_indices = _exact_candidate_doc_indices(q_words, docs, index)

    # Tier 1: EXACT across candidate docs first (so an EXACT hit in doc2 beats FOLDED in doc1).
    for di in exact_cand_indices:
        doc = docs[di]
        idx = doc.exact.find(q_exact)
        if idx != -1:
            spans.append((idx, idx + len(q_exact)))
            snippet = re.sub(r"\s+", " ", doc.exact[idx : idx + len(q_exact)]).strip()
            return ("EXACT", doc.rel_path, 1.0, snippet[:240], None, None)

    # Tier 2: NORMALIZED across candidate docs.
    if q_norm:
        for di in exact_cand_indices:
            doc = docs[di]
            idx = doc.norm.find(q_norm)
            if idx != -1:
                spans.append(doc.map_span_to_exact("norm", idx, idx + len(q_norm)))
                snippet = _slice_exact_snippet(doc, *spans[0])
                return ("NORMALIZED", doc.rel_path, 1.0, snippet, None, None)

    # Tier 3: FOLDED across candidate docs (word boundaries preserved).
    for di in exact_cand_indices:
        doc = docs[di]
        idx = doc.folded.find(q_folded)
        if idx != -1:
            spans.append(doc.map_span_to_exact("folded", idx, idx + len(q_folded)))
            snippet = _slice_exact_snippet(doc, *spans[0])
            return ("FOLDED", doc.rel_path, 1.0, snippet, None, None)

    # Ellipsis-segmented fallback: match EVERY non-empty segment in order inside one doc.
    # Never silently drop short segments (such as numbers like "999").
    segments = [s.strip() for s in ELLIPSIS_SPLIT_RE.split(q_exact) if fold_text(s)]
    if len(segments) >= 2:
        seg_prepped = [
            (seg, normalize_text(seg), fold_text(seg)) for seg in segments
        ]
        if index is not None:
            seg_doc_set: set[int] | None = None
            for _seg, _sn, sf in seg_prepped:
                sw = sf.split(" ") if sf else []
                if len(sw) >= 3:
                    cur = set(_exact_candidate_doc_indices(sw, docs, index))
                    seg_doc_set = cur if seg_doc_set is None else (seg_doc_set & cur)
                    if not seg_doc_set:
                        break
            seg_indices = sorted(seg_doc_set) if seg_doc_set is not None else list(range(len(docs)))
        else:
            seg_indices = list(range(len(docs)))

        best_seg_rank = len(STATUS_ORDER)
        best_seg_hit: tuple[str, str, str, str] | None = None
        for di in seg_indices:
            doc = docs[di]
            segment_spans = []
            cur_pos = 0
            worst = "EXACT"
            first_snippet = ""
            max_gap = 0
            prev_end: int | None = None
            ok = True
            for seg, seg_norm, seg_folded in seg_prepped:
                seg_hit = _find_exact_or_folded_in_doc(
                    doc,
                    seg,
                    seg_norm,
                    seg_folded,
                    min_pos=cur_pos,
                )
                if seg_hit is None:
                    ok = False
                    break
                s_status, s_start, s_end, s_snip = seg_hit
                segment_spans.append((s_start, s_end))
                if prev_end is not None:
                    max_gap = max(max_gap, s_start - prev_end)
                prev_end = s_end
                if not first_snippet:
                    first_snippet = s_snip
                if STATUS_RANK[s_status] > STATUS_RANK[worst]:
                    worst = s_status
                cur_pos = s_end
            if ok and STATUS_RANK[worst] < best_seg_rank:
                spans[:] = segment_spans
                best_seg_rank = STATUS_RANK[worst]
                gap_note = f" (max gap: {max_gap} chars)" if max_gap > 500 else ""
                if max_gap > 2000:
                    gap_note = (
                        f" (WARNING: max gap {max_gap} chars between segments — verify continuity)"
                    )
                best_seg_hit = (
                    worst,
                    doc.rel_path,
                    first_snippet,
                    f"Matched all {len(segments)} ellipsis-separated segments in order{gap_note}.",
                )
        if best_seg_hit is not None:
            status, rel_path, snippet, note = best_seg_hit
            return (status, rel_path, 1.0, snippet, None, note)

    # Space-insensitive compact match: word boundaries differ, so report as FUZZY
    # with an explicit diff hint rather than hiding edits inside FOLDED.
    compact_hit: tuple[str, float, str, str, str, int, int] | None = None
    if len(q_compact) >= 12:
        for doc in docs:
            idx = doc.folded_compact.find(q_compact)
            if idx != -1:
                raw_s, raw_e = doc.map_span_to_exact("compact", idx, idx + len(q_compact))
                snippet = _slice_exact_snippet(doc, raw_s, raw_e)
                raw_folded_slice = fold_text(doc.exact[raw_s:raw_e])
                sim = difflib.SequenceMatcher(None, raw_folded_slice, q_folded, autojunk=False).ratio()
                diff_hint = format_diff_hint(raw_folded_slice, q_folded)
                note = "Matched only after removing spaces (check word boundaries / OCR split words)."
                compact_hit = (doc.rel_path, sim, snippet, diff_hint, note, raw_s, raw_e)
                break

    # Tier 4: FUZZY across all docs (reuse SequenceMatcher seq2 cache across all docs/windows).
    best_ratio = compact_hit[1] if compact_hit is not None else 0.0
    q_counts = Counter(q_folded)
    sm: difflib.SequenceMatcher[str] = difflib.SequenceMatcher(None, "", q_folded, autojunk=False)
    floor = max(0.45, best_ratio)
    cand_ratio, best_doc, best_s, best_e, best_refined = _best_fuzzy_across_docs(
        docs, q_folded, q_compact, q_counts, sm, floor_ratio=floor, index=index
    )
    if cand_ratio > best_ratio:
        best_ratio = cand_ratio
        best_span = (best_s, best_e)
    else:
        best_doc = None
        best_span = (0, 0)

    if compact_hit is not None and (best_doc is None or compact_hit[1] >= best_ratio):
        rel_path, sim, snippet, diff_hint, note, raw_s, raw_e = compact_hit
        spans.append((raw_s, raw_e))
        return ("FUZZY", rel_path, sim, snippet, diff_hint, note)

    if best_doc is not None and best_ratio >= threshold:
        spans.append(best_doc.map_span_to_exact("folded", *best_span))
        snippet = _slice_exact_snippet(best_doc, *spans[0])
        diff_hint = format_diff_hint(best_refined, q_folded)
        return ("FUZZY", best_doc.rel_path, best_ratio, snippet, diff_hint, None)

    near_note = UNMATCHED_NOTE
    if best_doc is not None and best_ratio >= 0.45:
        near_note = (
            f"{UNMATCHED_NOTE} "
            f"(Closest text fragment: {best_doc.rel_path}, similarity {best_ratio:.3f}.)"
        )
    return ("UNMATCHED", None, best_ratio if best_doc and best_ratio > 0 else None, None, None, near_note)


def check_draft_dir(
    draft_dir: Path,
    raw_dir: Path,
    min_len: int = 18,
    threshold: float = 0.80,
    raw_subdirs: list[str] | None = None,
    max_file_mb: float | None = None,
    context: int = 0,
) -> dict[str, Any]:
    if context < 0:
        raise ValueError("Context length must be nonnegative")
    base = raw_dir.resolve()
    files, raw_files_skipped = _iter_raw_files(
        base, raw_subdirs=raw_subdirs, max_file_mb=max_file_mb
    )
    docs = [_build_raw_doc(path.relative_to(base).as_posix(), load_raw_text(path)) for path in files]
    index = build_corpus_index(docs, raw_files_skipped=raw_files_skipped)
    occurrences = collect_draft_quotes(draft_dir, min_len=min_len)

    # Cache literal strings only. Normalizing keys can silently classify a
    # second spelling as EXACT merely because the first spelling matched.
    texts = {doc.rel_path: doc.exact for doc in docs} if context else {}
    cache: dict[str, MatchResult] = {}

    def evaluate(occ: QuoteOccurrence) -> MatchResult:
        key = occ.text.strip()
        if key not in cache:
            spans: list[tuple[int, int]] = []
            status, path, sim, snippet, hint, note = match_quote_text(
                key, docs, threshold=threshold, index=index, spans=spans
            )
            windows = []
            if context and path is not None:
                windows = [_context_window(texts[path], a, b, context) for a, b in spans]
            cache[key] = MatchResult(
                status=status, source_file=occ.source_file, location=occ.location, quote=occ.text,
                matched_file=path, similarity=sim, matched_snippet=snippet,
                diff_hint=hint, note=note, context=windows,
            )
        return cache[key]

    # Suppress nested inline quotes only inside matched blockquotes.
    matched_bq_ids = {
        occ.bq_id for occ in occurrences
        if occ.kind == "blockquote" and occ.bq_id is not None
        and evaluate(occ).status in {"EXACT", "NORMALIZED", "FOLDED"}
    }
    dedup: dict[str, MatchResult] = {}
    for occ in occurrences:
        if occ.parent_bq_id in matched_bq_ids or not occ.text.strip():
            continue
        key = occ.text.strip()
        if key not in dedup:
            result = evaluate(occ)
            result.source_file, result.location = occ.source_file, occ.location
            dedup[key] = result
        if occ.location not in dedup[key].locations:
            dedup[key].locations.append(occ.location)

    results = list(dedup.values())
    counts = {name: 0 for name in STATUS_ORDER}
    for item in results:
        counts[item.status] += 1

    settings: dict[str, Any] = {
        "min_len": min_len,
        "threshold": threshold,
    }
    if context:
        settings["context"] = context
    if raw_subdirs:
        settings["raw_subdirs"] = list(raw_subdirs)
    if max_file_mb is not None:
        settings["max_file_mb"] = max_file_mb

    report: dict[str, Any] = {
        "draft_dir": str(draft_dir),
        "raw_dir": str(raw_dir),
        "raw_text_files": len(docs),
        "settings": settings,
        "counts": counts,
        "total_distinct_quotes": len(results),
        "quotes": [r.to_dict() for r in results],
    }
    if raw_files_skipped:
        report["raw_files_skipped"] = raw_files_skipped
    return report


def _short(text: str, limit: int = 88) -> str:
    flat = re.sub(r"\s+", " ", text).strip()
    return flat if len(flat) <= limit else flat[: limit - 3] + "..."


def print_report(report: dict[str, Any]) -> None:
    print(f"=== Quote Check: {report['draft_dir']} ===")
    skipped = report.get("raw_files_skipped", 0)
    skipped_str = f", {skipped} skipped by --max-file-mb" if skipped else ""
    print(
        f"Raw dir: {report['raw_dir']} ({report['raw_text_files']} searchable text file(s){skipped_str}) | "
        f"min_len={report['settings']['min_len']} | threshold={report['settings']['threshold']:.2f}"
    )
    for item in report["quotes"]:
        status = item["status"]
        extra_locs = len(item.get("locations") or []) - 1
        loc = item["location"] + (f" (+{extra_locs} more)" if extra_locs > 0 else "")
        quote = _short(item["quote"])
        if status in {"EXACT", "NORMALIZED", "FOLDED"}:
            extra = f" | {item['note']}" if item["note"] else ""
            print(f"[{status:<10}] {loc} | \"{quote}\" -> {item['matched_file']}{extra}")
        elif status == "FUZZY":
            print(
                f"[{status:<10}] {loc} | sim={item['similarity']:.3f} | "
                f"\"{quote}\" -> {item['matched_file']}"
            )
            if item["matched_snippet"]:
                print(f"             raw : {_short(item['matched_snippet'], 120)}")
            if item["diff_hint"]:
                print(f"             diff: {item['diff_hint']}")
            if item["note"]:
                print(f"             note: {item['note']}")
        else:
            sim_str = f" (closest={item['similarity']:.3f})" if item["similarity"] is not None else ""
            print(f"[{status:<10}] {loc}{sim_str} | \"{quote}\"")
            if item["note"]:
                print(f"             note: {item['note']}")

        for window in item.get("context", []):
            start, end = window["start"], window["end"]
            display = " | ".join(json.dumps(window[field], ensure_ascii=False)
                                 for field in ("before", "match", "after"))
            suffix = " (middle of match shortened)" if window["truncated"] else ""
            print(f"             text [{start}:{end}] {display}{suffix}")

    counts = report["counts"]
    print(
        "Summary: "
        + ", ".join(f"{name}={counts[name]}" for name in STATUS_ORDER)
        + f" (total={report['total_distinct_quotes']})"
    )
    if counts["UNMATCHED"] > 0:
        print(
            "Note: UNMATCHED means not found in searchable text files under raw/; "
            "image-only PDFs/scans must still be inspected visually."
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check quoted passages in Hidden History draft directories against raw/ text files."
    )
    parser.add_argument(
        "draft_dirs",
        nargs="+",
        help="One or more draft directories (e.g., workspace/<slug>/drafts).",
    )
    parser.add_argument(
        "--raw",
        dest="raw_dir",
        default=None,
        help="Raw directory to compare against (single draft_dir only; defaults to sibling ../raw/).",
    )
    parser.add_argument(
        "--raw-subdir",
        dest="raw_subdirs",
        action="append",
        default=None,
        help="Optional subdirectory under raw/ to search (repeatable; single draft_dir only).",
    )
    parser.add_argument(
        "--max-file-mb",
        dest="max_file_mb",
        type=float,
        default=None,
        help="Optional maximum raw file size in MiB to index (default: unlimited).",
    )
    parser.add_argument(
        "--min-len",
        type=int,
        default=18,
        help="Minimum quote length in characters to check (default: 18).",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.80,
        help="Minimum similarity ratio for FUZZY matches (default: 0.80).",
    )
    parser.add_argument(
        "--json",
        dest="json_out",
        default=None,
        help="Optional path to write JSON results.",
    )
    parser.add_argument(
        "--context", type=int, default=0, metavar="N",
        help="Show N extracted characters before and after each matching span (default 0).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any quote is FUZZY or UNMATCHED (default exits 0 in advisory mode).",
    )
    args = parser.parse_args(argv)

    if args.raw_dir is not None and len(args.draft_dirs) > 1:
        print("Error: --raw may only be used with a single draft_dir.", file=sys.stderr)
        return 2
    if args.raw_subdirs and len(args.draft_dirs) > 1:
        print("Error: --raw-subdir may only be used with a single draft_dir.", file=sys.stderr)
        return 2
    if args.max_file_mb is not None and not (math.isfinite(args.max_file_mb) and args.max_file_mb > 0):
        print("Error: --max-file-mb must be a finite number > 0.", file=sys.stderr)
        return 2
    if not (0.0 <= args.threshold <= 1.0):
        print("Error: --threshold must be between 0.0 and 1.0.", file=sys.stderr)
        return 2
    if args.min_len < 1:
        print("Error: --min-len must be >= 1.", file=sys.stderr)
        return 2

    reports: list[dict[str, Any]] = []
    totals = Counter()

    for raw_draft_arg in args.draft_dirs:
        draft_dir = Path(raw_draft_arg)
        if not draft_dir.is_dir():
            print(f"Error: draft directory not found: {draft_dir}", file=sys.stderr)
            return 2
        raw_dir = Path(args.raw_dir) if args.raw_dir is not None else draft_dir.resolve().parent / "raw"
        if not raw_dir.is_dir():
            print(
                f"Error: raw directory not found: {raw_dir} (pass --raw explicitly).",
                file=sys.stderr,
            )
            return 2
        try:
            report = check_draft_dir(
                draft_dir,
                raw_dir,
                min_len=args.min_len,
                threshold=args.threshold,
                raw_subdirs=args.raw_subdirs,
                max_file_mb=args.max_file_mb,
                context=args.context,
            )
        except (ValueError, FileNotFoundError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        reports.append(report)
        totals.update(report["counts"])
        print_report(report)

    summary = {name: totals[name] for name in STATUS_ORDER}
    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema_version": 1,
            "strict": args.strict,
            "summary": summary,
            "reports": reports,
        }
        out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if args.strict and (summary["FUZZY"] > 0 or summary["UNMATCHED"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
