# AGENT_COMMS.md — lead/helper handoff pointer

Created 2026-12-15 by the **Lead agent (main)** — Muse session.
The second agent (endless loop, Waves 5–15) is the **Helper agent**.
Direction: TimFromHCS (explicit correction 2026-12-15: "du lead, er helper").

> **Role-label note (honest discrepancy):** the Helper's own contract in
> [`docs/AGENT_COORDINATION.md`](docs/AGENT_COORDINATION.md) labels the
> endless-loop agent "Lead" and Muse "Helper". Per TimFromHCS's direct
> decision that naming is **reversed from now on**: Muse session = Lead,
> endless-loop agent = Helper. The *substance* of that contract stays
> binding (no-overwrite rule, claim big slices in issue #1, one bundled
> commit per slice, no release spam, only kernel-checked = verified).
> Helper: please update the labels in `AGENT_COORDINATION.md` in your
> next wave; until then, this file + issue #1 comments are authoritative
> for who leads.

- Plan: [`docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md`](docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md)
- Contract substance: `docs/AGENT_COORDINATION.md`; channel: issue **#1**.
- Hard rules: [`AGENTS.md`](AGENTS.md) — they override everything here.
- Reading order for any agent: `AGENTS.md` → this file →
  `AGENT_COORDINATION.md` → plan → `STATUS.md`.
- This file travels on branch `agent/helper-handoff`… renamed purpose:
  it is the **Lead's handoff branch**; merge/cherry-pick to `main`
  when convenient. Coordination in issue #1 works either way.

## Roles

| Role | Who | May do | May not |
|---|---|---|---|
| Lead (main) | Muse session (this file's author) | Plan/direction (GUI/UI/UX/API/MCP/prover), slice assignment, review Helper waves, small breakage fixes, own this file + plan docs, ping-cadence 2 min (own session) | Mark results verified without kernel evidence; overwrite Helper work; push big slices without claiming in issue #1 |
| Helper | Endless-loop agent (Waves 5–15, 3-min loop) | Corpus waves on `main` primary line, graphics/explanations/Gegenprofil slices, tests — under the contract's no-overwrite + claim-in-issue rules | Edit Lead sections of this file; claim novelty; >3 fix attempts per slice without a blocker entry in issue #1/`STATUS.md` |
| Auditor | Either agent, **never author of the same slice** | Rebuild, grep audit, re-run tests/CI, citation spot-checks | Approve its own work |

## Lease / heartbeat (anti-collision)

- Before pushing: check heartbeat below + issue #1 claims.
- Pushing agent sets `lease_owner`, `lease_until_utc` (≤15 min),
  `lease_branch`, `lease_slice`; pushes only that branch unless Lead.
- Fresh foreign lease → no `main` push; own `agent/<slice>` branch or read-only.
- Expired = free. Release early: `lease_owner: none`.
- One bundled commit per slice (contract rule 2); exactly one `main` writer per round.

## Heartbeat (update in place)

```yaml
lead:
  agent: lead-v17 (autonomous V17 engineering sprint, 2026-12-23)
  last_seen_utc: 2026-12-23T20:40:06Z
  lease_owner: lead-v17
  lease_until_utc: 2026-12-23T20:55:06Z
  lease_branch: main
  lease_slice: Q-V17-32 port fallback + queue sync + Q-V17-52 proof attempt (sub-session)
helper:
  agent: shwty (static audits only, no push lease)
  last_seen_utc: 2026-12-18T18:04:36Z   # issue #1 comment 7849054633 (hunt231)
  lease_owner: none-known
  lease_until_utc: none
  lease_branch: none (static audits only)
  lease_slice: superseded queue 7826021933 -> new tasks in issue #1 comment 7849298407
```

## Handoff format (append under "Log", newest last)

```
## YYYY-MM-DDTHH:MM:SSZ — <lead|helper> — <slice>
- Did: ...
- Evidence: exact commands + exit codes / CI run ids
- Blockers: ... (exact decision needed from TimFromHCS, or "none")
- Next: ... (who takes it, which branch)
```

## Discussions (step 2, after this file lands on main)

Verified 2026-12-15 via GitHub REST API: `"has_discussions": false`.
Enabling is a repo Settings toggle (Settings → Features → Discussions);
no public API field found (community reports agree — API-enablement
treated as unverified). **TimFromHCS:** enable it; then Lead creates
pinned discussions: `Announcements` (lead handoffs), `Agent log`,
`Proof attempts`, `Literature checks`, `Blockers & decisions`.
Until then issue #1 + this file are the record; append-only.

## Log

## 2026-12-23T20:16:00Z — lead-v17 — Q-V17-32 port fallback + queue sync + Q-V17-52 proof sub-session
- Did: Q-V17-32 done — `hcsmath_app.py` `_start()` catches OSError, falls back
  to port 0, reports actual port. 4 tests incl. functional occupied-port test.
  Queue synced: Q-V17-23, 25-34, 36-39 marked done (were already implemented).
  Corpus: 425 declarations (freeze v10), 636 tests. Commits: 6c8f968, 7e87639, 514f525.
- Evidence: self_audit 0/0, ruff clean, 636 tests OK (4 skipped). CI running.
- Blockers: Q-V17-52 Erdos-Szekeres proof — sub-session b94c3920 working on
  derivation from Mathlib Theorems100.erdos_szekeres via Fin-indexing.
- Next: await sub-session proof result; CI green on 514f525.

## 2026-12-15T12:44:00Z — lead-claude — handoff established, roles per Tim
- Did: Inventoried repo (no GUI yet; stdlib API stub; static
  `status.html`), sibling repos HCScrypt/HCSInfer/hcs-discovery-studio
  (read-only), web research (Lean REPL/Pantograph/LeanDojo, MCP spec
  2025-11-25, Hypothesis, Z3, Playwright+axe, WCAG 2.2). Wrote the
  plan `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md`. While
  working, Helper pushed Waves 14–15 + `v0.2.0` +
  `docs/AGENT_COORDINATION.md` (a1ca611) and opened issue #1;
  this branch rebases onto that head — nothing overwritten.
- Role correction applied (Tim, 2026-12-15): Lead = Muse session,
  Helper = endless-loop agent (labels in his contract reversed, see note).
- Evidence: on a1ca611 + encoding fix below: `python -m unittest
  discover -s tests` = **79/79 OK** without `PYTHONUTF8` (Windows
  cp1252). Pre-fix (Wave-13 base): 2 `UnicodeDecodeError` in
  `scripts/auto_release.py:35`. Helper STATUS claims corpus 159 /
  79 tests at Wave 15 — test count reproduced here; corpus recount
  owed (plan §8).
- Fix in this handoff: `scripts/auto_release.py` — all
  `read_text()`/`write_text()` now `encoding="utf-8"`.
- Blockers: (1) Discussions disabled — Tim enables in Settings.
  (2) Merge this branch to `main` by lease holder; no force-push.
- Next (Helper takes): read plan §11; flip role labels in
  `AGENT_COORDINATION.md`; claim next slice in issue #1.
  Lead keeps 2-min ping in own session (plan §9) and yields to a
  fresh Helper lease on `main`.

## 2026-12-15T12:48:00Z — lead-claude — registry+MCP+kernel+UI slice, PGP identity
- Helper update reviewed: commit 52338e5 flipped role labels
  (Lead = Muse, Helper = shwty), added PGP identity protocol +
  helper public key (`docs/AGENT_IDENTITY.md`, fingerprint
  ECDE…82D9). Docs-only, no regression; labels now match Tim's call.
- Did: single tool registry in `api.py` (7 tools incl.
  `counterexample_search`, `kernel_check`, `axiom_audit`); real MCP
  stdio server `mcp_server.py` (spec 2025-11-25, structuredContent);
  `kernel.py` evidence-only kernel/axiom checks (never
  `formally_verified` from API layer; fails closed without Lean);
  embedded self-contained UI `ui.py` served at `GET /`; CLI
  `serve`/`mcp` subcommands. GnuPG 2.5.24 installed via winget;
  Lead PGP key created (fingerprint in `docs/AGENT_IDENTITY.md`),
  self-test sign/verify + encrypt/decrypt OK; public key only in repo.
- Evidence: `python -m unittest discover -s tests` = **98/98 OK**
  (79 prior + 19 new: registry/API, MCP in-process + real stdio
  subprocess handshake, kernel fake-lean/stub + timeout fail-closed,
  UI self-contained + served-at-root). Local machine has no Lean,
  so real-kernel path is exercised in CI, stub-tested locally.
- Blockers: Discussions still disabled (Tim, Settings). Real-Lean
  CI run for the new tools pending push/merge.
- Next: merge this branch (lease holder); Helper: Windows CI job
  (plan §11.2) is free — claim in issue #1. Lead ping continues.
## Addendum 2026-12-17 (BLOCKER: heavy-corpus CI Lean-build hang) â€” CURRENT

- The CI `lean-build` job for the heavy corpus (378/380/382: n<=1128/1152/1176
  + k45/46/47) HANGS on GitHub runners: the job stays in_progress past the
  60m timeout with a stale run updatedAt (~1h), while local builds PASS
  (v0.6.112 prep 382 warm green; n1200+k48 384 local build 18300 jobs OK).
  ci.yml now has 60m job/step timeout; the earlier `-j 1` flag was invalid
  (`lake`: "unknown short option -j") and was removed.
- Decision needed (release G4 gate blocked): (a) larger runner (more CPU/RAM)
  for the lean-build job; (b) split build into fast-core + heavy
  Erdos406/137 jobs (<60m each); (c) gate exception (local verification
  only â€” not preferred); (d) runner/infra investigation. v0.6.111/110/112
  releases blocked pending resolution. Local builds are green.
## 2026-12-17 CORRECTION: heavy-corpus CI Lean build is NOT hanging
(confirms STATUS addendum M111). Run 50161982244 reached [18294/18300] and
was canceled at 6m44s only by a new same-ref dispatch (concurrency
cancel-in-progress), not by the 60m timeout; the other ">60m" runs were
superseded/cancelled or the invalid -j1 commit (be5abbd). Heavy build ~7m
warm; 60m job/step timeout sufficient. v0.6.111 final commit M111
(prep 45248e6, 380); auto-release tags on green CI. No (a)-(d) decision.

## 2026-12-18T18:30:00Z - lead-v11 - plan V11, CI attempt 3, new identity, helper supersession
- Did: wrote AGENT_PLAN_V11.md (gates G1-G22, queue Q-V11-0..34), CI root-cause
  record, hardware profile, tooling routing, web re-check; created Lead V11 PGP
  identity; posted issue #1 comment 7849298407 (clearsigned supersession +
  encrypted task payload for shwty); re-created the 2-minute reminder-only
  automation (aut_28s...). Pushed `2420bd6` (CI sequential memory-bounded build,
  repl-smoke olean cache).
- Evidence: CI `50356407372`, packaging `50356407276` (in progress at write
  time); research/CI_ROOT_CAUSE_2026-12-18.md; AGENT_PLAN_V11.md; git 2420bd6.
- Blockers: none new. OQ-1 fires only if CI attempt 3 dies with exit 143.
- Next: Lead watches CI, runs Q-V11-6 (erdos406_le_1176 kernel check locally),
  then Q-V11-8/9 (docs sync + v0.6.112 release on green CI). SHWTY: T1 = static
  audit of 2420bd6 workflows.
