# HCSMath v2.0.0 Roadmap — SOTA-Aligned

**Date:** 2026-12-24
**Author:** Lead V11
**Status:** Active

## 1. SOTA Research Findings (Web Search 2026-12-24)

### 1.1 State-of-the-Art in AI Theorem Proving (2024-2025)

| System | Year | Key Innovation | Open Source |
|---|---|---|---|
| **AlphaProof** (DeepMind) | 2024 | RL + Lean, IMO silver (4/6) | No |
| **Aristotle** (Harmonic) | 2025 | Hybrid informal/formal, IMO gold (5/6) | Yes |
| **DeepSeek-Prover-V2** | 2025 | RL, subgoal decomposition, 88.9% miniF2F | Yes |
| **Kimina-Prover** | 2025 | Scaling with model size, 80.7% miniF2F | Yes |
| **AlphaGeometry2** | 2025 | Geometry solver, 84% IMO geometry | No |

### 1.2 Key Trends HCSMath Should Adopt

1. **Hybrid informal/formal reasoning** — Combine natural language with Lean verification
2. **Subgoal decomposition** — Break theorems into manageable subgoals
3. **Autoformalization** — Translate natural language math to Lean
4. **Benchmark participation** — miniF2F, PutnamBench, IMO problems
5. **Expert iteration** — Learn from successful proofs

## 2. HCSMath v2.0.0 Goals

### 2.1 Engineering Goals
- [ ] Full test coverage (100% of critical paths)
- [ ] All hard gates G1-G34 green
- [ ] Stable release with wheels, sdist, EXE, installer
- [ ] CI green on exact release SHA
- [ ] `release_gate.py` exit 0
- [ ] `self_audit` 0/0

### 2.2 Component Status

| Component | Status | Priority |
|---|---|---|
| **Lean corpus** | 511 declarations, freeze v31 | High |
| **Python tests** | 632 passed, 4 skipped | High |
| **GUI (ui.py)** | WCAG 2.2 AA compliant | Medium |
| **Installer (Inno Setup)** | Working, needs v2.0 update | High |
| **MCP server** | Dual protocol supported | Medium |
| **HTTP API** | Modularized (registry.py), hardened | Medium |
| **Proof paper generator** | Working, 9 papers generated | Low |
| **REPL adapter** | Working with RAM caps | High |

### 2.3 v2.0.0 Release Checklist

- [ ] VERSION bump to 2.0.0
- [ ] CHANGELOG.md update
- [ ] pyproject.toml version sync
- [ ] web/data.json version sync
- [ ] README badge update
- [ ] Freeze v32 (current corpus)
- [ ] Full test suite green (632+ tests)
- [ ] self_audit 0/0
- [ ] ruff clean
- [ ] CI green on exact SHA
- [ ] release_gate.py exit 0
- [ ] Build wheels + sdist
- [ ] Build Windows EXE + installer
- [ ] Generate checksums + attestations
- [ ] Tag v2.0.0 + GitHub release

## 3. Next Actions (Priority Order)

1. **VERSION bump to 2.0.0** — Update all version references
2. **Full test run** — Verify all 632 tests pass
3. **self_audit + ruff** — Verify all gates green
4. **Build release artifacts** — wheels, sdist, EXE, installer
5. **CI verification** — Green on exact release SHA
6. **Tag + release** — v2.0.0 with all assets
7. **Continue P22+** — More math problems with improved tooling

## 4. Hard Gates Status (G1-G34)

All gates should be verified before v2.0.0 release:
- G1-G34: See AGENT_PLAN_V17.md for details
- Current status: All local gates green
- CI gates: Pending on v2.0.0 commit

## 5. Collaboration with Other Agents

- SHWTY 2: P06 Collatz branch pending rebase
- Other sessions: Bug hunting before v2.0.0 release
- Independent audit: Q-V17-53 for Erdős-Szekeres
