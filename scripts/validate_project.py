#!/usr/bin/env python3
"""Validate Hidden History project packages (drafts and published projects).

Checks enforced per AGENTS.md, WORKFLOW.md, and METHODOLOGY.md:
1. YAML syntax and required schema fields for meta.yaml, sources.yaml, claims.yaml
2. Weakest-core-claim consistency for verification_status and confidence_tier
3. Tier 4 baseline gate (Tier 4 / M## mainstream sources disallowed in claims.yaml supporting_sources)
4. Citation link integrity across manuscripts/*.md, README.md, translations/*.md, sources.md, sources.yaml, claims.yaml
5. Archival persistence (persistent_id or snapshot_url + accessed_date) and bare root-URL warnings for online sources
6. Status, tier, finding type, and disclaimer alignment across README.md and manuscripts/*.md
7. Evidence attribution completeness (evidence/ATTRIBUTION.md)
8. Published-mode gates: VERIFICATION_REPORT.md (clean PASS), CHANGELOG.md, cross-company models
9. Optional post-PASS parity check against workspace/<slug>/drafts/ (--compare-draft)
10. Private-file leak checks (local filesystem paths and git tracking of workspace/plans/HAR)
"""

from __future__ import annotations

import argparse
from collections import Counter
import difflib
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import yaml

VALID_FINDING_TYPES = {"Type A", "Type B", "Type C"}
VALID_NARRATIVE_TARGETS = {"popular_reference", "official_or_textbook", "academic_consensus"}
VALID_VERIFICATION_STATUSES = {
    "author-claimed",
    "ai-independently-verified",
    "contested",
    "retracted",
}
PUBLISHED_VERIFICATION_STATUSES = {"ai-independently-verified", "contested", "retracted"}
VALID_CONFIDENCE_TIERS = {
    "DIRECT-PRIMARY",
    "CORROBORATED-SYNTHESIS",
    "PROVISIONAL-HYPOTHESIS",
}
CONFIDENCE_RANK = {
    "PROVISIONAL-HYPOTHESIS": 1,
    "CORROBORATED-SYNTHESIS": 2,
    "DIRECT-PRIMARY": 3,
}
STATUS_RANK = {
    "retracted": 0,
    "author-claimed": 1,
    "contested": 2,
    "ai-independently-verified": 3,
}
VALID_TIERS = {"Tier 1", "Tier 2", "Tier 3", "Tier 4"}
VALID_INSPECTION_LEVELS = {"full_text", "excerpt", "abstract_only", "metadata_only"}

SOURCE_ID_RE = re.compile(r"^(P|S|M)\d{2,}$")
CLAIM_ID_RE = re.compile(r"^C\d{2,}$")
# Matches [P01] and grouped or located forms such as [P01, S02] and [P01, Art. 3; P02]
SOURCE_CITE_GROUP_RE = re.compile(r"\[((?:P|S|M)\d{2,}\b[^\[\]\n]*)\]")
SOURCE_ID_TOKEN_RE = re.compile(r"\b(?:P|S|M)\d{2,}\b")
STANDALONE_SOURCE_CITE_RE = re.compile(r"^\[(?:P|S|M)\d{2,}\b[^\[\]\n]*\]$")
# Matches `C01`, (C01) and lists or ranges such as (C01, C02) and `C01–C03`
CLAIM_CITE_GROUP_RE = re.compile(r"(?:`|\()(C\d{2,}(?:\s*[,;&–-]\s*C\d{2,})*)(?:`|\))")
CLAIM_ID_TOKEN_RE = re.compile(r"\bC\d{2,}\b")
SOURCES_MD_HEADING_RE = re.compile(r"^###\s+`\[((?:P|S|M)\d{2,})\]`", re.MULTILINE)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
REF_LINK_DEF_RE = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s+\S+.*$", re.MULTILINE)
MD_INLINE_LINK_RE = re.compile(
    r"!?\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\]\((?:[^()\n]|\([^()\n]*\))*\)"
)
MD_REF_LINK_RE = re.compile(r"!?\[([^\[\]\n]*)\]\[([^\[\]\n]*)\]")
INLINE_CODE_RE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1")

COMPANY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("google", re.compile(r"\b(google|gemini|palm|gemma)\b", re.IGNORECASE)),
    ("anthropic", re.compile(r"\b(anthropic|claude)\b", re.IGNORECASE)),
    ("openai", re.compile(r"\b(openai|gpt|chatgpt|o1|o3|o4)\b", re.IGNORECASE)),
    ("meta", re.compile(r"\b(meta|llama)\b", re.IGNORECASE)),
    ("mistral", re.compile(r"\b(mistral|mixtral)\b", re.IGNORECASE)),
    ("xai", re.compile(r"\b(xai|x\.ai|grok)\b", re.IGNORECASE)),
    ("deepseek", re.compile(r"\b(deepseek)\b", re.IGNORECASE)),
    ("alibaba", re.compile(r"\b(alibaba|qwen)\b", re.IGNORECASE)),
    ("cohere", re.compile(r"\b(cohere|command\s*r)\b", re.IGNORECASE)),
]

# Everything a published package may contain; working material must stay in workspace/
PUBLISHED_ROOT_FILES = {
    "README.md",
    "meta.yaml",
    "sources.yaml",
    "sources.md",
    "claims.yaml",
    "VERIFICATION_REPORT.md",
    "CHANGELOG.md",
}
PUBLISHED_MARKDOWN_DIRS = {"manuscripts", "translations"}
MANUSCRIPT_ALLOWED_SUFFIXES = {".md", ".tex", ".pdf"}

VERDICT_LINE_RE = re.compile(r"\*\*Final Verdict:\*\*[ \t]*(.*)")
VERIFIER_MODEL_LINE_RE = re.compile(r"\*\*Verifier Model(?:\(s\))?:\*\*[ \t]*(.*)")
FAIL_CELL_RE = re.compile(r"\|[ \t]*[*`]*FAIL[*`]*[ \t]*(?=\|)")

# Draft wording that would be false in a published project
UNAUDITED_WORDING_RE = re.compile(
    r"author-claimed|not\W{1,6}(?:yet\W{1,6})?been\W{1,6}audited|not\W{1,6}yet\W{1,6}(?:been\W{1,6})?verified",
    re.IGNORECASE,
)
PENDING_TEXT_RE = re.compile(r"^\s*(?:pending|populated during stage 5)\b", re.IGNORECASE)
PLACEHOLDER_PID_RE = re.compile(
    r"^(?:tbd|todo|pending|none|n/a|na|null|nil|placeholder|unknown|tba|fixme|xxx|\?+|-+|—+|\.{2,}|<.*>|\[.*\])$",
    re.IGNORECASE,
)

LOCAL_PATH_PATTERNS = [
    re.compile(r"/Users/[^\s\"'`)]+"),
    re.compile(r"/home/[^\s\"'`)]+"),
    re.compile(r"[A-Za-z]:\\[^\s\"'`)]+"),
    re.compile(r"\bhuman_action_requests\.md\b"),
]

ALLOWED_META_POST_PASS_KEYS = {
    "verification_status",
    "version",
    "published_date",
    "last_verified",
    "verification_summary",
    "ai_provenance",
}
ALLOWED_CLAIM_POST_PASS_KEYS = {
    "verification_status",
    "verifier_notes",
}


@dataclass
class ValidationResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0


def is_valid_iso_date(value: Any) -> bool:
    if isinstance(value, date):
        return True
    if not isinstance(value, str) or not DATE_RE.match(value.strip()):
        return False
    try:
        date.fromisoformat(value.strip())
        return True
    except ValueError:
        return False


def is_placeholder_persistent_id(value: Any) -> bool:
    """Return True if persistent_id is an obvious placeholder string."""
    if not isinstance(value, str):
        return False
    stripped = value.strip()
    if not stripped:
        return False
    return bool(PLACEHOLDER_PID_RE.fullmatch(stripped))


def is_generic_root_url(url: str) -> bool:
    """Return True if an http(s) URL has a bare root path ('' or '/') with no query or fragment."""
    parsed = urlsplit(url.strip())
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.netloc:
        return False
    return parsed.path in {"", "/"} and not parsed.query and not parsed.fragment


def is_tier4_source(src: dict[str, Any]) -> bool:
    """Return True if a source registry entry represents a Tier 4 mainstream baseline."""
    sid = src.get("id")
    return (
        src.get("tier") == "Tier 4"
        or src.get("category") == "mainstream_baseline"
        or (isinstance(sid, str) and sid.startswith("M"))
    )


def collect_tier4_sources(sources_data: dict[str, Any] | None) -> set[str]:
    """Collect all source IDs classified as Tier 4 / mainstream baseline."""
    tier4: set[str] = set()
    if not isinstance(sources_data, dict):
        return tier4
    sources = sources_data.get("sources")
    if not isinstance(sources, list):
        return tier4
    for src in sources:
        if not isinstance(src, dict):
            continue
        sid = src.get("id")
        if isinstance(sid, str) and is_tier4_source(src):
            tier4.add(sid)
    return tier4


def strip_fenced_code_blocks(text: str) -> str:
    """Remove fenced code blocks (``` or ~~~) while preserving line positions."""
    out_lines: list[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines():
        if fence_char is None:
            m = FENCE_OPEN_RE.match(line)
            if m:
                marker, rest = m.group(1), m.group(2)
                # CommonMark: backtick fence info strings cannot contain backticks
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


def extract_source_citations(text: str) -> list[str]:
    """Extract [P##]/[S##]/[M##] citation IDs from markdown, ignoring code blocks and markdown links."""
    cleaned = strip_fenced_code_blocks(text)

    # Collect defined markdown reference link labels (case-insensitive) and drop definition lines
    ref_labels = {m.group(1).strip().lower() for m in REF_LINK_DEF_RE.finditer(cleaned)}
    cleaned = REF_LINK_DEF_RE.sub("", cleaned)

    # Strip inline code spans except single-backtick citations like `[P01]`, `[P01, p. 3]` or `[P01; S02]`
    def _replace_inline_code(match: re.Match[str]) -> str:
        ticks, body = match.group(1), match.group(2)
        if len(ticks) == 1 and STANDALONE_SOURCE_CITE_RE.fullmatch(body.strip()):
            return match.group(0)
        return ""

    cleaned = INLINE_CODE_RE.sub(_replace_inline_code, cleaned)

    # Strip inline markdown links and images: [label](url), ![alt](url)
    cleaned = MD_INLINE_LINK_RE.sub("", cleaned)

    # Strip reference-style markdown links: [label][ref], [label][]
    def _replace_ref_link(match: re.Match[str]) -> str:
        label_part = match.group(2)
        if label_part == "" or label_part.strip().lower() in ref_labels:
            return ""
        if not SOURCE_ID_RE.fullmatch(label_part.strip()):
            return ""
        return match.group(0)

    cleaned = MD_REF_LINK_RE.sub(_replace_ref_link, cleaned)

    seen_order = dict.fromkeys(
        sid
        for group in SOURCE_CITE_GROUP_RE.findall(cleaned)
        for sid in SOURCE_ID_TOKEN_RE.findall(group)
        if sid.lower() not in ref_labels
    )
    return list(seen_order)


def extract_claim_citations(text: str) -> list[str]:
    """Extract C## claim IDs cited as `C01`, (C01) or in lists and ranges, ignoring fenced code blocks."""
    cleaned = strip_fenced_code_blocks(text)
    return list(
        dict.fromkeys(cid for group in CLAIM_CITE_GROUP_RE.findall(cleaned) for cid in CLAIM_ID_TOKEN_RE.findall(group))
    )


def _mentions_filename(text: str, candidate: str) -> bool:
    """Return True if candidate filename/path appears as a distinct token in text."""
    pattern = rf"(?<![A-Za-z0-9_.-]){re.escape(candidate)}(?![A-Za-z0-9_-]|\.[A-Za-z0-9_-])"
    return re.search(pattern, text) is not None


def infer_company(model_str: str) -> str | None:
    for company, pattern in COMPANY_PATTERNS:
        if pattern.search(model_str):
            return company
    return None


def load_yaml(path: Path, result: ValidationResult) -> Any | None:
    if not path.exists():
        result.error(f"Missing required file: {path.name}")
        return None
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        result.error(f"YAML syntax error in {path.name}: {exc}")
        return None
    if not isinstance(data, dict):
        result.error(f"{path.name} must parse to a YAML mapping/object.")
        return None
    return data


def expected_slug_for_dir(project_dir: Path, mode: str) -> str:
    resolved = project_dir.resolve()
    if mode == "draft" and resolved.name == "drafts":
        return resolved.parent.name
    return resolved.name


def validate_meta(
    meta: dict[str, Any],
    project_dir: Path,
    mode: str,
    result: ValidationResult,
    expected_slug: str | None = None,
) -> None:
    required_top = [
        "slug",
        "title",
        "subtitle",
        "finding_type",
        "narrative_target",
        "verification_status",
        "confidence_tier",
        "regions",
        "countries_modern",
        "time_period",
        "languages",
        "tags",
        "version",
        "published_date",
        "last_verified",
        "verification_summary",
        "ai_provenance",
        "summary",
    ]
    for key in required_top:
        if key not in meta:
            result.error(f"meta.yaml missing required key: '{key}'")

    slug = meta.get("slug")
    if not isinstance(slug, str) or not re.match(r"^-?\d{3,4}-[a-z0-9-]+$", slug):
        result.error(f"meta.yaml 'slug' must follow '<year>-<lowercase-kebab>' format; got {slug!r}")
    else:
        target_slug = expected_slug or expected_slug_for_dir(project_dir, mode)
        if slug != target_slug:
            result.error(f"meta.yaml slug '{slug}' does not match directory slug '{target_slug}'")

    for str_field in ("title", "subtitle", "version", "verification_summary", "summary"):
        val = meta.get(str_field)
        if not isinstance(val, str) or not val.strip():
            result.error(f"meta.yaml '{str_field}' must be a non-empty string")

    if meta.get("finding_type") not in VALID_FINDING_TYPES:
        result.error(
            f"meta.yaml 'finding_type' must be one of {sorted(VALID_FINDING_TYPES)}; got {meta.get('finding_type')!r}"
        )
    if meta.get("narrative_target") not in VALID_NARRATIVE_TARGETS:
        result.error(
            f"meta.yaml 'narrative_target' must be one of {sorted(VALID_NARRATIVE_TARGETS)}; got {meta.get('narrative_target')!r}"
        )

    status = meta.get("verification_status")
    if status not in VALID_VERIFICATION_STATUSES:
        result.error(
            f"meta.yaml 'verification_status' must be one of {sorted(VALID_VERIFICATION_STATUSES)}; got {status!r}"
        )
    elif mode == "published" and status not in PUBLISHED_VERIFICATION_STATUSES:
        result.error(
            f"Published project cannot have verification_status '{status}' (must pass independent review first)"
        )
    elif mode == "draft" and status != "author-claimed":
        result.warn(f"Draft meta.yaml has verification_status '{status}' (normally 'author-claimed')")

    if meta.get("confidence_tier") not in VALID_CONFIDENCE_TIERS:
        result.error(
            f"meta.yaml 'confidence_tier' must be one of {sorted(VALID_CONFIDENCE_TIERS)}; got {meta.get('confidence_tier')!r}"
        )

    for list_field in ("regions", "countries_modern", "tags"):
        val = meta.get(list_field)
        if not isinstance(val, list) or not val or not all(isinstance(x, str) and x.strip() for x in val):
            result.error(f"meta.yaml '{list_field}' must be a non-empty list of strings")

    tp = meta.get("time_period")
    if not isinstance(tp, dict):
        result.error("meta.yaml 'time_period' must be a mapping with start_year, end_year, label")
    else:
        for yr_key in ("start_year", "end_year"):
            if not isinstance(tp.get(yr_key), int):
                result.error(f"meta.yaml time_period.{yr_key} must be an integer")
        if (
            isinstance(tp.get("start_year"), int)
            and isinstance(tp.get("end_year"), int)
            and tp["start_year"] > tp["end_year"]
        ):
            result.error("meta.yaml time_period.start_year cannot exceed end_year")
        if not isinstance(tp.get("label"), str) or not tp["label"].strip():
            result.error("meta.yaml time_period.label must be a non-empty string")

    langs = meta.get("languages")
    if not isinstance(langs, dict):
        result.error("meta.yaml 'languages' must be a mapping")
    else:
        for sub in ("manuscripts", "primary_sources", "secondary_sources"):
            val = langs.get(sub)
            if not isinstance(val, list) or (sub != "secondary_sources" and not val):
                result.error(f"meta.yaml languages.{sub} must be a list" + (" (non-empty)" if sub != "secondary_sources" else ""))
        if isinstance(langs.get("manuscripts"), list) and "en" not in langs["manuscripts"]:
            result.error("meta.yaml languages.manuscripts must include 'en'")

    prov = meta.get("ai_provenance")
    if not isinstance(prov, dict):
        result.error("meta.yaml 'ai_provenance' must be a mapping with drafting_models and verifier_models")
    else:
        drafting = prov.get("drafting_models")
        verifiers = prov.get("verifier_models")
        if not isinstance(drafting, list) or not drafting or not all(isinstance(x, str) and x.strip() for x in drafting):
            result.error("meta.yaml ai_provenance.drafting_models must be a non-empty list of model names")
        if not isinstance(verifiers, list):
            result.error("meta.yaml ai_provenance.verifier_models must be a list")
        if mode == "published":
            if not isinstance(verifiers, list) or not verifiers:
                result.error("Published meta.yaml must record non-empty ai_provenance.verifier_models")
            elif isinstance(drafting, list) and drafting:
                draft_companies = {infer_company(m) for m in drafting}
                verify_companies = {infer_company(m) for m in verifiers}
                if None in draft_companies or None in verify_companies:
                    result.error(
                        "Cannot confirm that drafting and verifier models come from different companies; include "
                        "explicit company names (e.g., 'Google Gemini ...', 'Anthropic Claude ...') or extend COMPANY_PATTERNS"
                    )
                known_overlap = (draft_companies & verify_companies) - {None}
                if known_overlap:
                    result.error(
                        f"Independent verifier rule violated: drafting_models and verifier_models share company {sorted(known_overlap)}"
                    )

    if mode == "published":
        if not is_valid_iso_date(meta.get("published_date")):
            result.error("Published meta.yaml must have a valid YYYY-MM-DD 'published_date'")
        if not is_valid_iso_date(meta.get("last_verified")):
            result.error("Published meta.yaml must have a valid YYYY-MM-DD 'last_verified'")
        for date_field in ("published_date", "last_verified"):
            val = meta.get(date_field)
            # One day of slack covers time zones
            if is_valid_iso_date(val) and date.fromisoformat(str(val).strip()) > date.today() + timedelta(days=1):
                result.error(f"Published meta.yaml '{date_field}' is in the future: {val}")
        if str(meta.get("version", "")).startswith("0."):
            result.error(f"Published meta.yaml 'version' must be 1.0.0 or later; got {meta.get('version')!r}")
        if PENDING_TEXT_RE.search(str(meta.get("verification_summary", ""))):
            result.error("Published meta.yaml 'verification_summary' still says that the review is pending")


def validate_sources(
    sources_data: dict[str, Any],
    narrative_target: str | None,
    result: ValidationResult,
) -> set[str]:
    sources = sources_data.get("sources")
    if not isinstance(sources, list) or not sources:
        result.error("sources.yaml must contain a non-empty 'sources' list")
        return set()

    required_keys = [
        "id",
        "tier",
        "type",
        "title",
        "author_or_issuer",
        "date",
        "language",
        "repository",
        "call_number_or_locator",
        "canonical_url",
        "persistent_id",
        "snapshot_url",
        "accessed_date",
        "license_status",
        "inspection_level",
        "ocr_or_scan_checked",
        "notes",
    ]

    seen_ids: set[str] = set()
    has_primary = False
    has_mainstream = False
    has_secondary = False

    for idx, src in enumerate(sources):
        if not isinstance(src, dict):
            result.error(f"sources.yaml entry #{idx + 1} must be a mapping")
            continue
        sid = src.get("id")
        if not isinstance(sid, str) or not SOURCE_ID_RE.match(sid):
            result.error(f"sources.yaml entry #{idx + 1} has invalid id {sid!r} (expected P##, S##, or M##)")
            continue
        if sid in seen_ids:
            result.error(f"sources.yaml has duplicate source id '{sid}'")
        seen_ids.add(sid)

        for key in required_keys:
            if key not in src:
                result.error(f"sources.yaml [{sid}] missing required key '{key}'")

        tier = src.get("tier")
        if tier not in VALID_TIERS:
            result.error(f"sources.yaml [{sid}] invalid tier {tier!r}")
        else:
            if sid.startswith("P"):
                has_primary = True
                if tier not in {"Tier 1", "Tier 2"}:
                    result.error(f"sources.yaml [{sid}] has P-prefix but tier is {tier!r} (expected Tier 1 or Tier 2)")
            elif sid.startswith("S"):
                has_secondary = True
                if tier != "Tier 3":
                    result.error(f"sources.yaml [{sid}] has S-prefix but tier is {tier!r} (expected Tier 3)")
            elif sid.startswith("M"):
                has_mainstream = True
                if tier != "Tier 4":
                    result.error(f"sources.yaml [{sid}] has M-prefix but tier is {tier!r} (expected Tier 4)")

        for req_str in ("type", "title", "author_or_issuer", "language", "repository", "license_status", "notes"):
            val = src.get(req_str)
            if not isinstance(val, str) or not val.strip():
                result.error(f"sources.yaml [{sid}] '{req_str}' must be a non-empty string")

        date_val = src.get("date")
        if date_val is None or str(date_val).strip() == "":
            result.error(f"sources.yaml [{sid}] 'date' must be non-empty")

        insp = src.get("inspection_level")
        if insp not in VALID_INSPECTION_LEVELS:
            result.error(
                f"sources.yaml [{sid}] 'inspection_level' must be one of {sorted(VALID_INSPECTION_LEVELS)}; got {insp!r}"
            )

        if not isinstance(src.get("ocr_or_scan_checked"), bool):
            result.error(f"sources.yaml [{sid}] 'ocr_or_scan_checked' must be a boolean")

        url = src.get("canonical_url")
        pid = src.get("persistent_id")
        snap = src.get("snapshot_url")
        pid_is_placeholder = is_placeholder_persistent_id(pid)
        if pid_is_placeholder:
            result.error(
                f"sources.yaml [{sid}] 'persistent_id' contains a placeholder value {pid!r}; "
                "use a real persistent identifier or set it to null"
            )
        if isinstance(url, str) and url.strip():
            url_str = url.strip()
            if not url_str.startswith(("http://", "https://")):
                result.error(f"sources.yaml [{sid}] canonical_url must start with http:// or https://")
            else:
                is_primary_or_secondary = (not is_tier4_source(src)) and (
                    sid.startswith(("P", "S"))
                    or tier in {"Tier 1", "Tier 2", "Tier 3"}
                    or src.get("category") in {"primary", "secondary"}
                )
                if is_primary_or_secondary and is_generic_root_url(url_str):
                    result.warn(
                        f"sources.yaml [{sid}] canonical_url '{url_str}' has a bare root path; "
                        "cite a specific archival item, article, or document URL instead of a generic homepage"
                    )
            has_pid = isinstance(pid, str) and bool(pid.strip()) and not pid_is_placeholder
            has_snap = isinstance(snap, str) and snap.strip().startswith(("http://", "https://"))
            if not (has_pid or has_snap):
                result.error(
                    f"sources.yaml [{sid}] is an online source and requires either 'persistent_id' or 'snapshot_url'"
                )
            if not is_valid_iso_date(src.get("accessed_date")):
                result.error(f"sources.yaml [{sid}] online source requires valid YYYY-MM-DD 'accessed_date'")
        else:
            # Offline source must have bibliographic locator
            locator = src.get("call_number_or_locator")
            if not isinstance(locator, str) or not locator.strip():
                result.error(f"sources.yaml [{sid}] offline source requires non-empty 'call_number_or_locator'")

    if not has_primary:
        result.error("sources.yaml must include at least one primary source (P##)")
    if narrative_target in {"popular_reference", "official_or_textbook"} and not has_mainstream:
        result.error(
            f"sources.yaml must include at least one dominant narrative baseline (M##) for narrative_target='{narrative_target}'"
        )
    if narrative_target == "academic_consensus" and not has_secondary:
        result.error("sources.yaml must include secondary scholarly sources (S##) for narrative_target='academic_consensus'")

    return seen_ids


def validate_claims(
    claims_data: dict[str, Any],
    meta: dict[str, Any] | None,
    source_ids: set[str],
    mode: str,
    result: ValidationResult,
    tier4_sources: set[str] | None = None,
    abstract_only_sources: set[str] | None = None,
    metadata_only_sources: set[str] | None = None,
) -> tuple[set[str], set[str]]:
    tier4_ids = tier4_sources or set()
    abstract_ids = abstract_only_sources or set()
    metadata_ids = metadata_only_sources or set()
    limited_ids = abstract_ids | metadata_ids
    claims = claims_data.get("claims")
    if not isinstance(claims, list) or not claims:
        result.error("claims.yaml must contain a non-empty 'claims' list")
        return set(), set()

    seen_claims: set[str] = set()
    cited_sources: set[str] = set()
    core_statuses: list[str] = []
    core_tiers: list[str] = []

    required_keys = [
        "id",
        "core",
        "statement",
        "mainstream_contrast",
        "verification_status",
        "confidence_tier",
        "supporting_sources",
        "counter_or_nuance_sources",
        "verifier_notes",
    ]

    for idx, claim in enumerate(claims):
        if not isinstance(claim, dict):
            result.error(f"claims.yaml entry #{idx + 1} must be a mapping")
            continue
        cid = claim.get("id")
        if not isinstance(cid, str) or not CLAIM_ID_RE.match(cid):
            result.error(f"claims.yaml entry #{idx + 1} has invalid id {cid!r} (expected C##)")
            continue
        if cid in seen_claims:
            result.error(f"claims.yaml has duplicate claim id '{cid}'")
        seen_claims.add(cid)

        for key in required_keys:
            if key not in claim:
                result.error(f"claims.yaml [{cid}] missing required key '{key}'")

        core = claim.get("core")
        if not isinstance(core, bool):
            result.error(f"claims.yaml [{cid}] 'core' must be a boolean")

        for req_str in ("statement", "mainstream_contrast"):
            val = claim.get(req_str)
            if not isinstance(val, str) or not val.strip():
                result.error(f"claims.yaml [{cid}] '{req_str}' must be a non-empty string")

        c_status = claim.get("verification_status")
        if c_status not in VALID_VERIFICATION_STATUSES:
            result.error(f"claims.yaml [{cid}] invalid verification_status {c_status!r}")
        elif mode == "published" and c_status == "author-claimed":
            result.error(f"Published claims.yaml [{cid}] cannot remain 'author-claimed'")
        if mode == "published" and PENDING_TEXT_RE.search(str(claim.get("verifier_notes", ""))):
            result.error(f"Published claims.yaml [{cid}] 'verifier_notes' still holds draft placeholder text")

        c_tier = claim.get("confidence_tier")
        if c_tier not in VALID_CONFIDENCE_TIERS:
            result.error(f"claims.yaml [{cid}] invalid confidence_tier {c_tier!r}")

        if core is True:
            if c_status in STATUS_RANK:
                core_statuses.append(c_status)
            if c_tier in CONFIDENCE_RANK:
                core_tiers.append(c_tier)

        supp = claim.get("supporting_sources")
        if not isinstance(supp, list) or not supp:
            result.error(f"claims.yaml [{cid}] 'supporting_sources' must be a non-empty list")
        else:
            for ref in supp:
                if not isinstance(ref, dict):
                    result.error(f"claims.yaml [{cid}] supporting_sources entry must be a mapping")
                    continue
                sid = ref.get("source_id")
                if sid not in source_ids:
                    result.error(f"claims.yaml [{cid}] cites unknown supporting source '{sid}'")
                else:
                    cited_sources.add(sid)
                    if sid in tier4_ids or (isinstance(sid, str) and sid.startswith("M")):
                        result.error(
                            f"claims.yaml [{cid}] cites Tier 4 mainstream baseline source '{sid}' "
                            "in supporting_sources (METHODOLOGY.md §3.1: Tier 4 sources may document "
                            "the baseline narrative only, never serve as supporting evidence)"
                        )
                if not isinstance(ref.get("locator"), str) or not ref["locator"].strip():
                    result.error(f"claims.yaml [{cid}] supporting source '{sid}' requires non-empty 'locator'")

            supp_ids = {ref.get("source_id") for ref in supp if isinstance(ref, dict)}
            if supp_ids and supp_ids <= abstract_ids:
                result.warn(
                    f"claims.yaml [{cid}] rests only on sources read as abstracts {sorted(supp_ids)} "
                    "(METHODOLOGY.md: these may be cited only for what the abstract states)"
                )
            elif supp_ids and supp_ids <= metadata_ids:
                result.warn(
                    f"claims.yaml [{cid}] rests only on metadata_only sources {sorted(supp_ids)} "
                    "(no abstract or full text inspected)"
                )
            elif supp_ids and supp_ids <= limited_ids:
                result.warn(
                    f"claims.yaml [{cid}] rests only on abstract_only/metadata_only sources {sorted(supp_ids)} "
                    "(no full text or excerpt inspected)"
                )

        counter = claim.get("counter_or_nuance_sources")
        if not isinstance(counter, list):
            result.error(f"claims.yaml [{cid}] 'counter_or_nuance_sources' must be a list (may be empty)")
        else:
            for ref in counter:
                if not isinstance(ref, dict):
                    result.error(f"claims.yaml [{cid}] counter_or_nuance_sources entry must be a mapping")
                    continue
                sid = ref.get("source_id")
                if sid not in source_ids:
                    result.error(f"claims.yaml [{cid}] cites unknown counter_or_nuance source '{sid}'")
                else:
                    cited_sources.add(sid)

    if not core_statuses:
        result.error("claims.yaml must have at least one claim with core: true")
    elif meta is not None:
        weakest_status = min(core_statuses, key=lambda s: STATUS_RANK[s])
        if meta.get("verification_status") != weakest_status:
            result.error(
                f"Weakest-core-claim violation: meta.yaml verification_status is '{meta.get('verification_status')}', "
                f"but weakest core claim is '{weakest_status}'"
            )
        weakest_tier = min(core_tiers, key=lambda t: CONFIDENCE_RANK[t])
        if meta.get("confidence_tier") != weakest_tier:
            result.error(
                f"Weakest-core-claim violation: meta.yaml confidence_tier is '{meta.get('confidence_tier')}', "
                f"but weakest core claim is '{weakest_tier}'"
            )

    return seen_claims, cited_sources


def validate_markdown_files(
    project_dir: Path,
    meta: dict[str, Any] | None,
    source_ids: set[str],
    claim_ids: set[str],
    claims_cited_sources: set[str],
    mode: str,
    result: ValidationResult,
) -> None:
    readme_path = project_dir / "README.md"
    sources_md_path = project_dir / "sources.md"
    manuscripts_dir = project_dir / "manuscripts"
    en_manuscript = manuscripts_dir / "en.md"

    for req_file in (readme_path, sources_md_path, en_manuscript):
        if not req_file.exists():
            result.error(f"Missing required file: {req_file.relative_to(project_dir)}")

    manuscript_files = sorted(manuscripts_dir.glob("*.md")) if manuscripts_dir.exists() else []
    manuscript_tex_files = sorted(manuscripts_dir.glob("*.tex")) if manuscripts_dir.exists() else []
    manuscript_pdf_files = sorted(manuscripts_dir.glob("*.pdf")) if manuscripts_dir.exists() else []

    proj_slug = str(meta.get("slug") or "") if isinstance(meta, dict) else ""

    def _paper_lang(path: Path) -> str | None:
        """Extract language code from manuscripts/<slug>-<lang>.{tex,pdf}."""
        stem = path.stem
        if proj_slug and stem.startswith(f"{proj_slug}-"):
            lang_part = stem[len(proj_slug) + 1 :]
            if re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]+)?", lang_part):
                return lang_part
        return None

    tex_langs: set[str] = set()
    for tex_path in manuscript_tex_files:
        lang_code = _paper_lang(tex_path)
        if lang_code is None:
            result.error(
                f"{tex_path.relative_to(project_dir)} must follow '<slug>-<lang>.tex' naming "
                f"(expected prefix '{proj_slug}-')"
            )
        else:
            tex_langs.add(lang_code)

    pdf_langs: set[str] = set()
    for pdf_path in manuscript_pdf_files:
        lang_code = _paper_lang(pdf_path)
        if lang_code is None:
            result.error(
                f"{pdf_path.relative_to(project_dir)} must follow '<slug>-<lang>.pdf' naming "
                f"(expected prefix '{proj_slug}-')"
            )
        else:
            pdf_langs.add(lang_code)

    if meta and isinstance(meta.get("languages"), dict):
        declared_ms = set(meta["languages"].get("manuscripts") or [])
        actual_ms = {p.stem for p in manuscript_files} | tex_langs | pdf_langs
        if declared_ms and declared_ms != actual_ms:
            result.error(
                f"meta.yaml languages.manuscripts {sorted(declared_ms)} does not match manuscripts/ languages {sorted(actual_ms)}"
            )

    # Validate human-readable LaTeX (.tex) and PDF (.pdf) manuscripts
    if mode == "published":
        if "en" not in tex_langs:
            result.error(
                f"Published project is missing human-readable English LaTeX manuscript: manuscripts/{proj_slug}-en.tex"
            )
        if "en" not in pdf_langs:
            result.error(
                f"Published project is missing human-readable English PDF manuscript: manuscripts/{proj_slug}-en.pdf"
            )
    for lang_code in sorted(tex_langs - pdf_langs):
        result.error(
            f"manuscripts/{proj_slug}-{lang_code}.tex has no matching compiled manuscripts/{proj_slug}-{lang_code}.pdf"
        )
    for lang_code in sorted(pdf_langs - tex_langs):
        result.error(
            f"manuscripts/{proj_slug}-{lang_code}.pdf has no matching source manuscripts/{proj_slug}-{lang_code}.tex"
        )
    for tex_path in manuscript_tex_files:
        tex_text = tex_path.read_text(encoding="utf-8")
        check_local_leaks(tex_path, tex_text, result)
        # Ignore commented-out destinations. Consume escape pairs first so
        # that a literal \% in the generated prose preserves the rest of its line.
        tex_text = re.sub(r"(\\.)|%[^\n]*", r"\1", tex_text)
        if mode == "published" and r"\hypertarget{src:" not in tex_text and r"\begin{thebibliography}" not in tex_text:
            result.error(
                f"{tex_path.relative_to(project_dir)} must include a self-contained scholarly bibliography "
                "(build via scripts/build_manuscripts.py)"
            )
        # Generated papers use one destination per registry entry, even for
        # context sources that have no hyperlink in the main text.
        if mode == "published" and r"\hypertarget{src:" in tex_text:
            rel = tex_path.relative_to(project_dir)
            targets = re.findall(r"\\hypertarget\{src:([^{}]+)\}", tex_text)
            present = set(targets)
            if len(targets) != len(present):
                result.error(f"{rel} has duplicate bibliography destinations")
            if missing := source_ids - present:
                result.error(f"{rel} is missing bibliography entries: {sorted(missing)}")
            links = set(re.findall(r"\\hyperlink\{src:([^{}]+)\}", tex_text))
            if unknown := (links | present) - source_ids:
                result.error(f"{rel} refers to unknown sources: {sorted(unknown)}")
    for pdf_path in manuscript_pdf_files:
        # A partial copy can have a valid header while missing its trailer.
        with pdf_path.open("rb") as pdf:
            header = pdf.read(5)
            pdf.seek(max(0, pdf_path.stat().st_size - 1024))
            trailer = pdf.read()
        if header != b"%PDF-" or not trailer.rstrip().endswith(b"%%EOF"):
            result.error(f"{pdf_path.relative_to(project_dir)} has a missing PDF header or end marker")

    md_cited_sources: set[str] = set()

    # Validate README.md
    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8")
        check_local_leaks(readme_path, readme_text, result)
        for sid in extract_source_citations(readme_text):
            if sid not in source_ids:
                result.error(f"README.md cites unknown source '[{sid}]'")
            else:
                md_cited_sources.add(sid)
        for cid in extract_claim_citations(readme_text):
            if cid not in claim_ids:
                result.error(f"README.md references unknown claim '{cid}'")
        if meta:
            for field_name in ("verification_status", "confidence_tier", "finding_type", "narrative_target"):
                expected_val = meta.get(field_name)
                if isinstance(expected_val, str) and f"`{expected_val}`" not in readme_text:
                    result.error(f"README.md must display `{expected_val}` matching meta.yaml '{field_name}'")
        lower_readme = readme_text.lower()
        if "ai-based research" not in lower_readme or "not" not in lower_readme or "repository author" not in lower_readme:
            result.error("README.md is missing the mandatory AI-based research / non-author-verified disclaimer notice")

    # Validate manuscripts/*.md
    for ms_path in manuscript_files:
        ms_text = ms_path.read_text(encoding="utf-8")
        check_local_leaks(ms_path, ms_text, result)
        rel = ms_path.relative_to(project_dir)
        for sid in extract_source_citations(ms_text):
            if sid not in source_ids:
                result.error(f"{rel} cites unknown source '[{sid}]'")
            else:
                md_cited_sources.add(sid)
        for cid in extract_claim_citations(ms_text):
            if cid not in claim_ids:
                result.error(f"{rel} references unknown claim '{cid}'")
        if meta:
            for field_name in ("verification_status", "confidence_tier", "finding_type"):
                expected_val = meta.get(field_name)
                if isinstance(expected_val, str) and f"`{expected_val}`" not in ms_text:
                    result.error(f"{rel} must display `{expected_val}` matching meta.yaml '{field_name}'")
        if ms_path.name == "en.md":
            if not re.search(r"^##\s+.*(steelman|counter-arguments|limits)", ms_text, re.IGNORECASE | re.MULTILINE):
                result.error("manuscripts/en.md must include a mandatory Steelman, Counter-Arguments & Limits section")

    # A published text must not still call itself unaudited
    if mode == "published":
        for md_path in [readme_path, *manuscript_files]:
            if md_path.exists():
                stale = UNAUDITED_WORDING_RE.search(md_path.read_text(encoding="utf-8"))
                if stale:
                    result.error(f"{md_path.relative_to(project_dir)} still contains draft wording: {stale.group(0)!r}")

    # Validate translations/**/*.md citations and leaks
    translations_dir = project_dir / "translations"
    if translations_dir.exists():
        for tpath in sorted(translations_dir.rglob("*.md")):
            t_text = tpath.read_text(encoding="utf-8")
            check_local_leaks(tpath, t_text, result)
            rel = tpath.relative_to(project_dir)
            for sid in extract_source_citations(t_text):
                if sid not in source_ids:
                    result.error(f"{rel} cites unknown source '[{sid}]'")
                else:
                    md_cited_sources.add(sid)

    # Validate sources.md parity with sources.yaml
    if sources_md_path.exists():
        smd_text = sources_md_path.read_text(encoding="utf-8")
        check_local_leaks(sources_md_path, smd_text, result)
        smd_ids = set(SOURCES_MD_HEADING_RE.findall(smd_text))
        missing_in_md = source_ids - smd_ids
        extra_in_md = smd_ids - source_ids
        if missing_in_md:
            result.error(f"sources.md is missing entries present in sources.yaml: {sorted(missing_in_md)}")
        if extra_in_md:
            result.error(f"sources.md contains entries absent from sources.yaml: {sorted(extra_in_md)}")

    # Check evidence/ and evidence/ATTRIBUTION.md
    evidence_dir = project_dir / "evidence"
    if evidence_dir.exists():
        attr_path = evidence_dir / "ATTRIBUTION.md"
        asset_files = [
            p for p in sorted(evidence_dir.rglob("*"))
            if p.is_file() and p != attr_path and p.name not in {".gitkeep", ".DS_Store"}
        ]
        if attr_path.exists():
            attr_text = attr_path.read_text(encoding="utf-8")
            check_local_leaks(attr_path, attr_text, result)
            for sid in extract_source_citations(attr_text):
                if sid not in source_ids:
                    result.error(f"evidence/ATTRIBUTION.md cites unknown source '[{sid}]'")
                else:
                    md_cited_sources.add(sid)
        for asset in asset_files:
            if asset.suffix != ".md":
                continue
            asset_text = asset.read_text(encoding="utf-8")
            check_local_leaks(asset, asset_text, result)
            for sid in extract_source_citations(asset_text):
                if sid not in source_ids:
                    result.error(f"{asset.relative_to(project_dir)} cites unknown source '[{sid}]'")
                else:
                    md_cited_sources.add(sid)
        if asset_files:
            if not attr_path.exists():
                result.error("evidence/ contains asset files but is missing evidence/ATTRIBUTION.md")
            else:
                basename_counts = Counter(a.name for a in asset_files)
                for asset in asset_files:
                    rel_asset = asset.relative_to(evidence_dir).as_posix()
                    mentioned = _mentions_filename(attr_text, rel_asset) or (
                        basename_counts[asset.name] == 1 and _mentions_filename(attr_text, asset.name)
                    )
                    if not mentioned:
                        result.error(f"evidence/{rel_asset} is not documented in evidence/ATTRIBUTION.md")

    # Warn about uncited sources
    all_cited = md_cited_sources | claims_cited_sources
    uncited = source_ids - all_cited
    if uncited:
        result.warn(
            f"Sources in sources.yaml never cited in manuscripts/README/translations/claims.yaml: {sorted(uncited)}"
        )

    # Published-only files
    if mode == "published":
        vr_path = project_dir / "VERIFICATION_REPORT.md"
        if not vr_path.exists():
            result.error("Published project is missing VERIFICATION_REPORT.md")
        else:
            vr_text = vr_path.read_text(encoding="utf-8")
            # Compare the whole line: an unfilled template also starts with `PASS`
            verdicts = [m.group(1).strip() for m in VERDICT_LINE_RE.finditer(vr_text)]
            if not verdicts:
                result.error("VERIFICATION_REPORT.md does not contain a '**Final Verdict:**' line")
            elif len(verdicts) > 1:
                result.error(
                    f"VERIFICATION_REPORT.md must contain exactly one '**Final Verdict:**' line; found {len(verdicts)}"
                )
            elif not re.fullmatch(r"[*`]*PASS[*`]*", verdicts[0]):
                result.error(
                    f"Published project requires unambiguous 'PASS' in VERIFICATION_REPORT.md; found {verdicts[0]!r}"
                )
            if FAIL_CELL_RE.search(vr_text):
                result.error("VERIFICATION_REPORT.md contains a table cell marked FAIL")
            check_report_matches_project(vr_text, meta, result)

        cl_path = project_dir / "CHANGELOG.md"
        if not cl_path.exists():
            result.error("Published project is missing CHANGELOG.md")

        for path in sorted(p for p in project_dir.rglob("*") if p.is_file() and p.name not in {".gitkeep", ".DS_Store"}):
            rel = path.relative_to(project_dir)
            top = rel.parts[0]
            allowed = (
                rel.as_posix() in PUBLISHED_ROOT_FILES
                or (len(rel.parts) > 1 and top == "evidence")
                or (len(rel.parts) == 2 and top == "manuscripts" and path.suffix in MANUSCRIPT_ALLOWED_SUFFIXES)
                or (len(rel.parts) > 1 and top == "translations" and path.suffix == ".md")
            )
            if not allowed:
                result.error(f"Unexpected file in published project: {rel.as_posix()}")


def check_report_matches_project(vr_text: str, meta: dict[str, Any] | None, result: ValidationResult) -> None:
    """Require the report to name this project and a verifier from the company recorded in meta.yaml."""
    if not meta:
        return
    slug = meta.get("slug")
    if isinstance(slug, str) and not re.search(rf"(?<![\w-]){re.escape(slug)}(?![\w-])", vr_text):
        result.error(f"VERIFICATION_REPORT.md does not mention this project's slug '{slug}'")
    prov = meta.get("ai_provenance")
    verifiers = prov.get("verifier_models") if isinstance(prov, dict) else None
    recorded = {infer_company(m) for m in verifiers if isinstance(m, str)} - {None} if isinstance(verifiers, list) else set()
    line = VERIFIER_MODEL_LINE_RE.search(vr_text)
    if line is None:
        result.error("VERIFICATION_REPORT.md does not contain a '**Verifier Model:**' line")
    elif recorded and not any(p.search(line.group(1)) for company, p in COMPANY_PATTERNS if company in recorded):
        result.error("VERIFICATION_REPORT.md names a different verifier company than meta.yaml ai_provenance.verifier_models")


def check_local_leaks(path: Path, text: str, result: ValidationResult) -> None:
    for pattern in LOCAL_PATH_PATTERNS:
        m = pattern.search(text)
        if m:
            result.error(f"Private/local path leak detected in {path.name}: {m.group(0)!r}")
    if path.name != "CHANGELOG.md":
        if re.search(r"\]\([^)]*(?:workspace/|plans/)", text):
            result.error(f"Link to gitignored workspace/ or plans/ detected in {path.name}")


def compare_published_against_draft(
    published_dir: Path,
    draft_dir: Path,
    result: ValidationResult,
) -> None:
    if not draft_dir.exists():
        result.error(f"--compare-draft path does not exist: {draft_dir}")
        return

    # 1. meta.yaml allowed diff
    pub_meta = yaml.safe_load((published_dir / "meta.yaml").read_text(encoding="utf-8"))
    drf_meta = yaml.safe_load((draft_dir / "meta.yaml").read_text(encoding="utf-8"))
    if isinstance(pub_meta, dict) and isinstance(drf_meta, dict):
        all_keys = set(pub_meta.keys()) | set(drf_meta.keys())
        for k in sorted(all_keys):
            if k in ALLOWED_META_POST_PASS_KEYS:
                continue
            if k == "languages":
                p_langs = pub_meta.get("languages") or {}
                d_langs = drf_meta.get("languages") or {}
                if (
                    p_langs.get("primary_sources") != d_langs.get("primary_sources")
                    or p_langs.get("secondary_sources") != d_langs.get("secondary_sources")
                ):
                    result.error("Post-PASS modification disallowed in meta.yaml languages (primary/secondary sources)")
                continue
            if pub_meta.get(k) != drf_meta.get(k):
                result.error(f"Post-PASS modification disallowed in meta.yaml key '{k}'")
        # Also verify ai_provenance.drafting_models unchanged
        if (pub_meta.get("ai_provenance") or {}).get("drafting_models") != (
            drf_meta.get("ai_provenance") or {}
        ).get("drafting_models"):
            result.error("Post-PASS modification disallowed in meta.yaml ai_provenance.drafting_models")

    # 2. claims.yaml allowed diff
    pub_claims = yaml.safe_load((published_dir / "claims.yaml").read_text(encoding="utf-8"))
    drf_claims = yaml.safe_load((draft_dir / "claims.yaml").read_text(encoding="utf-8"))
    if isinstance(pub_claims, dict) and isinstance(drf_claims, dict):
        p_list = pub_claims.get("claims") or []
        d_list = drf_claims.get("claims") or []
        if len(p_list) != len(d_list):
            result.error("Post-PASS modification disallowed: number of claims in claims.yaml changed")
        else:
            for pc, dc in zip(p_list, d_list):
                for k in sorted(set(pc.keys()) | set(dc.keys())):
                    if k in ALLOWED_CLAIM_POST_PASS_KEYS:
                        continue
                    if pc.get(k) != dc.get(k):
                        result.error(
                            f"Post-PASS modification disallowed in claims.yaml [{pc.get('id')}] key '{k}'"
                        )

    # 3. sources.yaml, sources.md, translations/**, evidence/** must match byte-for-byte
    strict_rel_paths: set[Path] = {Path("sources.yaml"), Path("sources.md")}
    for sub in ("translations", "evidence"):
        for base in (published_dir, draft_dir):
            subdir = base / sub
            if subdir.exists():
                for p in subdir.rglob("*"):
                    if p.is_file() and p.name != ".DS_Store":
                        strict_rel_paths.add(p.relative_to(base))

    for rel in sorted(strict_rel_paths):
        p_file = published_dir / rel
        d_file = draft_dir / rel
        if p_file.exists() != d_file.exists():
            result.error(f"Post-PASS file mismatch between published and draft: {rel}")
        elif p_file.exists() and p_file.read_bytes() != d_file.read_bytes():
            result.error(f"Post-PASS content modification disallowed in {rel}")

    # 4. README.md and manuscripts/*.md may only differ on status/date/audit-note/edition-link lines
    allowed_line_re = re.compile(
        r"(Verification Status|Last Verified|AI-Based Research Notice|author-claimed"
        r"|ai-independently-verified|VERIFICATION_REPORT\.md|CHANGELOG\.md)",
        re.IGNORECASE,
    )
    allowed_disclaimer_line_re = re.compile(
        r"^(?:"
        r"AI-based research,\s*not yet independently verified\."
        r"|AI-based research;\s*independently verified by an AI verifier,\s*not by a human author\."
        r")$",
        re.IGNORECASE,
    )
    allowed_readme_paper_line_re = re.compile(
        r"^(?:"
        r"##\s+Academic Paper Editions \(PDF & LaTeX\)"
        r"|Human-readable typeset papers with a complete self-contained References section \(canonical English Markdown for AI consumption remains in \[manuscripts/en\.md\]\(manuscripts/en\.md\)\):"
        r")$"
    )
    # A paper link in running prose must not exempt a new historical claim.
    edition_link_re = re.compile(
        r"- \*\*[^*\n]+ \(`(?P<lang>[a-z-]+)`\):\*\* "
        r"\[manuscripts/(?P<stem>[a-z0-9-]+-(?P=lang))\.pdf\]\(manuscripts/(?P=stem)\.pdf\) · "
        r"\[manuscripts/(?P=stem)\.tex\]\(manuscripts/(?P=stem)\.tex\) "
        r"\*\((?:canonical verified edition|AI translation of the verified English edition; "
        r"primary-source quotes preserved verbatim)\)\*"
    )
    md_rel_paths = [Path("README.md")]
    if (published_dir / "manuscripts").exists():
        md_rel_paths.extend(
            p.relative_to(published_dir) for p in sorted((published_dir / "manuscripts").glob("*.md"))
        )
    for rel in md_rel_paths:
        p_file = published_dir / rel
        d_file = draft_dir / rel
        if not (p_file.exists() and d_file.exists()):
            result.error(f"Post-PASS markdown file missing in draft or published: {rel}")
            continue
        p_lines = p_file.read_text(encoding="utf-8").splitlines()
        d_lines = d_file.read_text(encoding="utf-8").splitlines()
        for line in difflib.unified_diff(d_lines, p_lines, lineterm=""):
            if line.startswith(("+++", "---", "@@", " ")):
                continue
            body = line[1:]
            if rel == Path("README.md") and line.startswith("+"):
                link = edition_link_re.fullmatch(body.strip())
                if link and all(
                    (published_dir / "manuscripts" / f"{link['stem']}.{ext}").is_file()
                    for ext in ("pdf", "tex")
                ):
                    continue
            if body.strip() and not (
                allowed_line_re.search(body)
                or allowed_disclaimer_line_re.fullmatch(body.strip())
                or (rel == Path("README.md") and allowed_readme_paper_line_re.fullmatch(body.strip()))
            ):
                result.error(f"Post-PASS disallowed edit in {rel}: {body[:100]!r}")


def check_git_isolation(repo_root: Path, result: ValidationResult) -> None:
    try:
        # The index covers both tracked and staged files; -z avoids quoting of non-ASCII paths
        tracked = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.split("\0")
    except (subprocess.SubprocessError, FileNotFoundError) as exc:
        result.warn(f"Could not run git isolation check: {exc}")
        return

    forbidden_prefixes = ("workspace/", "plans/")
    forbidden_exact = {"human_action_requests.md"}

    for path_str in tracked:
        if path_str in forbidden_exact or path_str.startswith(forbidden_prefixes):
            result.error(f"Git isolation violation: private file is tracked or staged in Git: {path_str}")


def validate_project(
    project_dir: Path,
    mode: str = "published",
    compare_draft: Path | None = None,
    check_git: bool = False,
    expected_slug: str | None = None,
) -> ValidationResult:
    result = ValidationResult()
    if not project_dir.is_dir():
        result.error(f"Project directory does not exist: {project_dir}")
        return result

    meta = load_yaml(project_dir / "meta.yaml", result)
    sources_data = load_yaml(project_dir / "sources.yaml", result)
    claims_data = load_yaml(project_dir / "claims.yaml", result)

    # Check raw YAML text for local leaks too
    for yname in ("meta.yaml", "sources.yaml", "claims.yaml"):
        ypath = project_dir / yname
        if ypath.exists():
            check_local_leaks(ypath, ypath.read_text(encoding="utf-8"), result)

    if meta is not None:
        validate_meta(meta, project_dir, mode, result, expected_slug=expected_slug)

    source_ids: set[str] = set()
    tier4_sources: set[str] = set()
    if sources_data is not None:
        source_ids = validate_sources(
            sources_data,
            meta.get("narrative_target") if meta else None,
            result,
        )
        tier4_sources = collect_tier4_sources(sources_data)

    claim_ids: set[str] = set()
    claims_cited_sources: set[str] = set()
    if claims_data is not None:
        sources_list = (sources_data or {}).get("sources") or []
        claim_ids, claims_cited_sources = validate_claims(
            claims_data,
            meta,
            source_ids,
            mode,
            result,
            tier4_sources=tier4_sources,
            abstract_only_sources={
                src["id"]
                for src in sources_list
                if isinstance(src, dict) and isinstance(src.get("id"), str) and src.get("inspection_level") == "abstract_only"
            },
            metadata_only_sources={
                src["id"]
                for src in sources_list
                if isinstance(src, dict) and isinstance(src.get("id"), str) and src.get("inspection_level") == "metadata_only"
            },
        )

    validate_markdown_files(
        project_dir,
        meta,
        source_ids,
        claim_ids,
        claims_cited_sources,
        mode,
        result,
    )

    if compare_draft is not None:
        if mode != "published":
            result.warn("--compare-draft is normally used with --mode published")
        compare_published_against_draft(project_dir, compare_draft, result)

    if check_git:
        # Walk up to find .git
        repo_root = project_dir.resolve()
        while repo_root != repo_root.parent and not (repo_root / ".git").exists():
            repo_root = repo_root.parent
        if (repo_root / ".git").exists():
            check_git_isolation(repo_root, result)

    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate one or more Hidden History project or draft packages.")
    parser.add_argument(
        "project_dir",
        type=Path,
        nargs="+",
        help="One or more paths to projects/<slug> or workspace/<slug>/drafts",
    )
    parser.add_argument(
        "--mode",
        choices=("draft", "published"),
        default="published",
        help="Validation mode (default: published)",
    )
    parser.add_argument(
        "--compare-draft",
        type=Path,
        default=None,
        help="Compare published project against its verified workspace/<slug>/drafts/ directory (single project_dir only)",
    )
    parser.add_argument(
        "--check-git",
        action="store_true",
        help="Verify git has no tracked or staged private files (workspace/, plans/, human_action_requests.md)",
    )
    parser.add_argument(
        "--slug",
        type=str,
        default=None,
        help="Override expected slug when directory name differs (single project_dir only)",
    )
    args = parser.parse_args(argv)

    multiple = len(args.project_dir) > 1
    if multiple and (args.slug is not None or args.compare_draft is not None):
        bad_flags = [
            flag
            for flag, val in (("--slug", args.slug), ("--compare-draft", args.compare_draft))
            if val is not None
        ]
        print(
            f"ERROR: {', '.join(bad_flags)} can only be used with a single project_dir.",
            file=sys.stderr,
        )
        return 2

    all_ok = True
    for pdir in args.project_dir:
        res = validate_project(
            pdir,
            mode=args.mode,
            compare_draft=args.compare_draft,
            check_git=args.check_git,
            expected_slug=args.slug,
        )
        prefix = f"[{pdir}] " if multiple else ""
        for w in res.warnings:
            print(f"WARNING: {prefix}{w}", file=sys.stderr)
        for e in res.errors:
            print(f"ERROR: {prefix}{e}", file=sys.stderr)

        if res.ok:
            print(f"OK: {pdir} passed validation ({args.mode} mode, {len(res.warnings)} warnings).")
        else:
            all_ok = False
            print(
                f"FAILED: {pdir} has {len(res.errors)} error(s) and {len(res.warnings)} warning(s).",
                file=sys.stderr,
            )

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
