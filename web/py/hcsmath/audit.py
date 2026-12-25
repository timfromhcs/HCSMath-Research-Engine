"""Lean source audit (textual, stdlib only).

Flags trust-boundary constructs: ``sorry``/``admit`` (incomplete proofs),
``axiom`` declarations, ``unsafe``, and ``native_decide`` (trusts the
compiler/native code, beyond the Lean kernel). Comments and string
literals are blanked before scanning (reasonably: line comments ``--``,
nested block comments ``/- -/``, double-quoted strings). This is a lint,
not a substitute for ``#print axioms`` + kernel checking: only a statement
checked by the Lean kernel with no extra axioms counts as formally
verified in this project.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Finding:
    kind: str          # sorry | admit | sorryAx | axiom | unsafe | native_decide
    line: int          # 1-based
    text: str
    severity: str      # error | trust_boundary

@dataclass
class AuditReport:
    source_name: str
    findings: list[Finding] = field(default_factory=list)
    @property
    def ok(self) -> bool:
        """True only if no findings at all (incl. trust-boundary flags)."""
        return not self.findings
    @property
    def has_incomplete_proof(self) -> bool:
        return any(f.kind in ("sorry", "admit") for f in self.findings)
    def summary(self) -> str:
        if self.ok:
            return f"{self.source_name}: no sorry/admit/sorryAx/axiom/unsafe/native_decide found"
        parts = [f"{f.kind} at line {f.line}" for f in self.findings]
        return f"{self.source_name}: " + "; ".join(parts)

def _blank_comments_and_strings(src: str) -> str:
    out, i, n = list(src), 0, len(src)
    def blank(a, b):
        for j in range(a, min(b, n)):
            if out[j] != "\n":
                out[j] = " "
    while i < n:
        if src.startswith("--", i):
            j = src.find("\n", i); j = n if j < 0 else j
            blank(i, j); i = j
        elif src.startswith("/-", i):
            depth, j = 1, i + 2
            while j < n and depth:
                if src.startswith("/-", j): depth += 1; j += 2
                elif src.startswith("-/", j): depth -= 1; j += 2
                else: j += 1
            blank(i, j); i = j
        elif src[i] == "'" and not (i and (src[i-1].isalnum() or src[i-1] in "_'")):
            # Lean char literal ('a', '"', '\\'', '\\n'); a prime directly
            # after an identifier char (x') is part of the identifier, not
            # a char literal, and must not blank following code.
            m = re.match(r"'(?:\\.|[^'\\])'", src[i:])
            if m:
                blank(i, i + m.end()); i += m.end()
            else:
                i += 1
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            blank(i, min(j + 1, n)); i = j + 1
        else:
            i += 1
    return "".join(out)

_PATTERNS = [
    ("sorryAx", re.compile(r"\bsorryAx\b"), "error"),
    ("sorry", re.compile(r"\bsorry\b"), "error"),
    ("admit", re.compile(r"\badmit\b"), "error"),
    ("axiom", re.compile(r"(?m)^\s*(?:(?:@\[[^\]]*\]|private|protected)\s+)*axiom\s+\S+"), "trust_boundary"),
    ("unsafe", re.compile(r"\bunsafe\b"), "trust_boundary"),
    ("native_decide", re.compile(r"\bnative_decide\b"), "trust_boundary"),
]

def audit_lean_source(source: str, source_name: str = "<string>") -> AuditReport:
    cleaned = _blank_comments_and_strings(source)
    lines = source.splitlines()
    findings = []
    for kind, pat, sev in _PATTERNS:
        for m in pat.finditer(cleaned):
            line = cleaned.count("\n", 0, m.start()) + 1
            findings.append(Finding(kind, line,
                                    lines[line - 1].strip() if line <= len(lines) else "", sev))
    findings.sort(key=lambda f: (f.line, f.kind))
    return AuditReport(source_name, findings)

def audit_lean_file(path: str | Path) -> AuditReport:
    p = Path(path)
    return audit_lean_source(p.read_text(encoding="utf-8"), str(p))

def print_axioms_template(theorem_name: str) -> str:
    """Lean snippet to list axioms a theorem depends on (run in Lean)."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.']*", theorem_name):
        raise ValueError(f"invalid theorem name: {theorem_name!r}")
    return (f"-- Trust-boundary check: expect only propext, Classical.choice,\n"
            f"-- Quot.sound (standard Lean axioms) and no sorryAx.\n"
            f"#print axioms {theorem_name}\n")

def trust_boundary_report(reports: list[AuditReport]) -> dict:
    return {
        "files_audited": len(reports),
        "clean_files": sum(1 for r in reports if r.ok),
        "incomplete_proofs": sum(1 for r in reports if r.has_incomplete_proof),
        "findings": [{"file": r.source_name, "kind": f.kind, "line": f.line,
                      "severity": f.severity}
                     for r in reports for f in r.findings],
        "note": ("Textual audit only. Formally verified requires Lean kernel "
                 "checking plus #print axioms with no sorryAx/extra axioms."),
    }
