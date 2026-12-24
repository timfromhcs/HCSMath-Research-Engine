# Prize trace — erdos-406

| Field | Value |
|---|---|
| Sponsor / program | `Erdos Problems` (Thomas Bloom, erdosproblems.com) |
| Problem id and title | `#406 — finitely many powers of 2 with only base-3 digits 0/1?` |
| Primary URL (checked ISO date) | `https://erdosproblems.com/406` — checked 2026-12-18, re-checked 2026-12-24 (statement unchanged, no prize amount displayed, "Proof claims (0)") |
| Mirror / secondary sources | none used; the page cites Er79/ErGr80 and Narkiewicz/Saye |
| Money at stake | none — direct primary evidence: the project's source data `data/problems.yaml` (`https://github.com/teorth/erdosproblems`, the erdosproblems.com project repository) lists `- number: "406"` with `prize: "no"` (checked 2026-12-24); the #406 problem page also displays no prize amount; prize index lists a USD 0 tier of 1,107 problems, total USD 59,733 (`https://erdosproblems.com/prizes`, checked 2026-12-24) |

| Field | Value |
|---|---|
| Eligibility rules (verbatim summary + URL) | no bounty: direct primary evidence `prize: "no"` for problem 406 in the project's source data `data/problems.yaml` (`https://github.com/teorth/erdosproblems`, checked 2026-12-24), and no prize amount displayed on the problem page; prize index `https://erdosproblems.com/prizes` (checked 2026-12-24) lists tiers incl. USD 0 × 1,107 problems; the page's proof-claims board records community claims, not referee verdicts (claimed/unverified as site policy) |
| Submission mechanics | community proof-claims board on the problem page; "Proof claims (0)" re-checked 2026-12-24; no sponsor submission channel was identified on the checked problem page; no submission is made |
| Deadlines / waiting periods | none found on the problem page or prize index (checked 2026-12-24) |
| Attribution requirements | cite the original Erdős sources per the site's citation note (problem page bibliography, checked 2026-12-24) |
| Who decides | no prize decision process applies (no bounty); per secondary sources (claimed/unverified) Erdős prizes are generally handled by the Combinatorics Foundation at its discretion, not the site operator |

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
| 2026-12-24 | Q-V17-54: primary sources re-checked (problem page + prize index); no bounty displayed, "Proof claims (0)"; checked dates refreshed; eligibility label unchanged; no submission | Research session Q-V17-54 |
| 2026-12-24 | Q-V17-54 coordinator review: direct primary evidence of no bounty cited (`data/problems.yaml`: `prize: "no"` for #406), `ineligible` label retained on that evidence; submission-mechanics wording scoped to what was checked; no submission | Research session Q-V17-54 |