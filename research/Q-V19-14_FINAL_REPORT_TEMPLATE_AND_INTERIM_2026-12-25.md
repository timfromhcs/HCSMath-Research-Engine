# Q-V19-14 — Final-report template (Q-V17-50/57) + interim evidence snapshot

Prepared 2026-12-25 (Q-V19-14). The timed runs themselves are **not**
complete: Q-V17-50 needs a 14-day window and Q-V17-57 a 30-day window of
elapsed time. This file (a) fixes the exact template the signed final
reports must use, and (b) records today's interim evidence honestly, so
no later report can quietly drop inconvenient facts.

## A. Mandatory final-report template (both runs)

1. **Window proof:** first and last ledger timestamps (UTC), total elapsed
   span vs required 14d/30d, snapshot/record counts at start and end.
2. **Exit-code accounting:** every `exit=` line counted; every nonzero
   exit listed individually with timestamp, command, and disposition.
   Known historical event that **must** appear (Q-V17-50):
   `2026-12-25T12:44:55Z`, `NameError: IntLit` in SELECT, 1 of 1150 exit
   lines at interim analysis (1149 zero). Current reproduction: SELECT ok.
   The final report must also reconcile attempt-record count vs exit-line
   count explicitly (failed iteration producing no goals record).
3. **Record integrity:** corrupt-line count (tolerant reader), outcome
   histogram, SO-RSI anomaly appendix (paste `scripts/so_rsi_report.py`
   output over the full ledger; anomalies are diagnostics, G16).
4. **Environment:** Python/Lean/OS versions, git SHAs covered, dependency
   inventory snapshot hash.
5. **Signatures:** Lead (V11) + SHWTY (ECDE…82D9) clearsigned blocks;
   `formally_verified=false` for the report as a whole (G3/G16).
6. **Explicit non-claims:** interim ≠ final; green CI on HEAD does not
   retroactively prove timed-run behaviour; no all-green wording while
   any nonzero exit exists in the window.

## B. Interim evidence snapshot (2026-12-25, this session)

- Q-V17-50 ledger `research/stability/q-v17-50/attempts.jsonl`:
  **1165 records**, outcomes: `goals` 1165, corrupt lines 0 (tolerant
  reader). SO-RSI over full ledger: 1 recurrence anomaly (records 0–2,
  same normalized detail signature, no intervening `closed`) —
  diagnostic evidence, not a loop verdict.
- Q-V17-57 telemetry `research/stability/q-v17-57/telemetry.jsonl`:
  **190 snapshots**; latest `timestamp_utc=2026-12-25T20:09:48Z`,
  `attempts.status=ok`.
- Root `attempts.jsonl`: 6 records (5 closed, 1 error), SO-RSI: no anomalies.
- These ledgers are committed evidence as of `038c0ea`; live appends after
  that SHA are session-local until the next commit (G41 labelling applies).

## C. What unblocks the finals

Elapsed time only (start ≈ 2026-12-24/25 → earliest finals ≈ 2026-01-08
for Q-V17-50 and ≈ 2026-01-24 for Q-V17-57, if runs stay uninterrupted),
plus signed reports in the template above. No code change can shorten
this; no report may be backdated. Work proceeds in parallel meanwhile
(V19 operating mode: ping = backup only, never a wait).
