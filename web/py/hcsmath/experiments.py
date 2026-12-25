"""Reproducible experiment runner: fixed seed, UTC ISO-8601 timestamp,
stable result ID ``HCSMATH-EXP-YYYYMMDD-<hash8>`` (hash over name+inputs+
seed, so identical setups share an ID), SHA-256 manifest of inputs/outputs,
JSON artifact written to disk. Results record what was computed; they are
not proofs."""
from __future__ import annotations

import hashlib
import json
import random
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def _canonical(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)

def sha256_of(obj: Any) -> str:
    data = obj if isinstance(obj, bytes) else _canonical(obj).encode("utf-8") \
        if not isinstance(obj, str) else obj.encode("utf-8")
    return hashlib.sha256(data).hexdigest()

def manifest(entries: dict[str, Any]) -> dict[str, str]:
    """SHA-256 per entry; Path values are hashed by file content."""
    out = {}
    for k, v in sorted(entries.items()):
        out[k] = sha256_of(Path(v).read_bytes()) if isinstance(v, (str, Path)) \
            and Path(v).is_file() else sha256_of(v)
    return out

@dataclass
class ExperimentResult:
    result_id: str
    name: str
    seed: int
    timestamp_utc: str
    inputs: dict
    outputs: dict
    manifest: dict[str, str]
    artifact_path: str | None = None

def run_experiment(name: str, inputs: dict, compute: Callable[[random.Random], dict],
                   seed: int = 0, artifact_dir: str | Path | None = None,
                   now: datetime | None = None) -> ExperimentResult:
    ts = (now or datetime.now(UTC)).astimezone(UTC)
    hash8 = sha256_of({"name": name, "inputs": inputs, "seed": seed})[:8]
    result_id = f"HCSMATH-EXP-{ts:%Y%m%d}-{hash8}"
    outputs = compute(random.Random(seed))
    if not isinstance(outputs, dict):
        raise TypeError("compute must return a dict")
    man = {"inputs": sha256_of(inputs), "outputs": sha256_of(outputs)}
    result = ExperimentResult(result_id, name, seed,
                              ts.isoformat().replace("+00:00", "Z"),
                              inputs, outputs, man)
    if artifact_dir is not None:
        d = Path(artifact_dir); d.mkdir(parents=True, exist_ok=True)
        p = d / f"{result_id}.json"
        p.write_text(json.dumps(result.__dict__, indent=2, sort_keys=True) + "\n",
                     encoding="utf-8")
        result.artifact_path = str(p)
    return result
