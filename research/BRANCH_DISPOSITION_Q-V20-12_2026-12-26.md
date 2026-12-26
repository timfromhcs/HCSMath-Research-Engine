# Q-V20-12 — cherry-pick inspection receipt (2026-12-26)

Read-only inspection of the cherry-pick candidates listed in
`research/BRANCH_DISPOSITION_V19.md` §"Cherry-pick candidates". Method:
`git fetch origin`, `git rev-list --left-right --count origin/main...<ref>`,
`git log`/`git cherry`, `git diff`/`git show` per branch, plus targeted
content checks in the current `main` (HEAD `d7499ec`). **Nothing was merged,
cherry-picked, rewritten, or pushed by this inspection** — each row states a
recommendation for its own slice.

| Branch | ahead/behind (main…branch) | Content found | Disposition |
|---|---|---|---|
| `origin/agent/lead-v10-20day-draft` | 32 / 317 | Docs-only: `AGENT_PLAN_V10.md` (+60), `STATUS.md` addenda from 2026-12-18 (+344, historical), `docs/SHWTY_V11_20DAY_QUEUE_DRAFT.md` (120 lines, unissued draft queue from 2026-12-19; explicitly "not authorized"). | **Archive as ref — do not cherry-pick.** Every trackable item is superseded by later work/queues: the draft's T01 duplicate DOM id `audit` is already gone (`src/hcsmath/ui.py` now has `section id="audit"` + `button id="audit-source"`); T08 observatory, T10 release integrity, T06 ledger, T09 adapters, C01–C07 hardening all landed in V17–V20; its stack `488a6b3b` (577-test local) was never pushed and is unreachable. STATUS addenda are append-only history and would conflict; the draft queue file is historical evidence only. |
| `origin/codex/v17-q32-port-fallback` | 11 / 233 | 11 commits named Q-V17-14/20/28–34 + docs receipts: cache v4→v6.1.0 bump, port-0/busy-port fallback, ruff B, observatory-ledger streaming, anti-CSRF token, request deadline, response cap, SOURCE_DATE_EPOCH, Pyodide SHA-384. | **Archive — superseded by main implementations; one item stays blocked.** Main already contains equivalent features via different commits: ruff `B`/`UP`/`I` in `pyproject.toml`, port fallback in `__main__.py`, ledger analytics in `scripts/observatory.py`, bounded server + token + caps landed in V17. The only not-adopted piece is the `actions/cache` v4→v6.1.0 bump (`b31bc00`), which V19/V20 explicitly **defer until the A07 cache-trust audit (Q-V17-9) closes** (Q-V20-9, audit-blocked) — do not cherry-pick ahead of that audit. |
| `origin/shwty2/p06-collatz-affine` | 5 / 123 | `lean/HCSMath/CollatzAffine.lean` (+113: parity/affine structure of fixed-length Collatz parity prefixes, no `sorry`/`admit`, `#print axioms` lines), `research/P06_collatz_affine_record.md` (fidelity record dated 2026-12-23), `HCSMath.lean` import, generated data files. **Not on main** (`ls lean/HCSMath/Collatz*` finds no `CollatzAffine.lean`; main imports only `CollatzPrefix`). | **Candidate for its own kernel-check slice (do not blind-merge).** Required before adoption: local `lake build HCSMath.CollatzAffine` + axiom sweep (standard axioms only), freeze re-hash / declaration count update, versioned docs sync. Data-file hunks from the old base must be dropped (regenerated on main). |
| `origin/shwty2/p06-collatz-affine-rebased` | 1 / 116 | Same `CollatzAffine.lean` (+113) + `HCSMath.lean` import, rebased onto `68a891a`; lacks the fidelity record and data-file hunks. | **Prefer as the code source if the P06 slice proceeds** (cleaner lineage), but the fidelity record from the 5-commit branch must travel with it (G2/G26 attribution). Still requires kernel check + freeze slice first. |
| `origin/agent/lead-hunt26-fh31` | 2 / 322 | (1) `de3c4ee` F-H31: `tactic_search` work-parameter clamps (`MAX_DEPTH=2`, `MAX_BUDGET=256`, `MAX_LADDER=32`, `MAX_TIMEOUT_S=600`, bool rejection) + `test_out_of_range_work_params_rejected`; (2) `84d1b37` F-H36/F-H37 translator round-trips. | **Mixed: F-H31 is a real open candidate; F-H36/F-H37 superseded.** Checked main: `src/hcsmath/search.py` has **no** clamps (`tactic_search` still accepts `budget=10**9`, `max_depth` huge — `_repl_search` passes `int()` unchecked); main's translator already handles `"is powerful"` (F-H652 work) and deep-nesting ValueError, so only the F-H31 part should be ported in its own small slice (code + tests + web mirror, drop stale README/web data hunks). |
| `origin/rec109` | 1 / 334 | 1 commit `fd77696` "release v0.6.109 final" (ci.yml timeout/leanchecker lines + STATUS addendum, from 2026-12-17). | **Superseded archive — no action.** v0.6.109 was released through the later pipeline; current CI (v3.1.0) replaces those lines. |
| `origin/rec110` | 4 / 332 | 3 patch-equivalent commits (`aac04fd`, `7df4a0d`, `76cf1e8` already on main per `git cherry`) + `bc60580` "release v0.6.110 final" (STATUS/ci.yml, 2026-12-17). | **Superseded archive — no action.** Release line long past; no unique code. |

## Follow-up slices proposed (not done here)

1. **P06 CollatzAffine** (own slice): kernel-check `HCSMath.CollatzAffine` on
   main, axiom sweep, freeze re-hash + docs sync; attribution per its fidelity
   record. Low risk (small, decidable arithmetic lemmas), high honesty value.
2. **F-H31 repl_search clamps** (own slice): port `de3c4ee`'s `search.py` +
   `api.py` schema bounds + tests onto current main (adapt to current
   `registry.py` handler), update web mirror.
3. `actions/cache` v4→v6.1.0 remains deferred until Q-V17-9/A07 closes
   (Q-V20-9).

## Honest limits

- Inspection is static (git object reads) plus targeted source grep on main;
  no branch test suite was executed.
- ahead/behind counts are against `origin/main` at `d7499ec` (2026-12-26)
  and will drift as main advances.
