# Agent checks and evidence

CI runs `python scripts/check_change.py` for shared repository checks. It runs
the existing self audit and validates registered fidelity bridge records.
The full test suite and Lean build remain separate CI gates.

For an optional local Git hook, run `git config core.hooksPath .githooks`.
Git for Windows needs its shell and a `python3` or `python` command on PATH.
The hook checks the working tree, including unstaged changes. CI checks the
committed tree. To remove the local setting, run `git config --unset core.hooksPath`.
Clients may also invoke the same Python command after an edit. No client plugin
or remote hook service is required.

## Build measurements

The Linux CI build logs `HCSMATH_BUILD_PROFILE` lines when GNU time is
available. They record elapsed time and peak resident memory for each
`lake build` invocation. Cache hits and dependency builds affect the result.
Peak RSS is not a sum of simultaneous processes. These measurements do not
establish a critical path or safe parallelism. Keep the sequential build until
a separate pinned Linux profiling experiment supplies that evidence.

## Fidelity and replay

Register intended-problem links under `research/fidelity_bridges/`. Each record
names the source, checked date, exact declaration, scope, bridge kind and
evidence. The validator checks record shape and declaration presence. It does
not establish semantic equivalence. A reviewed record needs a distinct reviewer.
An intended-problem proof still requires the corresponding Lean proposition,
kernel evidence and an independent fidelity decision.

`scripts/replay_evaluation.py` rechecks saved candidate statements against a
saved original in the supported syntax. See `research/REPLAY_EVALUATION.md`.
The synthetic calibration fixtures test both a match and an operator change.

## Signed task criteria

Use `templates/agent_task.md` for new signed tasks. Record observable pass,
notes and blocked criteria before work starts. A claim and report should cite
the task and the exact evidence revision.
