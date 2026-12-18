# Release receipt — v0.6.114 (2026-12-18, UTC)

Gates: G4 (CI green on the tagged commit), G10 (assets), G12 (docs), G13
(tag/VERSION), G17–G20, **G27 (slice contract)** and **G28 (lint gate)** — the
first release that uses the new quality machinery.

## Identity

| Item | Value |
|---|---|
| Tag | `v0.6.114` |
| Tagged commit | `864832432e48b147a543598d05054b49004b62a1` |
| `VERSION` at tag | `0.6.114` |
| Release published | 2026-12-18T20:51:45Z (assets attached, release list shows 20:57:15Z) |
| CI on the tagged commit | `50385845990` = **success** (includes the new `lint` job) |
| Packaging on the tagged commit | `50385846079` = **success** |
| Assets | `hcsmath-0.6.114-py3-none-any.whl`, `hcsmath-0.6.114.tar.gz`, `SHA256SUMS.txt` |
| Slice contract | `research/contracts/v0.6.114.md` (validated by `scripts/slice_gate.py`) |

## What shipped

- **G28 lint gate**: `ruff==0.16.9` pinned, curated rules in `pyproject.toml`,
  CI `lint` job, 49+ safe autofixes; repo clean under the selected set.
- **G27 slice contracts**: template + `scripts/slice_gate.py` (9 tests) and
  release-gate integration (3 tests).
- **Findings F-H674..F-H679** (checksums, attempt ledger, test recount, AmGm
  coverage, web-copy IO, workflow permissions/pins, structured statement records).
- **Secret scan**: unreadable known-suffix files are failures; tool caches are
  skip dirs.
- **Engineering standards v2** in plan §19 + sourced digest.

## Honest notes

- The tag was created by the fixed auto-release path (checkout of the validated
  `head_sha`, CI-success assertion, `--target`); the F-H220 anomaly is closed.
- The **ledger v3** and **LoopRunner v3** slices landed *after* this release
  commit (commits `15d6c9b`, `92e929f`) and therefore ride in the next version.
- No prize claim, no external publication, no Lean statement changes in this
  release.

## Reproduce

```
git fetch --tags && git checkout v0.6.114
python -m pip install -r requirements-dev.txt
python -m ruff check src scripts tests            # clean
PYTHONPATH=src python -m unittest discover -s tests   # 362 tests at this tag
PYTHONPATH=src python scripts/self_audit.py       # 381/362/0.6.114
```