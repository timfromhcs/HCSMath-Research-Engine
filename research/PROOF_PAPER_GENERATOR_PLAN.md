# HCSMath Proof Paper Generator Plan

**Date:** 2026-12-24
**Author:** Lead V11
**Status:** Planning

## 1. Research Findings (Web Search 2026-12-24)

### 1.1 Mathematical Paper Writing Best Practices

**LaTeX Structure (AMS Standard):**
- Use `amsart` document class with `amsmath`, `amsthm`, `amssymb` packages
- Theorem environments: `\newtheorem{theorem}{Theorem}[section]` with automatic numbering
- Proof environment: `\begin{proof} ... \end{proof}` with QED symbol (□)
- Cross-referencing: `\label` / `\ref` / `cleveref` for smart references

**Writing Style:**
- Linear, logical proof order; definitions before use
- Avoid excessive logical symbols (∀, ∃, ⇒) in prose
- Concise and precise; mathematical writing favors brevity
- Single numbering sequence for all theorem-like environments

**Key References:**
- Keith Conrad: "Advice on Mathematical Writing" (UConn)
- AMS LaTeX documentation, "Math into LaTeX" by Grätzer

### 1.2 Lean Formalization Submission Best Practices

**arXiv Submission (2024 trends):**
- Include prompts, scripts, and automation tools for reproducibility
- State Lean version used (Lean 4 recommended)
- Contribute to community benchmarks (ArXivLean, MathArena.ai)
- Hybrid approach: LLM-assisted extraction + manual verification

**Quality Assurance:**
- Kernel-checked proofs only (no `sorry`/`admit`)
- Axiom audit clean (no `sorryAx`)
- Independent review before submission

### 1.3 Lean-to-LaTeX Proof Generation Tools

| Tool | Description | Status |
|---|---|---|
| **Paperproof** | Displays Lean proofs in LaTeX using LLM conversion | Active |
| **ProofPress** | Browser-based Lean 4 → Overleaf-ready LaTeX | Active |
| **LeaVenTex** | Lean 4 → LaTeX converter, renders declarations as math LaTeX | Active |
| **lean2tex** | Lean statements as textbook maths with Lean checking | Active |

## 2. Proof Paper Generator Architecture

### 2.1 Pipeline

```
Lean Proof File (.lean)
    ↓
[1] Kernel Check (lake build + #print axioms)
    ↓
[2] Statement Extraction (parse theorem statements)
    ↓
[3] LaTeX Generation (LeaVenTex-style or custom)
    ↓
[4] Paper Assembly (AMS article with theorem/proof environments)
    ↓
[5] Quality Gates (self_audit, CI, axiom sweep)
    ↓
[6] Output: .tex + .pdf + .lean (reproducible bundle)
```

### 2.2 Paper Template Structure

```latex
\documentclass{amsart}
\usepackage{amsmath, amsthm, amssymb, cleveref}

\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{definition}[theorem]{Definition}

\title{HCSMath Formalized Results: [Title]}
\author{TimFromHCS / HCSMath Research Engine}
\date{\today}

\begin{document}
\maketitle

\section{Introduction}
% Statement fidelity record, source, date checked
% Scope honesty: formally_verified vs partial vs open

\section{Formalized Results}
\begin{theorem}\label{thm:main}
  [Statement in LaTeX math notation]
\end{theorem}
\begin{proof}
  [Proof sketch or reference to Lean file]
\end{proof}

\section{Reproducibility}
% Lean file path, commit SHA, lake build command
% Axiom audit results
% CI status

\end{document}
```

### 2.3 Generator Script Specification

**File:** `scripts/generate_proof_paper.py`

**Inputs:**
- Lean file path (e.g., `lean/HCSMath/Bernoulli.lean`)
- Theorem name (e.g., `HCSMath.bernoulli_inequality`)
- Output directory (e.g., `publication/papers/`)

**Process:**
1. Read Lean file, extract theorem statement and proof
2. Verify kernel check passes (`lake build` + `#print axioms`)
3. Generate LaTeX theorem environment with statement
4. Generate proof sketch (reference to Lean proof steps)
5. Assemble complete AMS paper with:
   - Title, author, date
   - Statement fidelity record
   - Theorem + proof environments
   - Reproducibility section (file path, commit, axioms)
6. Output: `.tex` file + metadata JSON

**Quality Gates:**
- Kernel check must pass before generation
- No `sorry`/`admit` in source file
- Axiom audit clean (allowlisted axioms only)
- Statement fidelity record present in file header

## 3. Implementation Phases

### Phase 1: Proof Paper Generator (NEXT)
- [ ] Create `scripts/generate_proof_paper.py`
- [ ] Parse Lean theorem statements
- [ ] Generate AMS LaTeX paper template
- [ ] Generate papers for all solved problems (P01-P16)
- [ ] Output to `publication/papers/`

### Phase 2: LaTeX Compilation
- [ ] Integrate with `pdflatex` or `latexmk`
- [ ] Generate PDF from .tex
- [ ] Verify PDF output

### Phase 3: arXiv Preparation
- [ ] Generate arXiv submission bundle
- [ ] Include .tex, .pdf, .lean files
- [ ] Include reproducibility manifest

### Phase 4: Submission Pipeline
- [ ] arXiv submission script
- [ ] Journal submission templates
- [ ] Prize problem submission formats

## 4. Solved Problems Ready for Paper Generation

| # | Problem | Lean File | Status |
|---|---|---|---|
| 1 | AM-GM inequality | `AmGm.lean` | solved |
| 2 | Category C refutation | `BenchmarkC1.lean` | solved |
| 3 | Erdős-Szekeres theorem | `ErdosSzekeres.lean` | solved |
| 4 | Schur S(2)=5 | `SchurS2.lean` | solved |
| 5 | Bernoulli's inequality | `Bernoulli.lean` | solved |
| 6 | Chebyshev's inequality | `Chebyshev.lean` | solved |
| 7 | Cauchy-Schwarz (4 terms) | `CauchySchwarz4.lean` | solved |
| 8 | Sum of squares inequality | `SumSquares.lean` | solved |

## 5. Next Steps

1. **Implement `scripts/generate_proof_paper.py`** — parse Lean files, generate LaTeX
2. **Generate papers for all 8 solved problems** — output to `publication/papers/`
3. **Add LaTeX compilation** — integrate `pdflatex` for PDF output
4. **Create arXiv bundle** — .tex + .pdf + .lean + manifest
5. **Continue with P17** (next math problem) while paper generator is built
