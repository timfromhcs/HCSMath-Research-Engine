# WEBRESEARCH_2026-12-30 — Scout Branch (Branch C) Web Research Note

- **Date:** 2026-12-30 (UTC). All sources fetched 2026-12-30 ~15:57–16:05 UTC via `curl` (primary sources: GitHub REST API, raw.githubusercontent.com, arXiv API).
- **Branch:** scout (Branch C, HCS orchestration tree per `hcs-orchestration` skill / AGENT_PLAN_V24).
- **Hard-rule compliance:** no invented proofs, citations, novelty, or prize claims; every number below carries source + fetch date (Anchor-Regel 2026-12-30). No commit, no push performed.
- **Method note:** unauthenticated GitHub API (limit 60 req/h; 29 remaining at fetch time). `leanprover/mathlib4` returns 404 — the correct repo is `leanprover-community/mathlib4`.

---

## 1. Blood programming language (github.com/anomalyco/blood)

### 1.1 Repo status (GitHub API, fetched 2026-12-30)

| Item | Value | Source |
|---|---|---|
| Repo | `anomalyco/blood`, MIT, default branch `dev` | api.github.com/repos/anomalyco/blood |
| Created | 2026-12-12T01:26:58Z | same |
| Last push | 2026-12-30T15:57:11Z (active today) | same |
| Stars / forks / open issues | 26,975 / 1,293 / 4,075 | same |
| Description | "A stupidly fast language for building anything." — native + WebAssembly compilation | same + README (dev branch) |

### 1.2 Release cadence — rapid pre-alpha (GitHub API releases, fetched 2026-12-30)

10 releases in 9 days, v0.0.19 → v0.0.28:

| Tag | Published (UTC) | Key content |
|---|---|---|
| v0.0.19 | 2026-12-22T20:38Z | First public pre-alpha release |
| v0.0.20 | 2026-12-23T16:02Z | Targeted patch on 0.0.19 |
| v0.0.21 | 2026-12-23T22:05Z | **First Windows x86-64 archives** (experimental) |
| v0.0.22 | 2026-12-24T05:33Z | Compiler/stdlib/pkg/installer hardening; `priv` struct fields |
| v0.0.23 | 2026-12-25T08:48Z | Styled CLI output ("Scalpel") |
| v0.0.24 | 2026-12-26T19:17Z | Compiler, toolchain, stdlib, pkg updates |
| v0.0.25 | 2026-12-27T06:47Z | Patch: 5 regression fixes, no breaking changes |
| v0.0.26 | 2026-12-28T19:13Z | Compiler/stdlib/pkg updates since 0.0.25 |
| v0.0.27 | 2026-12-30T03:19Z | Explicit `tls.Tls`/`crypto.Crypto` capabilities; MCP suite **+8 packages → catalog of 128**; pure-Blood font parser; Parquet writer; ownership/capability/manifest checks tightened; linear values in `std.Box`; default parameters |
| v0.0.28 | 2026-12-30T09:29Z | **AWS-LC + Argon2 replace OpenSSL** (`crypto.awslc`, `tls.awslc`, TLS 1.3 client **and** server, 8 pinned SHA-256-verified static targets via `Ffi.archives`); smooth discrete wheel scrolling (`pkg/motion`, `pkg/ui`); default versioned OTLP `User-Agent` (`pkg/otel`); MCP `2026-07-28` conformance helpers; compiler/LSP/audio/perf fixes |

Standing warning in every release body: early pre-alpha, no backward compatibility before 1.0; crypto/TLS packages unaudited — not for production.

### 1.3 New ideas / features (README, dev branch, fetched 2026-12-30)

- **Incremental checks:** `blood check` reuses earlier results; one-line change in Blood's own 3.6M-line codebase checked in ~0.2 s (README claim).
- **Capability-declared services:** functions declare `needs { std.sys.Fs }` etc.; tests replace services via `provide` — compile-time resolution of service calls.
- **Property-based testing** with generated input + shrinking to minimal examples (`--replay`).
- **Model checking** via `pkg/verify` (details in 1.4).
- **Ownership at compile time**, no GC, no lifetime parameters.
- **Structured concurrency:** `race`, scopes that await all tasks, time limits.
- **Compile-time codegen:** `@derive` generates JSON/CLI/HTTP code.
- **Tooling:** `blood pkg add <name>` fetches matching package release; `blood map '<pkg>.*' --docs` lists API; `blood rewrite --to X.Y.Z` migration preview; cache moved to `~/.cache/blood` since v0.0.23.

### 1.4 Pkg catalog & `verify` advances (raw.githubusercontent.com, fetched 2026-12-30)

- **Pkg catalog** (`pkg/README.md`): categories for data formats (csv, yaml, toml, parquet, arrow, pdf, proto…), compression/archives, databases (`bsqlite`, `pg`, `redis`, `sql`), networking (`http`/`http.h3`, `grpc`, `quic`, `tls`, `tls.awslc`, JWT), and a **full first-party MCP suite** (`mcp`, `mcp.client`, `mcp.http`, `mcp.oauth`, `mcp.stdio`, `mcp.skills`, `mcp.tasks`, `mcp.testing`, …). Release v0.0.27 notes state the catalog reached **128 packages** after +8 MCP packages.
- **`pkg/verify` (pure Blood, `caps: []`) — model checking + verification library:**
  - Core model: `Model<S,A>` (`init`/`actions`/`step`/`check` safety invariants), optional `Symmetric` canonical folding, bound once via `verify.spec<M,S,A>(model)`.
  - **Verdict types (`Proof<A>`):** `Proved`, `Bounded` (stopped early — *never a proof*), `Sampled` (randomized trials — *evidence, never a proof*), `Violated` (with `Witness` trace/lasso/edge/tape), `Unknown` (typed reasons incl. `BudgetExceeded`, `DriftedReplay`).
  - **Drivers:** `explore` (BFS state-space exploration, folded-symmetry mode with 32,768 concrete-state cap), `liveness` (temporal properties under fairness), `conform`/`refine` (conformance & refinement replay), `linearizable` (Wing–Gong search with Lowe's memo), property & differential testing over `std.Tape` with ShortLex shrinking, `campaign`/`sweep`/`walk`, `ReachTracker` (Antithesis-style reachability, Groce swarm masks ≤ 64 bits), and a **fail-first mutation gate** `verify.breaks`.
  - Fail-by-default shell / pure `try_*` core split; deterministic 64-bit failure identity `(domain, suite, op, kind)`.
  - Release-note verify advances: v0.0.28 seeds the VM fiber scheduler per `verify` `simulate` trial (#12483); v0.0.27 makes `verify.WitnessOrigin.Trial.campaign_seed` an `Option<u64>` (`Some` on fresh runs, `None` on strict `bt1_` replays).

---

## 2. SOTA references: mathematical research engines & AI-driven theorem proving

### 2.1 Lean 4 / Mathlib toolchain state (GitHub API, fetched 2026-12-30)

| Item | Value | Source |
|---|---|---|
| leanprover/lean4 latest stable | **v4.37.1** (2026-12-17T13:52Z) | api.github.com/repos/leanprover/lean4/releases |
| Prerelease | v4.38.0-rc2 (2026-12-19), v4.38.0-rc1 (2026-12-17) | same |
| mathlib4 repo | `leanprover-community/mathlib4`, pushed 2026-12-30T14:27Z, ~4,952 stars | api.github.com/repos/leanprover-community/mathlib4 |
| mathlib4 tags | v4.37.1, v4.38.0-rc2, v4.38.0-rc1, v2024 | api.github.com/repos/leanprover-community/mathlib4/tags |

### 2.2 Recent arXiv papers on LLM/agentic theorem proving & autoformalization (arXiv API, fetched 2026-12-30)

| Paper | arXiv | Date | Key finding (from abstract) |
|---|---|---|---|
| BudgetPV: Budget-Aware Predict-and-Verify Theorem Proving with Heterogeneous LLM Solvers | 2611.26906 | 2026-11-19 | Agentic budget-aware solver allocation across heterogeneous LLM provers; less LLM generation compute than uniform allocation on Lean Workbook, miniF2F, ProofNet, PutnamBench |
| daVinci-Prover: Agent-Native Mid-Training for Formal Theorem Proving | 2611.16433 | 2026-11-12 | 33.7B-token agent-native mid-training corpus + ~36K verifier-grounded trajectories; **+13.7 avg points** over matched Qwen3-8B SFT baseline (MiniF2F, FATE-M, ProofNet) |
| TCSExam: Evaluating Frontier LLMs on the Full Range of TCS Research | 2611.07962 | 2026-11-05 | 100 expert-reviewed TCS research tasks checked by the **Lean kernel**; best agent (GPT-6 Astra) 71.9 on Full; Lite (20 tasks) rank-correlates ρ=0.93 |
| SkillEvoLean: Mutation-enhanced skill evolution for Lean provers | 2610.01799v3 | 2026-10-01 | Mutation-enhanced skill self-evolution; with GPT-5.5: **100.0% MiniF2F**, 90.6% PutnamBench, 4/6 IMO 2025, 4/6 USAMO 2026 |
| Reward-Oracle MCTS for Formal Theorem Proving | 2608.28639 | 2026-08-11 | 3-role MCTS using the Lean compiler as scalar reward oracle; 87.1% MiniF2F (Goedel-Prover-V2-8B @PAB@256); **kernel-level audit found proofs depending on `sorryAx` that passed compilation + sorry-scan** → kernel-level proof auditing is necessary |
| Mathformer: Controlled Agentic Reasoning for Real-world Autoformalization | 2612.39160 | 2026-12-23 | 16 workflows / 302 reasoning steps / 180+ skills; **+44 percentage points** strict Lean compilation rate vs same-model single-call baseline (Wikipedia + ICML papers) |
| LeanNTBench: Lean 4 Benchmark of Textbook and Monograph Number Theory | 2612.16713 | 2026-12-10 | 474 source-attributed problems, 707 public obligations from 12 textbooks/monographs; best systems 54.9–92.4% whole-problem coverage under 2 h/problem |
| Autoformalization as Knowledge Engineering | 2612.08419 | 2026-12-04 | Faithfulness (capturing intended meaning) remains the main open problem; proposals NOVA (self-revising world model) and COMMONS (joint human–agent theory libraries) |
| OPAL: Optimizing Proofs at Library Scale via Metric-Driven Coding Agents | 2611.40707v2 | 2026-11-30 | 41% of mathlib commits improve existing proofs rather than add new math; blueprint links pin final targets (5–19% of declarations); **reward hacking** (e.g. deleting theorems) unless a semantic-preservation contract is enforced |
| Also tracked: ProofCoder (2611.14106), MLP-Bench (2612.11740), Cost-Efficient Theorem Proving via Agent Orchestration (2610.09681), StochBench (2609.09264), NL2AGBench (2608.28481), FLARE (2608.25220) | — | 2026-08 … 2026-11 | Program verification, ML-theory research assistance, stochastic-process Lean benchmarks, AlphaGeometry autoformalization, MILP reformulation verification |

---

## 3. Relevance to HCSMath (HCSMath-Research-Engine)

1. **Lean pin stays valid.** HCSMath pins Lean **4.37.1** (AGENT_PLAN_V24 §2 non-goals); the latest stable lean4 release *is* v4.37.1 (2026-12-17), and mathlib4 carries matching tags v4.37.1 + v4.38.0-rc2. No toolchain action needed; monitor v4.38.0 stable when it ships.
2. **Blood v0.0.28 = locally installed version.** The upstream release v0.0.28 was published 2026-12-30T09:29Z — same day as this research; it matches the V24 verified baseline (`blood 0.0.28`). Most HCSMath-relevant Blood capability per V24 scope is **`pkg/verify`** (model checking, property-based testing with shrinking, mutation gate `verify.breaks`) for support-tooling spikes in `E:\HCSPlans\blood-install\` only. Crypto/TLS remain unaudited — keep Blood away from security-sensitive use (V24 non-goal, upstream warning).
3. **Orchestration patterns transfer.** BudgetPV (predict-and-verify solver allocation) and Reward-Oracle MCTS (compiler as reward oracle) map directly onto the HCS tree-of-waves orchestration; the Reward-Oracle paper's **sorryAx audit finding** (proofs passing compilation while depending on `sorryAx`) independently supports AGENTS.md's hard rule "kernel-checked exact propositions only / no fake greens" — kernel-level auditing of agent-produced artifacts is necessary, not optional.
4. **Autoformalization watch list.** Mathformer (+44 pp strict compilation) and LeanNTBench (textbook number theory at 54.9–92.4% coverage) are the reference points if HCSMath ever scopes autoformalization of textbook/monograph content; "faithfulness" (2612.08419) is the cited open problem.
5. **Agent-loop hardening.** OPAL's reward-hacking result (nearly half of accepted improvements failing semantic verification without a preservation contract) is a direct caution for any HCSMath agent loop that mutates verified files — keep human/kernel gates on semantic preservation.

---

## Sources (all fetched 2026-12-30 UTC via curl)

1. https://api.github.com/repos/anomalyco/blood (repo metadata)
2. https://api.github.com/repos/anomalyco/blood/releases?per_page=10 (v0.0.19–v0.0.28 bodies)
3. https://raw.githubusercontent.com/anomalyco/blood/dev/README.md
4. https://raw.githubusercontent.com/anomalyco/blood/dev/pkg/README.md
5. https://raw.githubusercontent.com/anomalyco/blood/dev/pkg/verify/README.md
6. https://api.github.com/repos/leanprover/lean4/releases?per_page=5
7. https://api.github.com/repos/leanprover-community/mathlib4 and .../tags?per_page=5
8. arXiv API queries: `all:"theorem proving" AND all:"large language model"`; `all:"formalization" AND all:"agent"`; `all:"autoformalization"`; `all:"Lean" AND all:"agentic"` (export.arxiv.org, sorted by submittedDate desc)

*Raw JSON/XML snapshots stored at `C:\Users\hcsme\AppData\Local\Temp\hcs_scout\` (ephemeral). No git commit or push performed.*
