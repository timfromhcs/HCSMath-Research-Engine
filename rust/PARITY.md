# Rust parity receipt — Q-V23-11

Scope: first pure deterministic module `so_rsi.summarize_records`; no external crates.

Python reference command (2026-12-26):

```bash
PYTHONPATH=src python -c 'from hcsmath.so_rsi import summarize_records; records=[{"outcome":"closed"},{"outcome":"goals"},{"outcome":"closed"},{"outcome":"error"},{"outcome":"unknown"}]; print(summarize_records(records))'
```

Expected Python result:

```text
{'records': 5, 'by_outcome': {'closed': 2, 'error': 1, 'goals': 1, 'unknown': 1}}
```

Rust parity tests in `crates/hcsmath-core/tests/so_rsi_parity.rs` assert the same counts and sorted-key behavior. This is a per-module parity result, not a claim that the full engine has been ported.

## 2026-12-28 — Q-V24-8 characterization fixtures (G74)

Scope: `so_rsi.summarize_records` outcome histogram only. The full diagnostics output (`detect_anomalies`, `error_signature`, `sanitize_records`, `MAX_RECORDS`) is not ported or characterized; Python remains the reference.

Fixture format (`rust/fixtures/so_rsi/`): `<name>.in` is one outcome per line (no empty outcomes; a zero-byte file is the empty input). `<name>.expected` is sorted `outcome<TAB>count` lines (zero-byte file is the empty summary). ASCII outcomes only, so Rust `BTreeMap` order and Python `sorted` order agree.

Fixtures: `basic` (the existing parity case), `duplicates` (3×closed + 1×error), `single`, `empty`.

Commands:
- Rust: `cargo test --manifest-path rust/Cargo.toml -p hcsmath-core --test so_rsi_fixtures`
- Python characterization: `python -m pytest -q tests/test_rust_fixtures.py`

Result: both green (1 Rust test, 1 Python test; full-suite/CI receipt in STATUS.md). This is a per-module parity result, not a full-port claim; the port remains gated on each module passing G74.
