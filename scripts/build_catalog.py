#!/usr/bin/env python3
"""Sync PROJECTS.md from published metadata, retaining its editorial summaries."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

from validate_project import ValidationResult, load_yaml, validate_meta


ROOT = Path(__file__).resolve().parents[1]
SUMMARY_SECTION = "## Project Summaries\n"
TABLE_SEPARATOR = "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"
NAVIGATION = {
    "English manuscript": "manuscripts/en.md",
    "Sources": "sources.md",
    "Claims": "claims.yaml",
    "Independent report": "VERIFICATION_REPORT.md",
}


def read_project(directory: Path) -> dict:
    """Check the public metadata and the files readers reach from the catalog."""
    if directory.parent.is_symlink() or directory.is_symlink():
        raise ValueError(f"Refusing a linked public directory: {directory}")
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Refusing a link inside a public study: {path}")
    slug = directory.name
    result = ValidationResult()
    meta = load_yaml(directory / "meta.yaml", result)
    if meta is not None:
        validate_meta(meta, directory, "published", result)
    if not result.ok:
        raise ValueError(f"{slug}: {'; '.join(result.errors)}")

    languages = meta["languages"]["manuscripts"]
    if len(set(languages)) != len(languages) or any(
        not re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]+)?", code) for code in languages
    ):
        raise ValueError(f"{slug}: invalid or duplicate manuscript languages")
    for target in NAVIGATION.values():
        if not (directory / target).is_file():
            raise ValueError(f"{slug}: missing {target}")

    readme = (directory / "README.md").read_text(encoding="utf-8")
    for extension in ("pdf", "tex"):
        expected = {f"manuscripts/{slug}-{code}.{extension}" for code in languages}
        files = {
            p.relative_to(directory).as_posix()
            for p in (directory / "manuscripts").glob(f"*.{extension}")
            if p.is_file()
        }
        links = set(re.findall(rf"\]\((manuscripts/[^)]+\.{extension})\)", readme))
        if files != expected or links != expected:
            raise ValueError(
                f"{slug}: {extension} files and README.md links must match languages.manuscripts "
                f"(file differences: {sorted(files ^ expected)}, link differences: {sorted(links ^ expected)})"
            )
    return meta


def read_rows(table: str) -> dict[str, tuple[str, str]]:
    """Keep existing row order, title formatting and the curated Region & Era cell."""
    rows = {}
    for line in table.splitlines():
        if not line.strip():
            continue
        cells = line.strip().strip("|").split(" | ")
        link = re.fullmatch(r"\[([^]]+)\]\(projects/\1/\)", cells[0].strip())
        if not link or len(cells) != 8 or not cells[2].strip():
            raise ValueError(f"Malformed project row: {line}")
        slug = link[1]
        if slug in rows:
            raise ValueError(f"Duplicate project row: {slug}")
        rows[slug] = (cells[1], cells[2])
    return rows


def read_summaries(section: str) -> dict[str, tuple[str, str]]:
    """Extract the human-written body without folding lines or normalizing punctuation."""
    preamble, *blocks = re.split(r"(?m)^### ", section)
    if preamble.strip():
        raise ValueError("Unexpected text before the first project summary")
    summaries = {}
    for block in blocks:
        heading, _, body = block.partition("\n")
        match = re.fullmatch(r"\[([^]]+)\]\(projects/\1/\) — (.+)", heading)
        if not match:
            raise ValueError(f"Malformed summary heading: {heading}")
        slug, title = match.groups()
        if slug in summaries:
            raise ValueError(f"Duplicate summary: {slug}")
        # The classification and navigation are generated. Everything between them is prose.
        body = re.sub(r"^\*`Type [ABC]` .*?\(published [^)]+\)\*\n", "", body)
        lines = body.rstrip("\n").split("\n")
        if re.findall(r"\[([^]]+)\]\(", lines[-1]) == list(NAVIGATION):
            lines.pop()
        prose = "\n".join(lines).strip("\n")
        if not prose.strip():
            raise ValueError(f"{slug}: missing hand-written summary")
        summaries[slug] = (title, prose)
    return summaries


def check_map_coverage(countries, geography):
    """Catch new study locations before writing a catalog the atlas cannot open."""
    missing = sorted(set(countries).difference(geography["countries"]))
    if missing:
        raise ValueError(f"Refresh the map for {missing}. See reader/GEOGRAPHY.md")


def render(root: Path, original: str) -> str:
    prefix, marker, section = original.partition(SUMMARY_SECTION)
    header, separator, table = prefix.partition(TABLE_SEPARATOR)
    if not marker or not separator or "## Project Index\n" not in header or not table.rstrip().endswith("---"):
        raise ValueError("Expected the existing Project Index and Project Summaries sections")
    rows = read_rows(table.rstrip()[:-3])
    summaries = read_summaries(section)
    if (root / "projects").is_symlink():
        raise ValueError("Refusing a linked projects directory")
    projects = {
        directory.name: read_project(directory)
        for directory in sorted((root / "projects").iterdir())
        if directory.is_dir() and not directory.name.startswith(".")
    }
    for slug in sorted(rows.keys() | summaries.keys()):
        if slug not in projects:
            raise ValueError(f"{slug}: catalog entry has no published project")
    for slug in projects:
        if slug not in summaries:
            raise ValueError(f"{slug}: missing hand-written summary")
    geography = json.loads((root / "reader/geography.json").read_text(encoding="utf-8"))
    check_map_coverage(
        (name for meta in projects.values() for name in meta["countries_modern"]), geography
    )

    index, descriptions = [], {}
    # Append missing rows in summary order. The two existing orders are independent.
    for slug in dict.fromkeys([*rows, *summaries]):
        meta = projects[slug]
        heading, prose = summaries[slug]
        title, region = rows.get(slug, (heading, ""))
        if title.replace("*", "") != meta["title"]:
            title = meta["title"]
        if "|" in title or "\n" in title:
            raise ValueError(f"{slug}: title cannot be represented in the index")
        if not region:
            start = meta["time_period"]["start_year"]
            end = meta["time_period"]["end_year"]
            era = str(start) if start == end else f"{start}–{end}"
            region = f"{' & '.join(meta['regions'])} ({era})"
        path = f"projects/{slug}"
        link = f"[{slug}]({path}/)"
        papers = " · ".join(
            f"[{code}]({path}/manuscripts/{slug}-{code}.pdf)"
            for code in meta["languages"]["manuscripts"]
        )
        kind = meta["finding_type"]
        status = meta["verification_status"]
        tier = meta["confidence_tier"]
        date = meta["published_date"]
        index.append(f"| {link} | {title} | {region} | {papers} | {kind} | `{status}` | `{tier}` | {date} |")
        links = " · ".join(f"[{label}]({path}/{target})" for label, target in NAVIGATION.items())
        descriptions[slug] = (
            f"### {link} — {title}\n"
            f"*`{kind}` · `{tier}` · `{status}` (published {date})*\n\n"
            f"{prose}\n\n{links}"
        )
    return (
        header + separator + "\n".join(index) + "\n\n---\n\n"
        + marker + "\n" + "\n\n".join(descriptions[slug] for slug in summaries) + "\n"
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Report catalog drift without writing")
    mode.add_argument("--write", action="store_true", help="Update PROJECTS.md after all checks pass")
    args = parser.parse_args(argv)
    catalog = ROOT / "PROJECTS.md"
    try:
        original = catalog.read_text(encoding="utf-8")
        updated = render(ROOT, original)
        if updated == original:
            print("PROJECTS.md is up to date.")
        elif args.write:
            catalog.write_text(updated, encoding="utf-8")
            print("Updated PROJECTS.md.")
        else:
            print("PROJECTS.md is out of date. Run python3 scripts/build_catalog.py --write.", file=sys.stderr)
            return 1
    except (OSError, ValueError) as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
