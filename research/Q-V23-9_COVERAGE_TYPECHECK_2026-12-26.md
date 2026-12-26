# Q-V23-9 — Coverage- und Type-Check-Jobs: Evaluations-Receipt mit Messwerten (2026-12-26)

Status: **plan only**. Diese Receipt evaluiert die Coverage-/Type-Check-Jobs mit
 gemessenen Evidence und gibt Empfehlungen mit Priorität und Gate-Auswirkung.
Sie ändert **keine** Workflow, fügt kein Dependency hinzu und läuft kein CI.
Ausführung ist separat autorisiert (siehe §6).

Queue entry: `AGENT_PLAN_V23.md` §8, Q-V23-9 — "Evaluate coverage and
type-check jobs | Measured recommendation | after Wave 1".

## 1. Ist-Zustand (evidence: `.github/workflows/*.yml`, `requirements-dev.txt`, `pyproject.toml`)

**Es existieren keine Coverage-Jobs und keine Type-Check-Jobs.** Das wird
expresslich dokumentiert.

- `.github/workflows/ci.yml` definiert genau diese Jobs: `python-tests`
  (Matrix 3.12/3.14), `python-tests-windows`, `reallean-tests`, `lean-core`,
  `lean-build`, `audit` (sorry/admit), `lint` (ruff + `check_change.py` +
  `validate_workflows.py` + Lease-Collisions + Solved-Problems-Report),
  `wcag-audit`. Kein Job läuft `coverage`, `mypy` oder `pyright`.
- `grep -il "coverage|mypy|pyright" .github/workflows/*.yml` → **keine Treffer**
  in ANY Workflow-Datei (ci.yml, auto-release.yml, lean-4371-spike.yml,
  packaging.yml, pages.yml, pypi-release.yml, release.yml).
- `requirements-dev.txt` pinnt nur `hypothesis`, `z3-solver`, `PyYAML`, `ruff` —
  weder `coverage` noch `mypy`/`pyright`.
- `pyproject.toml` enthält keine `[tool.coverage]`- oder `[tool.mypy]`-Config.
- Nächstliegende bestehende Artefakte:
  - `tests/test_workbench_coverage.py` (Q-V20-16 Prep): targeted Branch-Coverage-Tests
    für `cas`/`linalg`/`numtheory`; Docstring zitiert coverage.py-Messung vom
    2026-12-26 (cas 81 %, linalg 89 %, numtheory 86 % vor dieser Datei).
    Belegt: Coverage-Messung wurde lokal bereits betrieben, aber nie in CI
    institutionalisiert.
  - `research/ENGINEERING_PRACTICES_2026-12-18.md` §3: bewusst **kein
    Coverage-Threshold** ("coverage and mutation testing are navigation signals,
    not gates") und **kein mypy-Gate** ("the engine is duck-typed around AST
    nodes; a strict pass would need a typing slice first (Q-V12-53)").
  - `AGENT_PLAN_V12.md` §Q-V12-53: Typing-Slice (`mypy --strict` zuerst auf
    `src/hcsmath/ast_nodes.py`, dann widen) ist **deferred**.

## 2. Gemessene Evidence (lokal, 2026-12-26, Python 3.13.13)

Messung 1 — Coverage (`coverage 7.17.0`):

```
PYTHONPATH=src python -m coverage run --source=src/hcsmath -m pytest tests \
    --ignore=tests/test_wcag_audit.py -q
→ 904 passed, 16 skipped, 1 failed, 243 subtests passed (45.54s)
```

Der eine Fehlschlag (`RealLean::test_lake_project_path_uses_pinned_toolchain`)
ist ein lokales Environment-Artefakt (`lake` ist auf PATH, Toolchain aber nicht
eingerichtet) und in CI durch das `reallean-tests`-Job-Setup abgedeckt; er
verfälscht die Coverage-Zahlen nicht relevant.

Ergebnis `coverage report` (36 Module, **TOTAL 88 %**: 4669 Stmts, 537 Miss):

| Modul | Cover | Anmerkung |
|---|---|---|
| `__main__.py` | 27 % | CLI-Einstieg, kaum getestet |
| `z3backend.py` | 17 % | **Caveat:** lokales z3 nicht installiert → Tests skipped; CI installiert `z3-solver`, CI-Wert läge höher |
| `subprocess_utils.py` | 76 % | |
| `repl_adapter.py` | 79 % | |
| `search.py` | 84 % | |
| `api.py` | 85 % | |
| `kernel.py` | 86 % | |
| `cas.py` | 87 % | konsistent mit Q-V20-16-Messung (81 % vor targeted Tests) |
| 20+ Module | 90–100 % | u. a. `adversarial`, `fidelity`, `sprint`, `tool_schema`, `transport`, `ui` zu 100 % |

Messung 2 — Type-Check (`mypy`, Default-Settings, **nicht** `--strict`):

```
python -m mypy src/hcsmath
→ Found 147 errors in 13 files (checked 36 source files)
```

Fehler pro Datei: `ast_nodes.py` **107** (77 % aller Fehler), `mcp_server.py` 10,
`search.py` 5, `ingest.py` 5, `registry.py` 4, `cas.py` 4, `z3backend.py` 3
(inkl. lokalem `import-not-found` für `z3`), `db.py` 2, `counterexample.py` 2,
`api.py` 2, `translator.py`/`attempts.py`/`__init__.py` je 1.

Fehlercodes: `arg-type` 73, `call-arg` 33, `union-attr` 19, `assignment` 8,
`attr-defined` 5, `operator` 4, `var-annotated` 2, `annotation-unchecked` 2,
`valid-type` 1, `return-value` 1, `import-not-found` 1.

Befund: Die Fehler koncentrieren sich im duck-typisierten AST-Knoten-Konstrukteur
(`ast_nodes.py:176/178`: `call-arg`/`arg-type` an `BinOp`/`Var`/`Sum`-Konstruktoren) —
exakt das Muster, das `ENGINEERING_PRACTICES_2026-12-18.md` und `AGENT_PLAN_V12.md`
(Q-V12-53) für ein strict mypy-Gate vorwarnen.

## 3. Empfehlungen (mit Priorität und Gate-Auswirkung)

### P1 — Coverage-Job als **informationaler Report** (keine Threshold-Gate) — hohe Priorität
- `coverage` (gepinnt) zu `requirements-dev.txt` hinzufügen; in `python-tests`
  (oder eigenem Job) `coverage run --source=src/hcsmath -m unittest discover -s tests`
  + `coverage report` + Artifact-Upload.
- **Begründung:** measured TOTAL 88 % zeigt, dass die Suite substanzielle,
  messbare Abdeckung hat; der Report ist ein Navigation-Signal für Lücken
  (`__main__.py` 27 %, `repl_adapter.py` 79 %, `subprocess_utils.py` 76 %),
  konsistent mit der Engineering-Practices-Entscheidung "navigation signal,
  not gate".
- **Gate-Auswirkung:** keine, wenn informational (kein Threshold). Ein späterer
  Threshold nur nach Typing-Slice und expliziter Gate-Entscheidung.

### P2 — Type-Check-Job: **nicht als harter Gate jetzt**; optional informational — mittlere Priorität
- measured 147 Fehler (Default-Settings), 77 % davon in `ast_nodes.py`.
- Empfehlung: mypy-Gate auf **Q-V12-53** (Typing-Slice, zuerst `ast_nodes.py`,
  dann widen) verschieben; optional ein **informationaler** mypy-Job
  (`--ignore-missing-imports`, Report only, never fails) zur Trendbeobachtung.
- **Gate-Auswirkung:** harter Gate jetzt würde CI rot machen (147 bekannte
  Fehler) und bestehende Gates nicht schwächen, sondern neue künstliche
  Blocker erzeugen — daher nicht empfohlen.

### P3 — Gezielte Lückentests in den gemessenen Low-Coverage-Modulen — niedrige Priorität
- Muster wie `tests/test_workbench_coverage.py` (Q-V20-16) auf `__main__.py`,
  `repl_adapter.py`, `subprocess_utils.py`, `search.py`, `api.py`, `kernel.py`
  anwenden. Keine Threshold-Erzwingung, reine Lückenschließung.

## 4. Gate-Auswirkung auf die Slice-Gates

Keine der vier Gates (`self_audit.py`, `check_change.py`, `validate_workflows.py`,
`check_readme_freshness.py`) wird durch diese Receipt berührt: keine Workflow-
Änderung, keine Dependency-Änderung, neuer File nur unter `research/`.

## 5. Ehrliche statement

Es existieren **keine** Coverage- und **keine** Type-Check-Jobs im Repo (Stand
2026-12-26, Branch `text/v23-2`, Basis Release v3.3.0). Alle oben genannten
Zahlen sind lokale Messungen auf diesem Branch, keine CI-Messungen.

## 6. Ausführung (separat zu autorisieren)

1. P1: `requirements-dev.txt`-Pin + Coverage-Step/Job in `ci.yml` + Artifact.
2. P2 optional: informationaler mypy-Job; harter Gate dekopplt von Q-V12-53.
3. P3: targeted Tests analog `test_workbench_coverage.py`.

Jede Ausführung benötigt eine separate Autorisierung; diese Receipt ändert
nichts davon.
