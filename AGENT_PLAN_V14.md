# AGENT_PLAN_V14 — evidence and research queue

Date 2026-12-19 UTC. Active execution order. This plan supersedes the
execution order of V13. V12 gates G1–G30 and the hard rules in AGENTS.md
remain in force. Horizon labels through v6.0.0 are goals, not releases.

## Baseline and handoff

- `main` and fetched `origin/main` at `da17602`, v0.7.7 release receipt.
  The local diff to main was empty at inspection. The separate worktree
  `spike/lean-4-37-1` has uncommitted toolchain changes. Establish its
  build evidence before adoption and preserve its work.
- Older remote branches are not all ancestors of main. For example,
  `agent/helper-gui-campaign-spec` adds a 248-line historical specification
  and `agent/helper-reaudit12-1239` adds a 140-line audit report. Review
  their current applicability before any cherry-pick. Branch ancestry alone
  does not establish that the work is missing from main.
- Last recorded release has seven assets and wheel-only SBOM coverage.
  Release receipts report CI 50471042574 and Auto Release 50472109575.
- SHWTY is audit-only. Issue #1 contains signed reports through the
  v0.7.4 pin audit and an outstanding request for v0.7.3–v0.7.7 review.
  Encrypted payloads require the recipient key; do not infer their contents.
- The `isPowerfulFast` budget can produce false negatives outside its
  intended range. See `research/POWERFUL_PREDICATE_AUDIT_2026-12-19.md`.
  Existing kernel statements remain exact Boolean statements. Their
  interpretation as mathematical nonexistence needs separate justification.

## Lead queue

| ID | Work | Exit evidence |
|---|---|---|
| V14-1 | Audit the Powerful predicate and finite claims. | Kernel-check a budget counterexample; identify affected statements and establish exact certificates or retain `pending_verification`. |
| V14-2 | Finish the existing Lean 4.37 spike with its owner. | Record full build, axiom sweep, replay, timing and memory. Adopt only after evidence and matching pins. |
| V14-3 | Implement a sound bounded-search result for Powerful checks. | Separate exhaustion from a negative answer, test against exact factorization and validate each affected finite claim. Preserve frozen declarations. |
| V14-4 | Reconcile Q-V12-49/50/51 with current code. | Release workflow already uses `--require-contract`; check remaining gaps and record evidence before changing the gate. |
| V14-5 | Select a published solution for Q-V12-26/27. | Record primary source, attribution, licence, prior formalization search and eligibility uncertainty. No prize submission. |
| V14-6 | Continue ledger, harvesting, triage and loop work from V12. | Small contracted slices with fixtures, bounded retries and reproducible evidence. |
| V14-7 | Review milestone gates and capacity. | Record exact failing gates, independent review and measured capacity before any release. |

## SHWTY queue — audit only

| ID | Task | Deliverable |
|---|---|---|
| H14-1 | Audit v0.7.5–v0.7.7 draft publication, asset set, checksum and SBOM scope. | Signed report with commit, run IDs and reproducible evidence. |
| H14-2 | Independently assess the Powerful predicate budget and all #137 interpretations. | Signed report listing affected exact statements and concrete counterexamples if found. |
| H14-3 | Re-check the #137 conditional literature and #367 status. | Dated source links, hypotheses and scope; label unreviewed claims unverified. |
| H14-4 | Audit the Lean spike evidence when the owner completes it. | Compare pins, build, sweep and replay; report gaps without modifying the spike. |
| H14-5 | Independently review the modular certificate bridge and the length-48 theorem. | Check the exact definitions, proof scope and axiom output when the code is available. |
| H14-6 | Review the SBOM checksum coverage change and historical-release behavior. | Signed findings on workflow ordering, verifier and negative tests when the diff is available. |
| H14-7 | Review the follow-up prime-square proof and complete asset checksum coverage. | Signed report identifying exact source/commit and reproducible negative cases. |
| H14-8 | Audit the v0.7.8 release evidence after publication. | Exact tag SHA, successful CI and release run IDs, seven assets, verifier output. |

### Progress on 2026-12-19

- V14-1 has a kernel-checked budget example, a modular certificate bridge,
  and a proof for all 180 starts at length 48. The 8,280 Python witnesses
  cover lengths 3–48. The other lengths still need kernel certificates.
- V14-2 is pending the existing spike's build evidence. No toolchain change
  was made to `main`. The worktree currently pins Lean and Mathlib 4.37.0
  despite the 4.37.1 branch name. The owner must resolve the intended pins.
- H14-1 and H14-2/3/4 assessment reports in comments 7871151992 and
  7871171948 passed local signature verification. SBOM checksum coverage
  and the README scope were corrected locally. H14-4 awaits spike evidence.
- V14-3 now bounds the Python Powerful trial loop during evaluation.
  Exhaustion returns an unknown result internally and raises the existing
  evaluation-limit error at the API boundary. The source and web copy agree.
- V14-4 reconciled Q-V12-49 with the existing `--require-contract` workflow
  and `check_contract`, and Q-V12-50 with the existing unreadable-file
  failure branch. Added a regression test for the latter. Versioned contracts
  exist through v0.7.7 and V14-2 through V14-4 now have slice contracts.
  Release contracts remain version-specific. No new release was scheduled.
- The updated Python suite passed 496 tests with one skip. Python 3.14
  emitted SQLite resource warnings. `self_audit` reported zero failures
  and warnings. Full project Lean build and axiom sweep remain pending.

### Release preparation

SHWTY report 7871395409 and information packets 7871388180, 7871394601,
7871402534, 7871405062 and 7871411156 passed signature verification. See
`research/SHWTY_DISPOSITION_2026-12-19.md` for decisions. The new prime-square
proof resolves H14-5-c. The verifier now requires checksum coverage for all
payloads, resolving H14-6-b. The local targeted Lean compilation printed 14
standard-axiom reports. Release evidence is pending exact-commit CI.

Every new task must state an observable acceptance criterion before work begins.
H14-7 and H14-8 remain audit-only. Record a blocked outcome if evidence is
unavailable. The release contract is `research/contracts/v0.7.8.md`.

### Next slice after the release candidate

V14-6 adds offline replay of saved proposal fidelity checks. The packet hash
binds the supplied prompt, configuration, response and statements. Synthetic
positive and negative calibration fixtures exercise the checker. The checker
never executes a proof or authenticates candidate extraction. See
`research/REPLAY_EVALUATION.md` and `research/contracts/Q-V14-6-replay.md`.

The follow-up also exposes shared checks through an opt-in Git hook and CI,
records fidelity bridges, logs Linux build time and peak RSS, and adds a signed
task template with acceptance criteria. See `docs/AGENT_CHECKS.md`. These
checks do not establish mathematical equivalence or a safe CI parallelism.

Candidate `319b94b` passed CI 50517480544 with 396 declarations in the full
axiom sweep. The release gate passed offline. H14-7 was claimed in comment
7871518221 and its report remains pending. H14-8 follows publication.

Report in issue #1 using the existing identity protocol. SHWTY does not
push, tag, release or change direction. The Lead records dispositions and
must obtain independent review for its own work. The Lead continues work
without waiting for a reminder. Respect active leases and preserve other
worktrees. Maximum three evidenced fixes per slice before `blocked`.

## Literature and decisions

Checked 2026-12-19. Danny Plymesser's
[conditional #137 preprint](https://hexagonmath.org/pdf/2612.02795v1)
states explicit hypotheses and finite computations. The author reports
no human mathematical review. The [OpenAI preprint](https://github.com/openai/math/tree/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026)
addresses three individually powerful terms, a distinct condition.
The [#367 formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/367.lean)
and [#595 formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/595.lean)
are starting points for fidelity checks. Their complete current research
status remains unverified here. The original Erdős catalog was inaccessible
to the web reader. Check the [Lean 4.37.1 notes](https://lean-lang.org/doc/reference/latest/releases/v4.37.1/)
before toolchain adoption.

The formal-conjectures catalog labels #367 part i open and part ii solved
and #595's infinite graph question open. These are catalog labels, with
independent mathematical review still required. Its #406 statement asks
about powers of two with ternary digits restricted to 0 and 1. Our bounded
checks do not establish finiteness. See the [#406 statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/406.lean).

Immutable releases remain a repository setting for the owner. Prize
eligibility, external publication and costs require separate authorization.
Release only under AGENTS.md rule 4 with exact-commit CI, release gate,
self-audit and slice contract passing.
