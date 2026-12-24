# Q-V17-54 Receipt — Erdős #406 prize-trace completion (2026-12-24)

## Summary

Q-V17-54: complete `research/prize_trace/erdos-406.md` verified against primary
sponsor rules. The trace already existed and was gate-green; this slice
re-checked the primary sources on 2026-12-24 and made the smallest honest
completion: refreshed checked dates, corrected which primary source supports
each claim, and marked characterizations as claimed/unverified where they rest
on secondary sources. No prize terms, eligibility, deadlines, or submission
status were invented.

**Final G25 eligibility label: `ineligible`** — now backed by direct primary
evidence cited in the trace itself (see below), resolving the coordinator's
consistency review. **Gate result: PASS** — `scripts/prize_trace_gate.py`
exit 0 (exact output below).

## Coordinator review corrections (2026-12-24)

1. **Label/evidence consistency**: direct primary evidence of no bounty was
   found and cited in the trace — the erdosproblems.com project's own source
   data file `data/problems.yaml` in `https://github.com/teorth/erdosproblems`
   lists, verbatim:
   ```
   - number: "406"
     prize: "no"
   ```
   (fetched 2026-12-24 via raw.githubusercontent.com). Together with no prize
   amount displayed on the #406 problem page, this supports retaining the
   `ineligible` label; the earlier "tier membership not directly re-verified"
   caveat was removed from the trace. No label change to
   `potentially_eligible_pending_review` was needed, and no tracker/release-note
   reconciliation is pending on this point.
2. **Submission mechanics wording**: replaced the unsupported absolute
   "no sponsor submission channel exists for this no-bounty problem" with the
   scoped statement "no sponsor submission channel was identified on the
   checked problem page; no submission is made".

## Primary source re-check (2026-12-24, UTC)

| Source | URL | Result |
|---|---|---|
| Problem page #406 | https://erdosproblems.com/406 | Live. Statement matches the trace ("finitely many powers of 2 with only base-3 digits 0/1?"). Raw HTML shows **no prize amount** displayed on the problem page and a "Proof claims (0)" link (`/forum/thread/406/proof-claims`). |
| Prize index | https://erdosproblems.com/prizes | Live. Tier list: $10000×2, $5000×1, $1000×10, $500×32, $250×20, $100×31, $78×2, $50×4, $44×2, $25×5, $24×1, $10×4, **$0×1107**; total value USD 59,733. |
| Project source data | https://github.com/teorth/erdosproblems → `data/problems.yaml` (raw: https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml) | Live. Entry for problem 406 verbatim: `- number: "406"` / `prize: "no"` (also `informal_status.state: "open"`). Direct primary evidence of no bounty. |

## Secondary-source claims (marked claimed/unverified in the trace)

- "Proof-claims board records community claims, not referee verdicts" — site
  policy characterization, claimed/unverified.
- "Erdős prizes are generally handled by the Combinatorics Foundation at its
  discretion, not the site operator" — per `research/PRIZE_TRACKER_DATA.md`
  secondary sources (secsig.org, claudegpt.si, github.com/teorth/erdosproblems),
  claimed/unverified. No prize decision process applies to #406 (no bounty,
  per the direct primary evidence above).

## Gate run (final, after all edits)

```
$ python scripts/prize_trace_gate.py research/prize_trace/erdos-406.md
prize trace: OK (research\prize_trace\erdos-406.md)
EXIT=0
```

(The gate also passed before this slice's edits — exit 0; the trace was
already complete. This slice improved sourcing precision and honesty, not gate
status.)

## Changed files

- `research/prize_trace/erdos-406.md` — refreshed checked dates to 2026-12-24
  on re-verified rows; cited direct primary evidence (`data/problems.yaml`
  `prize: "no"`) in the Money at stake and Eligibility rules rows; scoped the
  Submission mechanics statement; added 2026-12-24 decision-log rows
  (initial re-check + coordinator-review correction). Untouched: Sponsor,
  Problem id, Mirror row, What we have, Non-claims, Kernel evidence (CI run
  IDs not re-run in this slice), Fidelity record, Eligibility label
  (`ineligible`), Human approval status.
- `research/Q-V17-54_receipt.md` — this file (new, updated with final label
  and gate result).

No other files edited. No commit, no push, no tag, no release, no external
publishing, no prize submission.

## Remaining human decision

None blocking. The trace stays `ineligible` (direct primary evidence: no bounty
on #406; artifacts are finite sub-lemmas). Any future submission of stronger
results would need a new human approval request per the trace's standing rule.
