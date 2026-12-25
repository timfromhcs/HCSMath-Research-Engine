"""Theorem/conjecture/research database: SQLite + JSONL export/import.

Hard guard: status ``formally_verified`` can only be set with
``lean_kernel_checked=True`` AND the exact proposition hash of the stored
statement. Anything else raises ``ValueError``. No other status claims
verification; bounded numerics or a clean textual audit never suffice.
"""
from __future__ import annotations

import json
import sqlite3
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import Enum
from functools import wraps
from pathlib import Path
from threading import RLock

from .ast_nodes import Node, from_dict, proposition_hash, to_dict


# UP042: keep the str, Enum mixin for stable str()/serialization behavior.
class Status(str, Enum):  # noqa: UP042
    CONJECTURE = "conjecture"
    PENDING_VERIFICATION = "pending_verification"
    FORMALLY_VERIFIED = "formally_verified"
    REFUTED = "refuted"
    FAILED = "failed"

def _now() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")

@dataclass
class TheoremRecord:
    id: int | None
    title: str
    statement: Node
    proposition_hash: str
    status: Status
    lean_kernel_checked: bool
    created_at: str
    updated_at: str
    def to_dict(self) -> dict:
        return {"id": self.id, "title": self.title,
                "statement": to_dict(self.statement),
                "proposition_hash": self.proposition_hash,
                "status": self.status.value,
                "lean_kernel_checked": self.lean_kernel_checked,
                "created_at": self.created_at, "updated_at": self.updated_at}

_SCHEMA = """CREATE TABLE IF NOT EXISTS theorems (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  statement_json TEXT NOT NULL,
  proposition_hash TEXT NOT NULL,
  status TEXT NOT NULL,
  lean_kernel_checked INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL)"""

class DatabaseClosedError(sqlite3.ProgrammingError):
    """Raised when a public DB operation is attempted after close()."""


class TransactionRecoveryError(sqlite3.OperationalError):
    """Raised when a failed savepoint cleanup requires explicit recovery."""


def _close_operation(fn):
    """Mark the idempotent close operation for lifecycle decorators."""
    fn._hcsmath_close = True
    fn._hcsmath_lifecycle = True
    return fn


def _recovery_operation(fn):
    """Mark the explicit transaction-recovery operation."""
    fn._hcsmath_lifecycle = True
    return fn


def _synchronized(fn):
    @wraps(fn)
    def wrapped(self, *args, **kwargs):
        with self._lock:
            self._check_lifecycle(fn)
            return fn(self, *args, **kwargs)
    return wrapped


class TheoremDB:
    def __init__(self, path: str | Path = ":memory:"):
        # The local GUI serves requests on worker threads. Serialize access to
        # this connection, including nested operations such as add -> get.
        self._lock = RLock()
        # Explicit cross-process contention policy (V16-A06 note 1):
        # named timeout + busy_timeout instead of relying on stdlib
        # defaults. WAL stays off (V17 OQ-6: benchmark first).
        self.conn = sqlite3.connect(str(path), check_same_thread=False, timeout=5.0)
        self.conn.row_factory = sqlite3.Row
        self._closed = False
        self._transaction_broken = False
        try:
            self.conn.execute("PRAGMA busy_timeout = 5000")
            self.conn.execute(_SCHEMA); self.conn.commit()
        except BaseException:
            self.conn.close()
            self._closed = True
            raise

    def _check_lifecycle(self, fn=None):
        """Apply the shared closed/recovery guard under the DB lock.

        ``fn=None`` is used by ``__enter__`` and therefore applies both checks;
        decorated lifecycle operations supply their explicit markers.
        """
        if self._closed and not getattr(fn, "_hcsmath_close", False):
            raise DatabaseClosedError("database is closed")
        if self._transaction_broken and not getattr(
                fn, "_hcsmath_lifecycle", False):
            raise TransactionRecoveryError(
                "transaction recovery required after savepoint cleanup failure"
            )

    @_synchronized
    @_close_operation
    def close(self):
        if not self._closed:
            # Publish the closed flag only after SQLite has finished closing.
            # Otherwise another thread can observe _closed and use conn while
            # close is still in progress (notably on Windows/Python 3.14).
            self.conn.close()
            self._closed = True
    @_synchronized
    @_recovery_operation
    def recover_transaction(self):
        """Explicitly roll back a transaction after cleanup failure.

        This discards any caller-owned outer transaction as well as the import;
        it is intentionally an explicit recovery operation, not an automatic
        rollback that could destroy unrelated work. Raw callers of the public
        ``conn`` attribute can bypass this guard and must recover or close it
        themselves.
        """
        self.conn.rollback()
        self._transaction_broken = False

    def __enter__(self):
        with self._lock:
            self._check_lifecycle()
        return self

    def __exit__(self, *a): self.close()

    @staticmethod
    def _guard(status: Status, lean_kernel_checked: bool,
               supplied_hash: str | None, actual_hash: str) -> None:
        if status is Status.FORMALLY_VERIFIED:
            if not lean_kernel_checked:
                raise ValueError("formally_verified requires lean_kernel_checked=True")
            if supplied_hash != actual_hash:
                raise ValueError("formally_verified requires the exact proposition hash "
                                 f"{actual_hash}, got {supplied_hash!r}")

    def _insert(self, title: str, statement: Node, status: Status,
                lean_kernel_checked: bool, proposition_hash_value: str | None) -> int:
        """Validate and insert one row without committing the transaction.

        The caller owns the transaction boundary.  Keeping this separate from
        ``add`` lets JSONL import roll back all rows if any later row fails.
        """
        status = Status(status)
        h = proposition_hash(statement)
        self._guard(status, lean_kernel_checked, proposition_hash_value, h)
        now = _now()
        cur = self.conn.execute(
            "INSERT INTO theorems (title, statement_json, proposition_hash, status,"
            " lean_kernel_checked, created_at, updated_at) VALUES (?,?,?,?,?,?,?)",
            (title, json.dumps(to_dict(statement), sort_keys=True), h, status.value,
             int(lean_kernel_checked), now, now))
        return cur.lastrowid

    @_synchronized
    def add(self, title: str, statement: Node, status: Status = Status.CONJECTURE,
            lean_kernel_checked: bool = False,
            proposition_hash_value: str | None = None) -> TheoremRecord:
        record_id = self._insert(title, statement, status, lean_kernel_checked,
                                 proposition_hash_value)
        self.conn.commit()
        return self.get(record_id)

    def _row(self, row) -> TheoremRecord:
        return TheoremRecord(row["id"], row["title"],
                             from_dict(json.loads(row["statement_json"])),
                             row["proposition_hash"], Status(row["status"]),
                             bool(row["lean_kernel_checked"]),
                             row["created_at"], row["updated_at"])

    @_synchronized
    def get(self, record_id: int) -> TheoremRecord:
        row = self.conn.execute("SELECT * FROM theorems WHERE id=?",
                                (record_id,)).fetchone()
        if row is None:
            raise KeyError(f"no theorem record {record_id}")
        return self._row(row)

    @_synchronized
    def list(self, status: Status | None = None) -> list[TheoremRecord]:
        if status is None:
            rows = self.conn.execute("SELECT * FROM theorems ORDER BY id")
        else:
            rows = self.conn.execute(
                "SELECT * FROM theorems WHERE status=? ORDER BY id", (Status(status).value,))
        return [self._row(r) for r in rows]

    @_synchronized
    def search(self, query: str) -> list[TheoremRecord]:
        rows = self.conn.execute(
            "SELECT * FROM theorems WHERE title LIKE ? ORDER BY id",
            (f"%{query}%",))
        return [self._row(r) for r in rows]

    @_synchronized
    def update_status(self, record_id: int, status: Status,
                      lean_kernel_checked: bool = False,
                      proposition_hash_value: str | None = None) -> TheoremRecord:
        rec = self.get(record_id); status = Status(status)
        self._guard(status, lean_kernel_checked, proposition_hash_value,
                    rec.proposition_hash)
        self.conn.execute(
            "UPDATE theorems SET status=?, lean_kernel_checked=?, updated_at=? WHERE id=?",
            (status.value, int(lean_kernel_checked), _now(), record_id))
        self.conn.commit()
        return self.get(record_id)

    @_synchronized
    def delete(self, record_id: int) -> None:
        cur = self.conn.execute("DELETE FROM theorems WHERE id=?", (record_id,))
        self.conn.commit()
        if cur.rowcount == 0:
            raise KeyError(f"no theorem record {record_id}")

    @_synchronized
    def export_jsonl(self, path: str | Path) -> int:
        # Hold the same lock as writers so the exported snapshot cannot race
        # a concurrent add/import/update/delete operation.
        records = self.list()
        Path(path).write_text(
            "".join(json.dumps(r.to_dict(), sort_keys=True) + "\n" for r in records),
            encoding="utf-8")
        return len(records)

    @_synchronized
    def import_jsonl(self, path: str | Path) -> int:
        # Parse and validate the complete input before changing the database.
        records = []
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            d = json.loads(line)
            records.append((d["title"], from_dict(d["statement"]), Status(d["status"]),
                            bool(d.get("lean_kernel_checked", False)),
                            d.get("proposition_hash")))
        # A savepoint works in legacy and autocommit modes and, unlike BEGIN,
        # also works inside an already-open outer transaction. The RLock keeps
        # this import atomic with respect to other public DB operations.
        had_outer_transaction = self.conn.in_transaction
        savepoint = f"hcsmath_import_{uuid.uuid4().hex}"
        self.conn.execute(f"SAVEPOINT {savepoint}")
        try:
            for record in records:
                self._insert(*record)
        except BaseException as exc:
            # Roll back only this import, preserving any caller-owned outer
            # transaction and its earlier work. If rollback itself fails, do
            # not release: releasing an outermost savepoint could commit a
            # partial import. Any cleanup failure blocks later public writes
            # until the caller explicitly recovers the transaction.
            try:
                self.conn.execute(f"ROLLBACK TO SAVEPOINT {savepoint}")
            except BaseException as cleanup_exc:
                self._transaction_broken = True
                exc.add_note(
                    "savepoint rollback failed; transaction recovery required; "
                    f"savepoint left open: {cleanup_exc}"
                )
                if isinstance(cleanup_exc, (KeyboardInterrupt, SystemExit)):
                    # A second process interrupt must not be swallowed; retain
                    # the primary error as context and keep recovery latched.
                    raise cleanup_exc from exc
                raise exc from None
            try:
                self.conn.execute(f"RELEASE SAVEPOINT {savepoint}")
            except BaseException as cleanup_exc:
                self._transaction_broken = True
                exc.add_note(
                    "savepoint release failed after rollback; transaction recovery "
                    f"required: {cleanup_exc}"
                )
                if isinstance(cleanup_exc, (KeyboardInterrupt, SystemExit)):
                    raise cleanup_exc from exc
            raise exc from None
        else:
            try:
                self.conn.execute(f"RELEASE SAVEPOINT {savepoint}")
            except BaseException as release_exc:
                # A failed release after successful inserts must not leave
                # committable partial rows. Try to undo the import before
                # reporting the release failure.
                try:
                    self.conn.execute(f"ROLLBACK TO SAVEPOINT {savepoint}")
                except BaseException as rollback_exc:
                    self._transaction_broken = True
                    release_exc.add_note(
                        "savepoint release and rollback failed; transaction recovery "
                        f"required: {rollback_exc}"
                    )
                    if isinstance(rollback_exc, (KeyboardInterrupt, SystemExit)):
                        raise rollback_exc from release_exc
                    raise release_exc from None
                try:
                    self.conn.execute(f"RELEASE SAVEPOINT {savepoint}")
                except BaseException as cleanup_exc:
                    self._transaction_broken = True
                    release_exc.add_note(
                        "savepoint release failed again after rollback; transaction "
                        f"recovery required: {cleanup_exc}"
                    )
                    if isinstance(cleanup_exc, (KeyboardInterrupt, SystemExit)):
                        raise cleanup_exc from release_exc
                raise release_exc from None
            if not had_outer_transaction:
                # Releasing an outermost savepoint commits it; retain the
                # previous explicit commit boundary for the normal case.
                self.conn.commit()
        return len(records)
