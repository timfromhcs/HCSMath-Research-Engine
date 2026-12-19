# AGENT_PLAN_V6 — Path to v1.0 stable: kernel assurance, provenance, hypothesis hunting

## Current horizon update

The original V6 execution order is historical. The updated path through
v6.0.0, including the Z3 backend and current release gates, is maintained in
[AGENT_PLAN_V15.md](AGENT_PLAN_V15.md). Historical evidence below is retained.

- Date: 2026-12-15 · Supersedes execution order of PLAN V1–V5.
  `AGENTS.md` hard rules unchanged and override this plan.
- Roles (permanent, per TimFromHCS): **Lead = Runner + Builder**
  (runs loops/CI, builds tools, merges, releases on the standing
  line); **Helper = Hypothesis Finder + Auditor** (hypotheses,
  problem hunts, counterexamples, error reports, independent audits).
  Problem Former is a shared duty, Lead signs selection.

## 1. v1.0.0 gate checklist (all must hold; no date claims)

The repo's own line (`scripts/auto_release.py`): v1.0.0 only after
Mathlib CI green + stable corpus. Operationalized 2026-12-15:

- [x] Mathlib CI green (pinned v4.36.0 pair, axiom audits recorded).
- [x] Self-audit green in CI with zero warnings (SHA-pinned Actions).
- [x] Second kernel replay in CI: `leanchecker` step (core-scoped;
      Mathlib-module replay segfaulted the runner, documented §2).
      Comparator/paranoid evaluated: Windows sandbox blocked (local
      probe receipt 2026-12-15), CI route deferred honestly.
- [x] Release assets carry checksums (SHA256SUMS, fail-closed
      `--strict` verify) and SLSA build-provenance attestations
      (wheel job, pinned attest v2 SHA, since 2026-12-15).
- [ ] Corpus stability: freeze started 2026-12-15 with the frozen
    201-name inventory enforced by self-audit (removals/renames fail
    CI; additions allowed) — window duration still to elapse before
    v1.0.0; every verified theorem cited with a CI run (coverage).
- [x] Imo2010P4: bridge PROVED — `Imo2010P4BridgeInterior`,
      `Imo2010P4BridgeNormalization` and finally
      `imo2010P4_statement : Imo2010P4Statement` kernel-checked
      with clean axioms (2026-12-15; exact proposition + fidelity
      record in VERIFIED_RESULTS.md / Imo2010P4.lean).
- [x] Web demo deployed: Vercel production (project hcsmediacorp/web,
      live data.json regenerated from tree; browser has no kernel).
- [x] STATUS.md checkpoint matches reality (counts, blockers;
      updated through v0.6.8, corpus 201, tests 180).

v1.0.0 is cut by the standing VERSION-bump path only when every box
is evidenced. Until then releases stay 0.x minor/patch.

## 2. This slice (V6 first execution step)

- CI: `lake env leanchecker` replay step in the Lean job
  (bundled with toolchain ≥4.28; LEAN_NUM_THREADS=1 per upstream
  Mathlib guidance). Guards against environment-hacking constants
  that bypass the kernel during elaboration. First attempt
  (run 49582428584, whole-root replay incl. Mathlib-importing
  modules) segfaulted the runner (exit 139) loading the full
  Mathlib environment; the step is therefore scoped to the
  core-Lean modules (Basic + Waves) until a memory-safe way to
  replay Mathlib-importing modules on hosted runners is shown.
- Local Vulkan caps receipt (`research/VULKAN_CAPS_2026-12-15.md`):
  Quadro P400, driver 582.78, Vulkan 1.4.312 device API;
  VK_NV_application_driver_state absent → feature-detect-or-fallback
  rule stands for any HCSUDA-side work.
- Release prep v0.6.0.

## 3. Next phases (autonomous execution order)

P1. **Provenance (S3):** SHA256SUMS sidecars for wheel/EXE/installer
    artifacts in packaging CI; evaluate `actions/attest` SLSA
    provenance for the wheel job (pin by SHA like everything else).
    Exit: artifacts carry digests; verify script documented.
P2. **Comparator evaluation:** throwaway CI job running
    `lake comparator`/`lake check --paranoid` equivalents available
    in v4.36.0 on the AmGm corpus (challenge=solution statements);
    record per-checker pass/tool-limit honestly. Adopt only what
    runs reproducibility in CI with pinned versions.
P3. **Hypothesis hunt rounds (Helper primary):** Formal-Conjectures
    mining + hunt.py reports + tool error reports (V5 queue).
    Lead triages signed; ≥1 new fidelity-recorded target enters
    statement formalization.
P4. **Imo2010P4 completion path:** C=0 derivation (Helper) →
    full identity → bridge statement → bridge proof. Each step
    separately kernel-verified; IMO claim only via bridge.
P5. **Local-AI training prerequisites (research only):**
    recipe-hash manifest schema + silent-wrong checklist
    (CPU-LoRA/Axolotl packets); no training runs, no weight
    downloads, no GPU claims without Tim approval + hardware gate.
P6. **v1.0.0 gate review:** checklist §1 evidenced in STATUS;
    VERSION bump to 1.0.0 only when all boxes ticked.

## 4. Self-healing (standing, from V4 §3 — unchanged)

Detect → classify → ≤3 evidenced attempts → circuit-break to
`blocked` with exact decision needed → quarantine red main →
record everything. Self-audit is the deterministic detector for
documentation/count drift; CI is the detector for build/kernel.

## 5. Sources (checked 2026-12-15)

Lean reference “Validating a Lean Proof” + lean4checker README
(leanchecker bundled since v4.28.0; `lake env leanchecker <prefix>`;
LEAN_NUM_THREADS guidance via lean-action README); Kernel Arena /
comparator docs (lake comparator, --paranoid bundled checkers);
Helper packets 7740553214/7740568108/7740584729/7740602386/
7740616788 (Erdős #595, Beal feed, proof-finder, CPU-LoRA, Axolotl —
all signature-verified, adopted selectively in V5); local
`vulkaninfo` runs (this machine); SLSA/GitHub attestations docs.
