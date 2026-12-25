# SQLite WAL vs Rollback Journal — cross-process benchmark (2026-12-25)

OQ-6 cross-process evaluation for HCSMath TheoremDB concurrency.

## Workload

- 2 writer processes and 4 reader processes per mode
- 100 committed records per writer (200 total)
- 30 reads per reader with 10 ms sleep between reads
- `busy_timeout=5000ms`; `multiprocessing` `spawn` context
- one local run on Windows 11; metrics are measurements, not guarantees

## Results

| Metric | Rollback (DELETE) | WAL | Delta |
|---|---|---|---|
| Write throughput | 116.7 rec/s | 479.9 rec/s | +363.2 |
| Avg read latency | 43.18 ms | 0.11 ms | -43.07 ms |
| Max read latency | 352.96 ms | 1.81 ms | -351.15 ms |
| Total wall time | 1.71 s | 0.42 s | -1.29 s |
| Errors | 0 | 0 | — |

Raw metrics: `{"DELETE": {"avg_read_latency_ms": 43.18, "avg_write_time_s": 1.08, "error_count": 0, "errors": [], "journal_mode": "DELETE", "max_read_latency_ms": 352.96, "total_records": 200, "total_wall_s": 1.71, "write_throughput_records_per_s": 116.7}, "WAL": {"avg_read_latency_ms": 0.11, "avg_write_time_s": 0.21, "error_count": 0, "errors": [], "journal_mode": "WAL", "max_read_latency_ms": 1.81, "total_records": 200, "total_wall_s": 0.42, "write_throughput_records_per_s": 479.9}}`

## Decision

Keep the rollback journal as the default. TheoremDB defaults to `:memory:` and
serializes single-process access with `RLock`; this benchmark does not establish
a production multi-writer workload that requires WAL. Re-evaluate WAL only for
file-based, multi-process deployments with a measured contention requirement.

## Caveats

- WAL creates `-wal`/`-shm` sidecar files that need explicit cleanup.
- The in-memory default is unaffected by journal-mode selection.
- A single local run does not prove behavior under every filesystem or load.
