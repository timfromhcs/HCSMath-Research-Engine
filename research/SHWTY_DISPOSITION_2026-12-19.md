# SHWTY review disposition

Checked 2026-12-19 UTC. Comments in [issue 1](https://github.com/timfromhcs/HCSMath-Research-Engine/issues/1)
were verified with GPG against helper fingerprint
`ECDEFC3CE07429378A255F5299FFBC5A9EFD82D9`.

## H14-5 and H14-6

Report 7871395409 is accepted with notes. The helper independently recomputed
the 180 length-48 witnesses. The exact Lean proof scope remains finite.
The definition now documents its behavior at 0 and 1. `prime_223` and
`powerful_223_square` establish the unconditional example. The three modules
were recompiled on Lean 4.36.0, with elapsed times of 6.7, 6.6 and 12.0 seconds.
All 14 printed axiom reports contain only standard axioms or none. Full-project
CI and sweep remain necessary for release.

The verifier now requires checksum coverage for every published payload across
the two manifests, including Windows assets. Manifest entries must use the
published filenames. Strict verification rejects malformed and duplicate entries.
Older releases without complete coverage fail the current verifier. Their
published assets remain unchanged. No legacy bypass was added.

## Information packets

- 7871388180, [leanprof](https://github.com/lambdaclass/leanprof) — add native
  GNU time measurements to existing Linux build invocations. Consider a
  pinned, one-off Linux profiler experiment before changing parallelism.
  Native Windows compatibility and the pinned toolchain remain untested.
- 7871394601, [portable hooks](https://vercel.com/changelog/agent-plugins-1-1-brings-portable-hooks-to-agents)
  — expose the same repository checks to CI and an opt-in Git hook. Defer
  client-specific plugin packaging until compatibility is demonstrated.
- 7871402534, [HorizonMath](https://github.com/ewang26/HorizonMath) — adopt the
  design principle of replayable evaluation with synthetic calibration
  fixtures. No code or dataset imported and no paid model calls. License
  remains unverified.
- 7871405062, [Alpöge audit](https://dlgt.io/blog/alpoge-claude-obfuscated-lean-audit)
  — require explicit fidelity evidence for intended-problem claims. Existing
  registered bridge records make scope and review explicit. The article's
  counts are reported claims and have not been independently reproduced here.
- 7871411156, [agent-spec](https://github.com/ZhangHanDong/agent-spec) — adopt
  observable acceptance criteria in new signed tasks using the task template.
  No Rust runner dependency.
