# AGENT_PLAN_V24 — Blood integration & 3-agent orchestration masterplan (2026-12-30)

- **Date:** 2026-12-30 (UTC).
- **Status:** **ACTIVE** by explicit user directive of 2026-12-30 (TimFromHCS).
  This directive overrides the V23 anti-churn rule for exactly this plan.
- **Hard boundary:** `AGENTS.md` hard rules override this plan. Kernel-checked
  exact propositions only; no `sorry`/`admit` in verified files; no invented
  proofs, citations, novelty, or prize terms.
- **Operating mode:** orchestrator + 3 subagents, 2-minute ping as
  reminder-only backup. The ping never waits, gates, pushes, tags, or releases.

## 0. Executive summary

1. **Blood 0.0.28 installed and verified** on Windows 10/11 x86-64:
   `blood check` ok, `blood test` 1/1 passed, `blood build` + run of the
   generated exe succeeded. Toolchain doctor: clang.exe, lld-link.exe,
   LLVM-C.dll, Windows SDK, MSVC tools all ok.
2. **Blood is pre-alpha** (no backward compatibility before 1.0). Use for
   evaluation and spikes only — **not for production**, not for security-
   sensitive code (crypto/TLS unaudited). Lean remains the kernel-checked
   foundation of HCSMath; Blood does not replace it.
3. **New orchestration contract:** the main agent is orchestrator. Three
   subagents with separated roles: **forschen** (read-only research),
   **fixen** (concrete fixes only), **coden** ( Blood spike in a separate
   directory). Role separation author ≠ auditor is preserved.
4. **Blood skill installed** for this Vibe environment at
   `~/.vibe/skills/blood/` (official skill shipped with the installer).

## 1. Verified baseline at adoption

| Item | Evidence |
|---|---|
| Blood version | `blood 0.0.28 (#905363dd, store vintage #b6a0044a)` |
| Install root | `%LOCALAPPDATA%\Programs\Blood` (`bin\blood.exe`) |
| std-store | `share\blood\std-store-0.0.28-096ab95093b9` |
| Smoke test | `E:\HCSPlans\blood-install\hello`: check ok, test 1/1, exe prints `hello from hello` |
| Installer | `tools/install/install.ps1 -Version latest`, SHA-256 verified `096ab950…f6aa0b` |
| Windows prerequisites | clang + lld-link at `C:\Program Files\AMD\ROCm\7.1\bin`, LLVM at `C:\Program Files\LLVM`, Windows SDK 10.0.26100.0, MSVC 14.51 |
| HCSMath repo baseline | `VERSION` 3.18.0, HEAD `928f900` (2026-12-28), clean tree |
| Active plan before V24 | V23 + addenda 2026-12-26/27 (Q-V24-xx queue entries already referenced in commits) |

## 2. Blood integration scope

### In scope

- Evaluation spikes of Blood for HCSMath support tooling (scripts, test
  helpers, small algorithms) in `E:\HCSPlans\blood-install\` only.
- Keeping the official Blood skill (`blood`) available to agents for `.blood`
  work: `blood pkg search`, `blood map --sig`, inner loop `blood test`,
  finish gate `blood check` + `blood lint` + `blood build`.
- Dated research reports on Blood capabilities relevant to HCSMath
  (math packages, property-based testing, model checking `verify`).

### Non-goals

- No porting of kernel-checked Lean theorems or verified Python engine
  modules to Blood.
- No production or security-sensitive use of Blood (pre-alpha).
- No replacement of the Lean toolchain pin (currently 4.37.1).

## 3. Orchestration contract

| Role | Subagent | Boundaries |
|---|---|---|
| Orchestrator | main agent (this session) | Decomposition, 2-min ping, integration of results, no fake greens |
| Forschen | `forschen` (read-only) | Research/evaluation only, no writes to repo code; dated report as result |
| Fixen | `fixen` | Concrete bug/CI/test fixes only; no new features; no touching verified Lean files |
| Coden | `coden` | Blood spike code in `E:\HCSPlans\blood-install\spike\` only; `blood test` must pass |

Work directories are disjoint: repo (`HCSMath-Research-Engine`) for `fixen`,
`blood-install/spike` for `coden`, read-only for `forschen`.

## 4. Exit criteria for V24

- Blood spike with passing `blood test` exists and is documented.
- Forschen report with dated Blood capability assessment is present.
- Fixen has run the repo audit/tests and either fixed concrete findings or
  reported a clean baseline honestly.
- No regression in HCSMath CI/audit counts.
