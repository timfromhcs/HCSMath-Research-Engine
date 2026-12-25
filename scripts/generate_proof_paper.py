#!/usr/bin/env python3
"""Generate AMS LaTeX paper from Lean theorem file.

Reads a Lean file, extracts theorem statements, attempts kernel verification
via WSL Ubuntu (pinned Lean 4.36.0), and generates an AMS-style LaTeX paper.

Honesty guarantees (per AGENTS.md hard rules):
- `sorryAx` is NEVER in ALLOWED_AXIOMS (it is in FORBIDDEN_AXIOMS).
- Kernel checks run ONLY in WSL Ubuntu via an EXPLICIT, clean checkout
  path. The known-dirty `/home/tim/hcsmath-current/lean` is FORBIDDEN;
  the user MUST provide `--wsl-lean-path` pointing to an exact, clean
  export of the target commit. There is no default path.
- The generator verifies the target file's SHA-256 matches between
  the Windows source and the WSL checkout before claiming verification.
- The Lean toolchain version is checked (must be 4.36.0) before
  claiming kernel verification.
- No unconditional "CI green" or "kernel_check: passed" claims.
- "without sorry or admit" claim is LIMITED TO THE SINGLE TARGET FILE.
  A token scan of that file is required. The paper does NOT claim
  whole-project verification.
- Deterministic metadata: date from --date or git commit date; "unknown"
  if neither exists. Never the current date.
- Dirty-worktree/file-hash status recorded in metadata when source
  is not exactly HEAD.
- LaTeX special characters properly escaped. Proof text conditional
  on actual evidence.
- Axiom audit: only exact allowlist or no axioms qualifies as "clean".

Usage:
    python scripts/generate_proof_paper.py <lean_file> --wsl-lean-path /exact/clean/path
    python scripts/generate_proof_paper.py <lean_file> --no-kernel-check
    python scripts/generate_proof_paper.py <lean_file> --date 2026-12-24

Example (kernel check requires explicit clean WSL path):
    python scripts/generate_proof_paper.py lean/HCSMath/Bernoulli.lean \\
        --wsl-lean-path /home/tim/hcsmath-verify-96b2048/lean
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GENERATOR_VERSION = "4.1.8"

# The known-dirty WSL checkout path is FORBIDDEN as a default.
FORBIDDEN_WSL_PATHS = {
    "/home/tim/hcsmath-current/lean",
    "/home/tim/hcsmath-current",
}

# Pinned Lean toolchain version (per repository policy).
PINNED_LEAN_VERSION = "4.36.0"

# Allowlisted axioms per AGENTS.md hard rule 1.
ALLOWED_AXIOMS = {
    "propext", "Classical.choice", "Quot.sound",
}
FORBIDDEN_AXIOMS = {"sorryAx"}

# Tokens that indicate an incomplete proof (AGENTS.md hard rule 3).
FORBIDDEN_PROOF_TOKENS = ["sorry", "admit"]

# LaTeX special characters that must be escaped in text mode.
_TEXT_ESCAPES = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "#": r"\#",
    "_": r"\_",
    "%": r"\%",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}

# In math mode ($...$), only these need escaping; ^, _, ~ are fine.
_MATH_ESCAPES = {
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "#": r"\#",
    "%": r"\%",
    "\\": r"\backslash",
}

# Unicode math symbols commonly found in Lean statements -> LaTeX math commands.
_UNIVARIATE_MATH = {
    "ℝ": r"\mathbb{R}",
    "ℕ": r"\mathbb{N}",
    "ℤ": r"\mathbb{Z}",
    "ℚ": r"\mathbb{Q}",
    "≤": r"\leq",
    "≥": r"\geq",
    "≠": r"\neq",
    "→": r"\to",
    "⇒": r"\Rightarrow",
    "∀": r"\forall",
    "∃": r"\exists",
    "∧": r"\land",
    "∨": r"\lor",
    "¬": r"\neg",
    "∈": r"\in",
    "∉": r"\notin",
    "⊆": r"\subseteq",
    "⊂": r"\subset",
    "∪": r"\cup",
    "∩": r"\cap",
    "∅": r"\emptyset",
    "∞": r"\infty",
    "±": r"\pm",
    "×": r"\times",
    "·": r"\cdot",
    "√": r"\sqrt",
    "∑": r"\sum",
    "∏": r"\prod",
    "∫": r"\int",
    "α": r"\alpha",
    "β": r"\beta",
    "γ": r"\gamma",
    "δ": r"\delta",
    "ε": r"\epsilon",
    "θ": r"\theta",
    "λ": r"\lambda",
    "μ": r"\mu",
    "π": r"\pi",
    "σ": r"\sigma",
    "φ": r"\phi",
    "ω": r"\omega",
    "Γ": r"\Gamma",
    "Δ": r"\Delta",
    "Θ": r"\Theta",
    "Λ": r"\Lambda",
    "Ξ": r"\Xi",
    "Π": r"\Pi",
    "Σ": r"\Sigma",
    "Φ": r"\Phi",
    "Ψ": r"\Psi",
    "Ω": r"\Omega",
}


def latex_escape(text: str) -> str:
    """Escape a Lean statement for safe inclusion in LaTeX math mode."""
    if not text:
        return text
    result: list[str] = []
    for ch in text:
        if ch in _UNIVARIATE_MATH:
            result.append(_UNIVARIATE_MATH[ch])
        elif ch in _MATH_ESCAPES:
            result.append(_MATH_ESCAPES[ch])
        else:
            result.append(ch)
    return "$" + "".join(result) + "$"


def escape_text(text: str) -> str:
    """Escape plain text (file paths, names) for LaTeX text mode."""
    result: list[str] = []
    for ch in text:
        if ch in _TEXT_ESCAPES:
            result.append(_TEXT_ESCAPES[ch])
        else:
            result.append(ch)
    return "".join(result)


def extract_theorems(lean_file: Path) -> list[dict]:
    """Extract theorem statements from a Lean file."""
    text = lean_file.read_text(encoding="utf-8")
    theorems = []

    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(theorem|lemma)\s+(\w+)", line)
        if m:
            kind = m.group(1)
            name = m.group(2)
            decl_lines = [line]
            j = i + 1
            while j < len(lines) and not re.match(
                r"^(theorem|lemma|def|end|namespace)", lines[j]
            ):
                decl_lines.append(lines[j])
                if ":=" in lines[j]:
                    break
                j += 1
            decl = " ".join(decl_lines)
            sm = re.search(r":\s*(.+?)\s*:=", decl, re.DOTALL)
            if sm:
                statement = re.sub(r"\s+", " ", sm.group(1)).strip()
                theorems.append({
                    "name": name,
                    "kind": kind,
                    "statement": statement,
                    "file": str(lean_file),
                })
            i = j
        else:
            i += 1

    return theorems


def sha256_file(path: Path) -> str:
    """Compute SHA-256 of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def scan_for_forbidden_tokens(lean_file: Path) -> tuple[bool, list[str]]:
    """Scan a SINGLE Lean file for forbidden proof tokens (sorry/admit).

    Returns (clean, found_tokens). This scan is LIMITED TO THE TARGET
    FILE ONLY — it does not scan the whole project. The paper must
    not claim whole-project verification based on this scan.
    """
    text = lean_file.read_text(encoding="utf-8")
    found: list[str] = []
    for token in FORBIDDEN_PROOF_TOKENS:
        pattern = rf"\b{re.escape(token)}\b"
        if re.search(pattern, text):
            found.append(token)
    return len(found) == 0, found


def get_git_commit() -> str:
    """Get the current git commit SHA, or 'uncommitted' if not available."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=10, cwd=ROOT,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return "uncommitted"


def get_git_date() -> str:
    """Get the commit date in ISO 8601 format (UTC).

    Returns 'unknown' if git is unavailable or the repo has no commits.
    NEVER falls back to the current date (non-deterministic).
    """
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cI"],
            capture_output=True, text=True, timeout=10, cwd=ROOT,
        )
        if result.returncode == 0 and result.stdout.strip():
            dt = datetime.fromisoformat(result.stdout.strip())
            return dt.astimezone(timezone.utc).strftime("%Y-%m-%d")
    except (subprocess.TimeoutExpired, FileNotFoundError, ValueError):
        pass
    return "unknown"


def get_mathlib_checkout() -> dict:
    """Return the pinned Mathlib checkout rev from lean/lake-manifest.json.

    This records environment provenance only; it does NOT claim that the
    target Lean file imports Mathlib.
    """
    manifest_path = ROOT / "lean" / "lake-manifest.json"
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        for package in data.get("packages", []):
            if package.get("name") == "mathlib":
                return {
                    "rev": package.get("rev"),
                    "input_rev": package.get("inputRev"),
                }
    except (OSError, ValueError):
        pass
    return {"rev": None, "input_rev": None}


def map_verification_status(
    kernel_status: str,
    token_scan_clean: bool,
    axiom_status: str,
) -> str:
    """Map generator evidence to the publication template status enum.

    ``formally_verified`` requires a passed kernel build, a clean target-file
    token scan, and a clean axiom audit. All claims remain scoped to the exact
    propositions in the single target file.
    """
    if (
        axiom_status in {"forbidden", "failed", "unknown_axioms"}
        or not token_scan_clean
        or kernel_status == "failed"
    ):
        return "claimed / unverified"
    if kernel_status == "passed" and token_scan_clean:
        if axiom_status == "clean":
            return "formally_verified"
        return "pending_verification"
    if kernel_status == "not_attempted" and token_scan_clean:
        return "pending_verification"
    return "claimed / unverified"


def validate_stable_id(stable_id: str) -> bool:
    """Return whether stable_id matches the HCSMATH-YYYY-NNNN scheme."""
    return bool(re.fullmatch(r"HCSMATH-\d{4}-\d{4}", stable_id))


def is_canonical_index(index_path: Path | None) -> bool:
    """Return whether index_path is the canonical PUBLICATION_INDEX.md.

    ``None`` and an explicit path to the repository's default index are
    canonical; any alternate path is non-canonical.
    """
    if index_path is None:
        return True
    try:
        return index_path.resolve() == (ROOT / "PUBLICATION_INDEX.md").resolve()
    except OSError:
        return False


def stable_id_index_row_count(
    stable_id: str, index_path: Path | None = None
) -> int:
    """Return the number of matching table rows for stable_id in the index.

    Row presence is the assignment signal; the index status column is not
    parsed. Missing/unreadable indexes return 0.
    """
    path = index_path or (ROOT / "PUBLICATION_INDEX.md")
    try:
        rows = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return 0
    row_pattern = re.compile(rf"^\|\s*{re.escape(stable_id)}\s*\|")
    return sum(1 for row in rows if row_pattern.match(row))


def stable_id_is_indexed(stable_id: str, index_path: Path | None = None) -> bool:
    """Return whether stable_id has exactly one index row.

    ``assigned`` status requires exactly one row; duplicate rows are rejected
    by the CLI guard. ``proposed`` IDs may remain unindexed.
    """
    return stable_id_index_row_count(stable_id, index_path) == 1


def get_worktree_status() -> dict:
    """Get dirty-worktree status for the target repo.

    Returns dict with 'dirty' (bool) and 'detail' (str).
    """
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, timeout=10, cwd=ROOT,
        )
        if result.returncode == 0:
            dirty = bool(result.stdout.strip())
            return {
                "dirty": dirty,
                "detail": "clean" if not dirty else "has uncommitted changes",
            }
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return {"dirty": True, "detail": "unknown (git status failed)"}


def get_file_head_status(lean_file: Path) -> dict:
    """Check whether the target file's Git content matches HEAD.

    Git's diff machinery applies the repository's text normalization, so a
    CRLF working-tree file is not falsely reported as different from an LF
    blob. The SHA-256 field remains a raw-byte hash of the working file.
    """
    abs_lean_file = lean_file.resolve()
    file_hash = sha256_file(abs_lean_file)
    try:
        rel_path = abs_lean_file.relative_to(ROOT.resolve())
        git_path = str(rel_path).replace("\\", "/")
        head = subprocess.run(
            ["git", "rev-parse", "--verify", f"HEAD:{git_path}"],
            capture_output=True, text=True, timeout=10, cwd=ROOT,
        )
        if head.returncode != 0:
            return {
                "matches_head": False,
                "sha256": file_hash,
                "detail": "unknown (not tracked by git or git failed)",
            }
        diff = subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", git_path],
            capture_output=True, text=True, timeout=10, cwd=ROOT,
        )
        if diff.returncode == 0:
            matches = True
        elif diff.returncode == 1:
            matches = False
        else:
            return {
                "matches_head": False,
                "sha256": file_hash,
                "detail": "unknown (git diff failed)",
            }
        return {
            "matches_head": matches,
            "sha256": file_hash,
            "detail": "matches HEAD" if matches else "DIFFERS from HEAD",
        }
    except (subprocess.TimeoutExpired, FileNotFoundError, ValueError):
        pass
    return {
        "matches_head": False,
        "sha256": file_hash,
        "detail": "unknown (not tracked by git or git failed)",
    }


def check_wsl_ubuntu_available(wsl_dist: str) -> tuple[bool, str]:
    """Check if WSL Ubuntu is available and accessible."""
    try:
        result = subprocess.run(
            ["wsl.exe", "-d", wsl_dist, "--exec", "echo", "ok"],
            capture_output=True, text=True, timeout=30,
        )
        if result.returncode == 0 and "ok" in result.stdout:
            return True, f"WSL {wsl_dist} available"
        return False, f"WSL {wsl_dist} not accessible: {result.stderr[:200]}"
    except FileNotFoundError:
        return False, "wsl.exe not found on PATH"
    except subprocess.TimeoutExpired:
        return False, f"WSL {wsl_dist} check timed out"


def validate_wsl_lean_path(wsl_lean_path: str) -> tuple[bool, str]:
    """Validate that the WSL lean path is explicit and not a known-dirty path.

    Returns (valid, message).
    """
    if not wsl_lean_path:
        return False, "WSL lean path is required (--wsl-lean-path). No default."
    normalized = wsl_lean_path.rstrip("/")
    if normalized in FORBIDDEN_WSL_PATHS:
        return False, (
            f"WSL path '{wsl_lean_path}' is a known-dirty checkout. "
            "Provide an explicit, clean export path instead."
        )
    return True, "valid"


def get_wsl_lean_version(wsl_dist: str, wsl_lean_path: str) -> tuple[bool, str]:
    """Get the Lean version from the WSL checkout's lean-toolchain file.

    Returns (ok, version_or_error).
    """
    toolchain_path = f"{wsl_lean_path}/lean-toolchain"
    cmd = [
        "wsl.exe", "-d", wsl_dist, "--exec", "cat", toolchain_path,
    ]
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=10,
        )
        if result.returncode == 0:
            version = result.stdout.strip()
            # Accept both the repository's full elan toolchain specifier
            # (leanprover/lean4:v4.36.0) and a bare version (4.36.0).
            if version.startswith("leanprover/lean4:"):
                version = version.split(":", 1)[1]
            version = version.removeprefix("v")
            return True, version
        return False, f"Cannot read lean-toolchain: {result.stderr[:200]}"
    except Exception as e:
        return False, str(e)


def verify_wsl_file_matches(
    lean_file: Path,
    wsl_dist: str,
    wsl_lean_path: str,
) -> tuple[bool, str, str]:
    """Verify the target file in WSL matches the Windows source exactly.

    Computes SHA-256 of both files and compares.
    Returns (matches, windows_sha256, wsl_sha256_or_error).
    """
    # Resolve to absolute path for correct relative_to
    abs_lean_file = lean_file.resolve()
    abs_lean_dir = (ROOT / "lean").resolve()
    windows_hash = sha256_file(abs_lean_file)

    # Construct the WSL path to the same file
    try:
        rel_to_lean = abs_lean_file.relative_to(abs_lean_dir)
    except ValueError:
        return False, windows_hash, "Target file is not under <repo>/lean"

    # Convert Windows path separators to forward slashes for WSL
    wsl_rel_path = str(rel_to_lean).replace("\\", "/")
    wsl_file_path = f"{wsl_lean_path}/{wsl_rel_path}"
    cmd = ["wsl.exe", "-d", wsl_dist, "--exec", "sha256sum", wsl_file_path]
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=10,
        )
        if result.returncode != 0:
            return False, windows_hash, f"WSL file not found: {result.stderr[:200]}"
        # sha256sum output: "<hash>  <path>"
        wsl_hash = result.stdout.split()[0]
        if wsl_hash == windows_hash:
            return True, windows_hash, wsl_hash
        return False, windows_hash, wsl_hash
    except Exception as e:
        return False, windows_hash, str(e)


def check_kernel_wsl(
    lean_file: Path,
    wsl_dist: str,
    wsl_lean_path: str,
) -> tuple[bool, str, str, dict]:
    """Verify the Lean file builds successfully in WSL Ubuntu.

    ONLY runs in WSL Ubuntu with an EXPLICIT clean checkout path.
    Refuses to claim verification unless:
    1. WSL is available
    2. The WSL path is not a known-dirty path
    3. The target file in WSL matches the Windows source (SHA-256)
    4. The Lean toolchain is the pinned version (4.36.0)

    Returns (ok, message, command_used, evidence_dict).
    """
    evidence: dict = {
        "wsl_dist": wsl_dist,
        "wsl_lean_path": wsl_lean_path,
        "file_match": False,
        "toolchain_version": None,
        "toolchain_pinned": False,
    }

    # 1. Check WSL availability
    available, msg = check_wsl_ubuntu_available(wsl_dist)
    if not available:
        return False, f"not_attempted: {msg}", "", evidence

    # 2. Validate the WSL path is explicit and not known-dirty
    valid, msg = validate_wsl_lean_path(wsl_lean_path)
    if not valid:
        return False, f"not_attempted: {msg}", "", evidence

    # 3. Verify the target file matches between Windows and WSL
    matches, win_hash, wsl_hash = verify_wsl_file_matches(
        lean_file, wsl_dist, wsl_lean_path,
    )
    evidence["file_match"] = matches
    evidence["windows_sha256"] = win_hash
    evidence["wsl_sha256"] = wsl_hash
    if not matches:
        return False, (
            f"not_attempted: WSL file does not match Windows source. "
            f"Windows SHA-256: {win_hash[:16]}..., "
            f"WSL SHA-256: {wsl_hash[:16] if not wsl_hash.startswith(('Cannot', 'WSL', 'Target')) else wsl_hash}..."
        ), "", evidence

    # 4. Verify the pinned Lean toolchain version
    version_ok, version = get_wsl_lean_version(wsl_dist, wsl_lean_path)
    evidence["toolchain_version"] = version if version_ok else None
    if not version_ok:
        return False, f"not_attempted: {version}", "", evidence
    if version != PINNED_LEAN_VERSION:
        evidence["toolchain_pinned"] = False
        return False, (
            f"not_attempted: Lean toolchain is {version}, "
            f"expected pinned {PINNED_LEAN_VERSION}"
        ), "", evidence
    evidence["toolchain_pinned"] = True

    # 5. All checks passed — run the build
    module_name = lean_file.stem
    if lean_file.parent.name == "HCSMath":
        module = f"HCSMath.{module_name}"
    else:
        module = module_name

    wsl_cmd = (
        f"cd {wsl_lean_path} && "
        f"export PATH=\"$HOME/.elan/bin:$PATH\" && "
        f"lake build {module} 2>&1"
    )
    full_cmd = ["wsl.exe", "-d", wsl_dist, "--exec", "bash", "-c", wsl_cmd]
    cmd_str = " ".join(full_cmd)

    try:
        result = subprocess.run(
            full_cmd, capture_output=True, text=True, timeout=300,
        )
        if result.returncode == 0:
            return True, (
                "Build successful (WSL Ubuntu, explicit checkout path; "
                "target file hash and pinned toolchain verified)"
            ), cmd_str, evidence
        return False, f"Build failed: {result.stderr[-500:]}", cmd_str, evidence
    except subprocess.TimeoutExpired:
        return False, "Build timed out", cmd_str, evidence
    except Exception as e:
        return False, f"Error: {e}", cmd_str, evidence


def qualified_theorem_name(lean_file: Path, theorem_name: str) -> str:
    """Return the Lean namespace-qualified name of a theorem declaration.

    Module names and Lean namespaces are not interchangeable: for example,
    ``HCSMath/GoldbachExtended1400.lean`` declares ``HCSMath.goldbach_*``,
    while ``Erdos406General.lean`` declares ``HCSMath.Erdos406General.*``.
    Track the simple namespace/end blocks used by the project sources.
    """
    namespaces: list[str] = []
    declaration = re.compile(
        rf"^(?:theorem|lemma|def)\s+{re.escape(theorem_name)}\b"
    )
    for line in lean_file.read_text(encoding="utf-8").splitlines():
        namespace_match = re.match(r"^namespace\s+([A-Za-z0-9_.]+)", line)
        if namespace_match:
            namespaces.append(namespace_match.group(1))
            continue
        if re.match(r"^end(?:\s+[A-Za-z0-9_.]+)?\s*$", line):
            if namespaces:
                namespaces.pop()
            continue
        if declaration.match(line):
            prefix = ".".join(namespaces)
            return f"{prefix}.{theorem_name}" if prefix else theorem_name
    # Preserve a useful, honest fallback for declarations outside a namespace.
    return theorem_name


def check_axioms_wsl(
    lean_file: Path,
    theorem_name: str,
    wsl_dist: str,
    wsl_lean_path: str,
) -> tuple[bool, list[str], str]:
    """Check axioms of a theorem via #print axioms in WSL Ubuntu.

    Uses a UNIQUE temporary filename and checks the write return code.
    Cleans up the temp file reliably.

    Returns (ok, axioms_list, command_used).
    """
    available, msg = check_wsl_ubuntu_available(wsl_dist)
    if not available:
        return False, [], f"not_attempted: {msg}"

    valid, msg = validate_wsl_lean_path(wsl_lean_path)
    if not valid:
        return False, [], f"not_attempted: {msg}"

    module_name = lean_file.stem
    if lean_file.parent.name == "HCSMath":
        module = f"HCSMath.{module_name}"
    else:
        module = module_name

    # Use a UNIQUE temporary filename to avoid stale file issues
    unique_id = uuid.uuid4().hex[:12]
    check_filename = f"Check_{theorem_name}_{unique_id}.lean"
    wsl_check_path = f"{wsl_lean_path}/{check_filename}"

    qualified_name = qualified_theorem_name(lean_file, theorem_name)
    check_content = f"import {module}\n#print axioms {qualified_name}\n"

    # Write the check file via WSL — CHECK THE RETURN CODE
    try:
        write_cmd = [
            "wsl.exe", "-d", wsl_dist, "--exec", "bash", "-c",
            f"cat > {wsl_check_path}",
        ]
        write_result = subprocess.run(
            write_cmd, input=check_content.encode(),
            capture_output=True, timeout=30,
        )
        if write_result.returncode != 0:
            return False, [
                f"Failed to write check file: {write_result.stderr.decode()[:200]}"
            ], ""
    except Exception as e:
        return False, [f"Cannot write check file: {e}"], ""

    # Run the axiom check
    run_cmd = [
        "wsl.exe", "-d", wsl_dist, "--exec", "bash", "-c",
        f"cd {wsl_lean_path} && export PATH=\"$HOME/.elan/bin:$PATH\" && "
        f"lake env lean {check_filename} 2>&1",
    ]
    cmd_str = " ".join(run_cmd)

    try:
        result = subprocess.run(
            run_cmd, capture_output=True, text=True, timeout=60,
        )
        output = result.stdout + result.stderr

        # Parse axiom list
        match = re.search(r"depends on axioms:\s*\[([^\]]*)\]", output)
        if match:
            axioms = [a.strip() for a in match.group(1).split(",") if a.strip()]
            # Clean up the temp file
            _cleanup_wsl_file(wsl_dist, wsl_check_path)
            return True, axioms, cmd_str
        elif "does not depend on any axioms" in output:
            _cleanup_wsl_file(wsl_dist, wsl_check_path)
            return True, [], cmd_str
        _cleanup_wsl_file(wsl_dist, wsl_check_path)
        return False, [f"Parse error: {output[-200:]}"], cmd_str
    except Exception as e:
        _cleanup_wsl_file(wsl_dist, wsl_check_path)
        return False, [str(e)], ""


def _cleanup_wsl_file(wsl_dist: str, wsl_path: str) -> None:
    """Clean up a file in WSL. Best-effort, never raises."""
    try:
        subprocess.run(
            ["wsl.exe", "-d", wsl_dist, "--exec", "rm", "-f", wsl_path],
            capture_output=True, timeout=10,
        )
    except Exception:
        pass


def validate_axioms(axioms: list[str]) -> tuple[bool, list[str], str]:
    """Validate that axioms are exactly the allowlist or empty.

    Only these qualify as 'clean':
    - Empty list (no axioms)
    - Subset of {propext, Classical.choice, Quot.sound}

    Unknown axioms or forbidden axioms (sorryAx) prevent a clean claim.

    Returns (is_clean, problematic_axioms, status).
    """
    if not axioms:
        return True, [], "clean"

    forbidden = [a for a in axioms if a in FORBIDDEN_AXIOMS]
    if forbidden:
        return False, forbidden, "forbidden"

    unknown = [a for a in axioms if a not in ALLOWED_AXIOMS]
    if unknown:
        return False, unknown, "unknown_axioms"

    return True, [], "clean"


def generate_latex(
    theorems: list[dict],
    lean_file: Path,
    output_dir: Path,
    *,
    date: str,
    commit: str,
    kernel_status: str,
    kernel_command: str,
    axiom_status: str,
    token_scan_clean: bool,
    token_scan_found: list[str],
    kernel_evidence: dict,
    stable_id: str = "unassigned",
    stable_id_status: str = "unassigned",
    mathlib_checkout: dict | None = None,
    verification_status: str = "pending_verification",
    open_conjectures: list[str] | None = None,
    novelty_status: str = "none",
    license_name: str | None = None,
    copyright_notice: str | None = None,
) -> Path:
    """Generate AMS LaTeX paper from extracted theorems.

    All claims are truthful and scoped to the SINGLE TARGET FILE.
    The paper does NOT claim whole-project verification.
    """
    module_name = lean_file.stem
    title = f"Formalized Results: {module_name}"
    safe_title = escape_text(title)
    safe_file = escape_text(str(lean_file))
    safe_module = escape_text(f"HCSMath.{module_name}")
    safe_commit = escape_text(commit)
    safe_date = escape_text(date)
    safe_stable_id = escape_text(stable_id)
    safe_stable_id_status = escape_text(stable_id_status)
    safe_verification_status = escape_text(verification_status)
    safe_open_conjectures = escape_text(
        ", ".join(open_conjectures) if open_conjectures
        else "unverified - see source file headers and enclosing receipt"
    )
    safe_novelty = escape_text(
        "no novelty claimed" if novelty_status == "none" else "unverified"
    )
    mathlib_checkout = mathlib_checkout or {}
    safe_mathlib_rev = escape_text(str(mathlib_checkout.get("rev") or "unknown"))
    safe_mathlib_input_rev = escape_text(
        str(mathlib_checkout.get("input_rev") or "unknown")
    )
    safe_license = escape_text(license_name) if license_name else None
    safe_copyright = escape_text(copyright_notice) if copyright_notice else None

    # "without sorry or admit" is LIMITED TO THE SINGLE TARGET FILE.
    # It requires BOTH kernel build success AND a clean token scan
    # of that file. The paper explicitly does NOT claim whole-project
    # verification.
    no_sorry_admit_scoped = kernel_status == "passed" and token_scan_clean

    if kernel_status == "passed" and no_sorry_admit_scoped:
        intro_claim = (
            "This paper presents kernel-checked formalizations of mathematical "
            "results in Lean 4. The Lean kernel has verified that the proofs "
            "in the target source file compile, and a token scan of that "
            "file confirms no \\texttt{sorry} or \\texttt{admit}. "
            "This verification is SCOPED TO THE SINGLE SOURCE FILE and "
            "does not constitute whole-project verification."
        )
        kernel_item = (
            f"Kernel check: PASSED (\\texttt{{lake build {safe_module}}} "
            f"in WSL Ubuntu, file hash verified, Lean {PINNED_LEAN_VERSION})"
        )
        scan_item = (
            f"Token scan: CLEAN (target file only: no sorry/admit found)"
        )
    elif kernel_status == "passed" and not token_scan_clean:
        found_str = ", ".join(token_scan_found)
        intro_claim = (
            "This paper presents formalizations of mathematical results in "
            "Lean 4. WARNING: the kernel build succeeded but the token scan "
            f"of the target file found forbidden token(s): {escape_text(found_str)}. "
            "These results are NOT verified. "
            "Verification is SCOPED TO THE SINGLE SOURCE FILE."
        )
        kernel_item = "Kernel check: BUILD PASSED but token scan FAILED"
        scan_item = f"Token scan: FAILED (target file, found: {escape_text(found_str)})"
    elif kernel_status == "failed":
        intro_claim = (
            "This paper presents formalizations of mathematical results in "
            "Lean 4. WARNING: the kernel check FAILED. "
            "These results are NOT verified. "
            "Verification is SCOPED TO THE SINGLE SOURCE FILE."
        )
        kernel_item = "Kernel check: FAILED"
        scan_item = (
            "Token scan: CLEAN (target file only)"
            if token_scan_clean else
            f"Token scan: FAILED (target file, found: {escape_text(', '.join(token_scan_found))})"
        )
    else:  # not_attempted
        intro_claim = (
            "This paper presents formalizations of mathematical results in "
            "Lean 4. The kernel check was NOT performed. "
            "These results are UNVERIFIED. "
            "Verification requires an explicit clean WSL Ubuntu checkout "
            "with matching file hashes and pinned Lean "
            f"{PINNED_LEAN_VERSION}. "
            "Verification is SCOPED TO THE SINGLE SOURCE FILE."
        )
        kernel_item = "Kernel check: NOT ATTEMPTED"
        scan_item = (
            "Token scan: CLEAN (target file only)"
            if token_scan_clean else
            f"Token scan: FAILED (target file, found: {escape_text(', '.join(token_scan_found))})"
        )

    # Axiom audit statement
    if axiom_status == "clean":
        axiom_item = (
            "Axiom audit: All theorems in the target file depend only on "
            "allowlisted axioms (\\texttt{propext}, "
            "\\texttt{Classical.choice}, \\texttt{Quot.sound}) or no axioms."
        )
    elif axiom_status == "forbidden":
        axiom_item = (
            "Axiom audit: FAILED — forbidden axiom(s) detected including "
            "\\texttt{sorryAx}. These results are NOT valid."
        )
    elif axiom_status == "unknown_axioms":
        axiom_item = (
            "Axiom audit: FAILED — unknown axiom(s) detected. "
            "Only the exact allowlist or no axioms qualifies as clean."
        )
    elif axiom_status == "failed":
        axiom_item = (
            "Axiom audit: FAILED — the axiom check could not be completed "
            "or parsed. These results are NOT verified."
        )
    else:  # unknown / not performed
        axiom_item = (
            "Axiom audit: NOT PERFORMED. Run \\texttt{lake env lean} with "
            "\\texttt{\\#print axioms} in WSL Ubuntu to verify."
        )

    # Proof environment text: conditional on actual kernel evidence
    if kernel_status == "passed" and no_sorry_admit_scoped:
        proof_text = (
            "The proof is kernel-checked in Lean 4 (WSL Ubuntu, explicit "
            "checkout path; target file hash and pinned toolchain verified). "
            "See source file \\texttt{{{safe_thm_file}}} "
            "for the complete formal proof."
        )
    elif kernel_status == "passed":
        proof_text = (
            "The kernel build succeeded but the target source file contains "
            "forbidden token(s). This proof is NOT verified. "
            "See source file \\texttt{{{safe_thm_file}}}."
        )
    elif kernel_status == "failed":
        proof_text = (
            "The kernel check FAILED. This proof is NOT verified. "
            "See source file \\texttt{{{safe_thm_file}}}."
        )
    else:  # not_attempted
        proof_text = (
            "The proof is NOT kernel-checked. This result is UNVERIFIED. "
            "See source file \\texttt{{{safe_thm_file}}}."
        )

    license_block = ""
    if safe_license:
        license_block += f"\\noindent\\textbf{{License:}} {safe_license}\\par\n"
    if safe_copyright:
        license_block += f"\\noindent\\textbf{{Copyright:}} {safe_copyright}\\par\n"

    latex = f"""\\documentclass{{amsart}}
\\usepackage{{amsmath, amsthm, amssymb, cleveref}}

\\newtheorem{{theorem}}{{Theorem}}[section]
\\newtheorem{{lemma}}[theorem]{{Lemma}}
\\newtheorem{{corollary}}[theorem]{{Corollary}}
\\newtheorem{{definition}}[theorem]{{Definition}}

\\title{{{safe_title}}}
\\author{{TimFromHCS / HCSMath Research Engine}}
\\date{{{safe_date}}}

\\begin{{document}}
\\maketitle

\\noindent\\textbf{{DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED}}\\par
\\noindent\\textbf{{Stable ID:}} {safe_stable_id} ({safe_stable_id_status})\\par
\\noindent\\textbf{{Verification status:}} {safe_verification_status} (exact target-file propositions only)\\par
\\noindent\\textbf{{Mathlib checkout rev:}} \\texttt{{{safe_mathlib_rev}}} (input {safe_mathlib_input_rev})\\par
\\noindent\\textbf{{Open conjectures:}} {safe_open_conjectures}\\par
\\noindent\\textbf{{Novelty:}} {safe_novelty}\\par
{license_block}

\\section{{Introduction}}
{intro_claim}

\\section{{Formalized Results}}
"""

    for i, thm in enumerate(theorems):
        env_type = "theorem" if i == 0 else "lemma"
        label_name = thm["name"]
        safe_name = escape_text(thm["name"])
        safe_statement = latex_escape(thm["statement"])
        safe_thm_file = escape_text(thm["file"])
        proof_env_text = proof_text.format(safe_thm_file=safe_thm_file)
        latex += f"""
\\begin{{{env_type}}}
\\label{{thm:{label_name}}}
{safe_name}: {safe_statement}
\\end{{{env_type}}}

\\begin{{proof}}
{proof_env_text}
\\end{{proof}}
"""

    # Reproducibility section with truthful, scoped commands
    repro_lines = [
        "\\section{Reproducibility}",
        "\\begin{itemize}",
        f"  \\item Source file: \\texttt{{{safe_file}}}",
        f"  \\item Build: \\texttt{{lake build {safe_module}}} (in WSL Ubuntu)",
        f"  \\item Toolchain: Lean {PINNED_LEAN_VERSION} (pinned, WSL Ubuntu)",
        f"  \\item {kernel_item}",
        f"  \\item {scan_item}",
        f"  \\item {axiom_item}",
        f"  \\item Git commit: \\texttt{{{safe_commit}}}",
        f"  \\item Generated: {safe_date} by \\texttt{{scripts/generate_proof_paper.py}} v{GENERATOR_VERSION}",
    ]
    if kernel_command:
        # Use text mode rather than \\verb: escaping inside \\verb would
        # print backslashes literally and corrupt shell commands such as
        # `&&`, `$HOME`, and `2>&1`.
        repro_lines.append(
            f"  \\item Kernel command: \\texttt{{{escape_text(kernel_command)}}}"
        )
    # Add verification scope limitation
    repro_lines.append(
        "  \\item \\textbf{Scope:} Verification is limited to the single "
        "target source file. This paper does NOT claim whole-project "
        "verification."
    )
    repro_lines.extend([
        "\\end{itemize}",
        "",
        "\\end{document}",
    ])
    latex += "\n".join(repro_lines) + "\n"

    output_dir.mkdir(parents=True, exist_ok=True)
    tex_path = output_dir / f"{module_name}.tex"
    tex_path.write_text(latex, encoding="utf-8")
    return tex_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lean_file", type=Path, help="Path to Lean file")
    parser.add_argument(
        "--out", type=Path, default=ROOT / "publication" / "papers",
        help="Output directory for .tex files",
    )
    parser.add_argument(
        "--no-kernel-check", action="store_true",
        help="Skip kernel verification (mark as not_attempted)",
    )
    parser.add_argument(
        "--date", type=str, default=None,
        help="Override date (ISO 8601 YYYY-MM-DD). Default: git commit date. "
             "If unavailable, records 'unknown'.",
    )
    parser.add_argument(
        "--stable-id", type=str, default=None,
        help="Optional stable publication ID (HCSMATH-YYYY-NNNN).",
    )
    parser.add_argument(
        "--stable-id-status", choices=("proposed", "assigned"), default="proposed",
        help="Status of --stable-id (default: proposed; index assignment is separate).",
    )
    parser.add_argument(
        "--index-path", type=Path, default=None,
        help="Optional alternate publication index path for the stable-ID guard.",
    )
    parser.add_argument(
        "--open-conjecture", action="append", default=[],
        help="Open conjecture to state in the standalone paper (repeatable).",
    )
    parser.add_argument(
        "--novelty-status", choices=("none", "unverified"), default="none",
        help="Novelty claim status (default: none — no novelty claimed).",
    )
    parser.add_argument(
        "--license", dest="license_name", type=str, default=None,
        help="Optional license name for the standalone paper.",
    )
    parser.add_argument(
        "--copyright", dest="copyright_notice", type=str, default=None,
        help="Optional copyright notice for the standalone paper.",
    )
    parser.add_argument(
        "--wsl-dist", type=str, default="Ubuntu",
        help="WSL distribution name (default: Ubuntu)",
    )
    parser.add_argument(
        "--wsl-lean-path", type=str, default=None,
        help="EXACT path to a CLEAN Lean checkout INSIDE WSL. "
             "REQUIRED for kernel verification. No default — the known-dirty "
             "/home/tim/hcsmath-current/lean is FORBIDDEN. "
             "The target file must match the Windows source (SHA-256) and "
             f"the toolchain must be pinned Lean {PINNED_LEAN_VERSION}.",
    )
    args = parser.parse_args()

    lean_file = args.lean_file
    if not lean_file.is_file():
        print(f"Error: file not found: {lean_file}", file=sys.stderr)
        return 1
    if args.stable_id and not validate_stable_id(args.stable_id):
        print(
            f"Error: invalid stable ID {args.stable_id!r}; "
            "expected HCSMATH-YYYY-NNNN",
            file=sys.stderr,
        )
        return 2
    index_display = str(args.index_path) if args.index_path else "PUBLICATION_INDEX.md"
    if not is_canonical_index(args.index_path) and args.stable_id_status == "assigned":
        print(
            "WARNING: --index-path is non-canonical; 'assigned' is only valid "
            "for test/custom index use",
            file=sys.stderr,
        )
    if args.stable_id and args.stable_id_status == "assigned":
        row_count = stable_id_index_row_count(args.stable_id, args.index_path)
        if row_count != 1:
            if row_count == 0:
                detail = f"no row in {index_display}"
            else:
                detail = f"duplicate rows in {index_display} (count={row_count})"
            print(
                f"Error: stable ID {args.stable_id!r} is marked 'assigned' but has "
                f"{detail}; use 'proposed' or add exactly one index row first",
                file=sys.stderr,
            )
            return 2

    print(f"Generating paper for: {lean_file}")

    # Extract theorems
    theorems = extract_theorems(lean_file)
    if not theorems:
        print(f"Warning: no theorems found in {lean_file}")
        return 1
    print(f"Found {len(theorems)} theorem(s)")

    # Token scan for sorry/admit (LIMITED TO TARGET FILE ONLY)
    print("Scanning target file for forbidden tokens (sorry/admit)...")
    token_clean, token_found = scan_for_forbidden_tokens(lean_file)
    if token_clean:
        print("  Token scan: CLEAN (target file only)")
    else:
        print(f"  Token scan: FAILED (target file, found: {token_found})",
              file=sys.stderr)

    # Resolve metadata
    commit = get_git_commit()
    date = args.date or get_git_date()
    worktree_status = get_worktree_status()
    file_head_status = get_file_head_status(lean_file)
    mathlib_checkout = get_mathlib_checkout()
    stable_id = args.stable_id or "unassigned"
    stable_id_status = args.stable_id_status if args.stable_id else "unassigned"

    # Kernel check (WSL Ubuntu only, explicit clean path required)
    kernel_status = "not_attempted"
    kernel_command = ""
    kernel_evidence: dict = {}
    if not args.no_kernel_check:
        if args.wsl_lean_path is None:
            print("  Kernel check: NOT ATTEMPTED "
                  "(--wsl-lean-path is required for kernel verification)")
            kernel_status = "not_attempted"
        else:
            print(f"Checking kernel build in WSL {args.wsl_dist}...")
            ok, msg, cmd, kernel_evidence = check_kernel_wsl(
                lean_file, args.wsl_dist, args.wsl_lean_path,
            )
            kernel_command = cmd
            if ok:
                kernel_status = "passed"
                print(f"  {msg}")
            elif msg.startswith("not_attempted"):
                kernel_status = "not_attempted"
                print(f"  {msg} (continuing with unverified status)")
            else:
                kernel_status = "failed"
                print(f"  WARNING: {msg}", file=sys.stderr)
    else:
        print("Skipping kernel check (--no-kernel-check)")

    # Axiom check (only if kernel passed, WSL only)
    axiom_status = "unknown"
    if kernel_status == "passed":
        print("Checking axioms in WSL...")
        all_clean = True
        for thm in theorems:
            ok, axioms, _ = check_axioms_wsl(
                lean_file, thm["name"], args.wsl_dist, args.wsl_lean_path,
            )
            if not ok:
                all_clean = False
                axiom_status = "failed"
                print(f"  WARNING: axiom check failed for {thm['name']}",
                      file=sys.stderr)
                break
            is_clean, problematic, status = validate_axioms(axioms)
            if not is_clean:
                all_clean = False
                axiom_status = status
                print(f"  ERROR: {status} axioms in {thm['name']}: {problematic}",
                      file=sys.stderr)
                break
        if all_clean:
            axiom_status = "clean"
            print("  Axiom audit: clean")
    else:
        print("  Axiom audit: skipped (kernel check did not pass)")

    verification_status = map_verification_status(
        kernel_status, token_clean, axiom_status,
    )

    # Generate LaTeX
    print("Generating LaTeX...")
    tex_path = generate_latex(
        theorems, lean_file, args.out,
        date=date,
        commit=commit,
        kernel_status=kernel_status,
        kernel_command=kernel_command,
        axiom_status=axiom_status,
        token_scan_clean=token_clean,
        token_scan_found=token_found,
        kernel_evidence=kernel_evidence,
        stable_id=stable_id,
        stable_id_status=stable_id_status,
        mathlib_checkout=mathlib_checkout,
        verification_status=verification_status,
        open_conjectures=args.open_conjecture,
        novelty_status=args.novelty_status,
        license_name=args.license_name,
        copyright_notice=args.copyright_notice,
    )
    print(f"  Output: {tex_path}")

    # Generate metadata JSON with truthful status and scope
    metadata = {
        "lean_file": str(lean_file),
        "module": f"HCSMath.{lean_file.stem}",
        "stable_id": stable_id,
        "stable_id_status": stable_id_status,
        "publication_index": (
            str(args.index_path) if args.index_path else "PUBLICATION_INDEX.md"
        ),
        "index_is_canonical": is_canonical_index(args.index_path),
        "publication_status": "DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED",
        "verification_status": verification_status,
        "mathlib_checkout": mathlib_checkout,
        "open_conjectures": args.open_conjecture,
        "novelty_claim": args.novelty_status,
        "license": args.license_name,
        "copyright": args.copyright_notice,
        "theorems": [t["name"] for t in theorems],
        "kernel_check": kernel_status,
        "axiom_audit": axiom_status,
        "token_scan": {
            "scope": "target_file_only",
            "status": "clean" if token_clean else f"found: {token_found}",
        },
        "verification_scope": "single_target_file_only",
        "git_commit": commit,
        "generated_date": date,
        "worktree_status": worktree_status,
        "file_head_status": file_head_status,
        "kernel_evidence": kernel_evidence,
        "generated_by": f"scripts/generate_proof_paper.py v{GENERATOR_VERSION}",
        "generator_version": GENERATOR_VERSION,
        "pinned_lean_version": PINNED_LEAN_VERSION,
        "wsl_dist": args.wsl_dist if (not args.no_kernel_check and args.wsl_lean_path) else None,
        "wsl_lean_path": args.wsl_lean_path if (not args.no_kernel_check and args.wsl_lean_path) else None,
    }
    meta_path = tex_path.with_suffix(".json")
    meta_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"  Metadata: {meta_path}")

    print("\nPaper generation complete!")
    print(f"  LaTeX: {tex_path}")
    print(f"  Kernel status: {kernel_status}")
    print(f"  Token scan (target file only): {'clean' if token_clean else f'FAILED: {token_found}'}")
    print(f"  Axiom status: {axiom_status}")
    print(f"  Verification status: {verification_status}")
    print(f"  Verification scope: single target file only")
    print(f"  Next: compile with pdflatex {tex_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
