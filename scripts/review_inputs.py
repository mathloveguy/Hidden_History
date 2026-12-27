#!/usr/bin/env python3
"""Record or check the exact drafts/ and raw/ files in one review."""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import stat
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
REVIEW_FILES = ("AGENTS.md", "WORKFLOW.md", "METHODOLOGY.md", "templates/workspace/VERIFICATION_REPORT.md")


def file_digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inventory(project: Path) -> dict[str, str]:
    """Include all regular files. Fail on unreadable directories and links."""
    entries = {}

    def visit(folder: Path) -> None:
        for path in folder.iterdir():
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                visit(path)
            elif stat.S_ISREG(mode):
                name = path.relative_to(project).as_posix()
                if any(c in name for c in "\r\n\\"):
                    raise ValueError(f"Unsupported checksum filename {name!r}")
                entries[name] = file_digest(path)
            else:
                raise ValueError(f"Symlink or special file in review inputs: {path}")

    for tree in ("drafts", "raw"):
        folder = project / tree
        if not stat.S_ISDIR(folder.lstat().st_mode):
            raise ValueError(f"Expected a directory: {folder}")
        before = len(entries)
        visit(folder)
        if len(entries) == before:
            raise ValueError(f"No files under {folder}")
    return entries


def serialize(entries: dict[str, str]) -> bytes:
    """Match shasum -a 256 over project-relative paths sorted with LC_ALL=C."""
    return b"".join(
        entries[name].encode("ascii") + b"  " + os.fsencode(name) + b"\n"
        for name in sorted(entries, key=os.fsencode)
    )


def compare(baseline: bytes, current: dict[str, str]) -> list[str]:
    # Treat manifest names as labels. Never read a path from the manifest.
    expected = {}
    for n, line in enumerate(baseline.splitlines(), 1):
        match = re.fullmatch(rb"([0-9a-f]{64})  ((?:drafts|raw)/.+)", line)
        if not match:
            raise ValueError(f"Invalid manifest line {n}")
        name = os.fsdecode(match[2])
        if name in expected or any(part in {"", ".", ".."} for part in name.split("/")):
            raise ValueError(f"Invalid or duplicate path on line {n}")
        expected[name] = match[1].decode("ascii")
    if not expected:
        raise ValueError("Empty manifest")
    differences = []
    for name in sorted(expected.keys() | current.keys()):
        if name not in expected:
            differences.append(f"ADDED   {current[name]}  {name}")
        elif name not in current:
            differences.append(f"MISSING {expected[name]}  {name}")
        elif current[name] != expected[name]:
            differences.append(f"CHANGED {current[name]}  {name}")
    return differences


def prepare_review(project: Path, destination: Path, entries: dict[str, str]) -> None:
    """Make a fresh private review copy, leaving the coordinator's notes behind."""
    workspace = ROOT / "workspace"
    dest = destination.resolve()
    if workspace.is_symlink() or not dest.is_relative_to(workspace) or dest == workspace:
        raise ValueError("Review copies must stay inside workspace/")
    if dest.is_relative_to(project) or destination.is_symlink() or dest.exists():
        raise ValueError("Choose a new review folder outside the original study")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent) as temp:
        copy = Path(temp) / "review"
        for base, names in ((ROOT, REVIEW_FILES), (project, entries)):
            for name in names:
                source = base / name
                if source.resolve() != source or not source.is_file():
                    raise ValueError(f"Expected a regular file: {source}")
                target = copy / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
        if inventory(copy) != entries or inventory(project) != entries:
            raise ValueError("Review inputs changed during preparation")
        if dest.exists() or dest.is_symlink():
            raise ValueError("Review destination already in use")
        copy.rename(dest)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Study directory containing drafts/ and raw/")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--save", type=Path, help="Create a private manifest without overwriting a file")
    action.add_argument("--compare", type=Path, help="List changes from a saved manifest")
    parser.add_argument("--prepare", type=Path, help="Copy the inputs and review rules to a new folder in workspace/")
    parser.add_argument("--expect-sha256", help="Compare the inventory digest with the report")
    args = parser.parse_args(argv)
    if args.expect_sha256 is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect_sha256):
        parser.error("Expected a 64-digit SHA-256 digest")
    try:
        project = args.project.resolve(strict=True)
        if args.save:
            dest = args.save.resolve()
            if any(dest.is_relative_to(project / tree) for tree in ("drafts", "raw")):
                raise ValueError("Keep the manifest outside both input directories")
        entries = inventory(project)
        content = serialize(entries)
        digest = hashlib.sha256(content).hexdigest()
        print(f"{len(entries)} files, manifest SHA-256 {digest}")
        differences = compare(args.compare.read_bytes(), entries) if args.compare else []
        for line in differences:
            print(line)
        if args.expect_sha256 and digest != args.expect_sha256.lower():
            print("Manifest digest differs from the expected value", file=sys.stderr)
            return 1
        if differences:
            return 1
        if args.prepare:
            if args.save and args.save.resolve().is_relative_to(args.prepare.resolve()):
                raise ValueError("Keep the manifest outside the review copy")
            if args.save and (args.save.exists() or args.save.is_symlink()):
                raise ValueError("Refusing to replace an existing manifest")
            prepare_review(project, args.prepare, entries)
        if args.save:
            with args.save.open("xb") as stream:
                stream.write(content)
    except (OSError, ValueError) as exc:
        print(f"Cannot check review inputs: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
