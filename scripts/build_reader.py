"""Render a portable, offline reader from published studies only."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml
from markdown_it import MarkdownIt

from build_catalog import check_map_coverage, read_project
from validate_project import validate_project


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "reader"
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")
MARKDOWN.disable("image")  # Opening a paper must not fetch remote media.
STATUS = "ai-independently-verified"


def serialize(data):
    """Keep script end tags in study text inert, including in file:// mode."""
    return json.dumps(data, ensure_ascii=False, default=date.isoformat).replace("<", r"\u003c")


def local_file(base, path):
    if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError(f"Expected a regular public file: {path}")
    return path


def article(path, base, routes):
    tokens = MARKDOWN.parse(local_file(base, path).read_text(encoding="utf-8"))
    for token in tokens:
        for child in token.children or []:
            if child.type != "link_open":
                continue
            href = child.attrs["href"]
            parts = urlsplit(href)
            if parts.scheme in {"http", "https"} and parts.hostname:
                child.attrs.update(target="_blank", rel="noreferrer")
            else:
                # Local references must point to an exported page or attachment.
                target = (path.parent / parts.path).resolve()
                if target in routes and not parts.scheme and not parts.netloc:
                    child.attrs["href"] = routes[target]
                else:
                    child.attrs.pop("href")
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def study_content(folder, meta, out):
    slug = folder.name
    match = re.fullmatch(r"(-?\d{3,4})-[a-z0-9-]+", slug)
    if not match:
        raise ValueError(f"Expected a year-prefixed study slug: {slug}")
    doc = {"year": int(match[1]), "meta": meta}
    for key in ("claims", "sources"):
        file = local_file(folder, folder / f"{key}.yaml")
        doc[key] = yaml.safe_load(file.read_text(encoding="utf-8"))[key]
    if meta["verification_status"] != STATUS or any(
        claim["verification_status"] != STATUS for claim in doc["claims"]
    ):
        raise ValueError(f"{slug}: unexpected project or claim status")

    documents = {
        "text": folder / "manuscripts/en.md",
        "review": folder / "VERIFICATION_REPORT.md",
        "notes": folder / "sources.md",
    }
    routes = {
        folder / "sources.yaml": f"#{slug}/sources",
        folder / "claims.yaml": f"#{slug}/claims",
        folder / "translations": f"#{slug}/translations",
    }
    doc["excerpts"] = []
    for n, file in enumerate(sorted((folder / "translations").glob("*.md"))):
        key = f"excerpt-{n}"
        documents[key] = file
        doc["excerpts"].append({"id": key, "file": file.name})
    for key, file in documents.items():
        routes[file] = f"#{slug}/{key}"

    evidence_dir = folder / "evidence"
    if evidence_dir.is_symlink():
        raise ValueError(f"Expected a regular public directory: {evidence_dir}")
    attachments = [
        file for file in (sorted(evidence_dir.rglob("*")) if evidence_dir.is_dir() else [])
        if file.is_file() and file.suffix in {".csv", ".md"} and not file.name.startswith(".")
    ]
    for code in meta["languages"]["manuscripts"]:
        attachments.append(folder / "manuscripts" / f"{slug}-{code}.pdf")
    doc["files"] = {}
    for file in attachments:
        rel_name = file.relative_to(evidence_dir).as_posix() if file.is_relative_to(evidence_dir) else file.name
        dest = out / "files" / slug / rel_name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(local_file(folder, file), dest)
        doc["files"][rel_name] = routes[file] = dest.relative_to(out).as_posix()

    html = []
    for key, file in documents.items():
        content = article(file, folder, routes)
        html.append(f'<template id="{slug}-{key}">{content}</template>')
    return doc, html


def build(out):
    geo = json.loads((ASSETS / "geography.json").read_text(encoding="utf-8"))
    studies, pages = [], []
    public = ROOT / "projects"
    if public.is_symlink():
        raise ValueError(f"Refusing a linked projects directory: {public}")
    for folder in sorted(public.iterdir()):
        if folder.name.startswith(".") or not folder.is_dir():
            continue
        meta = read_project(folder)
        result = validate_project(folder, mode="published")
        if not result.ok:
            raise ValueError(f"{folder.name}: {'; '.join(result.errors)}")
        check_map_coverage(meta["countries_modern"], geo)
        doc, html = study_content(folder, meta, out)
        studies.append(doc)
        pages.extend(html)
    if not studies:
        raise ValueError("No published studies")
    studies.sort(key=lambda doc: (doc["year"], doc["meta"]["slug"]))

    method = article(ROOT / "METHODOLOGY.md", ROOT, {})
    attribution = article(ASSETS / "GEOGRAPHY.md", ASSETS, {})
    pages.append(f'<template id="method">{method}<hr>{attribution}</template>')
    data = serialize({
        "notice": "AI research and independent AI review. No human verification. "
                  "See each study for its confidence tier and source limitations.",
        "year_basis": "Study identifier, not the full date range of the documents.",
        "studies": studies,
    })
    (out / "studies.json").write_text(data + "\n", encoding="utf-8")
    shutil.copyfile(ROOT / "LICENSE", out / "LICENSE.txt")
    for name in ("style.css", "search.js", "atlas.js"):
        shutil.copyfile(ASSETS / name, out / name)
    template = (ASSETS / "index.html.in").read_text(encoding="utf-8")
    insert = {"STUDIES": data, "GEOGRAPHY": serialize(geo), "PAGES": "\n".join(pages)}
    html = re.sub(r"<!--(STUDIES|GEOGRAPHY|PAGES)-->", lambda m: insert[m[1]], template)
    (out / "index.html").write_text(html, encoding="utf-8")
    return len(studies)


def pack(reader, archive):
    """Package a fresh build, independent of file dates and OS metadata."""
    with ZipFile(archive, "x") as bundle:
        for path in sorted(reader.rglob("*")):
            if path.is_file():
                name = "Hidden-History/" + path.relative_to(reader).as_posix()
                entry = ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                bundle.writestr(entry, local_file(reader, path).read_bytes(), ZIP_DEFLATED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, help="Fresh folder or ZIP file")
    parser.add_argument("--zip", action="store_true", help="Create a portable ZIP instead of a folder")
    args = parser.parse_args()
    default = ROOT / "workspace" / ("reader.zip" if args.zip else "reader")
    dest = (args.output or default).absolute()
    if dest.exists() or dest.is_symlink():
        parser.error(f"Choose a fresh output path to avoid stale files: {dest}")
    if args.zip != (dest.suffix.lower() == ".zip"):
        parser.error("Use --zip with a .zip output path, or choose a folder name")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent) as scratch:
        out = Path(scratch) / "reader"
        out.mkdir()
        count = build(out)
        if args.zip:
            archive = Path(scratch) / "reader.zip"
            pack(out, archive)
            archive.rename(dest)
        else:
            out.rename(dest)
    if args.zip:
        print(f"{count} studies. Extract {dest} and open Hidden-History/index.html")
    else:
        print(f"{count} studies. Open {dest / 'index.html'}")


if __name__ == "__main__":
    main()
