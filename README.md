<div align="center">

<img src="docs/assets/hcsmath-logo.svg" width="112" alt="HCSMath logo">

# HCSMath Research Engine

**Autonomous mathematical research with a hard truth boundary.**
<br>
Open problems → formal statements → Lean kernel verdicts → timestamped artifacts.
<br>
Everything that is not kernel-checked is labelled as what it is — never upgraded.

![License MIT](https://img.shields.io/badge/License-MIT-success)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0-8A4FFF)
![Tests](https://img.shields.io/badge/Tests-167%20passing-success)
![Theorems](https://img.shields.io/badge/Lean%20declarations-187-blueviolet)

</div>

> **Verification policy (non-negotiable).** A result is *formally verified*
> only for the exact proposition stated in Lean, only after the Lean kernel
> has accepted it, and only with no `sorry`/`admit` and no `sorryAx` in its
> axiom audit. No model, oracle or LLM judge counts as a verifier — only
> the kernel. Everything else is `pending_verification`,
> `claimed / unverified` or `conjecture`. We never invent proofs,
> citations, or novelty.

## Start here (30-second version)

This project tries to solve math problems **and prove that the answers
are right**, using a program called *Lean* as the judge.

- A **theorem** is a math claim, like "for every positive number `a`,
  `a + 1` is greater than `a`".
- A **proof** in Lean is a step-by-step recipe the computer can check.
  If Lean accepts every step, the claim is certainly true — no
  opinions involved. That final check is done by Lean's **kernel**.
- The hard rule above means: a claim counts as *proven* only after
  the kernel accepts it **and** an audit shows no hidden shortcuts
  were used. An AI guessing an answer never counts.
- Everything here — GUI, API, MCP tools, counterexample search,
  templates — exists to *find* good claims and *check* them.
  Only the kernel decides.

New to Lean? Read `lean/HCSMath/AmGm.lean` first: it contains small,
fully documented proofs (for example "the geometric mean never
exceeds the arithmetic mean") where every proof idea is written in
plain English above the code.

## Status in numbers — and how to read them

<table>
<tr>
<td width="50%">

### Corpus
**187** Lean declarations
<br><sub>14 files · Waves 5–15 + AM-GM family · recount-verified</sub>

</td>
<td width="50%">

### Prize problems
**0 claimed solved**
<br><sub>partial lemmas only · tracker monitored</sub>

</td>
</tr>
<tr>
<td>

### Test suite
**167 tests green**
<br><sub>engine unit tests, property tests, mutation suite, contract tests</sub>

</td>
<td>

### Surfaces
**GUI · HTTP API · MCP · CLI · Web demo**
<br><sub>one tool registry, one evidence discipline</sub>

</td>
</tr>
</table>

**How to read these numbers**

- **187 Lean declarations** counts every `theorem`/`lemma` line in the
  corpus. Most are deliberately elementary pipeline proofs; they prove
  the *machinery* works. They are not 185 discoveries, and none of them
  solves a prize problem.
- **161 tests** are automated checks of the *Python engine code*
  (parser, checker, search, API, packaging) — not proofs themselves.
  Proof correctness is established separately, per theorem, by the
  Lean kernel (see [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md)).
- The two graphics below are **regenerated from the actual files**
  on every run (`scripts/make_readme_graphics.py`) — the numbers in
  the pictures therefore cannot quietly drift away from the code.

![Lean declarations by file](docs/graphics/readme-corpus.svg)

![Repository counts](docs/graphics/readme-status.svg)

## The newest proofs, in plain words

All of these live in `lean/HCSMath/AmGm.lean`, are kernel-checked in
CI, and carry a clean axiom audit (details:
[VERIFIED_RESULTS.md](VERIFIED_RESULTS.md)). In words:

| Proof | What it says |
|---|---|
| AM–GM squared | `4ab ≤ (a+b)²` for all reals — the difference is a square |
| Ratio form | `a/b + b/a ≥ 2` for positive `a, b` |
| Product form | `4ab ≤ (1+a²)(1+b²)` for all reals |
| Reciprocal form | `4/(a+b) ≤ 1/a + 1/b` for positives |
| Three-factor product | `8abc ≤ (a+b)(b+c)(c+a)` for positives |
| Square expansion | `(a+b)² ≤ (1+a²)(1+b²)` for all reals |
| Titu's lemma (2 terms) | `(a+b)²/(x+y) ≤ a²/x + b²/y` for positive `x, y` |
| Titu's lemma (3 terms) | the same with three fractions |
| Nesbitt's inequality | `a/(b+c) + b/(c+a) + c/(a+b) ≥ 3/2` for positives |
| Sum sandwich | `3(ab+bc+ca) ≤ (a+b+c)² ≤ 3(a²+b²+c²)` for all reals |
| Sum equality case | `(a+b+c)² = 3(ab+bc+ca)` exactly when `a = b = c` |
| AM–GM itself | `√(ab) ≤ (a+b)/2` for nonnegative `a, b` |
| AM–GM equality case | `√(ab) = (a+b)/2` exactly when `a = b` |
| HM ≤ GM | `2ab/(a+b) ≤ √(ab)` for positives (completes HM ≤ GM ≤ AM) |
| Cauchy–Schwarz (2 terms) | `(ac+bd)² ≤ (a²+b²)(c²+d²)` for all reals |
| Cauchy–Schwarz (3 terms) | the three-term version |
| Brahmagupta identity | `(a²+b²)(c²+d²) = (ac−bd)² + (ad+bc)²` |
| AM–GM for cubes | `3abc ≤ a³+b³+c³` for nonnegative `a, b, c` |
| Quadratic ≥ arithmetic | `(a+b)/2 ≤ √((a²+b²)/2)` for all reals |
| Triangle inequality (2D) | `√((a+c)²+(b+d)²) ≤ √(a²+b²) + √(c²+d²)` |

Current research frontier (not proven yet): **IMO 2010 Problem 4** in
`lean/HCSMath/Imo2010P4.lean` (statement only, fidelity-checked) and
its complex unit-circle model in `Imo2010P4Complex.lean`, where the
power-of-point identity, second-intersection formulas with
uniqueness, transport and signed-similarity steps are already proven.
The full problem is **not** claimed solved.

## Big problems & AI proposers (honest status)

The famous open problems — P vs NP, Riemann hypothesis, Navier–Stokes,
Yang–Mills, Hodge, Birch–Swinnerton-Dyer, Beal — are **open**: 2026
AI-assisted proof claims exist for several of them and are treated
here as `claimed / unverified` until the Clay/AMS process or an
independent kernel audit settles them. Our job on those fronts is
statement fidelity, barrier/definition notes, bounded checks, and
auditing artifacts proposition-by-proposition — never headlines.
Tracked, sourced, and dated in `research/PRIZE_TRACKER_DATA.md` and
`research/BIG_PROBLEMS_2026-12-15.md`; the full current plan is
[PLAN V3](docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md).

Local AI, honestly scoped: a **proposer adapter** (`llm_propose`,
MCP/HTTP) can ask a *loopback* OpenAI-compatible model (Ollama /
llama.cpp / LM Studio serving e.g. a Qwen-class GGUF) for tactic or
counterexample suggestions. Every suggestion is labelled
`proposal_unverified` and must still pass the Lean kernel or the
independent evaluator. No model is bundled, nothing leaves the
machine by default, and no proof is ever accepted from a model.
Configuration: `HCSMATH_LLM_URL` (default `http://127.0.0.1:11434`),
`HCSMATH_LLM_MODEL`. There is no diffusion-model component (image
models do not prove theorems) and no GPU training claim.

## What it does

| Stage | Tooling | Output |
|---|---|---|
| **Discover** | sourced problem/prize registers in `research/` | dated targets, `unverified` by default |
| **Formalize** | NL/LaTeX/Lean subset parser + fidelity hash check | AST with proposition hash |
| **Prove** | tactic ladder (`decide`/`omega`/`grind`/`aesop`/`simp`/`exact`) in isolated files | candidate or honest failure evidence |
| **Refute** | bounded search + mutation suite + Z3 backend | counterexample or `none_within_bound` |
| **Verify** | Lean kernel + `#print axioms` + DB hash guard | `formally_verified` only with all three |
| **Publish** | SHA-256 manifests, timestamped artifacts | drafts; publishing needs human approval |

```mermaid
flowchart LR
    subgraph PROPOSE["Proposers (untrusted)"]
        A["Agents / tactics / search / local LLM"]
    end
    subgraph GATES["Gates (deterministic)"]
        B["Fidelity hash"]
        C["Bounded counter-search"]
        D["Text audit + mutation suite"]
    end
    subgraph AUTHORITY["Authority"]
        E[["Lean kernel + axioms"]]
    end
    F[("TheoremDB hash guard")]
    G["GUI · API · MCP · CLI"]
    A --> B --> D --> E
    A --> C --> E
    E --> F --> G
```

## Run it your way

<table>
<tr>
<th>Way</th><th>What you get</th><th>Command</th>
</tr>
<tr>
<td><b>GUI program (Windows)</b></td>
<td><code>HCSMath.exe</code> — double-click starts the local server and opens the browser UI</td>
<td><code>scripts/build_packaging.ps1</code></td>
</tr>
<tr>
<td><b>Installer (Windows)</b></td>
<td><code>HCSMath-Setup.exe</code> — per-user Inno Setup install with shortcuts + uninstaller</td>
<td><code>scripts/build_packaging.ps1</code></td>
</tr>
<tr>
<td><b>Python package</b></td>
<td>pure-Python wheel <code>hcsmath-0.4.0</code> + <code>hcsmath</code> CLI</td>
<td><code>python -m build --wheel</code></td>
</tr>
<tr>
<td><b>From source</b></td>
<td>everything, incl. the Lean corpus and test suite</td>
<td>Quickstart below</td>
</tr>
<tr>
<td><b>Web demo</b></td>
<td>static page with live counts + real engine in the browser (Pyodide) — <b>no kernel</b></td>
<td>serve <code>web/</code> statically</td>
</tr>
</table>

<sub>Honest limits: no PyPI release yet · web demo not yet deployed ·
no Rust port · no Vulkan/CUDA backend (the kernel on CPU is the authority;
GPU would only ever propose) · no Lean-in-browser. Roadmap:
<a href="docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md">PLAN V3</a>.</sub>

## Interfaces

```bash
PYTHONPATH=src python3 -m hcsmath serve 8765   # GUI + HTTP API on loopback
PYTHONPATH=src python3 -m hcsmath mcp          # MCP server (stdio, spec 2025-11-25)
hcsmath audit lean/HCSMath/Basic.lean          # textual trust-boundary audit
hcsmath loop-once                              # one bounded agent-loop pass
```

**MCP client config:** command `python`, args `["-m", "hcsmath.mcp_server"]`,
env `PYTHONPATH=<repo>/src`.

Tools (one registry behind every surface): `list_theorems` ·
`verify_statement` · `audit_lean` · `search_problems` ·
`counterexample_search` · `counterexample_search_z3` ·
`kernel_check` · `axiom_audit` · `repl_probe` · `repl_search` ·
`llm_propose`.
The kernel/REPL/LLM tools return *evidence* — they never mark
anything verified.

## Quickstart

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src python3 -m unittest discover -s tests -v   # 161 tests

export PATH="$HOME/.elan/bin:$PATH"
lean lean/HCSMath/Basic.lean        # core check, no Mathlib: exit 0 = accepted

cd lean && lake exe cache get && lake build   # full Mathlib build
lake env lean HCSMath/AxiomAudit.lean
```

## Proof templates that improve themselves

New proofs start from a template, not a blank page:

- `templates/ProofTemplate.lean` — a complete, documented Lean file
  skeleton (header, docstring, axiom-audit footer) following
  [docs/PROOF_DOCUMENTATION.md](docs/PROOF_DOCUMENTATION.md).
- `templates/statement_record.md` — the fidelity log format: verbatim
  source statement, URL, date checked, translation choices.
- `scripts/proof_scaffold.py` generates a filled scaffold from the
  template. Crucially, it **recomputes hints from the verified
  corpus on every run**: tactic frequencies (which proof methods
  actually succeeded in `lean/HCSMath/`) and the count of recorded
  failed approaches are injected into the new file. The more proofs
  land, the better the next scaffold's starting hints become —
  automatically, with no hand-edited template text.

```bash
python3 scripts/proof_scaffold.py --name MyTopic --theorem my_theorem \
  --title "My Theorem" --type "∀ x : Nat, x = x" --args "{x : Nat}" \
  --source-url https://example.org --proof-body "rfl"
```

## Repository layout

```
lean/          Lean 4 library — Basic, Waves 5–15, MathlibExamples, AmGm, Imo2010P4*
src/hcsmath/   engine — translator · fidelity · counterexample · audit · db
               agents · api · mcp_server · kernel · repl_adapter · search ·
               proposer · mutations · ui · adversarial · z3backend
tests/         unit + Hypothesis properties + mutations + MCP/UI/packaging contracts
scripts/       loop_once · status_page · manifest · auto_release · graphics ·
               packaging · web-demo bundle · proof scaffold
packaging/     Windows EXE launcher · icon · Inno Setup script
web/           static demo with real engine (Pyodide); data.json generated
skills/        six role skills with hard gates (fidelity, prover, counterprover,
               auditor, literature, publisher)
templates/     proof template + statement-record template (self-improving scaffolds)
research/      sourced open-problem & prize data, discovery audits, spikes
docs/          plans · ADRs · graphics · proof explanations (EN/DE)
publication/   timestamped artifacts with SHA-256 manifests
```

## Contributing

Issues and pull requests are welcome. The house rules that keep this
repository trustworthy:

1. **Kernel first.** A pull request claiming a proof must show the
   exact Lean file, the kernel command that accepted it, and a clean
   `#print axioms` output — placeholders of any kind are rejected by CI.
2. **Fidelity first.** New formalizations start from the template and
   a verbatim source record (`templates/statement_record.md`).
3. **Tests stay green** on Ubuntu and Windows:
   `python -m unittest discover -s tests` must pass locally.
4. **Honest status words only** (`formally_verified`,
   `pending_verification`, `claimed / unverified`, `conjecture`,
   `blocked`) — see the verification policy at the top.

## Documents

[VERIFIED_RESULTS.md](VERIFIED_RESULTS.md) ·
[ROADMAP.md](ROADMAP.md) ·
[OPEN_PROBLEMS.md](OPEN_PROBLEMS.md) ·
[PRIZE_TRACKER.md](PRIZE_TRACKER.md) ·
[docs/proofs/AMGM_EXPLAINED.md](docs/proofs/AMGM_EXPLAINED.md) ·
[PLAN V3](docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md) ·
[ADR-001](docs/decisions/ADR-001-tool-registry-mcp.md) ·
[FAILED_APPROACHES.md](FAILED_APPROACHES.md)

## License

MIT — see [LICENSE](LICENSE).

---

<div align="center"><sub>Made with love by HCSMEDIA and TimFromHCS.</sub></div>
