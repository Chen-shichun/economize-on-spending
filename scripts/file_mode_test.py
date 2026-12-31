#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests for the file-mode reference helper."""
import tempfile
import unittest
from pathlib import Path

from safe_file_write import write_with_backup


class SafeFileWriteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def test_rewrite_creates_unique_backups_and_replaces_target(self):
        target = self.dir / "note.md"
        target.write_text("old", encoding="utf-8")
        first = write_with_backup(target, "new")
        self.assertEqual(target.read_text(encoding="utf-8"), "new")
        self.assertEqual(first.read_text(encoding="utf-8"), "old")
        second = write_with_backup(target, "newer")
        self.assertNotEqual(first, second)
        self.assertEqual(first.read_text(encoding="utf-8"), "old")
        self.assertEqual(second.read_text(encoding="utf-8"), "new")
        self.assertEqual(target.read_text(encoding="utf-8"), "newer")

    def test_failed_validation_keeps_original_and_cleans_temp(self):
        target = self.dir / "note.md"
        target.write_text("old", encoding="utf-8")

        def reject(_path):
            raise ValueError("bad content")

        with self.assertRaises(ValueError):
            write_with_backup(target, "new", validate=reject)
        self.assertEqual(target.read_text(encoding="utf-8"), "old")
        self.assertEqual(list(self.dir.glob("*.tmp")), [])
        backups = list(self.dir.glob("note.md.*.bak"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(encoding="utf-8"), "old")


if __name__ == "__main__":
    unittest.main()
