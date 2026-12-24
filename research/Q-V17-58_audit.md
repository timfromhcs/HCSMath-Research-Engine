# Q-V17-58 — Independent External Audit Report

- **Audit ID:** Q-V17-58
- **Date (UTC):** 2026-12-24
- **Auditor role:** Independent external auditor (this session); independent of the Q-V17-54/55/56 authors; no receipts trusted without reproduction.
- **Base commit (verified):** `756e593db4938c101252827e51f8d1459cdd5e9f` — `git rev-parse HEAD` returned exactly this SHA; working tree clean (`git status --short` empty).
- **Worktree:** `C:/Users/hcsme/.vibe/worktrees/HCSMath-Research-Engine-b896e29f6401/q-v17-58-audit` (branch `vibe/q-v17-58-audit`).
- **Boundaries respected:** no code or generated files edited; no commit/push/tag/release/deploy/prize submission/external publishing; no credentials used (all GitHub/erdosproblems checks via unauthenticated public endpoints); no edits to other repositories; Lean checks ran in WSL Ubuntu with pinned Lean 4.36.0 in a temporary exact-export directory (`/tmp/q-v17-58-audit`); `/home/tim/hcsmath-current` and `E:/HCSMATHNEW/hcsmath-spike437` were not touched; Mathlib was not rebuilt from source.

---

## Verdict

**PASS with minor discrepancies (none blocking).** All audit-scope areas reproduce cleanly at the exact commit. The full Goldbach, twin-prime, and Erdős #406 conjectures remain OPEN and are not overclaimed anywhere checked; finite checks are labelled as finite everywhere found.

---

## 1. Lean project files — PASS

Static scan (repo root, commit 756e593):

```
$ grep -rn --include="*.lean" -E "\bsorry\b|\badmit\b|native_decide" lean/ ; echo "EXIT: $?"
(EXIT: 1 — no matches)
$ grep -rn "sorryAx\|sorry_ax" lean/ ; echo "EXIT: $?"
(EXIT: 1 — no matches)
```
66 `.lean` files under `lean/`; `lean/lean-toolchain` = `leanprover/lean4:v4.36.0`; `lean/lakefile.toml` pins mathlib `rev = "v4.36.0"`; `lean/lake-manifest.json` locks mathlib to commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Independent kernel check (WSL Ubuntu, `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9)` — identical commit hash to the one quoted in `research/Q-V17-55_receipt.md`). The eight Mathlib-free `Erdos406*` modules were exported to a temporary directory and compiled in dependency order with `lean -o`:

```
=== compiling Erdos406D: exit=0   (n = 864..984, 144 `decide` cases)
=== compiling Erdos406E: exit=0   (120 cases)
=== compiling Erdos406F: exit=0   ( 48 cases)
=== compiling Erdos406G: exit=0   ( 48 cases; contains `erdos406_le_1200`)
=== compiling Erdos406General: exit=0
(Erdos406/B/C compiled earlier in the same session: exit=0)
```

Axiom audit (`#print axioms`, run against the freshly built oleans):

```
'HCSMath.erdos406_le_1200' depends on axioms: [propext, Quot.sound]
'HCSMath.erdos406_le_1176' depends on axioms: [propext, Quot.sound]
'HCSMath.Erdos406General.cleanPow2_even'      : [propext, Classical.choice, Quot.sound]
'HCSMath.Erdos406General.cleanPow2_mod6'      : [propext, Classical.choice, Quot.sound]
'HCSMath.Erdos406General.cleanPow2_mod9'      : [propext, Classical.choice, Quot.sound]
'HCSMath.Erdos406General.not_cleanPow2_odd'   : [propext, Classical.choice, Quot.sound]
'HCSMath.Erdos406General.pow2_mod9_of_mod6_eq_four' : [propext, Quot.sound]
'HCSMath.Erdos406General.pow64_mod9'          : [propext, Quot.sound]
'HCSMath.Erdos406General.cleanPow2_zero/two/eight' : does not depend on any axioms
```

All footprints are within the repo allowlist `{propext, Classical.choice, Quot.sound}` (per `scripts/axiom_sweep.py`); **no `sorryAx`**. This independently confirms the `VERIFIED_RESULTS.md` P06 claim (Lean 4.36.0, axioms `[propext, Quot.sound]`) for the headline finite proposition. Proofs use kernel `decide` + `omega` — no `native_decide`.

CI on the exact audited commit (verified via unauthenticated GitHub API, no credentials):

```
$ GET /repos/timfromhcs/HCSMath-Research-Engine/actions/runs/51587289633
run 51587289633, head_sha 756e593db493…, name CI, conclusion success
jobs: Lean core (no Mathlib, fast gate) -> success
      Lean build (pinned toolchain + Mathlib) -> success
      sorry/admit audit -> success
      Lint (ruff, curated rules) -> success
      Python tests (3.12 / 3.14 / Windows) -> success
      WCAG 2.2 AA audit -> success
```

The receipts' cited run 51582591246 on `dc5a773` was also re-verified via API: conclusion `success`, all 8 jobs `success` (matches the receipt verbatim).

**Not reproduced locally (marked unverified, covered by CI):** the full Mathlib-dependent corpus build (GoldbachExtended*, Wave*, etc.) was not rebuilt locally — doing so would require fetching Mathlib prebuilt oleans, and the forbidden paths were off-limits. Coverage instead: CI job "Lean build (pinned toolchain + Mathlib)" = success on the exact commit 756e593 (API-verified), plus independent Python recomputation of the finite mathematical claims (see §6).

## 2. Python tests, Ruff, self_audit — PASS

```
$ PYTHONPATH=src python -m pytest tests/ -q
693 passed, 19 skipped, 169 subtests passed   (exit 0)
$ PYTHONPATH=src python -m unittest discover -s tests     # CI's exact command
Ran 709 tests in 35.186s — OK (skipped=17)                (exit 0)
$ python -m ruff check src tests scripts
All checks passed!                                        (exit 0)
$ python scripts/self_audit.py
"ok": true, "failures": [], counts: {theorems: 523, tests: 712, files_scanned: 605}  (exit 0)
$ python scripts/check_freshness.py ; python scripts/check_freshness.py --strict-rows
freshness: OK / freshness: OK                             (exit 0 / exit 0)
$ python scripts/check_readme_freshness.py
readme-freshness: OK                                      (exit 0)
$ python scripts/prize_trace_gate.py research/prize_trace/erdos-406.md
prize trace: OK                                           (exit 0)
```

`self_audit` reports 11 pre-existing **notes** (write permissions `id-token`/`attestations`/`contents` in `auto-release.yml`/`packaging.yml`); these are disclosed as pre-existing notes, not failures, and are consistent with the standing release authorization in AGENTS.md rule 4. No check was weakened.

## 3. Supply-chain / workflow pins — PASS

- All GitHub Actions usages are full-SHA pinned: `actions/checkout@3d3c42e5…` (v7.0.1), `actions/setup-python@6d4fd22b…` (v7.1.0), `actions/setup-node@8fccf151…` (v7.2.0), `actions/cache@0057852b…` (v4), `actions/upload-artifact@cf430e03…` (v7.0.2), `actions/attest-build-provenance@4d101475…` (v4.2.2) — across `ci.yml`, `auto-release.yml`, `packaging.yml`, `release.yml`.
- `ci.yml` pins the elan installer by SHA-256 (`4e745b03…26727`) and fails closed if the toolchain is missing after retries; it asserts `lean --version` = 4.36.0 and greps the mathlib rev pin from `lake-manifest.json`.
- `persist-credentials: false` on every checkout; top-level `permissions: contents: read` in `ci.yml`.
- Lake dependencies locked by commit rev in `lean/lake-manifest.json`.
- Secrets scan over `*.py/*.yml/*.yaml/*.json/*.toml/*.md`: only hit is `tests/test_agent_transports.py:263 TOKEN = "test-secret-token-abc123"` — an obvious test fixture, not a credential.

## 4. GUI/CLI and browser trust boundaries — PASS

- `web/index.html` (Pyodide demo) states verbatim: "browser demo engine — kein Lean-Kernel … It cannot verify proofs because this page has no Lean kernel. Nothing here may claim *formally_verified*." The missing SRI pin on the jsDelivr Pyodide load is **explicitly disclosed** ("no SRI pin — dynamic import() cannot carry an integrity attribute") with fail-closed behavior.
- `web/readonly_tools.py`: every browser tool carries `formally_verified: False`; kernel/Z3/LLM/MCP tools are explicitly NOT available and unknown names raise (fail closed). Documented superset-match caveat vs local tools is stated.
- `packaging/hcsmath_app.py` (Windows EXE): loopback-only server (`ThreadingHTTPServer`), no external network calls in the launcher path.
- WCAG 2.2 AA audit job exists in CI and passes on the exact commit (API-verified).

## 5. Dry-run packet `publication/dry-run-q-v17-55/` + SHA-256 manifest — PASS (one minor finding)

Independent re-verification of all 19 manifest entries with two tools:

```
$ python (hashlib) over manifest.json files: MATCH 19, MISMATCH 0, MISSING 0
$ python scripts/manifest.py <19 files> vs manifest.json: mismatches NONE (19 vs 19)
```

Packet honesty: `README.md`, `draft-erdos-406-artifact.md`, `legal-attribution-checklist.md` all carry "DRAFT — HUMAN REVIEW REQUIRED — NOT SUBMITTED"; stable ID `unassigned`; scope limited to the finite classification n ≤ 1200 + general necessary conditions; `Erdos406Statement` stated-not-proved; novelty `unverified`; kernel evidence cited from records/CI with the explicit caveat that the packaging slice did not re-run the kernel. `STATUS.md` records Q-V17-55 as "PENDING HUMAN REVIEW".

**Minor findings:**
1. `manifest.json` field `git_commit` = `dc5a77338cc7…` (the parent commit), but the hashed contents correspond to the post-comment-edit state that was committed as `756e593` (I verified: the manifest hashes match the 756e593 tree; at `dc5a773` the two Lean files differ by comment-only edits, so a `git checkout dc5a773` + manifest verification would mismatch on `Erdos406.lean` and `Erdos406General.lean`). The receipt discloses the uncommitted comment edits, but inside the committed packet the `git_commit` field and the note "working tree has uncommitted comment-only edits" are stale relative to the commit that contains the manifest. Hashes themselves verify correctly against 756e593.
2. The manifest hashes are line-ending-sensitive: they match CRLF working-tree files (`core.autocrlf=true`; confirmed `git show 756e593:lean/HCSMath/Erdos406.lean | unix2dos | sha256sum` = manifest value, while the LF blob hash differs). Verification on LF checkouts (e.g. Linux CI) requires normalization. Not disclosed in the packet.
3. Timestamp inconsistency (cosmetic): `Q-V17-55_receipt.md` body says the manifest was regenerated at `2026-12-24T12:24:24Z`; `manifest.json` says `generated_utc: 2026-12-24T12:32:03.853528Z` (the receipt's coordinator note mentions the 12:32 regeneration; the body was not fully updated).

## 6. Q-V17-54/56 prize-trace / G25 labels — PASS (primary sources re-verified live)

Re-fetched primary sources on 2026-12-24 (unauthenticated):

- `https://raw.githubusercontent.com/teorth/erdosproblems/master/data/problems.yaml`:
  `- number: "406"` / `prize: "no"`; `informal_status.state: "open"`; `formal_status.state: "unformalized"`; `status.state: "open"` — directly supports the `ineligible` label and confirms #406 remains OPEN.
- `https://erdosproblems.com/406`: live; contains "Proof claims (0)"; no prize amount displayed.
- `https://erdosproblems.com/prizes`: live; "$0 : 1107 problems"; "The total value of prizes is 59733 dollars" — matches the trace (trace formats them as 1,107 / 59,733).

G25 label consistency: `research/prize_trace/erdos-406.md` (`ineligible`), `PRIZE_TRACKER.md` (G25 section added by Q-V17-56 with the same label + evidence pointer), `CHANGELOG.md` — consistent. No `submitted_pending`/`rejected`/`awarded` label found in use anywhere checked. Q-V17-56 honestly reports the stale checkbox in `research/v1.0.0_gate_checklist.md` (line 36: `[x] G25 … labels reconciled`, contradicted by `research/SHWTY_V1_AUDIT_2026-12-23.md` G25 "Partial") as a **pending human disposition**, not silently fixed.

**Minor finding:** the trace's "Fidelity record" row cites "`research/OPEN_PROBLEMS_DATA.md` (#406 entry)" — that file (53 lines, dated 2026-12-15) contains no #406 entry (only a generic Tier-1 Erdős item). Dangling reference; the actual fidelity records (Lean file headers, `research/P03_erdos406_record.md`) do exist.

## 7. Documentation honesty / no overclaim — PASS

- `OPEN_PROBLEMS.md`, `VERIFIED_RESULTS.md`, `STATUS.md`, `CHANGELOG.md` consistently state: full Goldbach and twin-prime conjectures remain OPEN; Erdős #406 full conjecture OPEN; every finite check is labelled finite with exact ranges; 2026 third-party claims are `claimed / unverified`; Q-V17-53 audit is marked "UNSIGNED DRAFT" with PGP signature pending.
- Independent mathematical recomputation (Python, this session) confirms the finite claims are true as stated:
  - Goldbach spot checks 600–1500 (10 decompositions, e.g. 1500 = 7 + 1493): all OK; all 50 even numbers 1402..1500 verified.
  - Twin primes in 1400..1500: exactly (1427,1429), (1451,1453), (1481,1483), (1487,1489) — matches P25 verbatim.
  - Erdős #406: for all n ≤ 1200, `2^n` has no ternary digit 2 **iff n ∈ {0, 2, 8}** — exactly the claimed classification; the general necessary conditions (even; n % 6 ∈ {0,2}; 2^n % 9 ∈ {1,4}) hold for those n.

---

## Discrepancy summary

| # | Location | Finding | Severity |
|---|---|---|---|
| 1 | `publication/dry-run-q-v17-55/manifest.json` | `git_commit` = `dc5a773` and note about "uncommitted edits" are stale inside commit 756e593; hashes verify against 756e593, not against the stated commit | Minor (disclosed in receipt; hashes correct) |
| 2 | same | SHA-256 manifest is CRLF-sensitive; fails on LF checkouts without normalization; not disclosed | Minor (reproducibility caveat) |
| 3 | `research/prize_trace/erdos-406.md` | "Fidelity record" cites a non-existent #406 entry in `research/OPEN_PROBLEMS_DATA.md` | Minor (dangling reference) |
| 4 | `research/v1.0.0_gate_checklist.md:36` | Checked G25 box contradicts SHWTY audit "Partial" — already disclosed by Q-V17-56 as pending human disposition | Known / disclosed |
| 5 | `research/Q-V17-55_receipt.md` vs `manifest.json` | Regeneration timestamp mismatch (12:24:24Z vs 12:32:03Z) | Cosmetic |

## Unverified items (not guessed)

- Full Mathlib-dependent corpus kernel build was not run locally (forbidden paths untouched; no Mathlib rebuild). Covered by CI run 51587289633 "Lean build (pinned toolchain + Mathlib)" = success on the exact commit 756e593 (API-verified) and by independent Python recomputation of the finite claims.
- GUI/CLI reviewed at the trust-boundary/documentation level plus passing test suite; not line-by-line audited (out of proportion for this slice).

## Reproducibility

All commands above were run in this worktree at commit `756e593db4938c101252827e51f8d1459cdd5e9f` on 2026-12-24 UTC. Lean kernel evidence: WSL Ubuntu, Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), temporary export `/tmp/q-v17-58-audit` (since removed). GitHub/erdosproblems evidence: unauthenticated public endpoints only.
