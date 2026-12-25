# SOTA, Prize Problems & Closed-Source Reference Scan (2026-12-25)

> **Epistemic honesty (`AGENTS.md` rule 2):** Entries obtained via web search
> summaries without direct primary-source/kernel re-verification are labelled
> **`claimed / unverified`**. No novelty, prize eligibility, or proof claim is
> made for HCSMath. Copyrighted PDFs, vendor docs, and proprietary assets must
> ONLY be kept in the gitignored directory `research/references_local/` — never
> committed to GitHub.

## 1. Complex & Prize Problems Status Snapshot (2026-12-25)

| Problem | Reported Status (2026-12-25) | Label | Notes / Primary Verification Needed |
|---|---|---|---|
| Poincaré Conjecture | Solved (Perelman, 2010; prize declined) | `claimed / unverified` (secondary summary) | Formal statement exists in `LeanMillenniumPrizeProblems`; full Lean proof not verified here |
| Riemann Hypothesis | Claimed AI-assisted Lean proof reported (Nov 2026) | `claimed / unverified` | Must check primary CMI page and original Lean repository/FRO statement before treating as verified |
| Birch & Swinnerton-Dyer (BSD) | Claimed rank-part Lean proof package reported (Dec 2026) | `claimed / unverified` | CMI requires peer review + 2-year waiting period |
| Navier–Stokes | Proposed counterexample/solution framework reported (Sep 2026) | `claimed / unverified` | Undergoing scrutiny; CMI status active |
| P vs NP | Open | `open` (secondary summary) | Statement formalized in `LeanMillenniumPrizeProblems` |
| Hodge Conjecture | Open | `open` (secondary summary) | Statement formalization incomplete |
| Yang–Mills Mass Gap | Open | `open` (secondary summary) | Statement formalization incomplete |
| Erdős Problems (`erdosproblems.com`) | >1,200 problems; ~50% reported resolved in 2026; AI-claim freeze reported Oct 2026 | `claimed / unverified` | Re-check individual `data/problems.yaml` per problem (see `research/prize_trace/erdos-406.md`) |

**Local-repo alignment:** HCSMath explicitly does **not** claim to solve any
Millennium Prize problem or open Erdős prize problem. Existing finite/known
formalizations (`PowerfulFinite46..50`, `ErdosSzekeres`, `GoldbachExtended*`,
`Erdos406*`) remain scoped strictly to their exact kernel-checked propositions.

## 2. Closed-Source / Commercial SOTA CAS References (Clean-Room Only)

| System | Latest Line Reported | SOTA Focus | Clean-Room Ideas Applicable to HCSMath |
|---|---|---|---|
| **Wolfram Mathematica** | Version 15 | Built-in AI assistants, MCP server integration, multimodal math-to-code, PDE/non-commutative algebra | MCP tool parity (`23` tools already), clean expression formatting, structured JSON tool outputs |
| **Maple** | Maple 2026 | AI assistant, PDF/photo-to-live-document conversion, higher-order recurrence solvers, assumption system | Symbolic simplification/canonicalization, exact rational algebra (`cas.py`, `linalg.py`), assumption-safe diagnostics |
| **MATLAB Symbolic Math Toolbox** | R2026b | Pattern-based symbolic substitution, Riccati recurrences, vectorized performance, TOML projects | Clean TOML-driven config (`pyproject.toml`), matrix/linear-algebra workbench (`linalg.py`), benchmarked numerics |
| **Magma** | V2.29 / V2.30 | 64-bit "Large" architecture, étale algebras, reductive groups, algebraic modular forms, number theory | Exact number-theory workbench (`numtheory.py`: primality, factorization, totient, Bézout, powerful numbers) |

*Clean-room boundary:* Zero proprietary source code, `.nb`/`.mlx` formats,
figures, or copyrighted manuals may enter this repository. Only publicly
documented mathematical behavior is implemented from scratch in stdlib Python.

## 3. AI Theorem Proving & Lean 4 SOTA References (2026-12-25)

| System | Access Model | Reported Focus | Epistemic Note |
|---|---|---|---|
| **AlphaProof / AlphaProof Nexus** (DeepMind) | Closed / proprietary | Test-time RL + Lean 4 | `claimed / unverified` (secondary summaries) |
| **Aristotle** (Harmonic) | Closed / proprietary | Agentic Lean 4 tree search | `claimed / unverified` (secondary summaries) |
| **Seed-Prover** (ByteDance) | Closed / research | RL loop for Lean 4 proof synthesis | `claimed / unverified` (secondary summaries) |
| **DeepSeek-Prover-V2** | Open weights | Recursive subgoal decomposition + formal prover | `claimed / unverified` (secondary summaries; arXiv link needs direct check) |

## 4. External PDF & Reference Storage Rule

- Put downloaded PDFs, vendor handbooks, and offline reference notes ONLY in:
  `research/references_local/` (added to `.gitignore` on `2026-12-25`).
- Verify with `git check-ignore research/references_local/test.pdf`.
- Tracked docs under `research/` contain only clean-room summaries, URLs, and
  ISO dates checked.
