"""Regression tests for deterministic Inno Setup input metadata."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import normalize_inno_inputs as normalize  # noqa: E402


class NormalizeInnoInputs(unittest.TestCase):
    def _make_tree(self, root: Path) -> dict[Path, bytes]:
        contents: dict[Path, bytes] = {}
        for relative in normalize.DEFAULT_INPUTS:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            data = f"contents of {relative.as_posix()}".encode()
            path.write_bytes(data)
            os.utime(path, (1, 1))
            contents[path] = data
        return contents

    def test_normalizes_every_input_without_changing_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            contents = self._make_tree(root)
            epoch = 1798133049
            touched = normalize.normalize_inputs(root, epoch)
            self.assertEqual(touched, [root / item for item in normalize.DEFAULT_INPUTS])
            for path, data in contents.items():
                self.assertEqual(int(path.stat().st_mtime), epoch)
                self.assertEqual(path.read_bytes(), data)

    def test_normalization_is_independent_of_checkout_directory(self) -> None:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            roots = [Path(first), Path(second)]
            for root in roots:
                self._make_tree(root)
            normalize.normalize_inputs(roots[0], 1798133049)
            normalize.normalize_inputs(roots[1], 1798133049)
            for relative in normalize.DEFAULT_INPUTS:
                self.assertEqual(
                    int((roots[0] / relative).stat().st_mtime),
                    int((roots[1] / relative).stat().st_mtime),
                )

    def test_missing_input_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._make_tree(root)
            (root / "dist-exe" / "HCSMath.exe").unlink()
            with self.assertRaises(ValueError):
                normalize.normalize_inputs(root, 1798133049)

    def test_missing_or_invalid_epoch_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._make_tree(root)
            with mock.patch.dict(os.environ, {"SOURCE_DATE_EPOCH": ""}):
                for value in (None, "", "not-a-number", -1, 0x100000000):
                    with self.subTest(value=value), self.assertRaises(ValueError):
                        normalize.normalize_inputs(root, value)


if __name__ == "__main__":
    unittest.main()
