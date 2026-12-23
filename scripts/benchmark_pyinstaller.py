#!/usr/bin/env python3
"""Q-V17-37: Benchmark PyInstaller onedir vs onefile for HCSMath.exe.

Builds both variants and measures:
  - artifact size (onefile: single .exe; onedir: directory with .exe + .dlls)
  - launch latency (time from process start to /health responding)
  - Inno Setup packaging implications (onefile: single file; onedir: many files)

Usage: .venv/Scripts/python.exe scripts/benchmark_pyinstaller.py
Output: decision report printed to stdout and written to
        research/PYINSTALLER_BENCHMARK_2026-12-23.md
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
APP = ROOT / "packaging" / "hcsmath_app.py"
ICON = ROOT / "packaging" / "hcsmath.ico"


def build(mode: str, outdir: Path) -> Path:
    """Build one variant. mode: 'onefile' or 'onedir'. Returns exe path."""
    work = outdir / f"build-{mode}"
    dist = outdir / f"dist-{mode}"
    cmd = [
        sys.executable, "-m", "PyInstaller",
        f"--{mode}", "--windowed", "--name", "HCSMath",
        "--icon", str(ICON), "--paths", str(SRC),
        "--distpath", str(dist), "--workpath", str(work),
        "--specpath", str(outdir),
        str(APP),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT))
    if proc.returncode != 0:
        raise RuntimeError(f"PyInstaller {mode} failed:\n{proc.stderr}")
    if mode == "onefile":
        return dist / "HCSMath.exe"
    return dist / "HCSMath" / "HCSMath.exe"


def measure_launch(exe: Path, port: int) -> float:
    """Measure time from process start to /health responding 200."""
    proc = subprocess.Popen(
        [str(exe), "--check", "--port", str(port)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    start = time.monotonic()
    try:
        # The --check flag starts the server, probes /health, and exits.
        # We measure wall time of the whole check cycle.
        proc.wait(timeout=30)
        return time.monotonic() - start
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()


def dir_size(path: Path) -> int:
    if path.is_file():
        return path.stat().st_size
    total = 0
    for p in path.rglob("*"):
        if p.is_file():
            total += p.stat().st_size
    return total


def main() -> int:
    print("== Q-V17-37: PyInstaller onedir vs onefile benchmark ==")
    results = {}
    with tempfile.TemporaryDirectory(prefix="hcsmath-pyinstaller-bench-") as td:
        outdir = Path(td)
        for mode in ("onefile", "onedir"):
            print(f"\n== Building {mode} ==")
            exe = build(mode, outdir)
            exe_dir = exe.parent if mode == "onedir" else exe
            size = dir_size(exe_dir)
            print(f"  artifact: {exe}")
            print(f"  size: {size / 1024 / 1024:.1f} MB")
            # Launch benchmark: run --check 3 times, take median
            launches = []
            for i in range(3):
                port = 8800 + i
                t = measure_launch(exe, port)
                launches.append(t)
                print(f"  launch {i+1}: {t:.2f}s (port {port})")
            launches.sort()
            median = launches[len(launches) // 2]
            results[mode] = {
                "size_mb": round(size / 1024 / 1024, 1),
                "median_launch_s": round(median, 2),
                "file_count": len(list(exe_dir.rglob("*"))) if exe_dir.is_dir() else 1,
            }
            print(f"  median launch: {median:.2f}s, files: {results[mode]['file_count']}")

    print("\n== Results ==")
    print(json.dumps(results, indent=2))

    # Decision report
    one = results["onefile"]
    two = results["onedir"]
    report = f"""# PyInstaller Benchmark — onedir vs onefile (2026-12-23)

Q-V17-37 benchmark of PyInstaller {subprocess.run([sys.executable, '-m', 'PyInstaller', '--version'], capture_output=True, text=True).stdout.strip()}.

## Measurements

| Metric | onefile | onedir |
|---|---|---|
| Artifact size | {one['size_mb']} MB | {two['size_mb']} MB |
| Median launch (--check) | {one['median_launch_s']}s | {two['median_launch_s']}s |
| File count | {one['file_count']} | {two['file_count']} |

## Analysis

- **onefile**: single self-extracting .exe. Pro: simple distribution (one file
  for Inno Setup). Con: extracts to %TEMP% on every launch (slower cold start,
  AV/SmartScreen heuristics, per-DLL signing impossible).
- **onedir**: .exe + bundled .dlls/.pyd in a stable directory. Pro: stable
  file paths (signable per-DLL), faster warm launch, better AV reputation.
  Con: many files to package in Inno Setup, larger total footprint on disk.

## Recommendation

See AGENT_PLAN_V17.md Q-V17-37 for the decision. Current release uses
**onefile**; switching to **onedir** is recommended when code-signing
lands (OQ-29/OQ-30, human-gated).
"""
    report_path = ROOT / "research" / "PYINSTALLER_BENCHMARK_2026-12-23.md"
    report_path.parent.mkdir(exist_ok=True)
    report_path.write_text(report, encoding="utf-8")
    print(f"\nReport written to {report_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
