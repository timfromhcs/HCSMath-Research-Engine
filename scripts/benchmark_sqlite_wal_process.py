#!/usr/bin/env python3
"""OQ-6: cross-process SQLite rollback-journal vs WAL benchmark.

The existing thread-based benchmark does not exercise cross-process locking.
This script uses ``multiprocessing`` with the ``spawn`` context so the result is
meaningful on Windows as well as POSIX. It writes a dated Markdown report and
prints the raw JSON metrics.

Usage:
  .venv/Scripts/python.exe scripts/benchmark_sqlite_wal_process.py \
      --report research/SQLITE_WAL_PROCESS_BENCHMARK_2026-12-25.md
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import sqlite3
import tempfile
import time
from pathlib import Path
from queue import Empty

ROOT = Path(__file__).resolve().parent.parent
WRITERS = 2
READERS = 4
RECORDS_PER_WRITER = 100
READS_PER_READER = 30


def _writer(db_path: str, wid: int, records: int, queue) -> None:
    errors: list[str] = []
    started = time.monotonic()
    try:
        conn = sqlite3.connect(db_path, timeout=10)
        conn.execute("PRAGMA busy_timeout=5000")
        for i in range(records):
            try:
                conn.execute(
                    "INSERT INTO theorems (title, data) VALUES (?, ?)",
                    (f"writer-{wid}-record-{i}", "x" * 100),
                )
                conn.commit()
            except sqlite3.OperationalError as exc:
                errors.append(f"writer {wid}: {exc}")
        conn.close()
    except Exception as exc:  # report worker failures to the parent
        errors.append(f"writer {wid}: {type(exc).__name__}: {exc}")
    queue.put({
        "kind": "writer",
        "elapsed_s": time.monotonic() - started,
        "errors": errors,
    })


def _reader(db_path: str, rid: int, reads: int, queue) -> None:
    errors: list[str] = []
    latencies: list[float] = []
    try:
        conn = sqlite3.connect(db_path, timeout=10)
        conn.execute("PRAGMA busy_timeout=5000")
        for _ in range(reads):
            started = time.monotonic()
            try:
                conn.execute("SELECT COUNT(*) FROM theorems").fetchone()
            except sqlite3.OperationalError as exc:
                errors.append(f"reader {rid}: {exc}")
            latencies.append(time.monotonic() - started)
            time.sleep(0.01)
        conn.close()
    except Exception as exc:  # report worker failures to the parent
        errors.append(f"reader {rid}: {type(exc).__name__}: {exc}")
    queue.put({"kind": "reader", "latencies_s": latencies, "errors": errors})


def run_mode(mode: str, db_path: Path) -> dict:
    """Run one journal mode with independent writer/reader processes."""
    conn = sqlite3.connect(str(db_path), timeout=10)
    conn.execute(f"PRAGMA journal_mode={mode}")
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS theorems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            data TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

    ctx = mp.get_context("spawn")
    queue = ctx.Queue()
    processes = []
    for wid in range(WRITERS):
        processes.append(ctx.Process(
            target=_writer, args=(str(db_path), wid, RECORDS_PER_WRITER, queue)))
    for rid in range(READERS):
        processes.append(ctx.Process(
            target=_reader, args=(str(db_path), rid, READS_PER_READER, queue)))

    started = time.monotonic()
    for process in processes:
        process.start()
    messages = []
    collection_errors = []
    for _ in processes:
        try:
            messages.append(queue.get(timeout=120))
        except Empty:
            collection_errors.append("worker did not report within 120s")
    for process in processes:
        process.join(timeout=5)
        if process.is_alive():
            process.terminate()
            process.join(timeout=5)
            collection_errors.append(f"worker {process.pid} did not exit")
    elapsed = time.monotonic() - started

    write_times = [m["elapsed_s"] for m in messages if m["kind"] == "writer"]
    read_latencies = [
        latency
        for m in messages if m["kind"] == "reader"
        for latency in m["latencies_s"]
    ]
    errors = collection_errors + [
        error for m in messages for error in m["errors"]
    ]
    total_records = WRITERS * RECORDS_PER_WRITER
    return {
        "journal_mode": mode,
        "total_records": total_records,
        "total_wall_s": round(elapsed, 2),
        "write_throughput_records_per_s": (
            round(total_records / elapsed, 1) if elapsed > 0 else 0
        ),
        "avg_write_time_s": (
            round(sum(write_times) / len(write_times), 2) if write_times else 0
        ),
        "avg_read_latency_ms": (
            round(sum(read_latencies) / len(read_latencies) * 1000, 2)
            if read_latencies else 0
        ),
        "max_read_latency_ms": (
            round(max(read_latencies) * 1000, 2) if read_latencies else 0
        ),
        "error_count": len(errors),
        "errors": errors[:5],
    }


def _report(results: dict[str, dict]) -> str:
    rollback = results["DELETE"]
    wal = results["WAL"]
    return f"""# SQLite WAL vs Rollback Journal — cross-process benchmark (2026-12-25)

OQ-6 cross-process evaluation for HCSMath TheoremDB concurrency.

## Workload

- {WRITERS} writer processes and {READERS} reader processes per mode
- {RECORDS_PER_WRITER} committed records per writer ({WRITERS * RECORDS_PER_WRITER} total)
- {READS_PER_READER} reads per reader with 10 ms sleep between reads
- `busy_timeout=5000ms`; `multiprocessing` `spawn` context
- one local run on Windows 11; metrics are measurements, not guarantees

## Results

| Metric | Rollback (DELETE) | WAL | Delta |
|---|---|---|---|
| Write throughput | {rollback['write_throughput_records_per_s']} rec/s | {wal['write_throughput_records_per_s']} rec/s | {wal['write_throughput_records_per_s'] - rollback['write_throughput_records_per_s']:+.1f} |
| Avg read latency | {rollback['avg_read_latency_ms']} ms | {wal['avg_read_latency_ms']} ms | {wal['avg_read_latency_ms'] - rollback['avg_read_latency_ms']:+.2f} ms |
| Max read latency | {rollback['max_read_latency_ms']} ms | {wal['max_read_latency_ms']} ms | {wal['max_read_latency_ms'] - rollback['max_read_latency_ms']:+.2f} ms |
| Total wall time | {rollback['total_wall_s']} s | {wal['total_wall_s']} s | {wal['total_wall_s'] - rollback['total_wall_s']:+.2f} s |
| Errors | {rollback['error_count']} | {wal['error_count']} | — |

Raw metrics: `{json.dumps(results, sort_keys=True)}`

## Decision

Keep the rollback journal as the default. TheoremDB defaults to `:memory:` and
serializes single-process access with `RLock`; this benchmark does not establish
a production multi-writer workload that requires WAL. Re-evaluate WAL only for
file-based, multi-process deployments with a measured contention requirement.

## Caveats

- WAL creates `-wal`/`-shm` sidecar files that need explicit cleanup.
- The in-memory default is unaffected by journal-mode selection.
- A single local run does not prove behavior under every filesystem or load.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--report",
        type=Path,
        default=ROOT / "research" / "SQLITE_WAL_PROCESS_BENCHMARK_2026-12-25.md",
        help="Markdown report path",
    )
    args = parser.parse_args()
    results = {}
    with tempfile.TemporaryDirectory(prefix="hcsmath-sqlite-process-") as td:
        for mode in ("DELETE", "WAL"):
            print(f"== Journal mode: {mode} ==", flush=True)
            result = run_mode(mode, Path(td) / f"bench-{mode}.db")
            results[mode] = result
            print(json.dumps(result, indent=2), flush=True)
    report = _report(results)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(report, encoding="utf-8")
    print(f"Report written to {args.report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
