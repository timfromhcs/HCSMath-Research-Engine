"""Packaging/web invariants: metadata, honest README/web claims, scripts."""
import json
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _theorem_total() -> int:
    n = 0
    for f in (ROOT / "lean/HCSMath").glob("*.lean"):
        n += len(re.findall(r"^(?:theorem|lemma)\s",
                            f.read_text(encoding="utf-8"), re.M))
    return n


class TestPackaging(unittest.TestCase):
    def test_pyproject_version_matches_VERSION(self):
        data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        version_file = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(data["project"]["version"], version_file)
        self.assertEqual(data["build-system"]["build-backend"],
                         "setuptools.build_meta")
        self.assertIn("hcsmath", data["project"]["scripts"])

    def test_packaging_scripts_exist(self):
        for rel in ["packaging/hcsmath_app.py", "packaging/hcsmath.iss",
                    "packaging/hcsmath.ico", "scripts/build_packaging.ps1",
                    "docs/assets/hcsmath-logo.svg"]:
            self.assertTrue((ROOT / rel).is_file(), rel)
        iss = (ROOT / "packaging/hcsmath.iss").read_text(encoding="utf-8")
        self.assertIn("HCSMath.exe", iss)
        self.assertIn("LicenseFile=..\\LICENSE", iss)
        self.assertIn("CloseApplications=yes", iss)
        self.assertIn("AppMutex=HCSMathResearchEngineMutex", iss)
        self.assertIn("UninstallDisplayIcon=", iss)
        self.assertIn('Name: "de";', iss)

    def test_readme_graphics_match_recount(self):
        for rel in ["docs/graphics/readme-corpus.svg",
                    "docs/graphics/readme-status.svg"]:
            self.assertTrue((ROOT / rel).is_file(), rel)
        data = json.loads((ROOT / "web/data.json").read_text(encoding="utf-8"))
        self.assertEqual(data["theorems_total"], _theorem_total())

    def test_readme_is_honest_about_missing_pieces(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for needle in ["0 claimed solved", "no PyPI release yet",
                       "browser has no Lean kernel", "no Vulkan/CUDA backend"]:
            self.assertIn(needle, readme)

    def test_packaging_workflow_builds_artifacts_only(self):
        wf = (ROOT / ".github/workflows/packaging.yml").read_text(
            encoding="utf-8")
        self.assertIn("upload-artifact", wf)
        self.assertIn("PyInstaller", wf)
        self.assertIn("ISCC", wf)
        self.assertIn("SHA256SUMS", wf)
        self.assertIn("scripts/checksums.py", wf)
        self.assertIn("actions/attest-build-provenance@", wf)
        self.assertIn("attestations: write", wf)
        # artifact-only by design: no credential use, no publishing steps
        self.assertNotIn("secrets.", wf)
        self.assertNotIn("pypa/gh-action-pypi-publish", wf)
        self.assertNotIn("softprops/action-gh-release", wf)

    def test_amgm_file_follows_proof_doc_standard(self):
        from hcsmath.audit import audit_lean_source
        src = (ROOT / "lean/HCSMath/AmGm.lean").read_text(encoding="utf-8")
        self.assertTrue(audit_lean_source(src).ok)
        for needle in ["# Two-variable AM-GM corollaries", "## Main statements",
                       "## References", "## Tags", "/-- **AM-GM, squared form.**",
                       "theorem four_mul_le_add_sq",
                       "theorem ratio_add_ratio_ge_two",
                       "theorem four_mul_le_one_add_sq_mul",
                       "theorem four_div_le_inv_add_inv",
                       "theorem eight_mul_le_prod_add",
                       "theorem add_sq_le_one_add_sq_mul",
                       "theorem sq_div_add_sq_div_ge",
                       "theorem sq_div_add_sq_div_add_sq_div_ge",
                       "theorem sq_sum_three_ge_three_mul_sum_prod",
                       "theorem sq_sum_three_eq_iff",
                       "theorem sq_sum_le_three_mul_sum_sq",
                       "theorem brahmagupta_fibonacci_identity",
                       "theorem three_mul_le_sum_cubes",
                       "theorem sq_arith_mean_le_mean_sq_two",
                       "theorem nesbitt",
                       "theorem geom_mean_le_arith_mean_two",
                       "theorem harmonic_mean_le_geom_mean_two",
                       "theorem cauchy_schwarz_two",
                       "theorem cauchy_schwarz_three",
                       "theorem geom_mean_eq_arith_iff",
                       "theorem arith_le_quadratic_mean_two",
                       "theorem sqrt_add_sqrt_ge_sqrt_add_two",
                       "Titu's lemma (Engel form), two terms",
                       "Nesbitt's inequality",
                       "#print axioms HCSMath.four_mul_le_add_sq"]:
            self.assertIn(needle, src)
        log = (ROOT / "RESEARCH_LOG.md").read_text(encoding="utf-8")
        self.assertIn("Show that a/b + b/a >= 2", log)
        std = (ROOT / "docs/PROOF_DOCUMENTATION.md").read_text(encoding="utf-8")
        self.assertIn("Mathlib", std)

    def test_repl_smoke_job_pins_toolchain_matching_repl(self):
        wf = (ROOT / ".github/workflows/packaging.yml").read_text(
            encoding="utf-8")
        self.assertIn("repl-smoke", wf)
        self.assertIn("1b9fdf8ab81e52ba8651207c07e405129de2ffbe", wf)
        self.assertIn("scripts/repl_smoke.py", wf)
        smoke = (ROOT / "scripts/repl_smoke.py").read_text(encoding="utf-8")
        self.assertIn("repl_probe", smoke)
        self.assertIn("formally verified", smoke)  # honesty note present

    def test_web_smoke_job_runs_committed_bundle(self):
        wf = (ROOT / ".github/workflows/packaging.yml").read_text(
            encoding="utf-8")
        self.assertIn("web-smoke", wf)
        self.assertIn("pyodide@314.0.8", wf)
        self.assertIn("node web/smoke.mjs", wf)
        self.assertTrue((ROOT / "web/smoke.mjs").is_file())

    def test_ci_runs_leanchecker_replay(self):
        ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn('lake env leanchecker "HCSMath.$m"', ci)
        self.assertIn("LEAN_NUM_THREADS", ci)

    def test_web_demo_never_claims_kernel(self):
        page = (ROOT / "web/index.html").read_text(encoding="utf-8")
        self.assertIn("kein Lean-Kernel", page)
        self.assertIn("NOT a proof", page)
        self.assertIn("data.json", page)
        self.assertIn("pyodide/v314.0.8", page)
        self.assertIn("py/modules.json", page)
        self.assertIn("/attempts/tracker", page)

    def test_action_pins_match_verified_dependabot_disposition(self):
        # Q-V17-14: checkout v7.0.1 / setup-node v7.2.0 / upload-artifact
        # v7.0.2 were already on main (their Dependabot branches are
        # obsolete); actions/cache* moved v4 -> v6.1.0 (Dependabot PRs
        # #6/#7/#8, one monorepo SHA for cache, cache/restore, cache/save).
        expected = {
            "actions/checkout": "3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1",
            "actions/setup-node": "8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce # v7.2.0",
            "actions/upload-artifact": "cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2",
            "actions/cache": "55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0",
            "actions/cache/restore": "55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0",
            "actions/cache/save": "55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0",
        }
        seen = {}
        for wf in (ROOT / ".github/workflows").glob("*.yml"):
            for action, pin in re.findall(r"uses: (actions/[\w/-]+)@([0-9a-f]{40} # [^\s]+)", wf.read_text(encoding="utf-8")):
                if action in expected:
                    seen.setdefault(action, set()).add(pin)
        for action, pin in expected.items():
            self.assertEqual(seen.get(action), {pin}, action)

    def test_web_pyodide_loader_is_hash_verified(self):
        # Q-V17-34: the CDN loader must be SHA-384-verified before import;
        # a bare dynamic import of the CDN URL would bypass the pin.
        page = (ROOT / "web/index.html").read_text(encoding="utf-8")
        self.assertIn("PYODIDE_LOADER_SHA384_B64", page)
        self.assertIn("VR+eYp8LZKGhhQ7Nql3TONJIMizM0VRxz87k6V7IyuQHElicjy7ULmkOuB2LFR3b", page)
        self.assertIn("importVerifiedPyodideLoader", page)
        self.assertNotIn("await import(PYODIDE_URL)", page)
        self.assertIn("Trust boundary (Q-V17-34)", page)

    def test_web_engine_copies_match_src(self):
        names = json.loads((ROOT / "web/py/modules.json").read_text(
            encoding="utf-8"))
        src_names = sorted(p.name for p in (ROOT / "src/hcsmath").glob("*.py"))
        self.assertEqual(names, src_names)
        for name in names:
            self.assertEqual(
                (ROOT / "web/py/hcsmath" / name).read_bytes(),
                (ROOT / "src/hcsmath" / name).read_bytes(), name)
        self.assertTrue((ROOT / "web/vercel.json").is_file())
        self.assertTrue((ROOT / "web/favicon.svg").is_file())


if __name__ == "__main__":
    unittest.main()
