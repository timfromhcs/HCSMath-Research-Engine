"""Packaging/web invariants: metadata, honest README/web claims, scripts."""
import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _theorem_total() -> int:
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from self_audit import count_theorems
    return count_theorems(ROOT)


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
                    "scripts/normalize_inno_inputs.py",
                    "docs/assets/hcsmath-logo.svg"]:
            self.assertTrue((ROOT / rel).is_file(), rel)
        iss = (ROOT / "packaging/hcsmath.iss").read_text(encoding="utf-8")
        self.assertIn("HCSMath.exe", iss)
        self.assertIn("LicenseFile=..\\LICENSE", iss)
        self.assertIn("CloseApplications=yes", iss)
        self.assertIn("AppMutex=HCSMathResearchEngineMutex", iss)
        self.assertIn("UninstallDisplayIcon=", iss)
        self.assertIn('Name: "de";', iss)
        script = (ROOT / "scripts" / "build_packaging.ps1").read_text(
            encoding="utf-8"
        )
        self.assertIn("if (-not $env:SOURCE_DATE_EPOCH)", script)
        self.assertIn("Test-Path $iscc", script)
        self.assertIn('$env:PYTHONHASHSEED = "0"', script)
        self.assertIn("normalize_inno_inputs.py", script)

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
        self.assertIn('PYTHONHASHSEED: "0"', wf)
        self.assertIn("normalize_inno_inputs.py", wf)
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
        self.assertIn("a82fa1a9e4bbfb669e9d2c36dab876dd0aa68b68", wf)
        self.assertIn("Retarget REPL checkout to this repo's toolchain", wf)
        self.assertIn("scripts/repl_smoke.py", wf)
        smoke = (ROOT / "scripts/repl_smoke.py").read_text(encoding="utf-8")
        self.assertIn("repl_probe", smoke)
        self.assertIn("formally verified", smoke)  # honesty note present

    def test_repl_cache_is_split_and_pin_is_single_sourced(self):
        """Q-V17-9/F1/F2: writes are gated and the REPL pin has one source."""
        wf = (ROOT / ".github/workflows/packaging.yml").read_text(
            encoding="utf-8")
        pin = "a82fa1a9e4bbfb669e9d2c36dab876dd0aa68b68"
        self.assertEqual(wf.count(pin), 1)
        self.assertIn("REPL_PIN: " + pin, wf)
        self.assertIn("ref: ${{ env.REPL_PIN }}", wf)
        self.assertIn("uses: actions/cache/restore@", wf)
        self.assertIn("uses: actions/cache/save@", wf)
        self.assertNotIn("uses: actions/cache@", wf)
        self.assertIn("key: ${{ steps.lake-repl-cache.outputs.cache-primary-key }}",
                      wf)
        save = wf.split(
            "name: Save Lake build dirs after successful smoke", 1)[1]
        self.assertIn("success() &&", save)
        self.assertIn("github.event_name == 'push'", save)
        self.assertIn("github.ref == 'refs/heads/main'", save)
        self.assertIn("steps.lake-repl-cache.outputs.cache-hit != 'true'", save)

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
        # Q-V23-4: the RealLean unittest lane must install the pinned toolchain
        # and run the kernel-check tests with Lean on PATH, otherwise the
        # RealLean class in test_kernel_check.py is silently skipped in CI.
        self.assertIn('unittest discover -s tests -p "test_kernel_check.py"', ci)
        # Q-V23-5: the lint job must YAML-validate all workflows in CI.
        self.assertIn("scripts/validate_workflows.py", ci)
        # Q-V23-7: Pages must deploy only after successful CI on main and
        # check out the exact CI head_sha, never an unvalidated moving ref.
        pages = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_run:", pages)
        self.assertIn("github.event.workflow_run.conclusion == 'success'", pages)
        self.assertIn("github.event.workflow_run.event == 'push'", pages)
        self.assertIn("github.event.workflow_run.head_branch == 'main'", pages)
        self.assertIn("github.event.workflow_run.head_sha", pages)
        # Q-V23-8: toolchain and Mathlib pins come from canonical project files.
        self.assertIn("scripts/check_toolchain_pins.py", ci)
        self.assertNotIn("grep -q 'version 4.36.0'", ci)
        self.assertNotIn("grep -q 'fc4f59e577feb1a4956671bc04ac18aaaf8cd842'", ci)
        release = (ROOT / ".github/workflows/auto-release.yml").read_text(encoding="utf-8")
        self.assertNotIn("Mathlib v4.36.0", release)
        self.assertIn("lean/lean-toolchain", release)

    def test_web_demo_never_claims_kernel(self):
        page = (ROOT / "web/index.html").read_text(encoding="utf-8")
        self.assertIn("kein Lean-Kernel", page)
        self.assertIn("NOT a proof", page)
        self.assertIn("data.json", page)
        self.assertIn("pyodide/v314.0.8", page)
        self.assertIn("py/modules.json", page)
        self.assertIn("/attempts/tracker", page)

    def test_web_demo_trust_boundary_cdn_notice(self):
        # Q-V17-34: the page must document the external CDN trust boundary
        # for the Pyodide dynamic import (no SRI possible on import()).
        page = (ROOT / "web/index.html").read_text(encoding="utf-8")
        self.assertIn("Trust boundary", page)
        self.assertIn("cdn.jsdelivr.net", page)
        self.assertIn("no SRI pin", page)
        self.assertIn("fails closed", page)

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


class TestHcsmathAppPortFallback(unittest.TestCase):
    """Q-V17-32: --port 0 / graceful port-in-use fallback in hcsmath_app.py."""

    def test_hcsmath_app_has_port_fallback(self):
        src = (ROOT / "packaging/hcsmath_app.py").read_text(encoding="utf-8")
        # The _start function must catch OSError and fall back to port 0
        self.assertIn("except OSError", src)
        self.assertIn("_OwnedTheoremServer(0, db)", src)
        self.assertIn("falling back to an OS-assigned port", src)
        self.assertIn("listening on http://127.0.0.1:", src)

    def test_hcsmath_app_docstring_mentions_fallback(self):
        src = (ROOT / "packaging/hcsmath_app.py").read_text(encoding="utf-8")
        self.assertIn("--port 0", src)
        self.assertIn("OS-assigned port", src)

    def test_hcsmath_app_start_function_signature(self):
        # _start must still return (server, thread) tuple
        src = (ROOT / "packaging/hcsmath_app.py").read_text(encoding="utf-8")
        self.assertIn("def _start(port: int) -> tuple[ThreadingHTTPServer, threading.Thread]:",
                      src)

    def test_port_fallback_functional(self):
        """Actually bind a port, then verify _start falls back to port 0."""
        import socket
        import sys
        
        # Occupy a port first
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("127.0.0.1", 0))
        sock.listen(1)
        occupied_port = sock.getsockname()[1]
        
        try:
            # Now try to start hcsmath_app on the occupied port — should fall back
            sys.path.insert(0, str(ROOT / "packaging"))
            import hcsmath_app
            server, thread = hcsmath_app._start(occupied_port)
            actual_port = server.server_address[1]
            # The actual port should be different from the occupied one
            self.assertNotEqual(actual_port, occupied_port)
            self.assertGreater(actual_port, 0)
            self.assertFalse(server.theorem_db._closed)
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)
            self.assertTrue(server.theorem_db._closed)
        finally:
            sock.close()
            sys.path.remove(str(ROOT / "packaging"))


    def test_start_failure_paths_close_database(self):
        """Constructor/thread failures and repeated close must not leak the DB."""
        import sqlite3
        import sys
        from unittest.mock import patch

        sys.path.insert(0, str(ROOT / "packaging"))
        try:
            import hcsmath_app

            db_class = hcsmath_app.TheoremDB
            server_class = hcsmath_app._OwnedTheoremServer
            databases = []
            servers = []
            self.addCleanup(lambda: [db.close() for db in databases])
            self.addCleanup(lambda: [server.server_close() for server in servers])

            def make_db():
                db = db_class()
                databases.append(db)
                return db

            def assert_closed(db):
                self.assertTrue(db._closed)
                with self.assertRaises(sqlite3.ProgrammingError):
                    db.conn.execute("SELECT 1")

            with patch.object(hcsmath_app, "TheoremDB", side_effect=make_db), \
                    patch.object(hcsmath_app, "_OwnedTheoremServer",
                                 side_effect=RuntimeError("constructor failed")):
                with self.assertRaisesRegex(RuntimeError, "constructor failed"):
                    hcsmath_app._start(0)
            self.assertEqual(len(databases), 1)
            assert_closed(databases[0])

            # BaseException during construction must also close the owned DB.
            with patch.object(hcsmath_app, "TheoremDB", side_effect=make_db), \
                    patch.object(hcsmath_app, "_OwnedTheoremServer",
                                 side_effect=KeyboardInterrupt("constructor interrupt")):
                with self.assertRaises(KeyboardInterrupt):
                    hcsmath_app._start(0)
            assert_closed(databases[-1])

            # OSError on port 0 and failure of the fallback retry both must
            # close the owned DB instead of leaking it during fallback.
            for port in (0, 8765):
                with self.subTest(port=port):
                    with patch.object(hcsmath_app, "TheoremDB",
                                      side_effect=make_db), \
                            patch.object(hcsmath_app, "_OwnedTheoremServer",
                                         side_effect=OSError("bind failed")):
                        with self.assertRaises(OSError):
                            hcsmath_app._start(port)
                    assert_closed(databases[-1])

            def make_server(port, db):
                server = server_class(port, db)
                servers.append(server)
                return server

            class FailingThread:
                def __init__(self, target, daemon):
                    self.target = target
                    self.daemon = daemon

                def start(self):
                    raise RuntimeError("thread start failed")

            with patch.object(hcsmath_app, "TheoremDB", side_effect=make_db), \
                    patch.object(hcsmath_app, "_OwnedTheoremServer",
                                 side_effect=make_server), \
                    patch.object(hcsmath_app, "threading") as threading_mock:
                threading_mock.Thread = FailingThread
                with self.assertRaisesRegex(RuntimeError, "thread start failed"):
                    hcsmath_app._start(0)
            self.assertEqual(len(servers), 1)
            assert_closed(servers[0].theorem_db)
            servers[0].server_close()  # repeated close is harmless
            assert_closed(servers[0].theorem_db)
            self.assertTrue(all(db._closed for db in databases))
        finally:
            sys.path.remove(str(ROOT / "packaging"))


    def test_server_close_defers_db_close_until_inflight_request_finishes(self):
        """A bounded close must not close SQLite under a live handler."""
        import http.client
        import sqlite3
        import sys
        import threading
        from unittest.mock import patch

        sys.path.insert(0, str(ROOT / "packaging"))
        try:
            import hcsmath_app

            db = hcsmath_app.TheoremDB()
            self.addCleanup(db.close)
            server = hcsmath_app._OwnedTheoremServer(0, db)
            server.shutdown_timeout = 0.05
            serve_thread = threading.Thread(target=server.serve_forever, daemon=True)
            serve_thread.start()
            entered = threading.Event()
            release = threading.Event()
            original_list = db.list
            original_close = db.close
            closed = threading.Event()
            responses = []
            errors = []

            def close_and_signal():
                original_close()
                closed.set()

            def blocked_list(*args, **kwargs):
                # Keep the real synchronized DB method in the request path.
                # RLock is reentrant, so original_list can acquire it again.
                with db._lock:
                    entered.set()
                    if not release.wait(timeout=5):
                        raise RuntimeError("test request was not released")
                    return original_list(*args, **kwargs)

            def fetch():
                connection = http.client.HTTPConnection(
                    "127.0.0.1", server.server_address[1], timeout=5)
                try:
                    connection.request("GET", "/theorems")
                    response = connection.getresponse()
                    responses.append((response.status, response.read()))
                except Exception as exc:  # surface worker failures in main thread
                    errors.append(exc)
                finally:
                    connection.close()

            def cleanup():
                release.set()
                server.shutdown()
                server.server_close()
                serve_thread.join(timeout=5)
                db.close()

            self.addCleanup(cleanup)
            # Establish a real SQLite query before the concurrent request.
            self.assertEqual(db.conn.execute("SELECT 1").fetchone()[0], 1)
            with patch.object(db, "list", side_effect=blocked_list), \
                    patch.object(db, "close", side_effect=close_and_signal):
                client_thread = threading.Thread(target=fetch, daemon=True)
                client_thread.start()
                self.assertTrue(entered.wait(timeout=5))
                server.shutdown()
                close_thread = threading.Thread(target=server.server_close, daemon=True)
                close_thread.start()
                close_thread.join(timeout=2)
                self.assertFalse(close_thread.is_alive(),
                                 "server_close did not honor its bound")
                self.assertFalse(db._closed)
                self.assertFalse(closed.is_set())
                # Do not use conn directly while the synchronized request holds
                # the DB lock; the open flag and close-completion event are the
                # race oracle. The final query below proves the close completed.
                release.set()
                client_thread.join(timeout=5)
                close_thread.join(timeout=5)
                self.assertFalse(client_thread.is_alive())
                self.assertEqual(errors, [])
                self.assertEqual(len(responses), 1)
                self.assertEqual(responses[0][0], 200)
                self.assertTrue(closed.wait(timeout=5),
                                "last handler did not close the owned DB")
                self.assertTrue(db._closed)
                with self.assertRaises(sqlite3.ProgrammingError):
                    db.conn.execute("SELECT 1")
        finally:
            sys.path.remove(str(ROOT / "packaging"))


if __name__ == "__main__":
    unittest.main()
