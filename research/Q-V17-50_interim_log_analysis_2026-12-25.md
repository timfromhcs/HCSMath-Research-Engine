# Q-V17-50 interim stability-log analysis (2026-12-25)

> **INTERIM / RUN STILL ACTIVE.** This is not the final 14-day signed summary.

## Log analysis

Analyzed `research/stability/q-v17-50/stability.log` and
`research/stability/q-v17-50/attempts.jsonl`:

- `exit=` lines: **1150**
- `exit=0`: **1149**
- nonzero exits: **1**
- attempt records: **1149**, all with outcome `goals`

## Nonzero exit found

At `2026-12-25T12:44:55Z` the log contains:

```text
SELECT: failed (NameError: name 'IntLit' is not defined)
...
2026-12-25T12:44:55Z exit=1
```

The following iteration returned `exit=0`. Therefore the run must **not** be
described as having every iteration green.

## Current reproduction

On current main, the same bounded loop command was run with a temporary attempt
log:

```text
.venv/Scripts/python.exe scripts/loop_once.py --research --bound 20 \
  --attempt-log C:/Users/hcsme/AppData/Local/Temp/qv1750-repro-attempts.jsonl
```

Result: `SELECT: ok`; all other stages `noop`/`ok`; process exit code **0**.
The historical `IntLit` NameError is therefore **not reproduced on current
HEAD**. The final Q-V17-50 report must still include the historical nonzero
exit and must not claim a perfectly green 14-day run.
