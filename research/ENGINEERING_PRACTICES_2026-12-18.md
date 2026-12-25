# Engineering practices for this repo — 2026-12-18 (sourced digest)

Purpose: turn current (2026) industry guidance on AI-assisted software work into
**binding rules** for this repository (plan V12 §19, gates G27–G30). Sources are
listed with what was actually read; nothing here is presented as a standard we
invented.

## 1. What the sources say (checked 2026-12-18)

| Source | Claim that matters here |
|---|---|
| `https://vertu.com/lifestyle/ai-coding-workflow-for-2025-2026-a-guide-to-high-quality-software-engineering` | Spec-driven, agentic workflow: planning first, **small changes**, human verification; trust in AI-generated code is *declining* while adoption rises; "write the tests first/with the implementation" is the most reliable correctness lever. |
| `https://quashbugs.com/blog/testing-ai-generated-code-qa-playbook` | **Evidence-first merge checklist**: write a *review contract* before reading the explanation (requested behaviour, non-goals, invariants, allowed files/dependencies, risk lane, required evidence, rollback owner); verify every API/dependency (names, versions, provenance, license, lockfile); run deterministic gates (formatter, linter, type check, build, tests, secret scanner, dependency checks, static security); **review every generated test** and reject weakened/no-op assertions; add cases from an independent contract or threat model; coverage and mutation testing are *navigation signals*, not gates. |
| `https://elitics.io/en/insights/ai-coding-agents-software-projects` | Agents help most with *tests* and mechanical work, least with *architecture*; **review is the new bottleneck**; tests written by an agent are reviewed as carefully as the code. |
| `https://kodus.io/en/ai-code-review-regulated-environments/` | In regulated settings, AI review tools must show rule enforcement and security control, not only "found issues". |
| `https://zencoder.ai/blog/software-engineering-best-practices`, `https://www.code-quality.io/best-supply-chain-security-tools-in-2026/` | Supply-chain hygiene (pinning, provenance, SBOM-style inventories) and static analysis are baseline expectations, not extras. |

## 2. Rules derived for HCSMath (binding)

1. **Slice contract first (G27).** Every non-trivial slice starts with
   `templates/slice_contract.md` filled in: goal, non-goals, invariants, allowed
   files/dependencies, risk lane (`low|medium|high`), required evidence,
   rollback. The contract is written *before* the diff and is part of the receipt.
2. **Deterministic quality gate (G28).** `ruff` with the curated rule set
   (`E9,F63,F7,F82,F401,W292,E401`, config in `pyproject.toml`, pinned
   `ruff==0.16.9`) runs in CI (`lint` job) and locally. The set grows only when
   the repo is clean under it — never "enable and ignore".
3. **Test-oracle discipline (G29).** A test must name the requirement it proves.
   Generated or agent-written tests are reviewed like code; weakened assertions,
   mock-only checks and implementation-coupled tests are rejected. Property/round-trip
   tests count more than example tests for parsers and generators.
4. **Dependency/API verification (G30).** Before using an external API, pin and
   verify the identity (name, version, provenance, license); record it. This repo
   stays stdlib-only at runtime; dev deps are pinned in `requirements-dev.txt`.
5. **Evidence over narrative.** Every claim carries command + exit code (+ log
   path). A green narrative is not evidence (this is G6/G19 applied to the
   engineering process itself).
6. **Small, revertible changes.** One bundled commit per slice; the contract's
   rollback line names how to undo it (`git revert <sha>` is acceptable).
7. **Review is the bottleneck.** Author != reviewer for every slice; the helper's
   static audits are one layer, not a substitute for the Lead's own gate.

## 3. What we deliberately do *not* adopt

- **No universal coverage threshold** (sources call coverage a navigation signal;
  a threshold would push us to write cheap tests).
- **No mutation-score gate** (expensive on a 350-test suite, and a surviving
  mutant is a signal, not a specification). It stays a manual probe for
  suspicious assertions.
- **No formatter mandate yet** (`ruff format`) — it would rewrite the whole
  corpus in one commit and bury review; it is a separate, planned slice (Q-V12-52).
- **No type-checker gate yet** (`mypy`) — the engine is duck-typed around AST
  nodes; a strict pass would need a typing slice first (Q-V12-53).

## 4. Immediate implementation status (2026-12-18)

| Rule | Status |
|---|---|
| G27 slice contract | template added (`templates/slice_contract.md`), validator `scripts/slice_gate.py` |
| G28 quality gate | `ruff` config in `pyproject.toml`, CI `lint` job, dev dependency pinned, repo clean (46 unused imports/newlines fixed) |
| G29 test-oracle discipline | review rule recorded here + in the plan; enforced by human review, not by a script |
| G30 dependency verification | runtime stdlib-only; dev deps pinned; workflow actions SHA-pinned (G18) |

Update 2026-12-25 (OQ-15): the curated Ruff set now also includes `UP` and `I`.
The slice applied mechanical pyupgrade/import-sorting fixes and kept the three
`str, Enum` compatibility classes with explicit `UP042` noqa comments rather
than changing their runtime behavior. See commit `670fcb450766279b018758a495572fd4877db1ec`.