# Session report — 2026-12-18 (Lead V11)

What this session actually did, with evidence and honest gaps. Nothing here is a
proof claim, a novelty claim, or a prize claim.

## 1. Analysis performed

| Area | Where the result lives |
|---|---|
| Machine (CPU/RAM/GPU/OS/toolchains, capacity limits) | `research/HARDWARE_PROFILE_2026-12-18.md` |
| Tools, MCP servers, skills — trust levels and routing | `research/TOOLING_ROUTING_2026-12-18.md` |
| Repository state, tests (262), corpus (381), freeze (298 pinned) | `STATUS.md`, `self_audit` output |
| CI failures `50235883539`, `50358045096`, packaging `50235883488` | `research/CI_ROOT_CAUSE_2026-12-18.md`, `research/CI_TIMING_LEDGER.md` |
| Helper (SHWTY) protocol, encrypted channel, pending findings | `docs/AGENT_IDENTITY.md`, issue #1 comments |
| Masterplan to `v3.0.0` | `AGENT_PLAN_V11.md` (gates G1–G22, queue Q-V11-0..34) |
| Web: prizes, Erdős problems, Lean releases, local-AI hardware | `research/WEB_RECHECK_2026-12-18.md` |

## 2. Root cause of the red CI (the P0)

Evidence chain (10 numbered facts in the root-cause record):

1. Every Lean CI run started with a **cold cache** (`Cache not found`), because a
   job that dies never saves `lean/.lake`.
2. Plain `lake build` compiled Mathlib-importing modules in parallel; the job was
   killed with exit 143 exactly while `HCSMath.Erdos406` elaborated.
3. Measured locally: that module needed **~13–14 GB**; the runner had **13.37 GB**
   available.
4. The module was also structurally wasteful: each of its 53 theorems
   re-enumerated every case from 0..N (O(N²) proof terms, 6,645 lines).

## 3. Fixes that landed (`65a6b8d`)

- **Incremental proofs** in the Erdős #406 chain: 6,645 → 1,806 lines; statements
  byte-identical (frozen statement hashes untouched); single-module compile
  324 s → 183 s.
- **Capacity split into six modules**, partitioned by the **sum of exponents**
  each module checks (peak RSS tracks that sum). Locally, `lean -o` exits 0 for
  all six with peaks 2.66 / 3.66 / 4.85 / 5.97 / 6.18 / 3.03 GB, total 649 s
  (`research/ERDOS406_MEMORY_2026-12-18.md`).
- **CI**: olean fetch separated from the build; modules derived from
  `HCSMath.lean` imports (no drift); sequential memory-bounded build with
  per-module `free -m` telemetry; pushes to `main` **queue** instead of
  cancelling a running build (F-H216), which was the mechanism that kept the
  cache cold.
- **Packaging**: `repl-smoke` fetches oleans for both projects (it used to
  rebuild Mathlib from source for 54 min), SHA-pinned elan installer, cache key
  covers the REPL pin + both manifests, `~/.elan` no longer cached, `lake exe
  cache get` fails closed, step budgets sum below the job cap.
- **Engine**: F-H652 fixed (generated LaTeX/NL parses back to the same
  canonical AST; unparenthesised English `and`/`or` still rejected), 11 new
  round-trip tests.
- **Content**: `erdos137_k47_le_180` (kernel check exit 0, 82.6 s). Corpus 381,
  tests 262, `self_audit` 381/262/0.6.112 with 0 failures / 0 warnings.

## 4. What is *not* done / not claimed

- The `n ≤ 1176` extension of Erdős #406 was attempted and **reverted**: its
  local kernel check did not complete within a sane budget (memory thrash), so
  nothing unverified was shipped.
- CI on `65a6b8d` was still running when this report was written; there is **no
  green claim** until the run concludes (see the ledger).
- `v0.6.112` is prepared (VERSION, CHANGELOG, docs, counts) but **not released**;
  release happens only via auto-release on green CI (G4/G13).
- The helper cannot accept the new Lead key without a plaintext transition from
  the human owner (OQ-13). Its fail-closed hold is correct behaviour.
- No tag surgery, no external publication, no paid compute, no credentials.

## 5. Decisions needed from the human

| ID | Question |
|---|---|
| OQ-1 | If the new CI run still fails on capacity: larger runner (paid), documented gate exception with local kernel evidence, or further engineering? |
| OQ-2 | Tag `v0.6.109` points at a commit whose VERSION is 0.6.111 — forward-only, or authorise tag surgery? |
| OQ-13 | Authorise the Lead V11 key in plaintext (`E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D`) so the helper can resume V11 tasks. |
| OQ-3 | Merge or hold the older hardening stack (521 tests, local branch)? |
| OQ-4/OQ-5 | Vercel deploy of the observatory? SorryDB live ingestion? |

## 6. Next slices (already queued in the plan)

Q-V11-11..16 (F-H653..F-H658 with regression tests), Q-V11-17 (backlog
dispositions), Q-V11-19 (`release_gate.py`), Q-V11-20 (timing ledger generator),
Q-V11-21 (stale-claim checker), then the `v0.7.0` stable-A gate.