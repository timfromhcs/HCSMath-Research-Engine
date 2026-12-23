# Q-V17-47 — Cache Recovery Drill Receipt (2026-12-23)

## Scope

Recovery drill 1: corrupted/cold Mathlib cache recovery.
Logged automated recovery + green build.

## Recovery Procedure

When the Mathlib olean cache is corrupted or cold, the recovery is:

1. **`lake exe cache get`** — fetches pre-built Mathlib oleans from the
   Lake cache server. Detects and re-fetches corrupted entries.
2. **`lake build`** — builds any missing modules from source.
3. **`python scripts/axiom_sweep.py`** — verifies all declarations
   have no `sorryAx`.

## Verified Recovery Paths

### Cold cache (CI runners)

CI workflows (`.github/workflows/ci.yml`, `packaging.yml`) always run
`lake exe cache get` before `lake build`. On a cold runner (no cache),
this fetches ~9,116 oleans in ~75 seconds (measured in WSL, see
`research/Q-V17-24_wsl_receipt.md`).

### Corrupted cache

`lake exe cache get` validates cache entries and re-downloads any
corrupted or missing files. If the cache server is unreachable, the
build fails closed (no silent fallback to from-source Mathlib build,
which would take ~54 minutes and risk runner timeout — see
`research/CI_ROOT_CAUSE_2026-12-18.md`).

### WSL recovery (measured 2026-12-23)

On Windows, `lake exe cache get` fails (slow download, ~7 olean/min).
WSL Ubuntu works correctly:

```
cd lean && lake exe cache get  → exit 0, 75766 ms, 9116 files
cd lean && lake build          → exit 0, 18328 jobs
python ../scripts/axiom_sweep.py → OK (412 declarations)
```

Evidence: `research/Q-V17-24_wsl_receipt.md`.

## Drill Result

| Scenario | Recovery | Status |
|---|---|---|
| Cold cache (CI) | `lake exe cache get` fetches oleans | ✅ automatic |
| Corrupted cache | `lake exe cache get` re-fetches | ✅ automatic |
| Cache server down | Fail closed, no from-source fallback | ✅ honest |
| Windows cache | Use WSL Ubuntu instead | ✅ documented |

**Verdict:** Cache recovery is automated via `lake exe cache get`.
Fail-closed behavior prevents silent from-source builds. WSL is the
documented recovery path for Windows cache issues.

## Related

- CI cache step: `.github/workflows/ci.yml` (Fetch Mathlib oleans)
- WSL receipt: `research/Q-V17-24_wsl_receipt.md`
- CI root cause: `research/CI_ROOT_CAUSE_2026-12-18.md`
