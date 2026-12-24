# Freeze generator and observatory reconciliation — 2026-12-24

**Status: DONE (generator/freshness only; no new corpus freeze)**

## Changes

- `scripts/self_audit.py` now exposes `ACTIVE_FREEZE` as the single active
  inventory path (`research/CORPUS_FREEZE_v35_2026-12-24.txt`).
- `scripts/observatory.py` resolves that same path and derives the displayed
  version from the filename instead of hardcoding v7/v8.
- `scripts/freeze_inventory.py` no longer hardcodes v7 or a regeneration date
  in new output. Version and date are derived from the conventional output
  filename; `--date` remains an explicit override.
- `web/observatory.html` was regenerated with the active v35 inventory:
  523 pinned declarations and SHA-256
  `56b672d4b112c5042a5fed6e6da68186156d9ce80fee09f057b604f6330b8783`.

The historical v35 inventory was **not edited**. No new freeze, VERSION bump,
or G9 re-hash was performed because no inventory content changed.

## Verification

- `python scripts/freeze_inventory.py --check research/CORPUS_FREEZE_v35_2026-12-24.txt`
  → `freeze inventory: OK (523 declarations)`.
- `python scripts/observatory.py` → regenerated HTML with v35/523 and the
  pinned hash above.
- Focused Observatory, freeze-inventory, and self-audit tests were run before
  regeneration; the only failure was the expected stale HTML freshness check,
  which was resolved by regeneration.
- Full repository verification: **717 passed, 4 skipped, 181 subtests passed**.
  Ruff, `self_audit`, README freshness, change checks, web DOM/Pyodide smoke,
  and the v35 inventory check all passed.
