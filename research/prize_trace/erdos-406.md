# Prize trace — erdos-406

| Field | Value |
|---|---|
| Sponsor / program | `Erdos Problems` (Thomas Bloom, erdosproblems.com) |
| Problem id and title | `#406 — finitely many powers of 2 with only base-3 digits 0/1?` |
| Primary URL (checked ISO date) | `https://erdosproblems.com/406` — checked 2026-12-18 |
| Mirror / secondary sources | none used; the page cites Er79/ErGr80 and Narkiewicz/Saye |
| Money at stake | none (the prize index lists 1,107 problems at USD 0) |

| Field | Value |
|---|---|
| Eligibility rules (verbatim summary + URL) | no bounty on this problem per `https://erdosproblems.com/prizes`; proof claims are recorded on the problem page and are not referee verdicts |
| Submission mechanics | community/referee; the page records "proof claims (0)" as of 2026-12-18 |
| Deadlines / waiting periods | none |
| Attribution requirements | cite the original Erdős sources per the site's citation note |
| Who decides | community/referee science, not the site operator |

| Field | Value |
|---|---|
| What we have / plan to have | finite classification `erdos406_le_*` for n ≤ 1152 in six Mathlib-free Lean modules (`Erdos406` … `Erdos406F`) |
| What it does **not** do | does not solve the conjecture, proves no infinite statement, and makes no novelty claim |
| Kernel evidence | `lake build` exit 0 in CI `50367811038`/`50385845990`; standalone `lean HCSMath/Erdos406*.lean` exit 0 |
| Fidelity record | `research/OPEN_PROBLEMS_DATA.md` (#406 entry) and the scope block in each Lean file header |
| Eligibility label (G25) | `ineligible` |
| Human approval status | not requested (no submission planned) |

| Date | Decision | By |
|---|---|---|
| 2026-12-18 | trace opened; finite sub-lemmas only, no submission without human approval | Lead V11 |
| 2026-12-18 | label set to `ineligible` because the problem carries no bounty and our artifacts are sub-lemmas | Lead V11 |