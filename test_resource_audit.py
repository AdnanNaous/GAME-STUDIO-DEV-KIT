import os
from pathlib import Path
import tempfile
import unittest
from resource_audit import audit, GIB


class ResourceAuditTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.root = Path(self.t.name) / "project"
        self.root.mkdir()
        self.scratch = self.root / "scratch"
        self.scratch.mkdir()
        (self.scratch / "a.txt").write_bytes(b"12345")
        (self.scratch / "b.txt").write_bytes(b"678")
        (self.root / "source.txt").write_bytes(b"protected")
        self.external = Path(self.t.name) / "outside"
        self.external.mkdir()
        (self.external / "secret").write_bytes(b"not allowed")
    def tearDown(self):
        self.t.cleanup()
    def test_explicit_count(self):
        r = audit(self.root, ["scratch"], 0)
        self.assertEqual(r["paths"][0]["logical_bytes"], 8)
        self.assertEqual(r["paths"][0]["files"], 2)
        self.assertTrue(r["scan_complete"])
    def test_free_only(self):
        r = audit(self.root, [], 0)
        self.assertEqual(r["entries_examined"], 0)
        self.assertTrue(r["scan_complete"])
    def test_traversal(self):
        with self.assertRaises(ValueError):
            audit(self.root, ["../outside"], 0)
    def test_wildcard(self):
        with self.assertRaises(ValueError):
            audit(self.root, ["scratch/*"], 0)
    def test_absolute(self):
        with self.assertRaises(ValueError):
            audit(self.root, [str(self.external)], 0)
    def test_dot(self):
        with self.assertRaises(ValueError):
            audit(self.root, ["."], 0)
    def test_overlap(self):
        with self.assertRaises(ValueError):
            audit(self.root, ["scratch", "scratch/a.txt"], 0)
    def test_missing(self):
        self.assertFalse(audit(self.root, ["missing"], 0)["paths"][0]["exists"])
    def test_limit(self):
        r = audit(self.root, ["scratch"], 0, max_entries=2)
        self.assertFalse(r["scan_complete"])
        self.assertLessEqual(r["entries_examined"], 2)
    def test_planned_space(self):
        base = audit(self.root, [], 0)
        r = audit(self.root, [], 1, base["free_bytes"]/GIB+10)
        self.assertFalse(r["projected_space_ok"])
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            audit(self.root, [], float("inf"))
    def test_symlink(self):
        try:
            os.symlink(self.external, self.scratch / "link", target_is_directory=True)
        except OSError:
            self.skipTest("symlink unavailable")
        with self.assertRaises(ValueError):
            audit(self.root, ["scratch/link"], 0)
        r = audit(self.root, ["scratch"], 0)
        self.assertEqual(r["paths"][0]["logical_bytes"], 8)
        self.assertEqual(r["paths"][0]["skipped_links_or_devices"], 1)
        self.assertFalse(r["scan_complete"])
    def test_readonly(self):
        before = {p: (p.stat().st_size, p.stat().st_mtime_ns) for p in self.root.rglob("*") if p.is_file()}
        audit(self.root, ["scratch"], 0)
        after = {p: (p.stat().st_size, p.stat().st_mtime_ns) for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)
        self.assertEqual((self.root / "source.txt").read_bytes(), b"protected")


if __name__ == "__main__":
    unittest.main()
