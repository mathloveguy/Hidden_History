"""Tests for project-relative review manifests."""

from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
from pathlib import Path
import tempfile
import unittest

from review_inputs import compare, main


class ReviewInputsTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.study = Path(scratch.name) / "study"
        self.raw = self.study / "raw" / "folio 1"
        self.draft = self.study / "drafts" / "manuscripts" / "한글.md"
        for path in [self.raw, self.draft]:
            path.parent.mkdir(parents=True)
            path.write_bytes(b"abc")
        self.manifest = self.study / "review.sha256"

    def invoke(self, *args):
        self.output = io.StringIO()
        with redirect_stdout(self.output), redirect_stderr(self.output):
            return main([str(self.study), *map(str, args)])

    def test_checksum_format_and_unrelated_files(self):
        digest = hashlib.sha256(b"abc").hexdigest()
        expected = f"{digest}  drafts/manuscripts/한글.md\n{digest}  raw/folio 1\n".encode()
        self.assertEqual(self.invoke("--save", self.manifest), 0)
        self.assertEqual(self.manifest.read_bytes(), expected)
        (self.study / "HANDOFF.md").write_text("Later note")
        self.assertEqual(self.invoke("--compare", self.manifest,
                                     "--expect-sha256", hashlib.sha256(expected).hexdigest()), 0)
        self.assertEqual(self.invoke("--expect-sha256", "0" * 64), 1)

    def test_differences_and_no_overwrite(self):
        self.assertEqual(self.invoke("--save", self.manifest), 0)
        before = self.manifest.read_bytes()
        self.raw.rename(self.raw.with_name("later"))
        self.draft.write_text("updated")
        self.assertEqual(self.invoke("--compare", self.manifest), 1)
        for label in ["ADDED", "MISSING", "CHANGED", hashlib.sha256(b"updated").hexdigest()]:
            self.assertIn(label, self.output.getvalue())
        self.assertEqual(self.invoke("--save", self.manifest), 2)
        self.assertEqual(self.manifest.read_bytes(), before)

    def test_does_not_write_inside_inputs(self):
        for folder in (self.draft.parent, self.raw.parent):
            dest = folder / "index.txt"
            self.assertEqual(self.invoke("--save", dest), 2)
            self.assertFalse(dest.exists())

    def test_incomplete_trees_and_links_fail(self):
        self.raw.unlink()
        self.assertEqual(self.invoke(), 2)
        self.raw.symlink_to(self.draft)
        self.assertEqual(self.invoke(), 2)
        self.raw.unlink()
        self.raw.parent.rmdir()
        self.assertEqual(self.invoke(), 2)
        self.raw.parent.symlink_to(self.draft.parent, target_is_directory=True)
        self.assertEqual(self.invoke(), 2)

    def test_reject_untrusted_or_duplicate_paths(self):
        digest = b"a" * 64
        line = digest + b"  raw/book\n"
        for text in [b"", b"invalid", line * 2, digest + b"  raw/../x", digest + b"  /book"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                compare(text, {})


if __name__ == "__main__":
    unittest.main()
