#!/usr/bin/env python3
"""OQ-6: Benchmark SQLite rollback journal vs WAL mode for HCSMath TheoremDB.

Compares:
  - rollback journal (default): single writer, readers block during write
  - WAL mode: readers don't block writers, better concurrency

Metrics:
  - Write throughput (records/sec with concurrent readers)
  - Read latency under write load
  - Total wall time for mixed workload

Usage: .venv/Scripts/python.exe scripts/benchmark_sqlite_wal.py
Output: research/SQLITE_WAL_BENCHMARK_2026-12-23.md
"""
from __future__ import annotations

import json
import sqlite3
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_benchmark(journal_mode: str, db_path: Path, num_writers: int = 2,
                  num_readers: int = 4, records_per_writer: int = 200) -> dict:
    """Run a mixed read/write workload and return metrics."""
    conn = sqlite3.connect(str(db_path), check_same_thread=False, timeout=10)
    conn.execute(f"PRAGMA journal_mode={journal_mode}")
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS theorems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            data TEXT NOT NULL
        )
    """)
    conn.commit()

    errors = []
    write_times = []
    read_latencies = []
    lock = threading.Lock()

    def writer(wid: int):
        nonlocal conn
        wconn = sqlite3.connect(str(db_path), timeout=10)
        wconn.execute("PRAGMA busy_timeout=5000")
        start = time.monotonic()
        for i in range(records_per_writer):
            try:
                wconn.execute(
                    "INSERT INTO theorems (title, data) VALUES (?, ?)",
                    (f"writer-{wid}-record-{i}", "x" * 100))
                wconn.commit()
            except sqlite3.OperationalError as e:
                with lock:
                    errors.append(f"writer {wid}: {e}")
        elapsed = time.monotonic() - start
        with lock:
            write_times.append(elapsed)
        wconn.close()

    def reader(rid: int):
        nonlocal conn
        rconn = sqlite3.connect(str(db_path), timeout=10)
        rconn.execute("PRAGMA busy_timeout=5000")
        for _ in range(50):
            start = time.monotonic()
            try:
                rconn.execute("SELECT COUNT(*) FROM theorems").fetchone()
            except sqlite3.OperationalError as e:
                with lock:
                    errors.append(f"reader {rid}: {e}")
            latency = time.monotonic() - start
            with lock:
                read_latencies.append(latency)
            time.sleep(0.01)
        rconn.close()

    threads = []
    for wid in range(num_writers):
        t = threading.Thread(target=writer, args=(wid,))
        threads.append(t)
    for rid in range(num_readers):
        t = threading.Thread(target=reader, args=(rid,))
        threads.append(t)

    total_start = time.monotonic()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    total_elapsed = time.monotonic() - total_start

    conn.close()

    total_records = num_writers * records_per_writer
    return {
        "journal_mode": journal_mode,
        "total_records": total_records,
        "total_wall_s": round(total_elapsed, 2),
        "write_throughput_records_per_s": round(total_records / total_elapsed, 1),
        "avg_write_time_s": round(sum(write_times) / len(write_times), 2) if write_times else 0,
        "avg_read_latency_ms": round(sum(read_latencies) / len(read_latencies) * 1000, 2) if read_latencies else 0,
        "max_read_latency_ms": round(max(read_latencies) * 1000, 2) if read_latencies else 0,
        "errors": errors[:5],
        "error_count": len(errors),
    }


def main() -> int:
    print("== OQ-6: SQLite WAL vs Rollback Journal Benchmark ==")
    results = {}
    with tempfile.TemporaryDirectory(prefix="hcsmath-sqlite-bench-") as td:
        for mode in ("DELETE", "WAL"):
            print(f"\n== Journal mode: {mode} ==")
            db_path = Path(td) / f"bench-{mode}.db"
            result = run_benchmark(mode, db_path)
            results[mode] = result
            print(json.dumps(result, indent=2))

    print("\n== Comparison ==")
    rollback = results["DELETE"]
    wal = results["WAL"]
    print(f"Write throughput: {rollback['write_throughput_records_per_s']} vs {wal['write_throughput_records_per_s']} records/s")
    print(f"Avg read latency: {rollback['avg_read_latency_ms']} vs {wal['avg_read_latency_ms']} ms")
    print(f"Max read latency: {rollback['max_read_latency_ms']} vs {wal['max_read_latency_ms']} ms")
    print(f"Total wall time: {rollback['total_wall_s']} vs {wal['total_wall_s']} s")

    # Decision report
    report = f"""# SQLite WAL vs Rollback Journal Benchmark (2026-12-23)

OQ-6 evaluation for HCSMath TheoremDB concurrency.

## Workload

- 2 writer threads, 4 reader threads
- 200 records per writer (400 total)
- 50 reads per reader with 10ms sleep between
- busy_timeout=5000ms

## Results

| Metric | Rollback (DELETE) | WAL | Delta |
|---|---|---|---|
| Write throughput | {rollback['write_throughput_records_per_s']} rec/s | {wal['write_throughput_records_per_s']} rec/s | {wal['write_throughput_records_per_s'] - rollback['write_throughput_records_per_s']:+.1f} |
| Avg read latency | {rollback['avg_read_latency_ms']} ms | {wal['avg_read_latency_ms']} ms | {wal['avg_read_latency_ms'] - rollback['avg_read_latency_ms']:+.2f} ms |
| Max read latency | {rollback['max_read_latency_ms']} ms | {wal['max_read_latency_ms']} ms | {wal['max_read_latency_ms'] - rollback['max_read_latency_ms']:+.2f} ms |
| Total wall time | {rollback['total_wall_s']} s | {wal['total_wall_s']} s | {wal['total_wall_s'] - rollback['total_wall_s']:+.2f} s |
| Errors | {rollback['error_count']} | {wal['error_count']} | — |

## Decision

See AGENT_PLAN_V17.md OQ-6 for the decision. Current: rollback journal
(default). WAL stays off unless multi-writer load requires it.

## Caveats

- In-memory DB (`:memory:`) is used by default in TheoremDB — WAL has no
  effect on in-memory databases.
- WAL creates `-wal`/`-shm` sidecar files that need explicit cleanup.
- The current RLock-based serialization in TheoremDB already handles
  single-process concurrency; WAL only helps cross-process access.
"""
    report_path = ROOT / "research" / "SQLITE_WAL_BENCHMARK_2026-12-23.md"
    report_path.write_text(report, encoding="utf-8")
    print(f"\nReport written to {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
