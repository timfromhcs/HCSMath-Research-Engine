# ADR-001 — One tool registry; real MCP stdio; no-oracle evidence tools

- Status: accepted (Lead, 2026-12-15)
- Context: `api.py` was an honestly-labelled stub with MCP-*style*
  dispatch and four tools; sibling repos (HCSInfer ADR-007,
  HCScrypt crates) run one control plane behind HTTP API + MCP.
  Plan: `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md` §4–6.

## Decision

1. **Single registry.** `TOOL_REGISTRY` in `src/hcsmath/api.py` is the
   only tool implementation. HTTP JSON-RPC, CLI and MCP all dispatch
   through `call_tool(name, params, db)`.
2. **Real MCP, pinned spec.** `src/hcsmath/mcp_server.py` implements
   MCP **2025-11-25** over stdio (newline JSON-RPC, `initialize`,
   `tools/list`, `tools/call`, notifications unanswered). Tool
   definitions carry `inputSchema` + annotations (`readOnlyHint`).
   Results return both text content and `structuredContent`.
   Newer spec revisions (2026 RCs) are re-checked before adoption,
   never chased in the corpus path.
3. **No oracle.** No tool returns a model verdict.
   `kernel_check`/`axiom_audit` (`src/hcsmath/kernel.py`) report kernel
   exit codes, output tails and parsed `#print axioms` only, and
   always return `formally_verified: false`. Recording that status
   remains gated by `TheoremDB`'s proposition-hash guard after review.
4. **Stdlib core stays.** No runtime dependencies were added;
   Hypothesis is dev/test-only (`requirements-dev.txt`, CI installs it).
   GUI phase 1 is one self-contained HTML file served by the API
   process (`src/hcsmath/ui.py`), matching HCScrypt/HCSInfer patterns.

## Consequences

- Adding a tool = one registry entry + contract tests; MCP/HTTP/CLI
  inherit it automatically.
- `kernel_check` spawns subprocesses: loopback-only server, argv-form
  commands, timeouts capped in `kernel.py` (`MAX_TIMEOUT_S`), temp dirs.
- Local machines without Lean get fail-closed `pending_verification`
  evidence; the real kernel path is exercised in CI.
- Rejected alternatives: external paid prover/oracle APIs (violates
  no-oracle rule), LLM-as-judge verification (unreliable), separate
  MCP-only implementations (drift risk), React GUI now (build step
  unjustified until phase-1 usage proves it).
