# SQLite WAL vs Rollback Journal Benchmark (2026-12-23)

OQ-6 evaluation for HCSMath TheoremDB concurrency.

## Workload

- 2 writer threads, 4 reader threads
- 200 records per writer (400 total)
- 50 reads per reader with 10ms sleep between
- busy_timeout=5000ms

## Results

| Metric | Rollback (DELETE) | WAL | Delta |
|---|---|---|---|
| Write throughput | 149.3 rec/s | 750.1 rec/s | +600.8 |
| Avg read latency | 43.01 ms | 0.23 ms | -42.78 ms |
| Max read latency | 802.31 ms | 6.0 ms | -796.31 ms |
| Total wall time | 2.68 s | 0.53 s | -2.15 s |
| Errors | 0 | 0 | — |

## Decision

See AGENT_PLAN_V17.md OQ-6 for the decision. Current: rollback journal
(default). WAL stays off unless multi-writer load requires it.

## Caveats

- In-memory DB (`:memory:`) is used by default in TheoremDB — WAL has no
  effect on in-memory databases.
- WAL creates `-wal`/`-shm` sidecar files that need explicit cleanup.
- The current RLock-based serialization in TheoremDB already handles
  single-process concurrency; WAL only helps cross-process access.
