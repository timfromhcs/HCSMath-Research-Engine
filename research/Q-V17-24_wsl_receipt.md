# Q-V17-24 — WSL full-corpus verification receipt (2026-12-23)

## Scope and source

The current Windows worktree, including the uncommitted Wave16 changes, was
copied without `.git` and build caches to:

`/home/tim/hcsmath-qv1724-wsl` (WSL Ubuntu, user `tim`).

The copied `lean/HCSMath/Wave16.lean` and `attempts.jsonl` hashes matched the
Windows originals:

- Wave16: `5b4600529187bec5d16bab958906c47284da56a86782b849477949af9092624b`
- Ledger: `411004ceab9de2b7736ac974d018e145b6508ff398ef4e67f359cb2530ecb9f7`

Toolchain in the WSL project: Lean 4.36.0, x86_64-unknown-linux-gnu, Lake
5.0.0-src+611c117. The existing WSL eval root build was reused only as a
95 MB incremental root-artifact cache; the eval repository was not edited.

## Commands and results

All commands were run in the WSL copy with `/home/tim/.elan/bin` in `PATH`.

- `cd lean && lake exe cache get` — **exit 0**; `Completed successfully in
  75766 ms!`; decompressed 9,116 already-cached files.
- `cd lean && lake build` — **exit 0**; `Build completed successfully
  (18328 jobs).`
- `cd lean && lake env lean HCSMath/Wave16.lean` — **exit 0**. The five
  Wave16 declarations report only `propext`, `Quot.sound`, or no axioms.
- `cd lean && lake env lean -j 1 HCSMath.lean` — **exit 0** (single-thread
  root import check used while diagnosing a threaded-root stall).
- `python3 scripts/axiom_sweep.py` — **exit 0** on the final build:
  `axiom sweep: OK (412 declarations)`.
- `python3 scripts/self_audit.py` — **exit 0**, 0 failures and 0 warnings;
  counts 412 theorems and 552 tests.

## Status boundary

These are local WSL kernel/build/audit results, not exact-commit CI, an
independent full-corpus review, a `v0.8.0` tag, or a release receipt. Earlier
Windows cache/build failures remain recorded in `FAILED_APPROACHES.md`; the
WSL result supersedes them for local full-corpus evidence. No novelty claim,
push, tag, release, or external publication is made.
