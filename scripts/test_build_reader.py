"""Boundaries of the portable reader."""

from pathlib import Path
import json
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import build_reader as reader


class ReaderTests(unittest.TestCase):
    def test_zip_preserves_relative_links_without_neighboring_files(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            site = base / "site"
            (site / "files").mkdir(parents=True)
            (site / "files/study.pdf").write_bytes(b"paper")
            (site / "index.html").write_text("files/study.pdf", encoding="utf-8")
            (base / "private.txt").write_text("private", encoding="utf-8")
            archive = base / "reader.zip"
            reader.pack(site, archive)
            with ZipFile(archive) as bundle:
                self.assertEqual(bundle.namelist(), [
                    "Hidden-History/files/study.pdf", "Hidden-History/index.html"
                ])
                target = bundle.read("Hidden-History/index.html").decode()
                self.assertEqual(bundle.read("Hidden-History/" + target), b"paper")
            with self.assertRaises(FileExistsError):
                reader.pack(site, archive)

    def test_data_cannot_end_script(self):
        data = {"title": "</script>海"}
        encoded = reader.serialize(data)
        self.assertNotIn("<", encoded)
        self.assertEqual(data, json.loads(encoded))

    def test_render_only_approved_local_routes_and_no_embeds(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            paper = base / "paper.md"
            paper.write_text(
                "[source](sources.md) [other](../private.txt)\n"
                "<script>hello</script> ![map](https://example.org/map.png)",
                encoding="utf-8",
            )
            html = reader.article(paper, base, {base / "sources.md": "#study/sources"})
            self.assertIn('href="#study/sources"', html)
            self.assertNotIn("private.txt", html)
            self.assertNotIn("<script", html)
            self.assertNotIn("<img", html)

    def test_reject_linked_evidence_directory(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            study = base / "study"
            study.mkdir()
            private = base / "private"
            private.mkdir()
            (private / "log.md").touch()
            (study / "evidence").symlink_to(private, target_is_directory=True)
            with self.assertRaises(ValueError):
                reader.local_file(study, study / "evidence/log.md")

    def test_build_supports_nested_evidence_numeric_year_sort_and_rejects_unverified(self):
        import yaml
        from test_validate_project import make_valid_package

        with TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            fake_root = base / "repo"
            (fake_root / "projects").mkdir(parents=True)
            (fake_root / "METHODOLOGY.md").write_text("# Methodology\n\nBody.\n", encoding="utf-8")
            (fake_root / "LICENSE").write_text("MIT\n", encoding="utf-8")

            geo_country = sorted(
                json.loads((reader.ASSETS / "geography.json").read_text(encoding="utf-8"))["countries"]
            )[0]
            s_old = make_valid_package(fake_root / "projects", slug="793-early-chronicle", published=True)
            s_new = make_valid_package(fake_root / "projects", slug="1880-modern-case", published=True)
            for pkg in (s_old, s_new):
                meta = yaml.safe_load((pkg / "meta.yaml").read_text(encoding="utf-8"))
                meta["countries_modern"] = [geo_country]
                (pkg / "meta.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
                readme = pkg / "README.md"
                readme.write_text(
                    readme.read_text(encoding="utf-8")
                    + f"\n- [English](manuscripts/{pkg.name}-en.pdf) · [TeX](manuscripts/{pkg.name}-en.tex)\n",
                    encoding="utf-8",
                )
            nested = s_old / "evidence" / "sub" / "data.csv"
            nested.parent.mkdir(parents=True)
            nested.write_text("a,b\n1,2\n", encoding="utf-8")
            (s_old / "evidence" / "ATTRIBUTION.md").write_text(
                "# Attribution\n\n- `sub/data.csv`: Public domain test fixture.\n",
                encoding="utf-8",
            )

            out = base / "out"
            orig_root = reader.ROOT
            try:
                reader.ROOT = fake_root
                count = reader.build(out)
            finally:
                reader.ROOT = orig_root

            self.assertEqual(count, 2)
            payload = json.loads((out / "studies.json").read_text(encoding="utf-8"))
            self.assertEqual(
                [s["meta"]["slug"] for s in payload["studies"]],
                ["793-early-chronicle", "1880-modern-case"],
            )
            self.assertTrue((out / "files" / "793-early-chronicle" / "sub" / "data.csv").is_file())
            self.assertIn("sub/data.csv", str(payload["studies"][0]))

            make_valid_package(fake_root / "projects", slug="1900-unverified-draft", published=False)
            out_bad = base / "out-bad"
            try:
                reader.ROOT = fake_root
                with self.assertRaises(ValueError):
                    reader.build(out_bad)
            finally:
                reader.ROOT = orig_root
