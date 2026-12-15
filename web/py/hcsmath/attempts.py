"""Attempt log: the dataset foundation for premise/tactic ranking.

Every tactic attempt made by ``search.tactic_search`` (and, later,
by the LLM proposer path) can be appended as one JSONL record:
statement hash, tactic, outcome, depth, source. Summaries computed
from the log (success rate per tactic) are *measurements on logged
data*, never proof claims. This is Phase E groundwork from PLAN V3:
no ranking model is trained here yet, and no record upgrades any
status - kernel evidence still decides everything.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class AttemptRecord:
    statement_hash: str
    tactic: str
    outcome: str  # closed | goals | error | unknown
    depth: int
    source: str = "ladder"  # ladder | llm | human | z3


def statement_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def append_attempts(path: str | Path, records: list[AttemptRecord]) -> int:
    """Append records as JSONL; returns how many were written."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(asdict(r), sort_keys=True) + "\n")
    return len(records)


def read_attempts(path: str | Path) -> list[dict]:
    p = Path(path)
    if not p.is_file():
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def summarize(path: str | Path) -> dict:
    """Counts per outcome/tactic and per-tactic close rate (measurement)."""
    records = read_attempts(path)
    by_outcome = Counter(r.get("outcome", "?") for r in records)
    by_tactic: Counter[str] = Counter()
    closed: Counter[str] = Counter()
    for r in records:
        tac = r.get("tactic", "?")
        by_tactic[tac] += 1
        if r.get("outcome") == "closed":
            closed[tac] += 1
    rates = {t: round(closed[t] / n, 4) for t, n in by_tactic.items()}
    return {"total": len(records), "by_outcome": dict(by_outcome),
            "by_tactic": dict(by_tactic), "close_rate_by_tactic": rates}
