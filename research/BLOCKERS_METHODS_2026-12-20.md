# Blockers and better methods — research note 2026-12-20

Lead research note (not a verified result except where a kernel check is
named). Sources checked 2026-12-20 via web search; Lean release-note
claims are from lean-lang.org release pages for v4.35.0.

## Blockers, re-assessed

| Blocker | Evidence now | Next method |
|---|---|---|
| Powerful certificates stop at length 48 | Generator hard-capped `3..48`. Python witness search for length 49, starts 1..180: `missing=[]` (exit 0). Generated Lean module kernel-checked locally in 17.8 s (warm imports), `lake build` exit 0, axioms only propext/Classical.choice/Quot.sound. Integrated as `PowerfulFinite49.lean` in this slice. | Continue length-by-length; measure per-length build time in CI. If a single `decide` ever explodes, shard by start-range (precedent: Erdos406 split into B/C modules for elaboration memory, freeze v5.1 note). |
| Kernel `decide` cost for large finite checks | Lean docs: `decide +kernel` reduces once in the kernel; `native_decide` compiles and adds compiler trust (extra axiom) — the axiom sweep's allowlist would reject it, so it can never back a `formally_verified` claim here. Reflection pattern (small checker + soundness lemma + `decide`) is what the current certificates already do. | Stay kernel-only. Use sharding and per-module builds; profile with `set_option profiler` before changing anything. |
| Independent kernel re-check | Lean 4.35 release notes: `lake check` rechecks exports with leanchecker and optionally independent kernels (`--paranoid`, nanoda/lean4lean/con-leche/con-ron). Repo pins 4.36.0; CI already runs leanchecker. | Evaluate `lake check` in the 4.37.1 spike (branch `spike/lean-4-37-1` exists; its local state was not re-verified in this slice — `unverified`). |
| SorryDB ingestion "unverified" for months | SorryDB now runs nightly crawls of Reservoir-listed repos; this repo has zero `sorry` under `lean/`, so there is nothing to ingest. The blocker is upstream Reservoir listing, not a local crawler. | Stop carrying it as an engineering blocker; track only if Reservoir listing is ever sought. External facts: github.com/SorryDB/SorryDB README, checked 2026-12-20. |
| HTTP Host/Origin false rejections (SHWTY V16-A01) | Signed report 7886362057 (PGP verified locally, fingerprint ECDE…82D9): no bypass; notes = canonicalization gaps (expanded IPv6, `localhost.`, default/leading-zero ports). | Fixed in this slice: canonical (host, port) comparison via `ipaddress` + unquote + trailing-dot strip; regression tests added. A01 follow-up recheck stays SHWTY A11. |
| Pantograph / Imo2010P4 interior / GitHub Discussions | Unchanged, still `unverified`/human-gated per older records; not re-checked in this slice. | Do not claim progress without primary-source re-checks. |

## Method order from here

1. Finish SHWTY A02–A10 dispositions, then A11 recheck of the A01 fix.
2. Extend Powerful lengths only with per-length kernel evidence and CI
   timing recorded; shard before any single module dominates build time.
3. In the Lean 4.37.1 spike, evaluate `lake check --paranoid` as an
   added independent-kernel gate before proposing a toolchain bump.
4. Resume V15-R research (V16-7) only after the above gates are green
   on the exact commit.
