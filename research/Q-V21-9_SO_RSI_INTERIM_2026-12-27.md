# Q-V21-9 interim SO-RSI diagnostic over stability ledger (2026-12-27)

Command: `scripts/so_rsi_report.py --jsonl research/stability/q-v17-50/attempts.jsonl`
(committed tool `so_rsi_report`, diagnostics only, G16).

Result at 1438 records:
- outcomes: `goals` 1438 (no closed/error records in this ledger segment)
- corrupt lines: **0**
- anomalies: **1 recurrence** (records 0–2, same normalized detail
  signature `goals:9fa79442dbbf:nested quantifiers share the search
  bound: inner…`, statement `e34546ae…`) — the original warmup triple
  already recorded 2026-12-26; **no new recurrence since**, 0 reversals,
  0 expectation mismatches.

Interpretation (honest): the bounded loop keeps producing the same
`goals` outcome by construction (research handlers on a seeded
conjecture); SO-RSI here evidences *stability of behaviour*, not
progress toward closed proofs. The final Q-V17-50 report must carry
this appendix plus the disclosed gaps/nonzero exit (Q-V19-14 template).

## Window segmentation (measured 2026-12-27 from telemetry timestamps)
- Segment A: 2026-12-25T03:51:51Z → 20:09:48Z (~16.3 h, 190 snapshots by
  first count at 20:09Z)
- Gap 1: 20:09:48Z → 2026-12-26T01:11:49Z (5.03 h; process stopped,
  restarted via scripts/stability_restart.ps1)
- Segment B: 2026-12-26T01:11:49Z → 01:17:01Z (minutes)
- Gap 2: 01:17:01Z → 20:41:10Z (19.4 h; server restart killed the loop
  ~01:37Z, Lead restart 08:26:52Z, plus a `git reset --hard` to
  origin/main during adoption rebasing replaced ledger files with the
  origin snapshot — local segment lines between were lost and are
  disclosed here rather than reconstructed)
- Segment C: 2026-12-26T20:41:10Z → last snapshot (continuous since)

Consequence: wall-clock span since 2026-12-25T03:51Z exceeds 45 h, but
coverage is segmented with two multi-hour gaps. The 14-day/30-day final
reports must present this segmentation table verbatim; "continuous
operation" claims would be false for Q-V17-50/57 as currently ledgered.
