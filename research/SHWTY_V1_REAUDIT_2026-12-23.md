# SHWTY v1.0.0 Re-Audit — 2026-12-23

## Scope und Verdict

- **Auditor:** SHWTY, unabhängige Session (Author ≠ Auditor).
- **Audit-Ziel:** `93f8a6017f43b3898f5475de266e3bcf94c98111` (fester
  Audit-Commit). `main` ist während des Audits auf `49f5fbb` mit nicht zum
  Audit gehörenden OQ-11-Tests weitergerückt; dieser Report auditiert nicht
  `49f5fbb`.
- **Verdict:** **BLOCKED** für das v1.0.0-Release-Gate.
- Die zuvor gemeldeten CI-/REPL-Blocker sind auf diesem Commit behoben. Der
  WSL-Build und der Axiom-Sweep sind ebenfalls erfolgreich.
- Es bleiben jedoch release-relevante Dokumentations-/Scope-Punkte offen,
  insbesondere G12 (Docs sync) und die Windows-RAM-Cap von Q-V17-43.
- Dieser Report ist entsprechend der G3-Entscheidung von TimFromHCS
  (2026-12-23) **nicht PGP-signiert**. Der Lead muss den Report
  git-committed machen. Kein Push, Tag, Release oder VERSION-Bump
  durch diesen Auditor.

## Verifizierte Evidenz auf `93f8a60`

| Prüfung | Ergebnis |
|---|---|
| `freeze_inventory.py --check research/CORPUS_FREEZE_v8_2026-12-23.txt` | `OK (412 declarations)`, Exit 0 |
| `self_audit.py` | `ok: true`, 0 failures, 0 warnings; 412 Theorems, 606 Tests, Version 0.7.15, 495 files |
| `ruff check src scripts tests web/py` | `All checks passed!` |
| `pytest tests/ -q` | 599 passed, 7 skipped, 160 Subtests; 606 Tests gesammelt |
| `unittest discover -s tests -p 'test_subprocess_sandbox.py' -v` | 12 Tests, 9 ok, 3 POSIX-skipped auf Windows |
| Vollständiges `unittest discover -s tests -q` lokal | 603 Tests, `OK (skipped=5)`; WCAG-Klassen-Skip wegen fehlendem axe-core |
| `check_freshness.py --strict-rows` | `freshness: OK`, Exit 0 |
| `prize_trace_gate.py research/prize_trace/erdos-406.md` | `prize trace: OK` |
| `slice_gate.py research/contracts/v1.0.0.md` | strukturell `OK` |
| Project-Lean-Scan `sorry|admit` (ohne `.lake`) | keine Treffer |
| `attempts.jsonl` | 6 unique rows, keine leeren `source_snapshot_hash`, keine negativen Dauern; 5 closed rows verweisen auf `Q-V17-24_wsl_receipt.md` |

### Lean- und CI-Nachweis

- Auf dem fixed Worktree `c72341b` wurde der WSL-Befehl erfolgreich beendet:
  `lake build` mit `Build completed successfully (18328 jobs)` und anschließend
  `axiom sweep: OK (412 declarations)`, Exit 0.
- Der Lean-Baum zwischen `c72341b` und `93f8a60` ist identisch
  (`git diff --quiet ... -- lean/` Exit 0; Tree-Hash
  `a38b6efd344f1f1af4e6518407ceff25f072ca8a` auf beiden Commits).
- CI auf dem exakten Ziel `93f8a60` ist grün:
  - Run **51404627185**: alle Jobs `success`, einschließlich
    `Lean build (pinned toolchain + Mathlib)`,
    `Full axiom sweep (all declarations, no sorryAx)` mit
    `axiom sweep: OK (412 declarations)` und
    `Replay core oleans through leanchecker (toolchain kernel replay)`.
  - Packaging-Run **51404627222**: alle Jobs `success`, einschließlich
    `Build pinned Lean REPL and smoke probe` mit `REPL smoke: OK`.
- Die CI-Testjobs verwenden `unittest discover` und sind auf `93f8a60`
  erfolgreich. Die drei WCAG-Tests werden in einem separaten Playwright/axe-
  Job ausgeführt; die Unit-Jobs melden wegen des klassenweiten WCAG-Skips
  `Ran 603 tests` statt 606.

## Behobene Blocker

1. **pytest → unittest:** `tests/test_subprocess_sandbox.py` importiert kein
   `pytest` mehr und verwendet `unittest.TestCase` sowie
   `unittest.skipIf`/`skipTest`. Der targeted CI-kompatible Lauf ist grün
   (12 Tests, 9 ok, 3 POSIX-skipped auf Windows).
2. **REPL Memory-Cap:** `src/hcsmath/repl_adapter.py` und
   `web/py/hcsmath/repl_adapter.py` sind identisch und verwenden
   `sanitized_env()` ohne `RLIMIT_AS` für `LeanReplSession`.
   `src/hcsmath/kernel.py` behält den 4-GiB-Cap für den Short-lived
   Single-File-Check. Der CI-REPL-Smoke-Probe ist erfolgreich; der frühere
   `ReplError: REPL stdout closed` tritt in Run 51404627222 nicht auf.
3. **Frühere Ledger-/Freshness-Punkte:** Die mechanischen Prüfungen von
   `attempts.jsonl` und `check_freshness.py --strict-rows` sind grün.

## Verbleibende Blocker und offene Nachweise

### B1 — G12 Docs sync ist weiterhin nicht erfüllt (release-blocking)

- `STATUS.md` enthält im aktuellen Kopf noch die Aussagen, dass
  `kernel.py` **und `repl_adapter.py`** einen 4-GiB-RAM-Cap verwenden. Das ist
  nach `93f8a60` für `repl_adapter.py` falsch.
- `STATUS.md` enthält außerdem veraltete Zählungen:
  - Kopf: `603 tests` bzw. `599 passed + 4 skipped = 603 tests`;
  - alter v0.7.15-Abschnitt: `585 tests (584 passed + 1 skipped)` und
    `412 theorems, 490 files`.
  Aktueller `self_audit.py`-Stand auf `93f8a60`: 606 Tests und 495 files.
- `research/contracts/v1.0.0.md` und
  `research/v1.0.0_gate_checklist.md` behaupten mit G12 `[x]`, dass
  STATUS/README/VERSION/pyproject/CHANGELOG/data.json auf
  `0.7.15 / 412 / 606` übereinstimmen. Das ist wegen `STATUS.md` nicht wahr.
- Der Contract-Eintrag `606 tests green (601 passed + 4 skipped + 1 fixed)`
  ist kein direkt reproduzierbares Testergebnis: lokal meldet pytest
  `599 passed, 7 skipped`; die Unit-CI meldet `Ran 603 tests` mit Skips, und
  die WCAG-Tests laufen separat. Die Dokumentation muss die Runner- und
  Skip-Semantik korrekt angeben.
- Das README-Badge `Tests-606 passing` ist mit den vorhandenen Skips nicht
  wörtlich belegt. `606 test methods` wäre korrekt; alternativ sind die
  tatsächlichen Passed/Skipped-Zahlen pro Runner anzugeben.
- Der Contract enthält noch den veralteten Punkt `SHWTY signed audit report
  in issue #1 — ... PGP key unavailable`, obwohl G3 zwischenzeitlich ohne
  PGP-Signatur entschieden wurde.

**Erforderliche Korrektur:** STATUS auf den tatsächlichen Stand
`93f8a60` bringen oder alte Abschnitte ausdrücklich als historisch
kennzeichnen; G12 in Contract/Checklist erst nach echter Synchronisation als
erfüllt markieren; Testzählungen und README-Badge an die gemessenen
Runner-Ergebnisse anpassen; den G3-Report-Eintrag auf „git-committed Report,
kein PGP erforderlich“ korrigieren.

### B2 — Q-V17-43 Windows-RAM-Cap ist nicht implementiert

- `src/hcsmath/subprocess_utils.py::make_resource_limits()` gibt auf
  `win32` `None` zurück. Die im Modul-Docstring erwähnte Funktion
  `_windows_job_limits` existiert nicht.
- Die POSIX-RAM/CPU-Tests sind unter WSL erfolgreich; die Windows-Tests
  erwarten ausdrücklich `None` bzw. skipped die POSIX-Fälle. Damit ist keine
  plattformübergreifende RAM-Isolation belegt.
- Nach dem REPL-Fix hat `LeanReplSession` auf allen Plattformen keinen
  RAM-Cap; `kernel.py` behält den Cap nur dort, wo `spawn_kwargs` ihn
  tatsächlich erzeugt (POSIX).

**Erforderliche Korrektur:** entweder Windows-Job-Object-RAM-Caps
implementieren und testen oder Q-V17-43 sowie alle Docs ausdrücklich auf
POSIX/WSL scoped und plattformübergreifende RAM-Cap-Claims entfernen.
Keine Tests abschwächen.

### B3 — G18 least-privilege ist nicht allein durch self_audit belegt

`self_audit.py` meldet weiterhin Write-Permissions `contents`, `id-token`
und `attestations` in den Release-Workflows. Der Checklist-Eintrag
`G18 ... least-privilege` ist daher nicht allein durch den grünen
Self-Audit als vollständig verifiziert zu werten. Die job-spezifischen
Permissions sind unabhängig zu prüfen oder die Claim-Formulierung
anzupassen.

### B4 — Zeitgebundene und release-spezifische Bedingungen

- Zum Audit-Zeitpunkt `2026-12-23T18:23:38Z` war der Lead-Lease bis
  `2026-12-23T18:26:15Z` gesetzt; `check_lease_collision.py` meldete
  `OK (no overlapping leases)`. Der Lease ist zeitgebunden und vor einem
  Release erneut zu prüfen/zu erneuern.
- G3 ist inhaltlich durch die Entscheidung ohne PGP-Signatur gelöst; die
  formale Bedingung „git-committed Report“ ist erst nach dem Commit dieses
  Reports durch den Lead erfüllt.
- `VERSION` bleibt `0.7.15`; ein `v1.0.0`-Tag und Release-Assets sind noch
  nicht vorhanden. Der VERSION-Bump, das Tag und die CI auf dem exakten
  Release-SHA bleiben release-spezifische Pending-Punkte. Der offline
  Release-Gate wegen des bereits bestehenden `v0.7.15`-Tags wird gemäß
  TimFromHCS als erwartetes Verhalten behandelt.

## Gate-Einschätzung

| Gate | aktueller Stand |
|---|---|
| G1/G11 Kernel/Second Kernel | Auf `93f8a60` durch grüne CI-Build-, Axiom-Sweep- und leanchecker-Schritte belegt; Release-SHA-Nachweis noch pending |
| G4 CI | Auf `93f8a60` grün (Runs 51404627185/51404627222); exakter v1.0.0-Tag-SHA pending |
| G5 Self-Audit | grün, 0/0 |
| G12 Docs sync | **rot/offen** wegen B1 |
| G18 Supply chain/least privilege | **nicht vollständig belegt** wegen B3 |
| G21 Continuity | Collision-Check grün, Lease aber zeitgebunden |
| G3 Independent audit | Session-Unabhängigkeit gegeben; Report-Commit durch Lead pending |
| G10/G13/release assets | pending, release-spezifisch und erwartbar |

## Erwartete Nicht-Findings

- Die dirty Worktree `spike/lean-4-37-1` bleibt gemäß G34 und der
  TimFromHCS-Vorgabe unverändert und ist preservation-evidence, kein Finding.
- `pending_verification`-Fidelity-Records der Wave16-Lemmata bleiben
  pending und sind kein v1.0.0-Blocker.
- Der offline Release-Gate wegen des alten `v0.7.15`-Tags wird nach dem
  vorgesehenen VERSION-Bump neu bewertet.

## Reihenfolge der Restarbeiten

1. B1 (Docs/Testzählungen/G3-Text) und B2 (Windows-Scope oder Implementierung)
   korrigieren; B3 unabhängig prüfen.
2. Report durch den Lead git-committed machen; Lease vor dem Release
   erneuern.
3. VERSION-Bump durch den autorisierten Lead/Human ausführen.
4. Erst danach Tag/Release: grüne CI auf dem exakten Release-SHA,
   `scripts/release_gate.py` Exit 0 und `self_audit` 0/0 erforderlich.

## Audit-Grenzen

- Kein PGP-Key und keine Signatur verwendet, gemäß ausdrücklicher G3-
  Entscheidung.
- Keine Pushes, Tags, Releases, externen Veröffentlichungen oder
  VERSION-Änderungen durch diesen Auditor.
- Lokale Windows-Läufe skipped POSIX-spezifische Tests; die POSIX-Nachweise
  stammen aus WSL/CI. Die REPL-Smoke-Evidenz stammt aus der Linux-CI.
