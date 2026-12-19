# AGENT_PLAN_V13 — Delta to V12: autonomous releases with EXE, evidence-first ops

**Date:** 2026-12-19 (UTC) · **Status:** Active masterplan. Supersedes the
execution order of `AGENT_PLAN_V4.md` … `AGENT_PLAN_V12.md`. V12 gates
(G1–G30), problem strategy, capacity model and queue stay in force where
this delta plan does not restate them. `AGENTS.md` hard rules override
both plans.

## 0. Baseline (verified 2026-12-19)

| Item | Value |
|---|---|
| `main` | `fae718e` == `origin/main`, v0.7.1; CI + Packaging + Auto Release green |
| Corpus / tests | 382 Lean declarations / 474 Python tests (with the sprint WIP, `self_audit` 0/0) |
| Releases | v0.7.0, v0.7.1 published — assets wheel/sdist/`SHA256SUMS.txt` only; **no EXE/installer attached** (packaging built them as workflow artifacts only) |
| Helper SHWTY | Audit-only; last reports: v0.7.0/v0.7.1 diff/release audits (issue #1, encrypted); T8 notes closed pre-v0.7.0 |
| Toolchain | Lean/Mathlib **v4.36.0** pinned; **v4.37.1 / Mathlib v4.37.0 published 2026-12-17/15** (spike queued, §3) |

## 1. Standing release authorization (AGENTS.md rule 4, 2026-12-19)

TimFromHCS granted the Lead standing authority to push/tag/publish GitHub
releases — including building and attaching the Windows EXE + Inno
installer — and to fix anything in this repo that blocks that path
(≤3 evidenced attempts per slice, then `blocked`). Mandatory conditions
never overridden: green CI on the exact commit, `release_gate.py` 0,
`self_audit` 0/0, slice contract. Not authorized: prize submissions,
PyPI/Vercel/arXiv/Zenodo, other repos, costs/credentials. SHWTY stays
audit-only (no pushes/tags/releases).

## 2. Release engineering 2026 (what changes and why)

Sources checked 2026-12-19: GitHub Docs *Artifact attestations*;
GitHub Changelog 2025-10-28 (Immutable Releases GA); Lean/Mathlib
v4.37.x release pages (see §6).

1. **EXE/installer are first-class release assets** (this slice):
   `auto-release.yml` gains a `windows-assets` job (pinned to the CI-validated
   SHA) that builds, smoke-tests, attests and uploads `HCSMath.exe`,
   `HCSMath-Setup.exe`, `SHA256SUMS-windows.txt` to the release. A red
   windows job fails the workflow loudly — never a silent partial release.
2. **Draft-then-publish** (direction, Q-V13-3): create the release as a
   draft, attach *all* assets (wheel/sdist/EXE/installer/checksums),
   verify the asset set, then publish. Target state with **Immutable
   Releases** enabled (repo setting; human toggle if it needs admin):
   assets/tags unmodifiable after publish, verifiable via
   `gh release verify <tag>` / `gh release verify-asset`.
3. **Attestation upgrade queued** (Q-V13-2): current pin is
   `actions/attest-build-provenance` v2 (`e8998f9…`); GitHub's current
   guidance is `actions/attest` v4 / wrapper v4.2.x, verified downstream with
   `gh attestation verify <file> -R timfromhcs/HCSMath-Research-Engine`.
   Upgrade = its own slice with a full release rehearsal (v0.7.3+).
4. **Installer version from `VERSION`** (this slice): `packaging/hcsmath.iss`
   took `/DMyAppVersion` (default fallback kept); `build_packaging.ps1` and
   both workflows pass the `VERSION` value. (Was hardcoded `0.2.0`.)
5. **SBOM** (queued, Q-V13-4): generate an SPDX/CycloneDX inventory for the
   wheel+EXE and attach it; README/releasenotes name it. Not gating until
   the generator is pinned and rehearsed.

## 3. Toolchain watch

- Lean **4.37.1** (2026-12-17; 4.37.0: ~24 % faster Mathlib build, cheaper
  kernel checks) and Mathlib **v4.37.0** (2026-12-15) exist; 4.38.0-rc2 is a
  prerelease (2026-12-19) — **do not adopt RCs**.
- Q-V13-5: spike on a branch — bump `lean-toolchain` + Mathlib rev together,
  full build + axiom sweep + leanchecker replay, capacity re-measure
  (Erdős #406 chain), freeze re-hash decision. Only then a normal slice.

## 4. Agents: Lead + SHWTY, endless work, 2-minute ping as backup only

- **Lead (this engine):** endless loop — select slice → contract → RED test
  → implement → gates → commit → push → CI → release (rule 4) → receipt.
  Works **without waiting** for any ping.
- **2-minute ping:** reminder-only automation (backup watchdog). It exists
  so a stalled/crashed session gets a nudge; it is never a gate, never a
  wait-state, and a ping that finds work already done changes nothing.
- **SHWTY (Helper):** independent static audits, web re-checks, hunts;
  encrypted reports in issue #1; dispositions by the Lead. No releases.
- Lease/handoff rules from V11/V12 unchanged (`AGENT_COMMS.md`, issue #1).

## 5. Queue Q-V13

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V13-0 | Lead | v0.7.2: rule-4 authorization, EXE release assets, installer version, README rewrite, sprint module, this plan | Green CI exact commit; `v0.7.2` release carries EXE+installer+windows sums; receipt | **done** (`20e07d6`, CI `50461830463`, Auto Release `50462884754`) |
| Q-V13-1 | Lead | Post-release asset audit of v0.7.2 (names, digests, attestation verify) | `gh attestation verify` + `checksums --verify` all pass; receipt in `research/` | **done** — found F-H222/F-H223, fixed in v0.7.3 (`08bb5ae`); `verify_release.py v0.7.3` exit 0 |
| Q-V13-2 | Lead | Attestation action v2 → v4 upgrade (SHA-pinned, from GitHub Docs) + rehearsal release | Attestations verify on the rehearsal release; pin recorded | **done** (v0.7.4 `62c4bdf`, pin `4d101475…` v4.2.2; `verify_release.py v0.7.4` exit 0) |
| Q-V13-3 | Lead | Draft-then-publish release flow + immutable-release check (`gh release verify`) | Release published only with complete asset set; fail-closed asset assertion | **done** (v0.7.5 `d8d87eb` rehearsal: publish job failed on missing GH_REPO, draft stayed private — fail-closed proven; fix + full rehearsal in v0.7.6. Immutable Releases toggle remains a human decision — would block in-place asset corrections) |
| Q-V13-4 | Lead | SBOM (SPDX/CycloneDX) for wheel+EXE as release asset | SBOM attached + named in notes; generator pinned | **done** (v0.7.7 `1bf407e`: stdlib CycloneDX wheel SBOM, attested + publish-asserted, `verify_release.py` exit 0; EXE-bundle inventory explicitly out of scope) |
| Q-V13-5 | Lead | Lean 4.37.1/Mathlib v4.37.0 spike branch (build, sweep, leanchecker, capacity) | Evidence report; adopt/reject decision recorded | open |
| Q-V13-6 | Lead | Continue V12 queue (Q-V12-13…35, 49–53) in order; category-B target choice (OQ-14/15) | Per-slice exits as in V12 §14/§19 | open |
| Q-V13-7 | SHWTY | Independent audit of v0.7.2 diff + windows-assets job | Signed report in issue #1; dispositions recorded | open |

## 6. Sources (checked 2026-12-19)

- GitHub Docs, *Artifact attestations* — `gh attestation verify <artifact> -R <owner>/<repo>`; SLSA Build L2 via attestations.
- GitHub Changelog 2025-10-28: Immutable Releases generally available (draft → attach → publish; `gh release verify`).
- Lean 4.37.0 release notes (2026-12-14), Lean 4.37.1 (2026-12-17), Mathlib v4.37.0 (2026-12-15), Lean 4.38.0-rc2 prerelease (2026-12-19).
- Repo-internal: `AGENTS.md` rule 4 (2026-12-19 authorization), `STATUS.md` tail, `AGENT_PLAN_V12.md`, issue #1 (SHWTY).

Made with love by HCSMEDIA and TimFromHCS.
