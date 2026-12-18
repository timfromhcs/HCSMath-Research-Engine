# Prize trace — <trace id>

Required by plan V12 gate **G23** before any work on a problem that carries
money. Fill every field; `scripts/prize_trace_gate.py` refuses incomplete traces.

## Sponsor and problem

| Field | Value |
|---|---|
| Sponsor / program | `<Clay / Justin Sun Prize / Erdős Problems / Beal / other>` |
| Problem id and title | `<e.g. erdosproblems.com/406 — base-3 digits>` |
| Primary URL (checked ISO date) | `<https://…> — checked YYYY-MM-DD` |
| Mirror / secondary sources | `<URLs or "none">` |
| Money at stake | `<amount and currency, or "none">` |

## Rules we must satisfy

| Field | Value |
|---|---|
| Eligibility rules (verbatim summary + URL) | `<…>` |
| Submission mechanics | `<e.g. GitHub PR with complete Lean proof / refereed publication>` |
| Deadlines / waiting periods | `<…>` |
| Attribution requirements | `<…>` |
| Who decides | `<sponsor body / referees / community>` |

## Our artifact

| Field | Value |
|---|---|
| What we have / plan to have | `<exact statement or formalization>` |
| What it does **not** do | `<explicit non-claims>` |
| Kernel evidence | `<command + exit code + CI run id>` |
| Fidelity record | `<research/… or templates/statement_record.md instance>` |
| Eligibility label (G25) | `ineligible` \| `potentially_eligible_pending_review` \| `submitted_pending` \| `rejected` \| `awarded` |
| Human approval status | `<not requested / requested YYYY-MM-DD / granted by …>` |

## Decision log

| Date | Decision | By |
|---|---|---|
| `YYYY-MM-DD` | `<e.g. "trace opened; no submission without approval">` | `<human/Lead>` |