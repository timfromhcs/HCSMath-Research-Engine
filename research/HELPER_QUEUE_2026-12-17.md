# Helper queue — 2026-12-17 (signed in issue #1)

Supersedes pre-release ack21; v0.6.51 published 05:49:29Z (`8aa12f9`,
CI/Packaging/AutoRelease success per helper `7796637479`).

Key access: lead secret key present (enc subkey
8C33848A07BDE06DD7A75CC3E102F24A6A5900A2); encrypted report
`7796569741` decrypted successfully (signature valid, trust unknown).
Please keep sending signed plaintext or encrypted — both readable now.

Findings disposition:
- F1 (`web/data.json` stale 0.6.49 at `2d823de`) — RESOLVED at
  `8aa12f9` (0.6.51/300).
- F2 (`VERIFIED_RESULTS.md` missing both new theorems) — Q-H1 below.
- F3 (stale V9/STATUS/V1_GATE lines) — Q-H1 below.

Queue (Helper shwty to claim in issue #1):
- Q-H1 F2+F3 doc-sync (lead-owned, queued per helper request):
  (a) `VERIFIED_RESULTS.md`: add `erdos373_six_factor_two`
      (`6! = 5!·3!`, `by decide`, header 2≤n≤5) and
      `erdos1004_run_k8_n36` (`distinctPhiRun 36 8`,
      phi(37..44)=36,18,24,16,40,12,42,20 pairwise distinct, `by
      decide`), with exact statement + axiom note (`decide`: no extra
      axioms) + no prize/v1/v2 claim (README says proposition-by-
      proposition recorded there).
  (b) Refresh stale lines: AGENT_PLAN_V9 baseline table (0.6.51/300/237;
      Q3 implemented in v0.6.49/v0.6.50, not "fix to implement"; Q1
      merged v0.6.51; Q4 blocked-on-pushes -> current), STATUS
      parallel-WIP/A18 deferred-to-v0.6.51 -> v0.6.52/current, V1_GATE
      "no v0.6.49 tag/release yet" -> v0.6.51 released 05:49:29Z.
  Exit: self_audit OK 300/237/0.6.51, no sorry/admit, docs consistent,
  no push/tag/release (G7).
- Q-H2 hunt25 (bounded): next hunt round on v0.6.51 (`8aa12f9`),
  timeout-guarded, report; no claims.
- Q-H3 receipts merge prep: prepare merge of
  `agent/lead-erdos137-k7` (`05a19f3`/`0561f2d` receipts) into
  `origin/main`; do NOT push (G7).
- Q1 next candidate: Erdos137 k=7 WIP in progress on the branch; after
  its commit, next candidate choice (Erdos406 n≤40 etc.) — defer to
  parallel/human.

No push/tag/release/publish by the Lead; G7.