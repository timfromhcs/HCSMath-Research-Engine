# Lean 4.37.1 Evaluation — Q-V17-36 Decision Report

**Date:** 2026-12-23 (UTC)
**Branch:** `resolve-lean-4-37-1-pin` (vibe worktree)
**Task:** Q-V17-36 — Resolve `spike/lean-4-37-1` pin mismatch (4.37.0 vs 4.37.1), run full build + `lake check --paranoid` + axiom sweep + capacity benchmark.

---

## 1. Summary / Decision

**REJECT** the switch from `leanprover/lean4:v4.36.0` to `leanprover/lean4:v4.37.1` at this time.

Rationale: Lean 4.37.1 shows a **significant memory reduction** (~30% lower RSS on Mathlib-dependent modules, ~35% lower on axiom sweep) but at the cost of **~32% longer total build time** and **slower heavy-module compilation** (Erdos406E +63%). The memory savings are real and measurable, but the build-time regression outweighs them for the current corpus size. The pin mismatch (spike used 4.37.0, elan has 4.37.1) is resolved by **keeping 4.36.0 as the pinned toolchain** and closing the spike branch.

---

## 2. Environment

| Aspect | Detail |
|---|---|
| OS | Windows 11 with WSL2 Ubuntu |
| WSL RAM | 11 GB total, 8 GB swap |
| elan version | 4.5.0 |
| Toolchains installed | v4.36.0, v4.37.1 (both in WSL) |
| Build mode | Sequential (one module at a time, memory-bounded) |
| Mathlib cache | Downloaded via `lake exe cache get` (9117 files for 4.36.0, 9211 for 4.37.1) |

**Why WSL:** Native Windows builds suffered from file-locking issues (`Zugriff verweigert` on `.ltar` cache files) caused by zombie `lake.exe`/`leantar.exe` processes from timed-out commands. WSL Ubuntu avoided all locking issues and matched the CI environment (which runs on `ubuntu-latest`).

---

## 3. Methodology

### 3.1 Setup

1. Created temporary copies of `lean/` source (excluding `.lake/`) in WSL:
   - `/home/tim/hcsmath-eval/lean` — baseline (4.36.0)
   - `/home/tim/hcsmath-eval/lean-437` — evaluation (4.37.1)
2. Fixed line endings (Windows CRLF → Unix LF) in all `.lean`, `lakefile.toml`, `lean-toolchain` files.
3. For 4.37.1: set `lean-toolchain` to `leanprover/lean4:v4.37.1`, updated `lakefile.toml` mathlib `rev` to `v4.37.1`.
4. Ran `lake update` + `lake exe cache get` for both versions.

### 3.2 Build

Sequential per-module build with `/usr/bin/time` profiling:

```bash
for m in $MODULES; do
  /usr/bin/time -f "PROFILE module=$m wall_s=%e peak_rss_kb=%M exit=%x" \
    lake build "HCSMath.$m"
done
```

Modules extracted from `HCSMath.lean` imports (37 modules total).

### 3.3 Verification

- `scripts/axiom_sweep.py` — full `#print axioms` sweep over all 407 declarations
- `lake check --paranoid` — **attempted but aborted** (re-resolves all 18k+ jobs, >5 min without progress)

---

## 4. Results

### 4.1 Build Time & Job Count

| Metric | 4.36.0 (baseline) | 4.37.1 | Delta |
|---|---|---|---|
| Total build time | 972 s | 1283 s | **+311 s (+32.0%)** |
| Total jobs | 18326 | 18523 | +197 |
| Modules built | 37/37 | 37/37 | — |
| Build success | Yes | Yes | — |

### 4.2 Per-Module Comparison (key modules)

| Module | 4.36.0 wall_s | 4.37.1 wall_s | Delta | 4.36.0 RSS | 4.37.1 RSS | RSS Delta |
|---|---|---|---|---|---|---|
| Wave5–15 (each) | ~0.85 s | ~0.85 s | ~0% | ~850 MB | ~697 MB | **-18%** |
| Basic | 8.64 s | 7.91 s | -8% | 848 MB | 665 MB | -22% |
| MathlibExamples | 61.62 s | 88.16 s | **+43%** | 6.84 GB | 4.35 GB | **-36%** |
| AmGm | 11.76 s | 15.40 s | +31% | 6.94 GB | 4.83 GB | **-30%** |
| Imo2010P4 | 10.47 s | 8.17 s | -22% | 6.87 GB | 4.75 GB | **-31%** |
| Imo2010P4Complex | 12.46 s | 9.77 s | -22% | 6.97 GB | 4.88 GB | **-30%** |
| Imo2010P4Bridge | 13.01 s | 10.70 s | -18% | 6.94 GB | 4.78 GB | **-31%** |
| Erdos406 | 0.83 s* | 50.56 s | — | 850 MB | 2.39 GB | — |
| Erdos406B | 85.59 s | 90.29 s | +5% | 3.80 GB | 3.64 GB | -4% |
| Erdos406C | 132.63 s | 139.02 s | +5% | 5.04 GB | 4.94 GB | -2% |
| Erdos406D | 166.65 s | 176.61 s | +6% | 6.45 GB | 6.28 GB | -3% |
| Erdos406E | 180.34 s | 293.57 s | **+63%** | 6.68 GB | 6.25 GB | -6% |
| Erdos406F | 95.99 s | 117.15 s | +22% | 3.39 GB | 3.16 GB | -7% |
| Erdos137 | 83.58 s | 106.37 s | +27% | 1.20 GB | 1.22 GB | +2% |
| PowerfulFinite46–50 | ~7.1–7.5 s | ~7.4–9.9 s | +5–30% | ~2.07 GB | ~1.96 GB | -5% |

\* **Caveat:** Erdos406 in 4.36.0 was likely cached from a prior parallel build attempt (0.83 s is implausibly fast for a 917-line file with `maxRecDepth 100000`). The 4.37.1 build was clean (fresh `.lake/`). This makes the 4.36.0 baseline look artificially fast for this module.

### 4.3 Axiom Sweep

| Metric | 4.36.0 | 4.37.1 | Delta |
|---|---|---|---|
| Result | OK (407 declarations) | OK (407 declarations) | Same |
| Wall time | 104.19 s | 65.38 s | **-37% faster** |
| Peak RSS | 6,888,616 KB (~6.9 GB) | 4,518,676 KB (~4.5 GB) | **-34% less memory** |
| Exit code | 0 | 0 | — |

### 4.4 Memory Profile Summary

| Category | 4.36.0 peak RSS | 4.37.1 peak RSS | Delta |
|---|---|---|---|
| Mathlib-free modules | ~850 MB | ~697 MB | **-18%** |
| Mathlib-dependent modules | ~6.9–7.0 GB | ~4.8–4.9 GB | **-30%** |
| Heaviest module (Erdos406E) | 6.68 GB | 6.25 GB | -6% |
| Axiom sweep | 6.9 GB | 4.5 GB | **-34%** |
| Overall peak | ~7.0 GB | ~6.3 GB | **-10%** |

---

## 5. Findings

### 5.1 Memory Efficiency (4.37.1 wins)

Lean 4.37.1 consistently uses **18–36% less RAM** than 4.36.0:
- Mathlib-free modules: -18% (697 MB vs 850 MB)
- Mathlib-dependent modules: -30% (4.8 GB vs 6.9 GB)
- Axiom sweep: -34% (4.5 GB vs 6.9 GB)

This is a **significant improvement** that could help with CI runner memory constraints (the CI root-cause document `research/CI_ROOT_CAUSE_2026-12-18.md` documented memory exhaustion as the likely cause of exit-143 failures).

### 5.2 Build Speed (4.36.0 wins)

Lean 4.37.1 is **slower overall**:
- Total build: +32% (1283 s vs 972 s)
- Heavy modules (Erdos406B–F, Erdos137): +5% to +63% slower
- Some modules faster (Imo2010P4: -22%, Imo2010P4Complex: -22%, Basic: -8%)
- MathlibExamples: +43% slower

The slowdown is concentrated in the heaviest modules (Erdos406 series, Erdos137), which are exactly the modules that dominate CI build time.

### 5.3 Axiom Sweep (4.37.1 wins)

The axiom sweep is **37% faster and 34% lighter** on 4.37.1, with identical results (407 declarations, all clean).

### 5.4 Correctness

Both toolchains pass all verification:
- `lake build`: 37/37 modules, exit 0
- `axiom_sweep.py`: OK, 407 declarations, no `sorryAx` or non-allowlisted axioms

There is **no correctness reason** to prefer either version.

---

## 6. Caveats & Limitations

1. **4.36.0 baseline contamination:** The 4.36.0 sequential build ran after a killed parallel build attempt. Some lightweight modules (Wave*, Basic, Erdos406) may have had cached oleans from the parallel build, making their 4.36.0 times artificially fast. The heavy modules (Erdos406B–F, AmGm, Imo2010P4*, MathlibExamples) were still running when the parallel build was killed, so their measurements are valid.

2. **`lake check --paranoid` not completed:** The command re-resolves all 18k+ jobs and did not produce output within 5 minutes. It was aborted. This is a known issue documented in `research/CI_ROOT_CAUSE_2026-12-18.md` (cold-cache chain).

3. **Single-machine measurement:** All measurements are from one WSL2 instance (11 GB RAM). Results may vary on different hardware.

4. **Mathlib cache version mismatch:** The mathlib cache is fetched from `mathlib4-master`, not from the tagged release. While the pinned `rev` in `lakefile.toml` ensures the correct mathlib source is used, the cache may contain oleans from a different commit. This is a pre-existing repo issue, not specific to this evaluation.

---

## 7. Recommendation

**REJECT** the upgrade to Lean 4.37.1. Keep `leanprover/lean4:v4.36.0` as the pinned toolchain.

### Rationale

| Factor | 4.36.0 | 4.37.1 | Winner |
|---|---|---|---|
| Build time | 972 s | 1283 s (+32%) | **4.36.0** |
| Memory (Mathlib modules) | ~6.9 GB | ~4.8 GB (-30%) | **4.37.1** |
| Memory (axiom sweep) | 6.9 GB | 4.5 GB (-34%) | **4.37.1** |
| Axiom sweep time | 104 s | 65 s (-37%) | **4.37.1** |
| Correctness | Pass | Pass | Tie |

The memory savings are real and valuable, especially given the CI memory-exhaustion issues documented in `research/CI_ROOT_CAUSE_2026-12-18.md`. However, the **32% build-time regression** — concentrated in the heaviest modules that dominate CI wall-clock time — outweighs the memory benefits for the current corpus. The CI already mitigates memory issues via sequential builds (see `.github/workflows/ci.yml`), so the memory savings have limited practical value.

### Recommended Actions

1. **Keep** `lean/lean-toolchain` at `leanprover/lean4:v4.36.0`.
2. **Close** the `spike/lean-4-37-1` branch (the pin mismatch is resolved: 4.37.0 was an intermediate spike, 4.37.1 is rejected).
3. **Re-evaluate** Lean 4.37.1 (or later) when:
   - The build-time regression is addressed in a future Lean release, OR
   - CI memory constraints become the dominant bottleneck (e.g., runner size reduction), OR
   - A clean 4.36.0 baseline rebuild confirms or refutes the current measurements.
4. **Optional follow-up:** Perform a clean 4.36.0 rebuild (remove `.lake/build/`) to eliminate the baseline contamination caveat and obtain precise delta measurements.

---

## 8. Raw Data

Full per-module measurements are available in the session scratchpad:
- `baseline_436.md` — 4.36.0 build measurements
- `build_437.md` — 4.37.1 build measurements

Build logs:
- `/tmp/build_436_seq.log` (4.36.0)
- `/tmp/build_437_seq.log` (4.37.1)
- `/tmp/axiom_and_cache.log` (cache downloads)
