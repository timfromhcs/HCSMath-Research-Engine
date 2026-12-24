"""Tests for scripts/freeze_inventory.py (plan V12 G9, Q-V12-9)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import freeze_inventory  # noqa: E402

LEAN_A = "namespace X\ntheorem a : True := trivial\nend X\n"
LEAN_B = "namespace Y\ntheorem b : 1 = 1 := rfl\ntheorem c : 2 = 2 := rfl\nend Y\n"


def make_tree(tmp: Path, files: dict[str, str]) -> Path:
    d = tmp / "lean" / "HCSMath"
    d.mkdir(parents=True)
    for name, text in files.items():
        (d / name).write_text(text, encoding="utf-8")
    return tmp


class Generate(unittest.TestCase):
    def test_entries_sorted_by_file_and_declaration(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), {"B.lean": LEAN_B, "A.lean": LEAN_A})
            entries = freeze_inventory.generate(root)
            self.assertEqual(3, len(entries))
            self.assertTrue(entries[0].startswith("A.lean:X.a:"))
            self.assertTrue(entries[1].startswith("B.lean:Y.b:"))
            self.assertTrue(entries[2].startswith("B.lean:Y.c:"))

    def test_entry_format(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), {"A.lean": LEAN_A})
            entry = freeze_inventory.generate(root)[0]
            file_name, qname, digest = entry.split(":")
            self.assertEqual("A.lean", file_name)
            self.assertEqual("X.a", qname)
            self.assertEqual(64, len(digest))

    def test_empty_tree(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), {})
            self.assertEqual([], freeze_inventory.generate(root))


class RenderAndCheck(unittest.TestCase):
    def test_render_header_has_count_and_date(self) -> None:
        text = freeze_inventory.render(
            ["A.lean:X.a:" + "0" * 64], "2026-12-18", version="v35"
        )
        self.assertIn("inventory v35 2026-12-18", text)
        self.assertIn("2026-12-18", text)
        self.assertIn("(1 declarations)", text)
        self.assertIn("A.lean:X.a:", text)

    def test_check_ok_and_drift(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), {"A.lean": LEAN_A})
            entries = freeze_inventory.generate(root)
            inv = Path(d) / "inv.txt"
            inv.write_text(freeze_inventory.render(entries, "2026-12-18"),
                           encoding="utf-8")
            self.assertEqual(0, freeze_inventory.main(
                ["--root", str(root), "--check", str(inv)]))
            # drift: pin a different statement hash
            inv.write_text(freeze_inventory.render(
                ["A.lean:X.a:" + "f" * 64], "2026-12-18"), encoding="utf-8")
            self.assertEqual(1, freeze_inventory.main(
                ["--root", str(root), "--check", str(inv)]))

    def test_out_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), {"A.lean": LEAN_A})
            out = Path(d) / "CORPUS_FREEZE_v36_2026-12-24.txt"
            self.assertEqual(0, freeze_inventory.main(
                ["--root", str(root), "--out", str(out)]))
            self.assertTrue(out.is_file())
            self.assertEqual(1, len(freeze_inventory.read_entries(out)))
            header = out.read_text(encoding="utf-8").splitlines()[0]
            self.assertIn("inventory v36 2026-12-24", header)


if __name__ == "__main__":
    unittest.main()
