# Q-V17-49 — Circuit Breaker Blocked Receipt (2026-12-23)

## Scope

Recovery drill 3: 3-attempt circuit breaker → honest `blocked` state.
Verified blocked receipt without fake green.

## Drill Procedure

The circuit breaker in `src/hcsmath/agents.py` (`LoopRunner`) tracks
consecutive stage failures. After `max_stage_failures` (default: 3)
consecutive failures on a stage, the stage is marked `blocked` and
no further attempts are made on it.

## Verified Behavior

Test: `tests/test_agents.py::test_loop_circuit_breaks_after_three_failures`

```
Stage "PROVE" fails 3× consecutively →
  attempt statuses: ["failed", "failed", "failed", "blocked", "blocked"]
  runner.blocked_stages contains "PROVE"
  No 4th/5th attempt reaches the Lean kernel.
```

Additional blocked-state tests:
- `tests/test_kernel_check.py` — refused kernel check never marks target closed
- `tests/test_runner.py` — blocked targets tracked in `RunResult.blocked`
- `tests/test_sprint.py` — closed and blocked reported separately

## Honesty Guarantees

- **No fake green**: A blocked stage is never reported as `closed` or
  `formally_verified`. The `blocked` status is explicit and distinguishable.
- **No silent skip**: The blocked state is recorded in `blocked_stages`
  and reported in run results.
- **Kernel never bypassed**: A refused kernel check never marks a target
  as verified, regardless of circuit breaker state.

## Receipt

| Check | Result |
|---|---|
| 3 consecutive failures trigger circuit breaker | ✅ |
| Blocked stage marked explicitly (not closed/verified) | ✅ |
| No further kernel attempts after block | ✅ |
| Blocked state reported in results | ✅ |
| No fake green anywhere in the flow | ✅ |

**Verdict:** Circuit breaker works as designed. Blocked state is honest
and distinguishable from success. No fake green detected.

## Related

- Implementation: `src/hcsmath/agents.py` (`LoopRunner`, `blocked_stages`)
- Tests: `tests/test_agents.py`, `tests/test_kernel_check.py`,
  `tests/test_runner.py`, `tests/test_sprint.py`
