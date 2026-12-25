# Tooling expansion inventory (V19 adoption, 2026-12-25)

Checked this session (local files + GitHub API; no secrets read or printed).

## Repo skills (in-repo, versioned)
Present: `hcsmath-auditor`, `hcsmath-counterprover`, `hcsmath-fidelity`,
`hcsmath-literature`, `hcsmath-prover`, `hcsmath-publisher` (6).
Added 2026-12-25: **`skills/hcsmath-endless-v19/SKILL.md`** — the V19
autonomous endless-work protocol (queue selection, single 2-min backup
ping never waited on, four security layers, per-slice loop). This is the
skill-level expansion adopted with V19; environment-provided skills
(~60 in the harness catalog: ast-grep, context7, serena, github, git,
memory, playwright, chrome-devtools, vercel, shadcn, mermaid, etc.) are
used on demand per AGENTS.md "on-demand tooling" and are not vendored here.

## MCP servers (environment catalog, not repo-vendored)
`C:\Users\hcsme\.config\opencode\mcp_catalog.json` lists 31 servers:
`timeout, vercel, blender, qwen-colab, colab-controller, ultra-browser,
github, context7, sequential-thinking, memory, fetch, playwright,
chrome-devtools, local-crawl, knowledge-db, ast-grep, better-design,
localai-gateway, rsi-capture, deepwiki, serena, system-one-jev, shadcn,
mermaid, time, git, godot, gamedev, markitdown, duckdb, filesystem,
verify, sqlite, basic_memory` (31 incl. `verifier`-adjacent entries as
catalogued). Catalog presence ≠ enabled-in-session; this session did not
add or enable new MCP servers, because G18/G30 require pin + trust review
first and the harness already exposes the relevant namespaces
(automation, github, context7, serena, ast-grep, fetch, mermaid, sqlite).
**Expansion rule (secure layers):** any future MCP/skill installation
requires (1) exact version/pin, (2) license + network-egress review,
(3) `self_audit.py` still 0/0 afterwards, (4) record in STATUS. Blind
"install everything" is rejected as a supply-chain risk — recorded here
honestly instead of claimed.

## Automations (2-minute ping consolidation)
Before: 3 active duplicates (`aut_28d46f896001itwPOTbjVJxxsG` 44 runs,
`aut_2934f71260011X0bSocyWYueiv` 339 runs, `aut_2a314694e0017MD18nz1ngAdFe`
14 runs) + 2 finished. After this adoption: exactly **one** active ping,
`HCSMath V19 endless backup ping (2 min, reminder only)`, no expiry
standing order; duplicates paused (kept, resumable, not deleted).
Semantics per TimFromHCS 2026-12-25: backup only — resume next unblocked
Q-V19 item if idle/stuck; never wait for it; work proceeds regardless.

## Repo tooling already in place (no install needed)
- CI/Packaging/Auto-Release/PyPI-OIDC workflows (`.github/workflows/`),
  SHA-pinned actions, SLSA attestations, CycloneDX SBOM.
- `scripts/`: self_audit, release_gate, verify_release, axiom_sweep,
  slice_gate, checksums, make_sbom, freshness/prize-trace/fidelity gates.
- `.venv` Python 3.14.6 + coverage 7.18.0 + ruff 0.16.9 + PyInstaller;
  Lean pinned 4.36.0 (PATH 4.33.1 caveat, G1 labelling applies).

## Explicitly not done (honest list)
- No new external MCP servers installed; no skills downloaded; no
  credentials touched; no PyPI/Vercel/code-signing/prize actions taken.
- Q-V19-5 (land dirty workbench slice) remains the next execution step —
  adoption of the plan does not itself commit the previous session's WIP.
