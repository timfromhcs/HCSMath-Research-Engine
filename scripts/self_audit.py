#!/usr/bin/env python3
"""Self-audit: repo invariants as executable checks (PLAN V4 §6).

Hard checks (exit 1 on failure):
- every lean/HCSMath/*.lean passes the textual trust-boundary audit
- VERSION file == pyproject.toml version
- README theorem/test badges == live recounts; web/data.json totals match
- web/py engine copies byte-identical to src/hcsmath
- every GitHub workflow declares top-level permissions
- no credential-shaped strings in tracked source files

Warnings (reported, not failing):
- workflow actions not pinned to a full commit SHA (supply-chain debt)

Usage: python3 scripts/self_audit.py [--root DIR]
Prints a JSON report; exit 0 = no hard failures.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from hcsmath.audit import _blank_comments_and_strings, audit_lean_source  # noqa: E402

SKIP_DIRS = {".git", ".ruff_cache", ".pytest_cache", "node_modules", "dist-test", "dist-exe", "dist-installer",
             "build", "build-exe", "third_party", "__pycache__", ".hypothesis", ".venv", "venv"}
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"BEGIN (?:[A-Z]+ )?PRIVATE KEY"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
]
SCAN_SUFFIXES = {".py", ".md", ".yml", ".yaml", ".toml", ".lean", ".html",
                 ".json", ".ps1", ".iss", ".txt", ".env", ".sh", ".js",
                 ".ts", ".cfg", ".ini", ".key", ".pem"}
# F-H678: scopes whose write grant is worth an explicit warning.
_SENSITIVE_PERMISSION_SCOPES = {
    "contents", "actions", "packages", "id-token", "attestations",
    "deployments", "security-events", "statuses", "checks", "issues",
    "pull-requests", "discussions", "pages",
}
# F-H678: also match job-level reusable-workflow `uses:` (no dash).
USES_RE = re.compile(r"^\s*(?:-\s+)?uses:\s*(\S+)", re.M)
SHA_RE = re.compile(r"^[0-9a-f]{40}$")

# Single source of truth for the active corpus inventory. Historical freeze
# files remain immutable; updating this constant is an explicit G9 decision.
ACTIVE_FREEZE = "research/CORPUS_FREEZE_v37_2026-12-25.txt"


def _read_text(path: Path, failures: list[str], label: str) -> str:
    """Read a required file; record a failure instead of crashing."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        failures.append(f"unreadable {label}: {type(e).__name__}: {e}")
        return ""


def _safe_read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


THEOREM_RE = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:protected|noncomputable|public|scoped)\s+)*"
    r"(?:theorem|lemma)\s+([^\s:({]+)", re.M)


def count_theorems(root: Path) -> int:
    n = 0
    for f in (root / "lean/HCSMath").glob("*.lean"):
        blanked = _blank_comments_and_strings(_safe_read(f))
        n += len(THEOREM_RE.findall(blanked))
    return n


def count_tests(root: Path, failures: list[str] | None = None) -> int:
    """Count collected test methods the way unittest collects them.

    F-H676 (SHWTY T2): the old version AST-walked the whole tree, so a
    `def test_*` nested inside another function inflated the count, and the
    regex fallback counted occurrences inside string literals/comments. It also
    used ``_safe_read`` (empty on error), so an unreadable test file silently
    undercounted. Now: top-level functions and class methods only, strict reads,
    and parse/IO errors are recorded as failures.
    """
    import ast
    n = 0
    for f in sorted((root / "tests").glob("test_*.py")):
        try:
            text = f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            msg = f"unreadable test file: {f.name}: {exc}"
            if failures is not None:
                failures.append(msg)
                continue
            raise ValueError(msg) from exc
        try:
            tree = ast.parse(text)
        except SyntaxError as exc:
            msg = f"test file does not parse: {f.name}: {exc}"
            if failures is not None:
                failures.append(msg)
                continue
            raise ValueError(msg) from exc
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                    and node.name.startswith("test_"):
                n += 1
            elif isinstance(node, ast.ClassDef):
                for sub in node.body:
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                            and sub.name.startswith("test_"):
                        n += 1
    return n


def _blank_comments_only(src: str) -> str:
    """Blank Lean comments/docstrings only; keep string/char literals.

    Freeze statement hashing uses this (auditor A8-3): changing a
    literal inside a frozen statement must change its hash.
    """
    out = list(src)
    i, n = 0, len(src)

    def blank(a, b):
        for j in range(a, min(b, n)):
            if out[j] != "\n":
                out[j] = " "

    while i < n:
        if src[i] == '"':
            # String literal (auditor A11-1): `--`/`/-` inside it is text.
            i += 1
            while i < n:
                if src[i] == "\\":
                    i += 2
                    continue
                if src[i] == '"':
                    i += 1
                    break
                i += 1
        elif src[i] == "'" and not (i and (src[i-1].isalnum() or src[i-1] in "_'")):
            # Char literal: skip its content likewise.
            j = i + 1
            if j < n and src[j] == "\\":
                j += 2
            elif j < n:
                j += 1
            i = j + 1 if j < n and src[j] == "'" else i + 1
        elif src.startswith("--", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            blank(i, j)
            i = j
        elif src.startswith("/-", i):
            depth, j = 1, i + 2
            while j < n and depth:
                if src.startswith("/-", j):
                    depth += 1
                    j += 2
                elif src.startswith("-/", j):
                    depth -= 1
                    j += 2
                else:
                    j += 1
            blank(i, j)
            i = j
        else:
            i += 1
    return "".join(out)


def _proof_terminator(text: str, start: int, limit: int) -> int:
    """Index of the declaration `:=` at bracket depth 0 (auditor A9-2):
    binder defaults / let-bindings inside parens do not truncate."""
    depth = 0
    i = start
    in_str = False
    while i < limit:
        ch = text[i]
        if in_str:
            if ch == "\\":
                i += 1
            elif ch == '"':
                in_str = False
        elif ch == '"' :
            in_str = True
        elif ch == "'" and not (i and (text[i-1].isalnum() or text[i-1] in "_'")):
            # Char literal ('(' etc.): skip its content (auditor A10-1).
            j = i + 1
            if j < limit and text[j] == "\\":
                j += 2
            elif j < limit:
                j += 1
            if j < limit and text[j] == "'":
                i = j
        elif ch in "([{⟨":
            # Auditor A13-3: ⟨⟩ (structure-instance/anonymous-constructor
            # notation) also encloses `:=` at statement level.
            depth += 1
        elif ch in ")]}⟩":
            depth -= 1
            if depth < 0:
                # Auditor A14-2: unbalanced source fails closed instead
                # of silently hashing a truncated statement segment.
                raise ValueError(
                    f"extractor: unbalanced brackets in statement at {i}")
        elif depth == 0 and text.startswith(":=", i):
            return i
        # Pattern-matching style: `|` at depth 0 at start of line (after
        # whitespace) starts the proof cases (auditor A14-3).
        elif depth == 0 and ch == "|":
            # Check if this | is at start of line (only whitespace before)
            j = i - 1
            while j >= start and text[j] in " \t":
                j -= 1
            if j < start or text[j] == "\n":
                return i
        i += 1
    return -1


def _normalize_segment(seg: str) -> str:
    """Collapse whitespace runs OUTSIDE string/char literals only
    (auditor A12-3: literal whitespace is statement content)."""
    out: list[str] = []
    i, n = 0, len(seg)
    pending_space = False
    while i < n:
        ch = seg[i]
        if ch == '"':
            if pending_space and out:
                out.append(" ")
            pending_space = False
            j = i + 1
            while j < n:
                if seg[j] == "\\":
                    j += 2
                    continue
                if seg[j] == '"':
                    j += 1
                    break
                j += 1
            out.append(seg[i:j])
            i = j
        elif ch == "'" and not (i and (seg[i-1].isalnum() or seg[i-1] in "_'")):
            if pending_space and out:
                out.append(" ")
            pending_space = False
            j = i + 1
            if j < n and seg[j] == "\\":
                j += 2
            elif j < n:
                j += 1
            if j < n and seg[j] == "'":
                j += 1
            out.append(seg[i:j])
            i = j
        elif ch.isspace():
            pending_space = True
            i += 1
        else:
            if pending_space and out:
                out.append(" ")
            pending_space = False
            out.append(ch)
            i += 1
    return "".join(out)


def _theorem_statements(blanked: str):
    """Yield (namespace-qualified name, statement sha256) per theorem.

    Namespace AND section stacks tracked (auditor A9-1: `end <section>`
    must not pop a namespace); statement segment ends at the first
    depth-0 `:=` before the next theorem (auditor A9-2/A9-3).
    Whitespace-normalized. Full-line `end` only (auditor A9-4).
    """
    import hashlib as _hl
    # Auditor A12-2: detect structure on the strings-blanked copy
    # (offsets align: blanking preserves length/newlines); hash
    # segments from the comments-only copy (literals preserved).
    detect = _blank_comments_and_strings(blanked)
    events = []
    for m in re.finditer(r"(?m)^[ \t]*namespace[ \t]+(\S+)", detect):
        events.append((m.start(), "ns", m.group(1)))
    for m in re.finditer(r"(?m)^[ \t]*section(?:[ \t]+(\S+))?[ \t]*$", detect):
        events.append((m.start(), "sec", m.group(1) or ""))
    for m in re.finditer(r"(?m)^[ \t]*end(?:[ \t]+(\S+))?[ \t]*$", detect):
        events.append((m.start(), "end", m.group(1) or ""))
    thms = list(THEOREM_RE.finditer(detect))
    for idx, m in enumerate(thms):
        events.append((m.start(), "thm", (idx, m)))
    events.sort(key=lambda e: e[0])
    stack: list[tuple[str, str]] = []
    for pos, kind, payload in events:
        if kind == "ns":
            # Dotted namespace = nested components (Lean semantics:
            # `end Bar` closes only the inner component, auditor A10-3).
            for part in payload.split("."):
                if part:
                    stack.append(("ns", part))
        elif kind == "sec":
            stack.append(("sec", payload))
        elif kind == "end":
            if payload:
                # Auditor A10-3/A12-1/A13-1: `end Bar` closes the inner
                # component of `namespace Foo.Bar`; `end Foo.Bar` closes
                # both. The match must be the stack TOP suffix and
                # kind-consistent (multi-part = namespace components;
                # single part = top ns or sec entry), else fail closed
                # instead of silently popping intervening scopes.
                parts = [p for p in payload.split(".") if p]
                top = stack[len(stack) - len(parts):] if len(stack) >= len(parts) else []
                names_ok = [n for _, n in top] == parts
                kinds_ok = all(k == "ns" for k, _ in top) if len(parts) > 1 else bool(top)
                if not (names_ok and kinds_ok):
                    raise ValueError(
                        f"extractor: unmatched end {payload!r} at offset {pos}")
                del stack[len(stack) - len(parts):]
            elif stack:
                stack.pop()
            else:
                raise ValueError(f"extractor: end with empty stack at {pos}")
        else:
            idx, m = payload
            limit = thms[idx + 1].start() if idx + 1 < len(thms) else len(blanked)
            end = _proof_terminator(blanked, m.start(), limit)
            if end <= 0:
                # Auditor A14-2: no depth-0 `:=` before the limit =
                # malformed statement; fail closed (never hash the
                # header alone, which can collide across statements).
                raise ValueError(
                    f"extractor: no proof terminator for {m.group(1)!r}")
            seg = blanked[m.start():end]
            norm = _normalize_segment(seg)
            ns = [name for kind2, name in stack if kind2 == "ns"]
            qname = ".".join(ns + [m.group(1)]) if ns else m.group(1)
            yield qname, _hl.sha256(norm.encode("utf-8")).hexdigest()


def _yaml_permissions(text: str):
    """(top_level_present, [all permissions values]) via real YAML parse.

    Returns None when PyYAML is unavailable (caller falls back to the
    regex scan). Recursive walk catches quoted keys, flow maps,
    anchors/aliases and job-level grants uniformly (auditor S3-1).
    Raises ValueError on YAML syntax errors.
    """
    try:
        import yaml
    except ImportError:
        return None
    doc = yaml.safe_load(text)
    values: list[str] = []

    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == "permissions":
                    if isinstance(v, str):
                        values.append(v)
                    elif isinstance(v, dict):
                        # F-H678 (SHWTY T2): mapping grants were never
                        # inspected, so `contents: write` passed silently.
                        for scope, grant in v.items():
                            if isinstance(grant, str):
                                values.append(f"{scope}:{grant}")
                walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(doc)
    top = isinstance(doc, dict) and "permissions" in doc
    return top, values


def _scan_current_theorems(root: Path, failures: list[str]) -> dict[str, str]:
    """Current theorem keys/hashes for the freeze scan.

    Auditor A17-4: an unreadable Lean file is an explicit failure (not
    an empty source that looks like a frozen-missing theorem); a
    duplicate key records the failure and keeps the first hash.
    """
    current: dict[str, str] = {}
    for f in (root / "lean/HCSMath").glob("*.lean"):
        try:
            source = f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            failures.append(
                f"unreadable Lean source for freeze scan: {f.name}: "
                f"{type(e).__name__}: {e}")
            continue
        blanked = _blank_comments_only(source)
        try:
            scanned = list(_theorem_statements(blanked))
        except ValueError as e:
            # Auditor A16-1: malformed Lean = recorded failure,
            # not an audit-killing exception.
            failures.append(f"freeze scan failed for {f.name}: {e}")
            continue
        for qname, shash in scanned:
            key = f"{f.name}:{qname}"
            if key in current:
                # Auditor A17-4: first hash wins; failure recorded.
                failures.append(f"duplicate theorem key in freeze scan: {key}")
                continue
            current[key] = shash
    return current


def audit_repo(root: Path) -> dict:
    root = Path(root)
    failures: list[str] = []
    warnings: list[str] = []

    for f in sorted((root / "lean/HCSMath").glob("*.lean")):
        rep = audit_lean_source(_read_text(f, failures, f.name), f.name)
        if not rep.ok:
            failures.append(f"lean audit failed: {f.name}: {rep.summary()}")

    version = _read_text(root / "VERSION", failures, "VERSION").strip()
    try:
        pyproj = tomllib.loads(_read_text(root / "pyproject.toml", failures,
                                          "pyproject.toml"))
        if pyproj["project"]["version"] != version:
            failures.append(
                f"version mismatch: VERSION={version} pyproject={pyproj['project']['version']}")
    except Exception as e:  # noqa: BLE001 - reported as finding
        failures.append(f"pyproject unreadable: {e}")

    # Coverage: every AmGm theorem must be cited in VERIFIED_RESULTS.md
    verified_text = _read_text(root / "VERIFIED_RESULTS.md", failures,
                               "VERIFIED_RESULTS.md")
    amgm_path = root / "lean/HCSMath/AmGm.lean"
    if amgm_path.is_file():
        # F-H677 (SHWTY T2): the old ^theorem-only regex missed `lemma`,
        # private/protected theorems and unicode identifiers, so those escaped
        # the VERIFIED_RESULTS.md citation check. Names are allowed to contain
        # arbitrary non-space characters up to the binder/colon.
        names = re.findall(
            r"(?m)^\s*(?:private\s+|protected\s+)?(?:theorem|lemma)\s+([^\s:({]+)",
            _read_text(amgm_path, failures, "AmGm.lean"))
        for name in names:
            if not re.search(rf"(?<![A-Za-z0-9_]){re.escape(name)}(?![A-Za-z0-9_])",
                             verified_text):
                failures.append(f"AmGm theorem not in VERIFIED_RESULTS.md: {name}")

    # Observatory freshness (T8 audit note a): web/observatory.html is generated
    # from web/data.json + the freeze inventory + the ledger. If data.json moved
    # without regenerating the page, the committed page is stale -> failure.
    obs_path = root / "web" / "observatory.html"
    if obs_path.is_file():
        sys.path.insert(0, str(root / "scripts"))
        try:
            import observatory
        except ImportError:  # pragma: no cover
            failures.append("observatory.py missing (freshness check disabled)")
        else:
            try:
                expected = observatory.build(root)
            except Exception as exc:  # noqa: BLE001 - reported, never silent
                failures.append(f"observatory build failed: {exc}")
            else:
                try:
                    actual = obs_path.read_text(encoding="utf-8")
                except OSError as exc:
                    failures.append(f"web/observatory.html unreadable: {exc}")
                else:
                    if actual.replace("\r\n", "\n") != expected:
                        failures.append(
                            "web/observatory.html is stale: run "
                            "python scripts/observatory.py")

    # G23 prize traces (plan V12): every file under research/prize_trace must be
    # a complete, validated trace (eligibility label in the G25 enum, URL with
    # checked date, explicit non-claims, no unfilled placeholders).
    trace_dir = root / "research" / "prize_trace"
    if trace_dir.is_dir():
        sys.path.insert(0, str(root / "scripts"))
        try:
            import prize_trace_gate  # local script module
        except ImportError:  # pragma: no cover - recorded, never silent
            failures.append("prize_trace_gate.py missing (G23 check disabled)")
        else:
            for tf in sorted(trace_dir.glob("*.md")):
                ttext = _read_text(tf, failures, tf.name)
                for problem in prize_trace_gate.validate(ttext):
                    failures.append(f"prize trace {tf.name}: {problem}")

    # Corpus freeze (PLAN V6/V12 gate): inventoried theorems must not be
    # removed or renamed; additions are allowed.
    freeze = root / ACTIVE_FREEZE
    # Auditor A5-2/A8-2: pin the freeze inventory by content hash so the
    # frozen set itself cannot be substituted silently. Frozen entries
    # also carry per-theorem statement hashes (v4, namespace-qualified
    # keys, depth-0 proof terminator): gutting/renaming a
    # frozen statement fails below. Hashing blanks comments only
    # (_blank_comments_only), so string/char literal edits also fail (A8-3).
    # v5 extension 2026-12-17 (auditor A15-2): 201 -> 298 pinned
    # declarations through v0.6.40; explicit Lead re-hash decision.
    # v5.1 re-hash 2026-12-18 (Lead V11, G9): Erdos406 finite checks split into
    # Erdos406/Erdos406B/Erdos406C for elaboration memory. Statement hashes are
    # unchanged; only the `file:` prefix of the moved entries changed
    # (>=408 -> B, >=792 -> C).
    # v7 re-hash 2026-12-18 (Lead V11, G9): full coverage of all 381 live
    # declarations (six-module Erdos406 chain + erdos137_k47_le_180),
    # inventory research/CORPUS_FREEZE_v7_2026-12-18.txt generated by
    # scripts/freeze_inventory.py; the v5 file stays as history.
    # v8 re-hash 2026-12-23 (Lead V17, G9): full coverage of all 412 live
    # declarations including Wave16 sub-lemmas (Q-V17-24),
    # inventory research/CORPUS_FREEZE_v8_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v7 file stays as history.
    # v9 re-hash 2026-12-23 (Lead V17, G9): 416 declarations including
    # BenchmarkC1 Category C refutation (Q-V17-44),
    # inventory research/CORPUS_FREEZE_v10_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v8 file stays as history.
    # v14 re-hash 2026-12-23 (Lead V17, G9): 465 declarations including
    # SchurS2 (P04), ErdosSzekeres (P01), Erdos137General (P02),
    # Erdos406General (P03).
    # inventory research/CORPUS_FREEZE_v14_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v13 file stays as history.
    # v15 re-hash 2026-12-23 (Lead V17, G9): 469 declarations including
    # GoldbachFinite (P05 finite Goldbach 4..100 + twin primes).
    # inventory research/CORPUS_FREEZE_v15_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v14 file stays as history.
    # v16 re-hash 2026-12-23 (Lead V17, G9): 471 declarations including
    # Erdos406G (P06: Erdos #406 extended to n ≤ 1200).
    # inventory research/CORPUS_FREEZE_v16_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v15 file stays as history.
    # v17 re-hash 2026-12-23 (Lead V17, G9): 474 declarations including
    # GoldbachExtended (P07: Goldbach 102..200 + twin primes 100..200).
    # inventory research/CORPUS_FREEZE_v17_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v16 file stays as history.
    # v18 re-hash 2026-12-23 (Lead V17, G9): 478 declarations including
    # Bernoulli (P08: Bernoulli's inequality, 4 theorems).
    # inventory research/CORPUS_FREEZE_v18_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v17 file stays as history.
    # v19 re-hash 2026-12-23 (Lead V17, G9): 481 declarations including
    # GoldbachExtended300 (P09: Goldbach 202..300 + twin primes 200..300).
    # inventory research/CORPUS_FREEZE_v19_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v18 file stays as history.
    # v20 re-hash 2026-12-23 (Lead V17, G9): 484 declarations including
    # Chebyshev (P10: Chebyshev's sum inequality, 3 theorems).
    # inventory research/CORPUS_FREEZE_v20_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v19 file stays as history.
    # v21 re-hash 2026-12-23 (Lead V17, G9): 487 declarations including
    # GoldbachExtended400 (P11: Goldbach 302..400 + twin primes 300..400).
    # inventory research/CORPUS_FREEZE_v21_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v20 file stays as history.
    # v22 re-hash 2026-12-23 (Lead V17, G9): 490 declarations including
    # GoldbachExtended500 (P12: Goldbach 402..500 + twin primes 400..500).
    # inventory research/CORPUS_FREEZE_v22_2026-12-23.txt generated by
    # scripts/freeze_inventory.py; the v21 file stays as history.
    _FREEZE_SHA256 = "8caea4fb2d4bdbc2c3c9b9e819ccda1776e2af7c99d8374b42660e59cf0685d7"
    if freeze.is_file():
        import hashlib as _hl
        # Normalize line endings: CI checkouts may be CRLF, local LF.
        try:
            _raw = freeze.read_bytes()
        except OSError as e:
            failures.append(f"corpus freeze inventory unreadable: {e}")
            _raw = b""
        _norm = _raw.replace(b"\r\n", b"\n")
        if _hl.sha256(_norm).hexdigest() != _FREEZE_SHA256:
            failures.append("corpus freeze inventory content hash mismatch "
                            "(inventory substituted or edited without "
                            "updating the pinned hash in self_audit.py)")
    if not freeze.is_file():
        # Auditor A4-2: deleting the freeze file must not disable the gate.
        failures.append("corpus freeze inventory missing: "
                        "research/CORPUS_FREEZE_2026-12-15.txt")
    if freeze.is_file():
        # v2 format: file:name:sha256(normalized statement text).
        frozen: dict[str, str] = {}
        for ln in _read_text(freeze, failures, "CORPUS_FREEZE").splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            parts = ln.rsplit(":", 1)
            # Auditor A16-1: 64-hex validation + duplicate-key detection.
            if (len(parts) != 2 or len(parts[1]) != 64
                    or any(c not in "0123456789abcdef" for c in parts[1])):
                failures.append(f"malformed freeze entry: {ln[:80]!r}")
                continue
            if parts[0] in frozen:
                failures.append(f"duplicate frozen key: {parts[0]}")
                continue
            frozen[parts[0]] = parts[1]
        current = _scan_current_theorems(root, failures)
        if len(frozen) != 535:
            failures.append(
                f"corpus freeze inventory entry count {len(frozen)} != 535 "
                "(frozen set itself must not shrink silently)")
        for name in sorted(set(frozen) - set(current)):
            failures.append(f"frozen corpus theorem missing/renamed: {name}")
        for name in sorted(set(frozen) & set(current)):
            if frozen[name] != current[name]:
                failures.append(
                    f"frozen corpus theorem statement changed: {name}")

    theorems, tests = count_theorems(root), count_tests(root, failures)
    readme = _read_text(root / "README.md", failures, "README.md")
    badges = re.findall(r"declarations-(\d+)-blueviolet", readme)
    if not badges or any(int(b) != theorems for b in badges):
        failures.append(f"README theorem badge != recount {theorems}")
    badges = re.findall(r"Tests-(\d+)%20collected", readme)
    if not badges or any(int(b) != tests for b in badges):
        failures.append(f"README test badge != recount {tests}")
    try:
        data = json.loads(_read_text(root / "web/data.json", failures,
                                     "web/data.json") or "{}")
    except json.JSONDecodeError as e:
        failures.append(f"web/data.json invalid JSON: {e}")
        data = {}
    if data.get("theorems_total") != theorems or data.get("test_methods") != tests:
        failures.append("web/data.json totals stale vs recount")

    try:
        names = json.loads(_read_text(root / "web/py/modules.json", failures,
                                      "web/py/modules.json") or "null")
    except json.JSONDecodeError as e:
        failures.append(f"web/py/modules.json invalid JSON: {e}")
        names = None
    src_names = sorted(p.name for p in (root / "src/hcsmath").glob("*.py"))
    if names != src_names:
        failures.append("web/py/modules.json drift vs src/hcsmath")
    else:
        for name in names:
            try:  # F-H677: an unreadable copy is a failure, not a traceback
                web_bytes = (root / "web/py/hcsmath" / name).read_bytes()
                src_bytes = (root / "src/hcsmath" / name).read_bytes()
            except OSError as e:
                failures.append(f"web copy unreadable: {name}: {e}")
                continue
            if web_bytes != src_bytes:
                failures.append(f"web copy drift: {name}")
                break

    wf_files = sorted((root / ".github/workflows").glob("*.yml")) + \
        sorted((root / ".github/workflows").glob("*.yaml"))
    _permission_notes: list[str] = []
    if not wf_files:
        failures.append("no workflow files found under .github/workflows "
                        "(the supply-chain scan would pass vacuously)")
    for wf in wf_files:
        text = _read_text(wf, failures, wf.name)
        try:
            parsed = _yaml_permissions(text)
        except Exception as e:  # YAML syntax error: fail closed, recorded
            failures.append(f"workflow YAML unparseable: {wf.name}: {e}")
            parsed = (True, [])
        if parsed is not None:
            top_present, perm_values = parsed
            if not top_present:
                failures.append(
                    f"workflow without TOP-LEVEL permissions: {wf.name}")
            if any(v == "write-all" for v in perm_values):
                failures.append(
                    f"workflow with write-all permissions: {wf.name}")
            for value in perm_values:
                scope, _, grant = value.partition(":")
                if grant == "write" and scope in _SENSITIVE_PERMISSION_SCOPES:
                    _permission_notes.append(
                        f"write permission '{scope}' in {wf.name}")
        else:
            # Fallback regex scan (no PyYAML): block/flow/quoted/tagged.
            perm = re.search(r"^permissions:[ \t]*(\S*)", text, re.M)
            if not perm:
                failures.append(
                    f"workflow without TOP-LEVEL permissions: {wf.name}")
            for pm in re.finditer(
                    r"(?m)(?:^[ \t]*|[{,][ \t]*)['\"]?permissions['\"]?[ \t]*:[ \t]*"
                    r"(?:!!\w+[ \t]+)?(\S*)", text):
                if pm.group(1).strip("\"'") == "write-all":
                    failures.append(
                        f"workflow with write-all permissions: {wf.name}")
                    break
        for mm in USES_RE.finditer(text):
            ref = mm.group(1)
            if ref.startswith("./"):
                continue  # local action
            tail = ref.rsplit("@", 1)[-1] if "@" in ref else ""
            if not SHA_RE.fullmatch(tail):
                warnings.append(
                    f"unpinned action ref (not full SHA): {ref} in {wf.name}")

    scanned = 0
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        try:
            rel_parts = p.relative_to(root).parts
        except ValueError:
            continue
        # Auditor S1/R1: SKIP_DIRS match at root level only (a root path
        # containing e.g. "build" must not silently scan zero files, and
        # nested dirs like src/build/ must not hide secrets). VCS/build
        # internals (.git/.lake/__pycache__) always skipped at any depth.
        if any(part in {".git", ".lake", "__pycache__"} for part in rel_parts):
            continue
        if rel_parts and rel_parts[0] in SKIP_DIRS:
            continue
        # Q-V23-11: Cargo build output is generated, not source. Skip only
        # rust/target; rust source and manifests remain in the secret scan.
        if len(rel_parts) >= 2 and rel_parts[0] == "rust" and rel_parts[1] == "target":
            continue
        suffix = p.suffix.lower()
        known = suffix in SCAN_SUFFIXES or suffix == ""
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            if known:
                failures.append(
                    f"undecodable file in secret scan: {p.relative_to(root)}")
            continue
        except OSError as exc:
            # F-H677 remainder (Q-V12-50): an unreadable known-suffix file could
            # hide a credential, so it is a failure, not a silent skip.
            if known:
                failures.append(
                    f"unreadable file in secret scan: {p.relative_to(root)}: {exc}")
            continue
        if not known and ("�" in text[:200] or "\x00" in text[:200]):
            continue  # binary-looking unknown-suffix file: not text
        scanned += 1
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                failures.append(f"credential-shaped string in {p.relative_to(root)}")
    if scanned == 0:
        failures.append("secret scan scanned 0 files (refusing silent pass)")

    return {"ok": not failures, "failures": failures, "warnings": warnings,
            "notes": _permission_notes,
            "counts": {"theorems": theorems, "tests": tests,
                       "version": version, "files_scanned": scanned}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path,
                    default=Path(__file__).resolve().parent.parent)
    a = ap.parse_args(argv)
    report = audit_repo(a.root)
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
