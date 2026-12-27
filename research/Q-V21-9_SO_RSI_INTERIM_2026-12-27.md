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
