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
