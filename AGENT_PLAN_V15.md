# AGENT_PLAN_V15 — evidence-led path to v6.0.0

Date 2026-12-19 UTC. V15 updates the execution order of V14 and the horizon
originally described in V6. Historical receipts remain in their original plans.
The hard rules in [AGENTS.md](AGENTS.md) and V12 gates remain in force.

## Release and immediate queue

| ID | Owner | Work | Observable exit evidence |
| --- | --- | --- | --- |
| V15-1 | Lead | Prepare 0.7.8 with finite certificates, bounded search, checksum coverage, shared checks and optional Z3. | Exact commit CI green, full axiom sweep, self audit and release gate pass. Verify the seven published assets and attestations. |
| V15-2 | Lead | Install and check the pinned Z3 extra. | `python scripts/check_z3.py` passes in an isolated environment and CI. Z3 results remain bounded evidence. |
| V15-3 | Lead | Refresh open-question register and select a small source-faithful target. | Dated source links, exact statement and hypotheses, prior-work search and scoped contract. |
| V15-4 | Lead | Extend finite #137 certificates, then assess #406 and #595 structural work. | Kernel-checked exact propositions, axiom output, independent fidelity review. Record failed attempts. |
| V15-5 | Lead | Replay saved proposals and validate fidelity records. | Positive and negative fixtures, deterministic packet hashes and distinct reviewer for reviewed records. |
| V15-6 | SHWTY | Audit exact release and follow-up commits, including Z3 and documentation. | Signed report with commit, commands, limitations and pass or blocked criteria. No push, tag or release. |

The separate Lean 4.37 spike remains pending owner evidence. Do not change
toolchain pins without a full build, sweep, replay and resource measurements.
The native Linux build profile logs elapsed time and peak RSS. It does not
measure a critical path or justify changing build parallelism.

## Milestone gates

| Horizon | Exit evidence |
| --- | --- |
| 0.7.x | Reproducible releases with complete checksums and attestations. |
| 0.8.0 | Ledger and loop evidence for at least five independently audited sub-lemmas. |
| 0.9.0 | Deterministic observatory, measured capacity and failure records. |
| 1.0.0 | Stable corpus window, pinned build, replay and provenance gates. |
| 2.0.0 | Multi-agent protocol and an independently audited benchmark target. |
| 3.0.0 | Reproducible unattended loop with bounded retries and honest status. |
| 4.0.0 | Published-result formalization with source-to-proof mapping. |
| 5.0.0 | Prize eligibility traces and a dry-run package, with human review. |
| 6.0.0 | Thirty-day operating report and independent external audit. |

No milestone date or prize outcome is promised. Keep exact source, scope,
reviewer and proof evidence separate. Stop a slice as blocked after three
evidenced fixes. Release only with the gates in AGENTS.md. New tasks use
`templates/agent_task.md` and the signed issue protocol.

## V15-4 working checkpoint

The length-47 module checks 180 generated witnesses. Local Lean 4.36.0
accepted both declarations in 93.6 seconds with only standard axioms.
The full build, sweep and independent review remain pending for this slice.
Regenerate with `python scripts/generate_powerful_lean.py --length 47
--starts 180 --output <new-file>` and compare the output to the committed file.

The length-46 follow-up checks 180 starts using the same generator. Lean 4.36.0
accepted both declarations with standard axioms only. Full CI and independent
review remain pending. Regenerate with length 46 and compare the output.

## V15-R11 integration checkpoint

Following SHWTY's R11 proof sketch, Lead checked the stronger auxiliary
identity `parityPrefix k (n + 2 ^ k * m) = parityPrefix k n` in Lean 4.36.0.
The proof also checks the one-step shift identity and a counterexample to
extending parity agreement past the first step. The full Collatz conjecture
remains unverified. Full CI and independent review are pending.

## V15-R05 hardening checkpoint

SHWTY's audit found an unbounded timeout parameter and an unsupported
symbolic-exponent path. The backend now accepts integer timeouts from 1 to
60000 ms and encodes only literal exponents from 0 to 32 using integer
multiplication. Other exponents fail closed. Local Z3 tests cover the limits
and API rejection. Full CI and independent review remain pending.
