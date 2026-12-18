import unittest

from hcsmath.__main__ import _cli_safe


class CliEncodingTests(unittest.TestCase):
    def test_utf8_passthrough(self) -> None:
        self.assertEqual(_cli_safe("a → b", encoding="utf-8"), "a → b")

    def test_cp1252_arrow_fallback(self) -> None:
        self.assertEqual(_cli_safe("a → b", encoding="cp1252"), "a -> b")

    def test_cp1252_quantifiers_and_bounds(self) -> None:
        self.assertEqual(_cli_safe("∀ n, n ≤ 1", encoding="cp1252"), "forall n, n <= 1")


if __name__ == "__main__":
    unittest.main()
