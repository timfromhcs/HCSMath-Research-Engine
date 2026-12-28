"""Characterize the Rust so_rsi fixtures against the Python reference."""

from __future__ import annotations

from pathlib import Path

from hcsmath.so_rsi import summarize_records

FIXTURES = Path(__file__).resolve().parents[1] / "rust" / "fixtures" / "so_rsi"


def _lines(path: Path) -> list[str]:
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line]


def test_rust_so_rsi_fixtures_match_python_reference() -> None:
    inputs = sorted(FIXTURES.glob("*.in"))
    expecteds = sorted(FIXTURES.glob("*.expected"))
    assert inputs, "missing so_rsi input fixtures"
    assert {p.stem for p in inputs} == {p.stem for p in expecteds}, "fixture inputs/expected must pair up"
    for inp in inputs:
        records = [{"outcome": line} for line in _lines(inp)]
        expected: dict[str, int] = {}
        for line in _lines(inp.with_suffix(".expected")):
            outcome, count = line.split("\t")
            expected[outcome] = int(count)
        assert summarize_records(records)["by_outcome"] == expected, inp.name
