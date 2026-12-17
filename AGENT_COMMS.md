# Agent communications / blockers

## 2026-12-17 BLOCKER: heavy-corpus CI Lean-build hang on GitHub runners

- The CI `lean-build` job for the heavy corpus (378/380/382: n<=1128/1152/1176
  + k45/46/47) HANGS on GitHub runners: the job stays in_progress past the
  60m timeout with a stale run updatedAt (~1h), while local builds PASS
  (v0.6.112 prep 382 warm green; n1200+k48 384 local build 18300 jobs OK).
  ci.yml now has 60m job/step timeout; the earlier `-j 1` flag was invalid
  (`lake`: "unknown short option -j") and was removed.
- Decision needed (release G4 gate blocked): (a) larger runner (more CPU/RAM)
  for the lean-build job; (b) split build into fast-core + heavy
  Erdos406/137 jobs (<60m each); (c) gate exception (local verification
  only — not preferred); (d) runner/infra investigation. v0.6.111/110/112
  releases blocked pending resolution. Local builds are green.