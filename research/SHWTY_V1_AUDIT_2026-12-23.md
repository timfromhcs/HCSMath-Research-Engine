# SHWTY independent audit — v1.0.0 release gate (Q-V17-40)

**Audit timestamp (UTC):** 2026-12-23T17:24:07Z  
**Verdict:** **BLOCKED — this is not a v1.0.0 release approval.**  
**PGP signature:** **not created; G3 remains open.**

## 1. Scope and commit identity

The requested checkout was `E:\HCSMATHNEW\HCSMath-Research-Engine`, initially on
`main` at `f56b10a385b3426ce990ba6b3ab57311c6f2b14d`. During the audit, that
checkout moved externally to `6479dc7a9509743e59e160c1a8c4fb26b8427ed2`.
The diff from `f56b10a` to `6479dc7` contains only `.github/workflows/ci.yml`
and `AGENT_PLAN_V17.md`; it contains no Lean-source change.

To avoid auditing a moving target, the authoritative checks below were run in
the clean, immutable audit worktree:

`C:\Users\hcsme\.vibe\worktrees\HCSMath-Research-Engine-b896e29f6401\v100-release-gate-audit`

that worktree was on `vibe/v100-release-gate-audit` at exactly
`f56b10a385b3426ce990ba6b3ab57311c6f2b14d` before this report was written.
No push, tag, release, issue comment, or other external publication was performed.
The report is an untracked audit artifact in both the requested `E:` checkout and
the exact audit worktree.

Current project version is **0.7.15**. Neither local nor remote `v1.0.0` tag was
present at audit time. The gate checklist itself was not edited; its checkboxes
were open when the audit started.

## 2. Command evidence

| Check | Observed result | Exit / interpretation |
|---|---|---|
| `python scripts/freeze_inventory.py --check research/CORPUS_FREEZE_v8_2026-12-23.txt` | `OK (412 declarations)` | **0; local green.** The normalized Git-blob SHA256 is `c1654512b30884a4e9a7c422ba60e088f3f69508bb1b71c9701c17ef0522d332`, matching the pin in `self_audit.py`. |
| `python scripts/self_audit.py` (project Python 3.14.6) | `ok: true`, `failures: []`, `warnings: []`; counts: 412 theorems, 591 tests, version 0.7.15 | **0; local green.** Notes list write permissions `contents`, `id-token`, and `attestations` in release workflows; these are supply-chain review items, not silently ignored failures. |
| `python -m pytest tests/ -q` with the global Python | Collection failed with `ModuleNotFoundError: No module named 'hcsmath'` | **2; environment invocation is not a valid green result.** The CI-compatible invocation needs `PYTHONPATH=src`. |
| `PYTHONPATH=src <project-venv-python> -m pytest tests/ -q -rs` in the exact worktree | **590 passed, 1 skipped, 160 subtests passed** when the already installed `axe-core` was supplied; without it: **587 passed, 4 skipped**. All 591 tests were collected. | **No test failures.** The remaining skip is the intentional missing-Z3 test (`TestZ3Missing`) while Z3 is installed. The three other skips in a clean worktree are missing `axe-core`, not passing WCAG evidence. The temporary dependency link was removed afterward. |
| `python -m ruff check src scripts tests web/py` with global Python | `No module named ruff` | **1; global environment lacks the tool.** |
| `<project-venv-python> -m ruff check src scripts tests web/py` (ruff 0.16.9) | `All checks passed!` | **0; local green.** |
| `lake build` in `lean/` | Lean toolchain identity verified as **4.36.0** via `lake env lean --version`. A clean build was attempted, but was stopped before completion; an earlier build attempt timed out after 300 seconds and a WSL attempt stalled after its network fallback. | **No exit 0; G1 is not verified.** This is an incomplete build, not a claimed Lean proof failure. |
| `python scripts/axiom_sweep.py` | `FAILED (412 declarations)`; Lean could not find `lean/.lake/build/lib/lean/HCSMath.olean` | **1; no `sorryAx`-free sweep result.** The missing Olean is a consequence of the incomplete build. |
| `grep -rnwE 'sorry|admit' lean/ --include='*.lean'` | 528 matches, all under `.lake` dependencies; project-only scan with `--exclude-dir=.lake` has **0 matches** | The unfiltered command is not a valid project-source audit. Project-only grep exit 1 means no matches. A separate textual `sorryAx` scan of project Lean sources also found no matches, but this does not replace `#print axioms`. |
| `python scripts/slice_gate.py research/contracts/v1.0.0.md` | `slice contract: OK` | **0; structural validation only.** The contract still has unchecked evidence boxes and `Commit: TBD`. |
| `python scripts/release_gate.py --root . --offline --require-contract` | `release gate: BLOCKED`; `tag v0.7.15 already exists (forward release expected)` | **1.** This command currently evaluates the 0.7.15 version, not a completed 1.0.0 release. CI, remote-tag, and asset checks were skipped by `--offline`. |
| Read-only remote CI query for exact `f56b10a` | CI run **51390722780: cancelled**; packaging-only run **51390722929: success**; Auto Release run **51390741900: skipped** | **G4 is red.** Packaging jobs succeeding do not substitute for green CI on the exact release commit. |
| Read-only remote tag query | `v0.7.15` exists; `v1.0.0` does not | **G13 is not satisfied.** |

## 3. Gate matrix (G1–G34)

“Green local” means only the stated local evidence; it does not override a red
release gate or the requirement for green CI on the exact release SHA.

| Gate | Status | Evidence / required follow-up |
|---|---|---|
| G1 Kernel-exact | **Open / blocked** | Clean `lake build` did not finish; axiom sweep failed for missing `HCSMath.olean`. Complete the pinned 4.36.0 build and obtain a 412-declaration sweep with exit 0. |
| G2 Statement fidelity | **Unverified / partial** | `check_fidelity_bridges.py` reports 5 records and 0 structural failures, but all five are `pending_verification`; the script explicitly cannot establish semantic equivalence. A complete corpus fidelity review is not evidenced. |
| G3 Independent audit | **Blocked** | This report is unsigned because no SHWTY private key is available in the authorized local keyring. Author/auditor separation alone does not satisfy the signed-report requirement. |
| G4 CI green exact SHA | **Red** | Exact-SHA CI run 51390722780 is cancelled. Obtain a successful CI run and per-job conclusions for the actual release SHA. |
| G5 Self-audit | **Green local** | `ok: true`, zero failures and zero warnings; counts match 412/591/0.7.15. Review the listed workflow write permissions separately under G18. |
| G6 No fake green | **Red / needs correction** | `README.md` and the `STATUS.md` header contain stale counts/version information, and `FAILED_APPROACHES.md` says “None yet” despite an error record in `attempts.jsonl`. Reconcile the records before claiming this gate. |
| G7 Authorization boundary | **Blocked for release** | Rule 4 is documented, but it is Lead-only and conditional on green gates. Those gates are not green; the auditor performed no release action. |
| G8 Taxonomy | **Unverified** | A complete reconciliation of status vocabulary across all documents was not established by this audit. |
| G9 Corpus stability | **Green local** | Freeze check passes with 412 declarations and the normalized pinned hash matches. The Windows CRLF file has a different raw byte hash; `self_audit.py` explicitly normalizes line endings. |
| G10 Artifacts | **Missing** | No v1.0.0 wheel, sdist, EXE/installer, strict SHA256SUMS, SBOM set, or SLSA attestation set was present to verify. |
| G11 Second kernel | **Missing** | No leanchecker replay receipt for exact `f56b10a` was produced; the exact-SHA CI run is cancelled. |
| G12 Docs sync | **Red** | `README.md` says version 0.7.13, 407 declarations, and 552 Python methods, while its badges say 591/412 and `VERSION`, `pyproject.toml`, and `web/data.json` say 0.7.15. `STATUS.md` also says 585 local tests, not the observed 591 collected. |
| G13 Release integrity | **Missing** | `VERSION` is 0.7.15 and `v1.0.0` is absent. Do not delete or reuse the existing v0.7.15 tag; prepare the intended version bump and release contract first. |
| G14 Prize-proof scope | **Partial / unverified globally** | The concrete `erdos-406` trace contains explicit non-claims and an `ineligible` label. A complete scope review of all prize-adjacent work was not performed. |
| G15 Self-healing ledger | **Red / needs correction** | `attempts.jsonl` has 6 unique rows; all 6 have empty `source_snapshot_hash`, one has negative duration, and five rows say `closed` while their detail says final file verification is still required. Reclassify or reopen them with evidence. |
| G16 Prover honesty | **Red / unverified** | The same “closed but final verification still required” records prevent an honest prover-honesty sign-off. Only kernel-checked exact propositions may be labelled verified. |
| G17 Reproducibility | **Open** | The exact worktree was initially clean, but there is no completed clean rebuild, deterministic artifact set, or `SOURCE_DATE_EPOCH` evidence. |
| G18 Supply-chain hygiene | **Open / attention required** | Actions are SHA-pinned in the inspected workflows, but `self_audit.py` notes write grants for `contents`, `id-token`, and `attestations` in release workflows. Least privilege must be reviewed, not assumed. |
| G19 Observability | **Unverified** | This audit has timestamped local output, but no complete timestamped red-gate log set for the exact release commit was produced. |
| G20 Capacity honesty | **Unverified** | Benchmark documents exist, but this audit did not independently rerun the required cold/warm and resource-budget evidence. |
| G21 Agent continuity | **OK at check time; recheck required** | `check_lease_collision.py` reported no overlapping leases at 17:24 UTC. The recorded Lead lease was until 17:25 UTC and `main` moved during the audit; recheck heartbeat and leases immediately before any release action. |
| G22 Claim freshness | **Red in strict mode** | Default `check_freshness.py` exits 0 but emits 70 undated-row warnings. `--strict-rows` exits 1 for those rows in `research/CI_TIMING_LEDGER.md`. |
| G23 Prize-trace | **Green local for the concrete trace** | `python scripts/prize_trace_gate.py research/prize_trace/erdos-406.md` exits 0. The no-argument template check is incomplete and is not the concrete release evidence. |
| G24 Formalization fidelity | **Partial / unverified** | Five bridge records pass structural validation, but all remain `pending_verification`; semantic proof-step mapping and equivalence review are not established. |
| G25 Eligibility honesty | **Partial** | The concrete Erdos-406 trace uses the valid `ineligible` label. Full tracker/release-note reconciliation was not independently completed. |
| G26 Attribution | **Unverified** | Attribution across all derived statements and release artifacts was not fully checked; release artifacts are absent. |
| G27 Slice contract | **Green structurally; evidence open** | `slice_gate.py` exits 0. This does not check off the contract's required evidence; its evidence boxes and commit field remain open. |
| G28 Ruff | **Green local** | Ruff 0.16.9 reports `All checks passed!` with the curated rule set. |
| G29 Test-oracle discipline | **Unverified** | Passing tests do not prove that every test names its requirement or that no assertion was weakened; a complete oracle review is still required. |
| G30 Dependency verification | **Partial** | Runtime metadata has no mandatory dependencies and Z3 is optional/pinned, but `requirements-dev.txt` still has lower-bound entries for Hypothesis and PyYAML and no complete license-check evidence was supplied. |
| G31 Transport parity | **Local tests green; CI open** | Transport tests are included in the passing local suite. Exact-SHA CI is cancelled, so the release gate remains open. |
| G32 Installer / packaging | **Missing for release** | Packaging tests can pass locally, but no v1.0.0 wheel/EXE/installer metadata, SBOM coverage, or attested assets exist; version is still 0.7.15. |
| G33 WCAG 2.2 AA | **Open** | WCAG tests pass only when `axe-core` is supplied; a clean worktree skips three of them. Exact-SHA CI is not green, and the complete static-web audit was not established here. |
| G34 Spike preservation | **Unverified / partial** | The spike branch and dirty spike worktree exist and were not modified by this auditor. The complete remote-branch classification was not revalidated. |

Post-release checks (`verify_release.py v1.0.0`, downloading all eight assets,
checksum verification, and SLSA verification) are **not performed and not green**,
because no v1.0.0 tag or release exists.

## 4. Exact blockers and remediation

1. **Fix the release target first.** Decide whether the release is `f56b10a` or the
   newer `6479dc7` commit. If `f56b10a` is intended, use the immutable audit
   worktree; if `main` has moved, repeat the audit on the new exact SHA. Do not
   tag a moving checkout.
2. **Complete G1/G11.** Run a resource-bounded clean `lake build` with Lean
   4.36.0, then `python scripts/axiom_sweep.py` and the core `leanchecker` replay.
   Record exit codes, declarations, axioms, and receipts. The current missing
   Olean is not a pass.
3. **Restore G4.** Obtain green CI on the exact release commit and record the run
   ID and per-job conclusions. The cancelled run 51390722780 cannot be cited as
   green CI.
4. **Synchronize version and documentation.** Reconcile README, STATUS, VERSION,
   pyproject, CHANGELOG, web/data, and counts. Prepare the intended v1.0.0 version
   bump rather than deleting the existing v0.7.15 tag. Then validate the v1.0.0
   contract and run the non-offline release gate when authorized.
5. **Correct honesty/freshness records.** Fill source snapshot hashes and valid
   durations in `attempts.jsonl`; reopen or reclassify the five premature `closed`
   rows; update `FAILED_APPROACHES.md`; add ISO dates to the 70 strict-freshness
   rows.
6. **Produce release evidence.** Build all eight expected assets, strict checksum
   manifests, SBOMs, and SLSA attestations. Only the authorized Lead may tag or
   publish after every gate is green; this auditor did not do so.
7. **Complete the remaining review items.** Recheck leases/heartbeats, workflow
   least privilege, WCAG with `axe-core`, dependency/license pins, attribution,
   and the branch/spike inventory.
8. **Sign G3 properly.** Make the existing authorized SHWTY private key available
   through the secure local GnuPG keyring (never paste private key material into
   the repository or chat), clear-sign the final report, and verify the signature.
   Until then this Markdown report is explicitly **unsigned** and G3 stays open.

## 5. Signature status

The repository contains `docs/identity/shwty-helper-pgp.asc`, but it is a
**public** key block. `gpg --list-secret-keys` in the available keyring returned
no secret keys. No signature was fabricated and no new identity/key was generated.
Therefore this report does **not** satisfy the signed-independent-audit gate G3.
