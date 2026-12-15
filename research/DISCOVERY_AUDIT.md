# HCSMath Discovery Audit — timfromhcs

- Date checked: 2026-12-15
- Owner: TimFromHCS / GitHub `timfromhcs` (https://github.com/timfromhcs)
- Method: public GitHub REST API `GET https://api.github.com/users/timfromhcs/repos?per_page=100&sort=updated` (read-only), GitHub connector `get_me` + `search_repositories` (`user:timfromhcs HCSMath` → `total_count: 0`), shallow clones (`git clone --depth 1`) into `~/workspace/HCSMath/discovery/`, local inspection of `~/workspace/HCSUDA/repo` (not modified, not re-cloned). Old repositories are read-only for this audit; nothing was pushed.
- Hard rule: no invented proofs, citations, novelty, or rewards. Anything not verified below is labelled **unverified**.

## 1. Existence check: HCSMath-Research-Engine

- `GET https://api.github.com/repos/timfromhcs/HCSMath-Research-Engine` → **HTTP 404 Not Found** on 2026-12-15.
- Connector `search_repositories` query `user:timfromhcs HCSMath` → **0 items**.
- No repository with `HCSMath` in name or description among the 36 public repos (table below). Code search via unauthenticated REST returned HTTP 401 (authentication required), so code-level search is **unverified** via that route; name/description search is verified negative.
- Conclusion: `timfromhcs/HCSMath-Research-Engine` does **not** exist publicly as of 2026-12-15. The local directory `~/workspace/HCSMath/HCSMath-Research-Engine/` is a new local scaffold created for this mission, not a clone.

## 2. All public repositories (36)

Profile (API + connector `get_me`, agreeing): login `timfromhcs`, public_repos 36, followers 3, created 2026-06-15T10:20:59Z.

| Repository | Description | Language | Stars | Updated (UTC) | Default branch |
|---|---|---|---:|---|---|
| [HCSUDA](https://github.com/timfromhcs/HCSUDA) | Local-first Vulkan/CPU compute runtime with HCSIR, CUDA-source migration, Studio cockpit and Android companion. | C++ | 1 | 2026-12-10T19:45:30Z | main |
| [ESP-Miner](https://github.com/timfromhcs/ESP-Miner) | Hardened ESP-Miner firmware for Bitaxe Bitcoin ASIC miners (ESP32-S3, BM1366/BM1370): Wi-Fi and DHCP recovery, safer OTA, and claims labelled by evidence. | C | 2 | 2026-12-10T04:45:03Z | master |
| [HCScrypt](https://github.com/timfromhcs/HCScrypt) | Local-First Mathematical Research, Formal Proof & Integer Factorization Workbench · Exact Rust Arithmetic Core · Lean 4.33.1 Formal Proofs · Optional HCSUDA Vulkan & MoE Heuristic Training Bridge | Rust | 0 | 2026-12-01T12:33:11Z | main |
| [ultra-low-latency-nasdaq-itch50-core](https://github.com/timfromhcs/ultra-low-latency-nasdaq-itch50-core) | Chiplab | Python | 1 | 2026-11-30T12:43:47Z | main |
| [local-ai-backend](https://github.com/timfromhcs/local-ai-backend) | Local OpenAI-compatible gateway for GGUF models: lazy loading, duo plan/execute/verify, single-file EXE, ONNX/WebGPU demo | Python | 0 | 2026-11-29T18:16:24Z | main |
| [hcs-trading-intelligence](https://github.com/timfromhcs/hcs-trading-intelligence) | Local-first crypto research and policy-bounded spot trading foundation | Python | 1 | 2026-11-28T17:09:06Z | main |
| [HCSInfer](https://github.com/timfromhcs/HCSInfer) | Local-first Windows runtime for text, vision and image generation on AMD Ryzen / Radeon 680M: one control plane (model registry, job queue, memory budget) over llama.cpp and stable-diffusion.cpp, with HTTP API, MCP stdio, an embedded local web UI and a hardware-aware doctor - evidence-driven, no fake completion. | C++ | 0 | 2026-11-17T14:31:35Z | main |
| [HSCL1](https://github.com/timfromhcs/HSCL1) | HSCL1 OS - one system, three modes. Made with love by hcsmedia | Python | 2 | 2026-11-15T18:08:12Z | main |
| [hcs-neural-foundry](https://github.com/timfromhcs/hcs-neural-foundry) | Local-first neural network workbench: design, inspect and edit weights, train, evolve, benchmark and export - honestly and reproducibly | Python | 0 | 2026-11-11T20:13:38Z | main |
| [CQ-HECS](https://github.com/timfromhcs/CQ-HECS) | CQ-HECS: capability-first classical quantum-circuit simulator with four paths, fail-closed result contracts, and a hardware-aware noise bridge. | Python | 1 | 2026-11-08T19:05:55Z | main |
| [hcs-therapy-studio](https://github.com/timfromhcs/hcs-therapy-studio) | A local-first wellbeing, psychoeducation, reflection, multimodal and AI research studio. Runs locally with CPU/Vulkan inference and an optional browser edition. Made with love by hcsmedia and timfromhcs. | TypeScript | 0 | 2026-11-05T13:01:16Z | main |
| [hcs-material-research-kit](https://github.com/timfromhcs/hcs-material-research-kit) | Local-first virtual materials research studio: structures, reproducible classical simulations, provenance. | TypeScript | 1 | 2026-11-05T07:13:34Z | main |
| [hcs-image-model-evolution](https://github.com/timfromhcs/hcs-image-model-evolution) | Autonomous Image Model Evolution Lab for few-step distilled Qwen-Image-2.1 models | Python | 1 | 2026-11-04T14:24:01Z | main |
| [hcs-discovery-studio](https://github.com/timfromhcs/hcs-discovery-studio) | Local-first, reproducible computational drug-discovery workbench with a React UI, CLI, versioned API and honest provenance. | Python | 1 | 2026-11-04T11:42:44Z | main |
| [hcs-foundry](https://github.com/timfromhcs/hcs-foundry) | HCS Foundry - local-first AI model lab. Built to learn, tested to improve. | Python | 1 | 2026-11-02T17:15:14Z | main |
| [sha256-research-framework](https://github.com/timfromhcs/sha256-research-framework) | Reproducible SHA-256 cryptanalysis research framework for Windows 11 with native CPU, Vulkan compute, WSL solvers, independent verification, and ML guidance. | C++ | 2 | 2026-10-13T19:20:24Z | main |
| [hcs-colab-turboquant-gateway](https://github.com/timfromhcs/hcs-colab-turboquant-gateway) | One Google Colab notebook that builds a TurboQuant llama.cpp, serves abliterated Qwen3 GGUF models behind an OpenAI-compatible HTTPS gateway, and verifies every step. | Jupyter Notebook | 0 | 2026-10-04T18:58:00Z | main |
| [HCSCoder-9B](https://github.com/timfromhcs/HCSCoder-9B) | — | Python | 0 | 2026-10-02T21:31:07Z | main |
| [hcs-linux](https://github.com/timfromhcs/hcs-linux) | HCS Linux — AI-Native, Local-First, Privacy-Oriented Linux Distribution | Rust | 1 | 2026-10-02T16:05:47Z | main |
| [hcs-local-ai](https://github.com/timfromhcs/hcs-local-ai) | Production-grade, local-first AI serving stack and autonomous orchestration daemon for AMD iGPU / Vulkan with OpenAI & Anthropic API compatibility | Python | 1 | 2026-10-01T00:43:49Z | main |
| [bitcoin-quant](https://github.com/timfromhcs/bitcoin-quant) | Bitcoin Core Quantum Secure (New Chain Hard-Fork) integration/staging tree | — | 1 | 2026-09-30T10:09:09Z | master |
| [HCS-MovieForge](https://github.com/timfromhcs/HCS-MovieForge) | HCS MovieForge - Autonomous Local-First AI Film Production Workstation | Python | 0 | 2026-09-27T11:06:10Z | master |
| [FlyBrain](https://github.com/timfromhcs/FlyBrain) | Vulkan-First Artificial Organism Research Framework based on Janelia MaleCNS Connectome | Python | 1 | 2026-09-21T11:51:33Z | main |
| [local-coding-agent-stack](https://github.com/timfromhcs/local-coding-agent-stack) | — | TypeScript | 1 | 2026-09-20T21:44:24Z | main |
| [prime-agent](https://github.com/timfromhcs/prime-agent) | Prime Agent V3 - local-first autonomous agent workbench | Python | 0 | 2026-09-15T19:15:02Z | main |
| [hcs-worldjumper](https://github.com/timfromhcs/hcs-worldjumper) | HCS WorldJumper: Photorealistic Multi-World First-Person Exploration Game Engine built from real GLB maps | Python | 0 | 2026-09-15T02:34:16Z | main |
| [3d-outdoor-map-explorer](https://github.com/timfromhcs/3d-outdoor-map-explorer) | Headless 3D Outdoor Map Processing Pipeline & First-Person Browser World Explorer | Python | 0 | 2026-09-14T21:15:16Z | main |
| [flgodtv](https://github.com/timfromhcs/flgodtv) | FLGODTV: Autonomous Evolving Multi-Agent Ecosystem & Neural Connectome Simulation Platform | C++ | 1 | 2026-09-14T14:21:17Z | main |
| [QuantyCoin](https://github.com/timfromhcs/QuantyCoin) | Quantenresistenter ASIC-freundlicher Coin | C++ | 1 | 2026-09-06T13:45:18Z | main |
| [cvut](https://github.com/timfromhcs/cvut) | Drop-in NVIDIA CUDA Runtime (libcudart) & SASS-to-SPIR-V lifter for AMD Radeon, Intel Arc & Apple Silicon GPUs via Vulkan 1.3. | C++ | 1 | 2026-09-05T14:05:21Z | main |
| [tt-universal-edge-ai-asic](https://github.com/timfromhcs/tt-universal-edge-ai-asic) | Universal Edge AI ASIC: Open-Source Silicon Accelerator for LLMs (llama.cpp GGUF Q4_K/IQ) & Diffusion DiT (Flux, SDXL) in SkyWater SKY130 130nm CMOS. | Python | 0 | 2026-08-27T10:08:02Z | main |
| [payquant](https://github.com/timfromhcs/payquant) | PayQuant (PQN) - Quantum-Safe Self-Optimizing AI Blockchain | C++ | 0 | 2026-08-16T07:37:48Z | main |
| [hcscoin](https://github.com/timfromhcs/hcscoin) | A BTC Hard-Fork that is different from the rest, quantum secure and comes with built in lottery Airdrops. | C++ | 0 | 2026-08-04T19:53:17Z | master |
| [quantdiffusion](https://github.com/timfromhcs/quantdiffusion) | — | C++ | 0 | 2026-07-16T23:12:19Z | main |
| [bitcoin-pq-poc-realmine](https://github.com/timfromhcs/bitcoin-pq-poc-realmine) | Mainnet Miner for the Bitcoin Post Quantum Softfork | C++ | 0 | 2026-07-02T17:25:11Z | main |
| [bitcoin-pq-poc](https://github.com/timfromhcs/bitcoin-pq-poc) | Bitcoin Post Quantum Soft Fork (Proof of Concept) | C++ | 0 | 2026-07-02T11:05:13Z | main |

Notes: only fork in the list is `bitcoin-quant`; none archived (per API fields `fork`/`archived`). Closest math/formal-proof predecessor is **HCScrypt** (Lean 4.33.1 in its description), followed by **CQ-HECS** (quantum-circuit simulator, SAT/provenance research) and **HCSUDA** (Vulkan/CPU compute runtime). No HCSMath repo exists (see §1).

## 3. Deep audit: CQ-HECS

- URL: https://github.com/timfromhcs/CQ-HECS — Python, 1 star, updated 2026-11-08T19:05:55Z (API), default branch `main`, 40 remote branches (API `GET /repos/timfromhcs/CQ-HECS/branches?per_page=100`, incl. many `agent/*`, `release/*`, `research/quantum-gravity-studio`).
- Shallow clone: `~/workspace/HCSMath/discovery/CQ-HECS`, clean working tree.
- Latest commit on `main` (shallow HEAD): `25e16e5c7054be09d6493b062f19f8476dbf2bcd`, 2026-11-21T09:59:39+01:00, "Merge pull request #54 from timfromhcs/research/quantum-gravity-studio".
- File counts (excluding `.git`): **1793 files** — `.json` 620, `.qasm` 303, `.md` 277, `.py` 235, `.png` 77, `.csv` 70, `.cpp` 51, `.hpp` 38, `.ts` 38, others smaller. Top-level: `research/` 1290, `tests/` 139, `cqhecs/` 81, `web/` 69, `scripts/` 42, `src/` 38, `include/` 29, `docs/` 25, `shaders/` 18, `benchmarks/` 9.
- Agents/docs/tests: `AGENTS.md` + `AGENTS_V6.md`, `ARCHITECTURE.md`, `CHANGELOG.md`, `README.md`, `LICENSE`, `pyproject.toml`, `pytest.ini`; 139 files under `tests/` (Python + C++ + web conformance), per-version `research/*/TEST_MATRIX.md` and evidence directories.
- Content character (from `AGENTS.md`): v4.0.0 mission contract on a v3.7.0 baseline; four-path classical quantum-circuit simulator, exact SAT/#SAT layer with certificate checkers (DRAT/LRAT), provenance/evidence ledger, explicit non-claims (e.g. must not claim P=NP, poly-time arbitrary simulation, or formal verification from a checker alone).
- Reusable for HCSMath (concepts/patterns, re-implement or copy with attribution after license check — do not bulk-copy): fail-closed typed result contracts (`UNKNOWN`/`UNRESOLVED` instead of fabricated success), evidence ledger + test-matrix discipline, certificate-checker pattern (recompute, never trust stored booleans), SAT solver/certificate code as a candidate backend for combinatorial search, AGENTS.md mission-contract structure.
- Do-not-reuse: quantum-circuit simulation core, QASM corpus (303 files), web/WASM studio, research evidence bulk (1290 files) — out of scope for a math research engine and would bloat the repo. Unfinished work signal: many `agent/*`/`release/*` branches and a v4 target in `AGENTS.md` vs. latest `main` merge from a research branch; treat v4 as **unverified/in-progress**, not shipped.

## 4. Deep audit: HCScrypt (closest predecessor, cloned for relevance)

- URL: https://github.com/timfromhcs/HCScrypt — Rust, 0 stars, updated 2026-12-01T12:33:11Z, default branch `main`, only branch `main` (API).
- Shallow clone: `~/workspace/HCSMath/discovery/HCScrypt`, clean.
- Latest commit: `19edc6499ebda30de9981a068dbeb854997a4428`, 2026-12-01T13:30:30+01:00, "feat(ci,release): split CPU/Vulkan EXEs, GitHub best-practices README, and CI/Wheels/Lean workflows".
- File counts: **43 files** — `.toml` 12, `.rs` 9, `.lean` 5, `.md` 3, `.yml` 3, `.json` 3, others 8. Layout: `crates/` 19 (core, factor, cert, store, api, mcp, ui, vulkan, cli), `lean/` 7, `.github/` 3, `bindings/` 2, `challenges/` 2.
- Lean: toolchain `leanprover/lean4:v4.33.1` (`lean/lean-toolchain`), `lean/lakefile.lean`, 3 theorem files (`Arithmetic.lean`, `FactorCert.lean`, `Complexity.lean`) with 5 named theorems (`gcd_divides_both`, `factor_product_eq`, `mod_inv_witness_sound`, `cert_factor_dvd_of_mem`, `scope_implies_nontrivial`), each followed by `#print axioms`; grep found no `sorry` outside comments claiming zero sorry. README claims 0 sorry and standard axioms only — **not independently rebuilt in this audit (unverified by execution)**.
- Agents/docs: `AGENTS.md` (large master spec: truth standard, RSA-factoring scope limits, Lean proof-hygiene gates, self-healing loop), `README.md`, `SECURITY.md`, `LICENSE` (MIT per README badge).
- Reusable: Lean project skeleton + proof-hygiene gates (pinned toolchain, `#print axioms`, no-sorry rule), certificate-verifier pattern (`hcscrypt-cert`: recompute product/primality, ignore JSON booleans), exact-arithmetic Rust core ideas, MCP/API layering, truthfulness/scope language.
- Do-not-reuse: RSA-factoring engine as HCSMath core (different mission; keep as external/adjacent), Vulkan/MoE training bridge, UI. Unfinished: v0.1.0 per README; AGENTS.md V2.0 hard gate (RSA-155) explicitly open — do not inherit that gate.

## 5. Deep audit: HCSUDA (local, inspected read-only)

- URL: https://github.com/timfromhcs/HCSUDA — C++, 1 star, updated 2026-12-10T19:45:30Z, default branch `main`.
- Local checkout: `~/workspace/HCSUDA/repo` (pre-existing; not re-cloned, not modified), clean working tree at audit time.
- Latest local commit: `b64deb0ceb365ec0c4f34d5db2835c39e9875057`, 2026-12-08T09:59:27+01:00, "feat(v21.1g): Q6_K dequant — CPU oracle … registry 35; 278/0". 14 remote branches visible locally (incl. `release/v10.0.0-rc.3`, `release/v10.0.0-rc.4`, several `feat/*`).
- File counts (excluding `.git`/`build` etc.): **563 files** — `.md` 140, `.json` 78, `.py` 71, `.cpp` 63, `.png` 49, `.comp` 35, `.ps1` 31, `.h` 31, `.rs` 14. Top-level: `docs/` 189, `tests/` 112, `src/` 52, `scripts/` 45, `shaders/` 35, `benchmarks/` 31, `tools/` 21, `crates/` 18.
- Agents/docs/tests: `AGENTS.md` (V9 autonomous engineering contract, evidence-before-claims rules), `docs/TEST_MATRIX.md`, extensive `tests/` (C++ unit, Python, PowerShell installer/release).
- Reusable: evidence/test-matrix discipline, CPU-oracle-vs-GPU differential testing pattern (relevant if HCSMath ever uses GPU search: CPU/kernel remains authoritative), release-gate honesty rules.
- Do-not-reuse: Vulkan runtime, shaders, GGUF/inference/training code — no math-proof relevance; do not couple HCSMath builds to HCSUDA. No `HCSMath` mentions found in HCSUDA Markdown (grep, bounded).

## 6. Local workspace check

`find ~/workspace -maxdepth 4 -iname '*hcsmath*' -o -iname '*cq-hecs*' -o -iname '*hcscrypt*'` found only: `~/workspace/HCSMath/` (new mission tree incl. `discovery/` clones from this audit and the `HCSMath-Research-Engine/` scaffold with empty `lean/HCSMath`, `src/hcsmath`, `research`, `publication`, `scripts`, `tests` dirs at audit start), plus `CQ-HECS-V2-ROADMAP.md` inside the fresh CQ-HECS clone. No pre-existing local HCSMath/CQ-HECS/HCScrypt material outside these.

## 7. Reuse / do-not-reuse decisions (summary)

| Source | Reuse (pattern, with attribution) | Do not reuse |
|---|---|---|
| HCScrypt | Lean 4 skeleton + proof-hygiene gates, certificate recompute-verifier, exact arithmetic, truth/scope language | RSA factoring core, Vulkan/MoE bridge, UI, V2 RSA-155 gate |
| CQ-HECS | Fail-closed contracts, evidence ledger/test matrix, SAT + certificate checking as candidate search backend, AGENTS contract structure | Quantum simulation, QASM corpus, web studio, 1290-file research bulk |
| HCSUDA | Evidence discipline, CPU-oracle differential pattern, release honesty | Vulkan/inference/training code; no build coupling |

All reuse is subject to license check per file (HCScrypt README states MIT; CQ-HECS/HCSUDA have `LICENSE` files whose terms were not audited here — **unverified** until read).
