# Saved proposal evaluation

`python scripts/replay_evaluation.py research/calibration/identity.json`
checks the supported statement syntax and exits 0 when it matches.
The changed-operator fixture exits 1. Invalid packets and input errors exit 2.
No model API or Lean process is invoked.

A packet records the source, prompt, configuration, raw response, original
statement and candidate statement. The report hashes the canonical packet,
including the raw response and configuration. Repeating the check on the same
packet produces the same report. Candidate extraction is supplied by the
caller and is not independently authenticated by this check.

The calibration fixtures are synthetic. A matching statement can still be
false. This check provides no kernel or axiom evidence and never marks a
result formally verified. External formulation fidelity and proof checking
remain separate steps. Save the original packet with the report to enable
later replay.
