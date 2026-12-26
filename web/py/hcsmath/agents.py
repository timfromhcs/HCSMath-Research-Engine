"""Agent roles, task queue, checkpoints, bounded self-healing loop.

Foundation only: stages dispatch to registered handlers or recorded
no-ops; failures are captured and the loop continues with the next stage
(self-healing = record + continue, never claim success). Iterations are
hard-bounded; there is no endless process.
"""
from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from enum import Enum
from pathlib import Path

from .attempts import read_attempts_tolerant
from .so_rsi import MAX_RECORDS, detect_anomalies, sanitize_records


# UP042: keep the str, Enum mixin for stable str()/serialization behavior.
class Role(str, Enum):  # noqa: UP042
    DIRECTION = "Direction"
    LITERATURE = "Literature"
    STRATEGY = "Strategy"
    CONJECTURE = "Conjecture"
    NUMERICS = "Numerics"
    FORMALIZATION = "Formalization"
    VERIFICATION = "Verification"
    ADVERSARIAL = "Adversarial"
    PUBLICATION = "Publication"
    HCSMATH_DEV = "HCSMathDev"

# UP042: keep the str, Enum mixin for stable str()/serialization behavior.
class TaskStatus(str, Enum):  # noqa: UP042
    PENDING = "pending"; RUNNING = "running"; DONE = "done"; FAILED = "failed"

STAGES = ("DISCOVER", "RESEARCH", "SELECT", "FORMALIZE", "EXPERIMENT",
          "CONJECTURE", "COUNTEREXAMPLE", "PROVE", "VERIFY", "ADVERSARIAL",
          "PUBLISH", "IMPROVE", "BUILD", "TEST")
MAX_ITERATIONS = 10
DEFAULT_MAX_STAGE_FAILURES = 3

@dataclass
class Task:
    id: str
    title: str
    role: Role
    priority: int = 0            # higher runs first
    status: TaskStatus = TaskStatus.PENDING
    payload: dict = field(default_factory=dict)
    result: dict | None = None
    error: str | None = None
    def to_dict(self) -> dict:
        d = asdict(self); d["role"] = self.role.value; d["status"] = self.status.value
        return d
    @classmethod
    def from_dict(cls, d: dict) -> Task:
        return cls(d["id"], d["title"], Role(d["role"]), d.get("priority", 0),
                   TaskStatus(d.get("status", "pending")), d.get("payload", {}),
                   d.get("result"), d.get("error"))

class TaskQueue:
    def __init__(self): self._tasks: list[Task] = []
    def add(self, task: Task) -> Task:
        if any(t.id == task.id for t in self._tasks):
            raise ValueError(f"duplicate task id {task.id!r}")
        self._tasks.append(task); return task
    def next_pending(self) -> Task | None:
        pending = [t for t in self._tasks if t.status is TaskStatus.PENDING]
        return max(pending, key=lambda t: t.priority) if pending else None
    def all(self) -> list[Task]:
        return sorted(self._tasks, key=lambda t: -t.priority)
    def to_dict(self) -> dict:
        return {"tasks": [t.to_dict() for t in self._tasks]}
    @classmethod
    def from_dict(cls, d: dict) -> TaskQueue:
        q = cls(); q._tasks = [Task.from_dict(t) for t in d.get("tasks", [])]
        return q

@dataclass
class StageRecord:
    stage: str
    status: str                  # ok | noop | failed
    detail: str = ""
    error: str | None = None

@dataclass
class LoopReport:
    iterations: int
    records: list[StageRecord] = field(default_factory=list)
    so_rsi: list[dict] = field(default_factory=list)
    @property
    def failures(self) -> list[StageRecord]:
        return [r for r in self.records if r.status == "failed"]

class LoopRunner:
    """Bounded loop: ``loop_once`` runs each stage once per iteration."""
    def __init__(self, handlers: dict[str, Callable[[dict], dict]] | None = None,
                 queue: TaskQueue | None = None,
                 max_stage_failures: int = DEFAULT_MAX_STAGE_FAILURES,
                 attempt_log: str | Path | None = None):
        if max_stage_failures < 1:
            raise ValueError("max_stage_failures must be >= 1")
        self.handlers = dict(handlers or {})
        unknown = set(self.handlers) - set(STAGES)
        if unknown:
            raise ValueError(f"unknown stages: {sorted(unknown)}")
        self.queue = queue or TaskQueue()
        self.context: dict = {}
        self.max_stage_failures = max_stage_failures
        self.attempt_log = Path(attempt_log) if attempt_log else None
        self.stage_failures: dict[str, int] = {}
        self.blocked_stages: set[str] = set()

    def loop_once(self, iterations: int = 1) -> LoopReport:
        if not 1 <= iterations <= MAX_ITERATIONS:
            raise ValueError(f"iterations must be 1..{MAX_ITERATIONS} (bounded loop)")
        report = LoopReport(iterations)
        for iteration in range(1, iterations + 1):
            for stage in STAGES:
                if stage in self.blocked_stages:
                    report.records.append(StageRecord(
                        stage, "blocked",
                        f"circuit-broken after {self.max_stage_failures} consecutive failures"))
                    continue
                handler = self.handlers.get(stage)
                if handler is None:
                    report.records.append(StageRecord(stage, "noop", "no handler registered"))
                    continue
                try:
                    out = handler(self.context) or {}
                    if not isinstance(out, dict):
                        raise TypeError("handler must return dict or None")
                    self.context.update(out)
                    self.stage_failures[stage] = 0
                    report.records.append(StageRecord(stage, "ok", str(out)[:200]))
                except Exception as e:  # capture + continue (self-healing)
                    count = self.stage_failures.get(stage, 0) + 1
                    self.stage_failures[stage] = count
                    if count >= self.max_stage_failures:
                        self.blocked_stages.add(stage)
                    report.records.append(StageRecord(stage, "failed", "", f"{type(e).__name__}: {e}"))
            if self.attempt_log is not None:
                report.so_rsi.append(self._so_rsi_snapshot(iteration))
        return report

    def _so_rsi_snapshot(self, iteration: int) -> dict:
        """Read the configured ledger tolerantly and attach diagnostics only.

        The attempt ledger is append-only and unbounded, so the detector input
        is capped at the ``MAX_RECORDS`` most recent records (the same bound
        ``sanitize_records`` enforces) before the pure detectors run; the
        dropped count is reported as ``records_dropped``.
        """
        if self.attempt_log is None:  # pragma: no cover - guarded by caller
            raise RuntimeError("attempt_log is not configured")
        records, corrupt, present = read_attempts_tolerant(self.attempt_log)
        dropped = max(0, len(records) - MAX_RECORDS)
        if dropped:
            records = records[-MAX_RECORDS:]
        snapshot = detect_anomalies(sanitize_records(records))
        snapshot.update({
            "iteration": iteration,
            "log_present": present,
            "corrupt_lines": corrupt,
            "records_dropped": dropped,
            "source": str(self.attempt_log),
        })
        return snapshot

    def checkpoint(self, path: str | Path) -> None:
        """Persist queue, context, attempt log, and circuit-breaker state.

        ``stage_failures``, ``blocked_stages`` and ``max_stage_failures`` are
        restored by :meth:`recover`, so a recovered runner does not retry
        circuit-broken stages with fresh counters.
        """
        data = {"saved_at": datetime.now(UTC).isoformat(),
                "queue": self.queue.to_dict(), "context": self.context,
                "attempt_log": str(self.attempt_log) if self.attempt_log is not None else None,
                "stage_failures": self.stage_failures,
                "blocked_stages": sorted(self.blocked_stages),
                "max_stage_failures": self.max_stage_failures}
        Path(path).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8")

    @classmethod
    def recover(cls, path: str | Path,
                handlers: dict[str, Callable[[dict], dict]] | None = None) -> LoopRunner:
        """Restore a checkpoint.

        Raises ``ValueError`` when the checkpoint is missing or corrupt;
        Tasks left RUNNING by a crash return to PENDING for retry.
        """
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            raise ValueError(f"cannot recover checkpoint {path}: {e}") from e
        runner = cls(handlers, TaskQueue.from_dict(data.get("queue", {})),
                     max_stage_failures=data.get("max_stage_failures",
                                                 DEFAULT_MAX_STAGE_FAILURES),
                     attempt_log=data.get("attempt_log"))
        runner.context = data.get("context", {})
        runner.stage_failures = {str(k): int(v) for k, v
                                 in data.get("stage_failures", {}).items()}
        runner.blocked_stages = set(data.get("blocked_stages", []))
        for t in runner.queue.all():
            if t.status is TaskStatus.RUNNING:
                t.status = TaskStatus.PENDING
        return runner
