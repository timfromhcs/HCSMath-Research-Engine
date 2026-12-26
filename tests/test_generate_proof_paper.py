"""Regression tests for scripts/generate_proof_paper.py hardening (Q-V17-53).

Final round — covers all coordinator review issues:
1. sorryAx never in ALLOWED_AXIOMS
2. LaTeX escaping
3. Kernel checks run ONLY in WSL Ubuntu via EXPLICIT clean path
   (no default, no known-dirty paths, file hash + toolchain verification)
4. Deterministic dates ('unknown' fallback, never current date)
5. Truthful conditional proof text
6. Token scan LIMITED TO TARGET FILE (not whole project)
7. Strict axiom validation (unknown axioms prevent clean)
8. check_axioms_wsl checks write return code, uses unique filenames
9. Dirty-worktree/file-hash status in metadata
10. Verification scope honestly limited to single target file
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Add scripts/ to path for import
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import generate_proof_paper as gpp  # noqa: E402


class TestAxiomAllowlist(unittest.TestCase):
    """sorryAx must NEVER be in ALLOWED_AXIOMS (AGENTS.md hard rule 1)."""

    def test_sorryAx_not_in_allowed(self) -> None:
        self.assertNotIn("sorryAx", gpp.ALLOWED_AXIOMS)

    def test_sorryAx_in_forbidden(self) -> None:
        self.assertIn("sorryAx", gpp.FORBIDDEN_AXIOMS)

    def test_allowed_axioms_are_standard(self) -> None:
        expected = {"propext", "Classical.choice", "Quot.sound"}
        self.assertEqual(gpp.ALLOWED_AXIOMS, expected)


class TestValidateAxiomsStrict(unittest.TestCase):
    """validate_axioms must ONLY accept exact allowlist or empty."""

    def test_empty_axioms_is_clean(self) -> None:
        is_clean, problematic, status = gpp.validate_axioms([])
        self.assertTrue(is_clean)
        self.assertEqual(status, "clean")

    def test_exact_allowlist_is_clean(self) -> None:
        is_clean, _, status = gpp.validate_axioms(
            ["propext", "Classical.choice", "Quot.sound"])
        self.assertTrue(is_clean)
        self.assertEqual(status, "clean")

    def test_sorryAx_is_forbidden(self) -> None:
        is_clean, problematic, status = gpp.validate_axioms(["sorryAx"])
        self.assertFalse(is_clean)
        self.assertIn("sorryAx", problematic)
        self.assertEqual(status, "forbidden")

    def test_unknown_axiom_prevents_clean(self) -> None:
        is_clean, problematic, status = gpp.validate_axioms(
            ["propext", "SomeUnknownAxion"])
        self.assertFalse(is_clean)
        self.assertIn("SomeUnknownAxion", problematic)
        self.assertEqual(status, "unknown_axioms")


class TestTokenScanScoped(unittest.TestCase):
    """Token scan is LIMITED TO THE TARGET FILE (coordinator requirement)."""

    def test_clean_file_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            lean_file = Path(tmpdir) / "Test.lean"
            lean_file.write_text(
                "theorem test_thm : 1 + 1 = 2 := by\n  rfl\n",
                encoding="utf-8",
            )
            clean, found = gpp.scan_for_forbidden_tokens(lean_file)
            self.assertTrue(clean)
            self.assertEqual(found, [])

    def test_sorry_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            lean_file = Path(tmpdir) / "Test.lean"
            lean_file.write_text(
                "theorem test_thm : 1 + 1 = 2 := by\n  sorry\n",
                encoding="utf-8",
            )
            clean, found = gpp.scan_for_forbidden_tokens(lean_file)
            self.assertFalse(clean)
            self.assertIn("sorry", found)

    def test_admit_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            lean_file = Path(tmpdir) / "Test.lean"
            lean_file.write_text(
                "theorem test_thm : 1 + 1 = 2 := by\n  admit\n",
                encoding="utf-8",
            )
            clean, found = gpp.scan_for_forbidden_tokens(lean_file)
            self.assertFalse(clean)
            self.assertIn("admit", found)

    def test_word_boundary_avoids_false_positive(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            lean_file = Path(tmpdir) / "Test.lean"
            lean_file.write_text("defsorry_value : Nat := 42\n",
                                 encoding="utf-8")
            clean, found = gpp.scan_for_forbidden_tokens(lean_file)
            self.assertTrue(clean)


class TestWslPathValidation(unittest.TestCase):
    """WSL path must be explicit and not a known-dirty path (issue #1)."""

    def test_forbidden_paths_rejected(self) -> None:
        for forbidden in gpp.FORBIDDEN_WSL_PATHS:
            valid, msg = gpp.validate_wsl_lean_path(forbidden)
            self.assertFalse(valid, f"Path {forbidden} should be rejected")
            self.assertIn("known-dirty", msg)

    def test_empty_path_rejected(self) -> None:
        valid, msg = gpp.validate_wsl_lean_path("")
        self.assertFalse(valid)
        self.assertIn("required", msg)

    def test_none_path_rejected(self) -> None:
        valid, msg = gpp.validate_wsl_lean_path(None)  # type: ignore
        self.assertFalse(valid)

    def test_explicit_clean_path_accepted(self) -> None:
        valid, msg = gpp.validate_wsl_lean_path(
            "/home/tim/hcsmath-verify-96b2048/lean")
        self.assertTrue(valid)

    def test_no_default_wsl_lean_path(self) -> None:
        """The CLI must not have a default for --wsl-lean-path."""
        import inspect
        src = inspect.getsource(gpp.main)
        # The argparse default should be None, not a path
        self.assertIn('"--wsl-lean-path", type=str, default=None', src)
        # And the old default should NOT be present
        self.assertNotIn('default="/home/tim/hcsmath-current/lean"', src)

    def test_forbidden_wsl_paths_constant_exists(self) -> None:
        self.assertIn("/home/tim/hcsmath-current/lean",
                      gpp.FORBIDDEN_WSL_PATHS)


class TestPinnedToolchain(unittest.TestCase):
    """Lean toolchain must be verified as pinned 4.37.1 (issue #1; adopted Q-V21-4)."""

    def test_pinned_version_constant(self) -> None:
        self.assertEqual(gpp.PINNED_LEAN_VERSION, "4.37.1")

    def test_real_elan_toolchain_string_is_normalized(self) -> None:
        from unittest.mock import patch

        with patch("generate_proof_paper.subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = "leanprover/lean4:v4.36.0\n"
            run.return_value.stderr = ""
            ok, version = gpp.get_wsl_lean_version(
                "Ubuntu", "/exact/clean/lean")
        self.assertTrue(ok)
        self.assertEqual(version, "4.36.0")

    def test_check_kernel_wsl_checks_toolchain(self) -> None:
        """check_kernel_wsl must verify toolchain before building."""
        import inspect
        src = inspect.getsource(gpp.check_kernel_wsl)
        self.assertIn("get_wsl_lean_version", src)
        self.assertIn("PINNED_LEAN_VERSION", src)

    def test_verify_wsl_file_matches_exists(self) -> None:
        """File hash verification between Windows and WSL must exist."""
        self.assertTrue(hasattr(gpp, "verify_wsl_file_matches"))

    def test_check_kernel_wsl_verifies_file_match(self) -> None:
        import inspect
        src = inspect.getsource(gpp.check_kernel_wsl)
        self.assertIn("verify_wsl_file_matches", src)
        self.assertIn("file_match", src)


class TestQualifiedTheoremNames(unittest.TestCase):
    """#print axioms must use Lean namespaces, not module names."""

    def test_hcsmath_namespace(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "GoldbachExtended1400.lean"
            path.write_text(
                "namespace HCSMath\ntheorem goldbach_test : True := by trivial\nend HCSMath\n",
                encoding="utf-8",
            )
            self.assertEqual(
                gpp.qualified_theorem_name(path, "goldbach_test"),
                "HCSMath.goldbach_test",
            )

    def test_nested_namespace(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "Erdos406General.lean"
            path.write_text(
                "namespace HCSMath.Erdos406General\n"
                "theorem cleanPow2_test : True := by trivial\n"
                "end HCSMath.Erdos406General\n",
                encoding="utf-8",
            )
            self.assertEqual(
                gpp.qualified_theorem_name(path, "cleanPow2_test"),
                "HCSMath.Erdos406General.cleanPow2_test",
            )

    def test_unqualified_declaration(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "Plain.lean"
            path.write_text("theorem plain_test : True := by trivial\n", encoding="utf-8")
            self.assertEqual(gpp.qualified_theorem_name(path, "plain_test"), "plain_test")

    def test_axiom_check_uses_qualified_name(self) -> None:
        import inspect

        source = inspect.getsource(gpp.check_axioms_wsl)
        self.assertIn("qualified_theorem_name(lean_file, theorem_name)", source)
        self.assertNotIn("{module}.{theorem_name}", source)


class TestCheckAxiomsWslRobustness(unittest.TestCase):
    """check_axioms_wsl must check write return code and use unique names
    (coordinator issue #2)."""

    def test_uses_unique_filename(self) -> None:
        import inspect
        src = inspect.getsource(gpp.check_axioms_wsl)
        self.assertIn("uuid", src)
        self.assertIn("uuid4", src)

    def test_checks_write_return_code(self) -> None:
        import inspect
        src = inspect.getsource(gpp.check_axioms_wsl)
        self.assertIn("write_result.returncode", src)
        self.assertIn("!= 0", src)

    def test_cleanup_function_exists(self) -> None:
        self.assertTrue(hasattr(gpp, "_cleanup_wsl_file"))

    def test_cleanup_called_on_all_paths(self) -> None:
        import inspect
        src = inspect.getsource(gpp.check_axioms_wsl)
        # Cleanup should be called in success, parse error, and exception paths
        cleanup_count = src.count("_cleanup_wsl_file")
        self.assertGreaterEqual(cleanup_count, 3,
                                "Cleanup should be called on all paths")


class TestDeterministicDate(unittest.TestCase):
    """Deterministic dates: 'unknown' fallback, never current date."""

    def test_get_git_date_returns_iso_or_unknown(self) -> None:
        date = gpp.get_git_date()
        self.assertTrue(
            date == "unknown" or re.match(r"^\d{4}-\d{2}-\d{2}$", date),
            f"Expected ISO date or 'unknown', got: {date}"
        )

    def test_get_git_date_no_datetime_now_fallback(self) -> None:
        import inspect
        src = inspect.getsource(gpp.get_git_date)
        self.assertEqual(src.count("datetime.now"), 0,
                         "Must not use datetime.now() as fallback")
        self.assertIn('"unknown"', src)

    def test_no_today_in_generate_latex(self) -> None:
        import inspect
        src = inspect.getsource(gpp.generate_latex)
        self.assertNotIn("\\\\today", src)


class TestTruthfulProofText(unittest.TestCase):
    """Proof text must be conditional on actual evidence."""

    def _make_theorems(self) -> list[dict]:
        return [{
            "name": "test_theorem",
            "kind": "theorem",
            "statement": "x : ℝ) (hx : -1 ≤ x) : (1 + x) ^ n ≥ 1 + n * x",
            "file": "lean/HCSMath/Test.lean",
        }]

    def _generate(self, kernel_status: str, token_clean: bool = True) -> str:
        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir)
            tex_path = gpp.generate_latex(
                self._make_theorems(),
                Path("lean/HCSMath/Test.lean"),
                out,
                date="2026-12-24",
                commit="abc123",
                kernel_status=kernel_status,
                kernel_command="",
                axiom_status="unknown",
                token_scan_clean=token_clean,
                token_scan_found=[] if token_clean else ["sorry"],
                kernel_evidence={},
            )
            return tex_path.read_text(encoding="utf-8")

    def test_passed_and_clean_says_kernel_checked(self) -> None:
        content = self._generate("passed", token_clean=True)
        self.assertIn("kernel-checked in Lean 4", content)
        self.assertNotIn("verified clean checkout", content)

    def test_passed_but_token_failed_says_not_verified(self) -> None:
        content = self._generate("passed", token_clean=False)
        self.assertIn("NOT verified", content)
        self.assertNotIn("kernel-checked in Lean 4", content)

    def test_failed_says_not_verified(self) -> None:
        content = self._generate("failed", token_clean=True)
        self.assertIn("NOT verified", content)

    def test_not_attempted_says_unverified(self) -> None:
        content = self._generate("not_attempted", token_clean=True)
        self.assertIn("NOT kernel-checked", content)
        self.assertIn("UNVERIFIED", content)


class TestVerificationScopeHonesty(unittest.TestCase):
    """Verification scope must be honestly limited to single target file."""

    def _generate(self) -> str:
        theorems = [{
            "name": "test_theorem",
            "kind": "theorem",
            "statement": "1 = 1",
            "file": "lean/HCSMath/Test.lean",
        }]
        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir)
            tex_path = gpp.generate_latex(
                theorems,
                Path("lean/HCSMath/Test.lean"),
                out,
                date="2026-12-24",
                commit="abc123",
                kernel_status="not_attempted",
                kernel_command="",
                axiom_status="unknown",
                token_scan_clean=True,
                token_scan_found=[],
                kernel_evidence={},
            )
            return tex_path.read_text(encoding="utf-8")

    def test_scope_limitation_in_latex(self) -> None:
        content = self._generate()
        self.assertIn("Scope:", content)
        self.assertIn("single", content.lower())
        self.assertIn("does NOT claim whole-project", content)

    def test_token_scan_scoped_to_target_file(self) -> None:
        content = self._generate()
        self.assertIn("target file only", content.lower())

    def test_intro_claim_mentions_scope(self) -> None:
        content = self._generate()
        # The intro should mention the scope limitation
        self.assertIn("SCOPED TO THE SINGLE SOURCE FILE", content)


class TestMetadataHonesty(unittest.TestCase):
    """Metadata must include dirty-worktree and file-hash status."""

    def test_get_worktree_status_returns_dict(self) -> None:
        status = gpp.get_worktree_status()
        self.assertIn("dirty", status)
        self.assertIn("detail", status)
        self.assertIsInstance(status["dirty"], bool)

    def test_get_file_head_status_returns_dict(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            lean_file = Path(tmpdir) / "Test.lean"
            lean_file.write_text("theorem t : True := by trivial\n",
                                 encoding="utf-8")
            status = gpp.get_file_head_status(lean_file)
            self.assertIn("matches_head", status)
            self.assertIn("sha256", status)
            self.assertIn("detail", status)

    def test_crlf_worktree_file_matches_head(self) -> None:
        status = gpp.get_file_head_status(
            Path("lean/HCSMath/GoldbachExtended1400.lean")
        )
        self.assertTrue(status["matches_head"], status)
        self.assertEqual(status["detail"], "matches HEAD")

    def test_sha256_file_function(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            f = Path(tmpdir) / "test.txt"
            f.write_text("hello", encoding="utf-8")
            h = gpp.sha256_file(f)
            self.assertEqual(len(h), 64)  # SHA-256 hex length

    def test_metadata_structure_in_main(self) -> None:
        """The metadata dict in main() must include honesty fields."""
        import inspect
        src = inspect.getsource(gpp.main)
        self.assertIn("worktree_status", src)
        self.assertIn("file_head_status", src)
        self.assertIn("verification_scope", src)
        self.assertIn("token_scan", src)
        self.assertIn("kernel_evidence", src)
        self.assertIn("single_target_file_only", src)
        self.assertIn("target_file_only", src)


class TestNoNativeWindowsLake(unittest.TestCase):
    """No native Windows lake execution ever."""

    def test_no_native_lake_invocation(self) -> None:
        source = Path(gpp.__file__).read_text(encoding="utf-8")
        self.assertNotIn("shutil.which(\"lake\")", source)
        self.assertNotIn(".elan/bin/lake", source)
        self.assertNotIn("resolve_lean_dir", source)
        self.assertNotIn("_find_lake", source)

    def test_wsl_only_functions_exist(self) -> None:
        self.assertTrue(hasattr(gpp, "check_kernel_wsl"))
        self.assertTrue(hasattr(gpp, "check_axioms_wsl"))
        self.assertTrue(hasattr(gpp, "check_wsl_ubuntu_available"))


class TestLatexEscaping(unittest.TestCase):
    """LaTeX special characters must be escaped."""

    def test_escapes_unicode_mathbb(self) -> None:
        self.assertIn(r"\mathbb{R}", gpp.latex_escape("x : ℝ"))

    def test_escapes_unicode_leq(self) -> None:
        self.assertIn(r"\leq", gpp.latex_escape("a ≤ b"))

    def test_escapes_braces(self) -> None:
        result = gpp.latex_escape("{x}")
        self.assertIn(r"\{", result)
        self.assertIn(r"\}", result)

    def test_escapes_dollar(self) -> None:
        self.assertIn(r"\$", gpp.latex_escape("cost $5"))

    def test_wraps_in_math_mode(self) -> None:
        result = gpp.latex_escape("a + b")
        self.assertTrue(result.startswith("$"))
        self.assertTrue(result.endswith("$"))

    def test_escape_text_escapes_underscore(self) -> None:
        self.assertIn(r"\_", gpp.escape_text("my_file"))


class TestExtractTheorems(unittest.TestCase):
    """Theorem extraction from Lean files."""

    def test_extracts_theorem(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            f = Path(tmpdir) / "Test.lean"
            f.write_text("theorem t : 1 = 1 := by rfl\n", encoding="utf-8")
            theorems = gpp.extract_theorems(f)
            self.assertEqual(len(theorems), 1)
            self.assertEqual(theorems[0]["name"], "t")

    def test_extracts_lemma(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            f = Path(tmpdir) / "Test.lean"
            f.write_text("lemma l : True := by trivial\n", encoding="utf-8")
            theorems = gpp.extract_theorems(f)
            self.assertEqual(len(theorems), 1)
            self.assertEqual(theorems[0]["kind"], "lemma")

    def test_no_theorems_returns_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            f = Path(tmpdir) / "Test.lean"
            f.write_text("def x := 1\n", encoding="utf-8")
            self.assertEqual(gpp.extract_theorems(f), [])


class TestBundleMetadataV41(unittest.TestCase):
    """Q-V17-53 bundle disposition: v4.1.0 metadata and standalone labels."""

    def test_map_verification_status_formally_verified(self) -> None:
        self.assertEqual(
            gpp.map_verification_status("passed", True, "clean"),
            "formally_verified",
        )

    def test_map_verification_status_pending(self) -> None:
        self.assertEqual(
            gpp.map_verification_status("passed", True, "unknown"),
            "pending_verification",
        )
        self.assertEqual(
            gpp.map_verification_status("not_attempted", True, "unknown"),
            "pending_verification",
        )

    def test_map_verification_status_claimed_unverified(self) -> None:
        self.assertEqual(
            gpp.map_verification_status("failed", True, "clean"),
            "claimed / unverified",
        )
        self.assertEqual(
            gpp.map_verification_status("passed", False, "clean"),
            "claimed / unverified",
        )
        self.assertEqual(
            gpp.map_verification_status("passed", True, "forbidden"),
            "claimed / unverified",
        )
        self.assertEqual(
            gpp.map_verification_status("passed", True, "failed"),
            "claimed / unverified",
        )
        self.assertEqual(
            gpp.map_verification_status("passed", True, "unknown_axioms"),
            "claimed / unverified",
        )
        self.assertEqual(
            gpp.map_verification_status("not_attempted", True, "forbidden"),
            "claimed / unverified",
        )

    def test_get_mathlib_checkout_matches_manifest(self) -> None:
        data = json.loads(Path("lean/lake-manifest.json").read_text(encoding="utf-8"))
        expected = next(p for p in data["packages"] if p["name"] == "mathlib")
        self.assertEqual(
            gpp.get_mathlib_checkout(),
            {"rev": expected["rev"], "input_rev": expected["inputRev"]},
        )

    def test_validate_stable_id(self) -> None:
        self.assertTrue(gpp.validate_stable_id("HCSMATH-2026-0013"))
        self.assertFalse(gpp.validate_stable_id("HCSMATH-26-0013"))
        self.assertFalse(gpp.validate_stable_id("unassigned"))
        self.assertTrue(gpp.is_canonical_index(None))
        self.assertTrue(gpp.is_canonical_index(gpp.ROOT / "PUBLICATION_INDEX.md"))
        with tempfile.TemporaryDirectory() as tmpdir:
            self.assertFalse(gpp.is_canonical_index(Path(tmpdir) / "other.md"))
        with tempfile.TemporaryDirectory() as tmpdir:
            index = Path(tmpdir) / "PUBLICATION_INDEX.md"
            index.write_text(
                "| HCSMATH-2026-0013 | 2026-12-24 | P24 | proposed |\n",
                encoding="utf-8",
            )
            self.assertTrue(
                gpp.stable_id_is_indexed("HCSMATH-2026-0013", index)
            )
            self.assertFalse(
                gpp.stable_id_is_indexed("HCSMATH-2026-0014", index)
            )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            lean_file = root / "Test.lean"
            lean_file.write_text(
                "theorem t : True := by trivial\n", encoding="utf-8"
            )
            index = root / "PUBLICATION_INDEX.md"
            index.write_text("", encoding="utf-8")
            cmd = [
                sys.executable, str(Path(gpp.__file__)), str(lean_file),
                "--no-kernel-check", "--stable-id", "HCSMATH-2026-9999",
                "--stable-id-status", "assigned", "--index-path", str(index),
                "--out", str(root),
            ]
            proc = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("HCSMATH-2026-9999", proc.stderr)
            self.assertIn("assigned", proc.stderr)
            self.assertIn(str(index), proc.stderr)
            index.write_text(
                "| HCSMATH-2026-9999 | 2026-12-24 | Test | assigned |\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("WARNING", proc.stderr)
            self.assertIn("non-canonical", proc.stderr)
            metadata = json.loads((root / "Test.json").read_text(encoding="utf-8"))
            self.assertEqual(metadata["stable_id"], "HCSMATH-2026-9999")
            self.assertEqual(metadata["stable_id_status"], "assigned")
            self.assertEqual(metadata["publication_index"], str(index))
            self.assertFalse(metadata["index_is_canonical"])
            index.write_text(
                "| HCSMATH-2026-9999 | 2026-12-24 | Test | assigned |\n"
                "| HCSMATH-2026-9999 | 2026-12-24 | Duplicate | assigned |\n",
                encoding="utf-8",
            )
            self.assertEqual(
                gpp.stable_id_index_row_count("HCSMATH-2026-9999", index), 2
            )
            self.assertFalse(gpp.stable_id_is_indexed("HCSMATH-2026-9999", index))
            proc = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("duplicate", proc.stderr)

    def test_cli_explicit_canonical_index_assigned(self) -> None:
        """An explicit canonical index must not warn in a hermetic CLI run."""
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            script = root / "scripts" / "generate_proof_paper.py"
            script.parent.mkdir()
            script.write_text(
                Path(gpp.__file__).read_text(encoding="utf-8"), encoding="utf-8"
            )
            lean_file = root / "Test.lean"
            lean_file.write_text(
                "theorem t : True := by trivial\n", encoding="utf-8"
            )
            index = root / "PUBLICATION_INDEX.md"
            index.write_text(
                "| HCSMATH-2026-9999 | 2026-12-25 | Test | assigned |\n",
                encoding="utf-8",
            )
            out = root / "out"
            cmd = [
                sys.executable, str(script), str(lean_file),
                "--no-kernel-check", "--date", "2026-12-25",
                "--stable-id", "HCSMATH-2026-9999",
                "--stable-id-status", "assigned", "--index-path", str(index),
                "--out", str(out),
            ]
            proc = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertNotIn("WARNING", proc.stderr)
            self.assertNotIn("non-canonical", proc.stderr)
            metadata = json.loads(
                (out / "Test.json").read_text(encoding="utf-8")
            )
            self.assertTrue(metadata["index_is_canonical"])
            self.assertEqual(metadata["publication_index"], str(index))

    def _generate(self, **overrides) -> str:
        theorems = [{
            "name": "test_theorem",
            "kind": "theorem",
            "statement": "1 = 1",
            "file": "lean/HCSMath/Test.lean",
        }]
        kwargs = {
            "date": "2026-12-24",
            "commit": "abc123",
            "kernel_status": "not_attempted",
            "kernel_command": "",
            "axiom_status": "unknown",
            "token_scan_clean": True,
            "token_scan_found": [],
            "kernel_evidence": {},
        }
        kwargs.update(overrides)
        with tempfile.TemporaryDirectory() as tmpdir:
            tex_path = gpp.generate_latex(
                theorems, Path("lean/HCSMath/Test.lean"), Path(tmpdir), **kwargs
            )
            return tex_path.read_text(encoding="utf-8")

    def test_generate_latex_bundle_fields(self) -> None:
        content = self._generate(
            kernel_status="passed",
            axiom_status="clean",
            stable_id="HCSMATH-2026-0013",
            stable_id_status="proposed",
            mathlib_checkout={"rev": "abc123", "input_rev": "v4.36.0"},
            verification_status="formally_verified",
            open_conjectures=["Goldbach", "twin prime"],
            novelty_status="none",
            license_name="MIT",
            copyright_notice="Copyright (c) 2026 HCSMEDIA / TimFromHCS",
        )
        self.assertIn("DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED", content)
        self.assertIn("HCSMATH-2026-0013", content)
        self.assertIn("proposed", content)
        self.assertIn(r"formally\_verified", content)
        self.assertIn("Goldbach, twin prime", content)
        self.assertIn("no novelty claimed", content)
        self.assertIn("MIT", content)
        self.assertIn("Copyright (c) 2026 HCSMEDIA / TimFromHCS", content)
        self.assertIn("abc123", content)

    def test_generate_latex_defaults_are_honest(self) -> None:
        content = self._generate()
        self.assertIn("unassigned", content)
        self.assertIn(r"pending\_verification", content)
        self.assertIn("unverified", content)
        self.assertIn("no novelty claimed", content)
        failed_axioms = self._generate(axiom_status="failed")
        self.assertIn("Axiom audit: FAILED", failed_axioms)
        self.assertNotIn("Axiom audit: NOT PERFORMED", failed_axioms)

    def test_metadata_structure_v41(self) -> None:
        import inspect
        src = inspect.getsource(gpp.main)
        for key in (
            "stable_id", "stable_id_status", "verification_status",
            "mathlib_checkout", "open_conjectures", "novelty_claim",
            "publication_status", "license", "copyright", "index_is_canonical",
        ):
            self.assertIn(key, src)
        self.assertIn("PUBLICATION_INDEX.md", src)
        self.assertIn("assigned", src)


if __name__ == "__main__":
    unittest.main()
