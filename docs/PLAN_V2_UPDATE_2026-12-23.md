# PLAN V2 UPDATE — Packaging, Web, Distribution (2026-12-23)

- Date: 2026-12-23 · Author: Lead V17 · Supersedes status sections of
  `PLAN_V2_PACKAGING_WEB_2026-12-15.md` (original plan structure unchanged)
- Sources checked 2026-12-23.

## 0. Current baseline (verified 2026-12-23)

- **Corpus:** 446 Lean declarations (freeze v12), 636 Python tests,
  514 files scanned. self_audit 0/0, ruff clean.
- **Released:** v1.0.0 on `1e6ecda` (2026-12-23), 8 assets
  (wheel, sdist, 2× SBOM, HCSMath.exe, HCSMath-Setup.exe, 2× SHA256SUMS).
  `verify_release.py v1.0.0`: failures: [].
- **Solved problems:** 3 (AM-GM, Category C refutation, Erdős-Szekeres).
  Soft-gate registry: `research/SOLVED_PROBLEMS.md`.
- **CI:** All fast gates green. Lean build + axiom sweep green after
  private-theorem exclusion fix (commit e47de06).

## 1. Tracks — Status Update

### A. Windows GUI + installer — RELEASED ✅
- v1.0.0 includes HCSMath.exe + HCSMath-Setup.exe (8 assets total).
- Port fallback added (Q-V17-32): `_start()` catches OSError, falls back
  to port 0, reports actual port on stderr.
- Unsigned (honest label). SmartScreen/SAC known limitation documented.

### B. Web demo (Pyodide/WASM) — SHIPPED ✅
- `web/index.html` with pinned Pyodide v314.0.8 via jsDelivr CDN.
- Trust boundary documented (no SRI possible on dynamic import).
- WCAG 2.2 AA CI audit job active (`wcag-audit`).
- Cockpit UI (`ui.py`) 100% offline, WCAG 2.2 AA compliant.

### C. Wheels / sdist / SBOM — RELEASED ✅
- `SOURCE_DATE_EPOCH` deterministic builds (Q-V17-28).
- CycloneDX SBOM for wheel + EXE bundle (Q-V17-38).
- GitHub attestations enabled.

### D. MCP protocol — SHIPPED ✅
- Dual protocol support (2025-11-25 + 2026-07-28 stateless `_meta`).
- Tool annotations, schema bounds, error_code enum across transports.

## 2. Next Distribution Steps

| Track | Status | Next Step |
|---|---|---|
| PyPI | NOT authorized (rule 4) | Dry-run `twine check` only; human approval required |
| Vercel | Deferred | Re-evaluate if remote mode needed (v2.0+) |
| Rust port | Not planned | stdlib-only Python is sufficient for v1.0.0 |
| Vulkan/CUDA | Not planned | No GPU backend; CPU-only is honest scope |
| Code signing | Human-gated (cost) | Label unsigned; document attestation workflow |

## 3. Soft Gate: Solved Problems

New mechanism (2026-12-23): `research/SOLVED_PROBLEMS.md` registry +
`scripts/solved_problems_report.py` CI report. Informational, non-blocking.
Tracks which mathematical problems have kernel-checked Lean proofs.

## 4. Honest Scope Notes

- No PyPI release (not authorized under AGENTS.md rule 4).
- No prize submissions (human-gated).
- Binaries unsigned (no paid certs).
- Web demo uses CDN Pyodide (trust boundary documented).
- Finite checks ≠ full conjecture (e.g., Erdős #406 up to n=1152 only).
