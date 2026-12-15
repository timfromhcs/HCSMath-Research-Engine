#!/usr/bin/env python3
"""Build the browser engine bundle for web/: copy src/hcsmath/*.py
to web/py/hcsmath/ and write web/py/modules.json.

The copies are committed so any static host (Vercel, GitHub Pages,
a plain file server) can serve web/ without a build step. Drift is
guarded by tests/test_packaging.py (copies must match src/ bytes).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "hcsmath"
DST = ROOT / "web" / "py" / "hcsmath"


def main() -> int:
    DST.mkdir(parents=True, exist_ok=True)
    names = sorted(p.name for p in SRC.glob("*.py"))
    for name in names:
        shutil.copyfile(SRC / name, DST / name)
    (ROOT / "web" / "py" / "modules.json").write_text(
        json.dumps(names, indent=2) + "\n", encoding="utf-8")
    print(f"copied {len(names)} modules -> web/py/hcsmath/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
