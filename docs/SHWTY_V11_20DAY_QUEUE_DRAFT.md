# SHWTY V11 20-Tage-Queue — DRAFT (nicht ausgestellt)

**Status:** DRAFT for Lead V11 / TimFromHCS. Not issued, not signed, not authorized.
Every task requires a V11-clearsigned authorization (fingerprint
`E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D`) and, per OQ-13,
TimFromHCS plaintext authorization of the V11 key/queue. Until then the
helper must fail closed and execute nothing. This draft only plans work.

**Ground rules:** static audit/public-source checks by default; no repository
code execution, no pushes/tags/releases, no status upgrades, no novelty/prize
claims; `formally_verified=false` unless a Lean kernel check exists; one claim
at a time; duplicate-claim window; re-read issue #1; audit-only unless the
queue explicitly grants a sandbox/read-only exception (OQ-7).

## A. Web search / research (new problems, papers, claims)

| ID | Scope | Exit criteria | Dependency |
|---|---|---|---|
| W01 | Re-check all Erdős problem pages in `research/OPEN_PROBLEMS_DATA.md` (last-edited dates, status changes) | Dated table; new OPEN/SOLVED rows; no silent upgrades | — |
| W02 | Prize landscape re-check (CMI, AMS, sponsors, 2026 AI claims) | Dated `research/WEB_RECHECK_*`; all claims `claimed / unverified` unless primary source | — |
| W03 | Formal Conjectures / SorryDB / Compfiles stats and new statements | Dated counts; fixtures/provenance; live ingestion only if authorized | — |
| W04 | New preprints/claims touching Beal/RH/NS/Erdős | Source + date + scope; no status change without referee/2y/acceptance | — |
| W05 | Lean 4.37.1 vs 4.36.0 spike on `Erdos406` (time/memory) | Measurement table; toolchain decision (OQ-6) | — |
| W06 | Tooling/MCP routing refresh (skills, servers, trust levels) | Updated `research/TOOLING_ROUTING_*` | — |
| W07 | Hardware/CI capacity re-check (runner sizes, cache limits, disk) | Budget table; G19/G20 evidence | — |
| W08 | Search for new Tier-1 Erdős sub-lemma targets (#367/#595/#1196 etc.) | 5 candidate statements with fidelity/scope notes | W01 |
| W09 | Literature check for V16 A09/A10 fixes and similar UI/benchmark issues | Findings + proposed tests | A09/A10 |
| W10 | 20-day backlog refresh: prioritize 20 high-value, low-risk audit items | Ranked queue with owners/exit criteria | — |

## B. Theorem verification / Lean

| ID | Scope | Exit criteria | Dependency |
|---|---|---|---|
| T01 | V16 A09 fix: duplicate DOM id `audit` in `src/hcsmath/ui.py` (section line 104 vs button line 108; listener line 199 binds the section). Draft recommendation: rename the button id to `audit-btn` and update the listener, add a unique-id regression test (no duplicate ids; button listener targets the button), then UI smoke | Unique IDs; click no longer cross-fires; regression test; UI smoke | A09 report (1211) |
| T02 | V16 A11–A14 rechecks at follow-up SHA | Per-finding disposition; unresolved cases listed | A09/A10 fixes |
| T03 | F-H652–F-H658 implementations (translator round-trip, identifier/domain, LaTeX tokens, counterexample warnings/accounting, Z3 AST) | Existing V11 queue status; tests green | V11 queue |
| T04 | Erdos #406/#137/#373/#1004 Tier-1 sub-lemma sprint (next feasible cases) | Fidelity + scope + kernel + sweep + audit per lemma; no prize upgrade | W08 |
| T05 | Collatz parity prefix shift / Powerful certificates length 46/47 follow-ups | Kernel-checked exact statements; docs sync | V15 results |
| T06 | Attempts-ledger v2 (schema, strict identity, bounds, duplicate keys, streaming limits) | Tests; no status upgrade; analytics measurements | F-H499–F-H501 |
| T07 | Prover/LoopRunner v2 budget against measured hardware | Reproducible report; no training; timeouts | T06, hardware profile |
| T08 | Observatory/status page deterministic render + provenance binding | HTTP 200 local; a11y smoke; no stale counts | T01/T02 |
| T09 | Adapters (formal-conjectures/SorryDB/Compfiles) read-only ingestion | Fixtures + hashes; live run dated or `unverified` | W03 |
| T10 | Release integrity automation (tag==VERSION, strict checksums, SLSA, clean rebuild) | Fail-closed script/tests; receipt | — |

## C. Coding tips / hardening (static, no execution)

| ID | Scope | Exit criteria | Dependency |
|---|---|---|---|
| C01 | HTTP fail-closed: body caps, timeouts/slow-drip, non-dict JSON, bind guard, socket timeouts | Tests for boundaries; no hang/crash; docs | A02 |
| C02 | MCP stdio: handler exception containment/recovery | Fuzz/edge tests; server survives | A03 |
| C03 | Registry schema: seed/text bounds, numeric edge cases, unknown fields | Property tests; schema/handler parity | A04 |
| C04 | CLI/HTTP/MCP error consistency (envelopes, unknown tool, read-only routes) | Contract tests per interface | A05 |
| C05 | SQLite: WAL/busy_timeout/per-file lock or documented single-instance; closed flag | Concurrency tests; no cross-process lock claim without evidence | A06 |
| C06 | CI cache/permissions: exact keys, no prefix restore, PR read-only, save conditions | Audit + CI run; no stale olean | A07 |
| C07 | Release preflight/provenance: exact-SHA, 7-asset assert, attestation scope, clean tree | Negative tests; fail-closed | A08 |
| C08 | Benchmark: cold/warm separation, sample sizes, uncertainty, no unsupported speedup | Methodology + report; docs | A10 |
| C09 | Property/fuzz suite for translator/schema/attempts (round-trips, bounds, duplicate keys) | New tests; CI green | T03/T06 |
| C10 | Packaging: EXE/installer attestation/signing scope, Windows smoke timeouts, artifact identity | Decision (OQ-11) + implementation if approved | — |

## D. Operations / protocol

| ID | Scope | Exit criteria | Dependency |
|---|---|---|---|
| O01 | OQ-13: Tim plaintext authorization for V11 key/queue; then signed Ack + big queue | Signed authorization; helper unblocks | Human |
| O02 | Lease/claim hygiene: expire stale leases, retire V10 key or publish revocation, key table current | No orphaned claims; G21 | Human/O01 |
| O03 | V11 queue/state sync: Q-V11-0..34 + 20-day items; STATUS/web checked dates | No stale rows (G22) | — |
| O04 | Release/tag audit: v0.7.10 assets/attestations, tag==VERSION, any 0.6.110–0.6.118 anomalies | Receipts; no unresolved anomaly without approval | — |
| O05 | 20-day run report: completed/deferred/blocked per item, exact decisions, no fake green | Dated report; ledger; circuit-breaks | — |

**Issuance rule:** only Lead V11 (key `E2D2…358D`) may clearsign a queue/task;
only TimFromHCS may authorize the V11 key/queue (OQ-13). This draft is not
such an authorization. The helper must not start any item until the signed
queue exists.

---

## Draft plans for V11 (not authorized, not applied)

- **T02 — A11–A14 rechecks:** require the follow-up SHA for each accepted
  fix; re-audit only that SHA; return per-finding PASS / PASS WITH NOTES /
  BLOCKED with unresolved cases and scope. Do not treat unfixed items as
  fixed. A11–A14 stay pending until the relevant fixes exist.
- **T03 — F-H493–F-H495 merge/CI:** stack `488a6b3b` is local-only
  (577 tests OK, skipped=7, 208.3s; self_audit 380/577/330). Merge plan:
  rebase/merge onto the V11 mainline, re-apply the current CI split if the
  stack carries the old pre-split `ci.yml`, run the non-Lean gate and
  Lean/CI on the exact commit, then push/release only under the V11
  standing line/G13. This session does not push or apply it.
- **T01 — A09:** recommendation in the row above (rename button id to
  `audit-btn`, update listener, unique-id regression test, UI smoke).

---

## Ready-to-issue order after OQ-13 (draft, not authorized)

1. Lead V11 clearsigned Ack + this queue (key `E2D2…358D`) after Tim's
   plaintext authorization; the helper may then claim items one at a time.
2. T01 (A09 duplicate-id fix; small, high value), T03 (merge/CI plan for
   stack `488a6b3b`), T02 (A11–A14 rechecks at follow-up SHAs).
3. W01/W02 dated web/prize re-checks; T04 Tier-1 sub-lemma sprint;
   T06 attempts-ledger v2; T07 prover budget; T08/T09/T10 and C01–C10
   as dependencies allow.
4. O01–O05 protocol/lease/key hygiene and the 20-day run report.

No item starts before the signed queue exists; this section is a draft
ordering, not an authorization.

---

## Status notes 2026-12-19 (V10 handoff, non-authorizing)

- F-H493–F-H495 implemented locally on stack `488a6b3b` (not pushed):
  input caps, reserved/AST validation, NL round-trips, 15 new tests,
  suite 577 OK (7 skipped, 208.3s), `self_audit` 380/577/330. T03 status:
  implemented locally; merge/CI pending with V11.
- V16 A09 remains BLOCKED (duplicate DOM id `audit`); T01 open;
  A11–A14 pending follow-up fixes.
- OQ-13 open: V11 key not on this machine; this V10 session cannot sign
  or execute V11 tasks. This draft remains NOT issued; no main push,
  tag, release or V11 execution by this session.
