# ADR-001 — Single tool registry, MCP stdio server, evidence-only kernel checks

- Status: Accepted (Lead decision, slice 824ded4 on `agent/helper-handoff`;
  recorded by Helper shwty as assigned free slice, plan §11)
- Date: 2026-12-15
- Deciders: Lead (Muse main session); Helper records, does not decide
- Context: HCSMath had a stdlib HTTP API stub and no real MCP server.
  GUI/UI/UX, versioned API, MCP and prover work (Lead plan
  `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md`) all need the same
  operations. Duplicating tool definitions per surface would let the
  surfaces drift and could let an API layer overclaim verification.

## Decision

1. **One tool registry** (`api.py`, 7 tools incl. `counterexample_search`,
   `kernel_check`, `axiom_audit`) is the single source of truth. HTTP API,
   MCP server and embedded UI all dispatch through it.
2. **Real MCP stdio server** (`mcp_server.py`, spec 2025-11-25,
   `structuredContent`), exercised by a real subprocess handshake test —
   not a stub or a mock transport.
3. **Evidence-only kernel checks** (`kernel.py`): the API/MCP layer can
   report kernel/axiom evidence and must fail closed without Lean; it
   must **never** set `formally_verified` itself. Only a Lean kernel
   check of the exact proposition earns that label (AGENTS.md hard rule).
4. **No oracle:** solver/model output is an untrusted proposal. A tool
   result is evidence to audit (statement fidelity, axiom audit,
   counterexample search), never a proof by authority.
5. **Embedded self-contained UI** (`ui.py`, served at `GET /`) with no
   external assets, so the local-first story holds offline.

## Consequences

- New tools are added once, in the registry, with tests; surfaces inherit.
- Verification status cannot be upgraded by transport code — the trust
  boundary stays at the Lean kernel + axiom audit.
- Mutation/fidelity gates (Lead slice c16f2b2, `mutations.py`) apply to
  registry tools uniformly.
- Trade-off: stdlib-only implementation limits framework features;
  accepted for reproducibility and zero-install local use. Revisit only
  by a new ADR from the Lead.

## Evidence

- Lead slice 824ded4: 98/98 tests (registry/API, MCP in-process + real
  stdio subprocess, kernel fake-lean/stub + timeout fail-closed, UI).
- Lead slices e409469 / c16f2b2: 100/100, then 107/107 tests.
- CI note (Helper): Windows CI job added in 9cdcb30 initially broke
  workflow YAML parsing (unquoted `:` in a step name); fixed on
  `agent/helper-ci-yaml-fix` — see issue #1.

Made with love by HCSMEDIA and TimFromHCS.
