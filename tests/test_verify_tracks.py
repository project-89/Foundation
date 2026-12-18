"""Fast routing tests, independent of Lake, the publisher runtime and review state."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ci"))
import verify_tracks as tracks
import check_math_views as views


class VerificationTracks(unittest.TestCase):
    def test_single_domain_changes(self):
        for path in (*tracks.MATH_INPUTS, "Foundation/New.lean", "Tools/GenViews.lean"):
            self.assertEqual(tracks.select([path]), ["math"])
        self.assertEqual(tracks.select(["tests/test_foundationctl.py"]), ["governance"])
        self.assertEqual(tracks.select(["program/policy.json"]), list(tracks.TRACKS))
        self.assertEqual(tracks.select(["experiments/lm_core/organism/model.py"]), ["living-mind"])

    def test_navigation_track_needs_only_standard_python(self):
        self.assertEqual(tracks.select(["README.md", "experiments/registry.json"]), ["organization"])
        for track in ("documentation", "organization"):
            self.assertEqual(tracks.commands(track), [
                (sys.executable, "-I", "-B", "ci/verify_docs.py", track)])
        self.assertEqual(tracks.select(["README.md", "ci/check.sh"]), list(tracks.TRACKS))

    def test_relocated_living_mind_guide_and_certificate_runtime(self):
        for path in ("docs/research/LIVING_MIND.md", "certs/requirements-certs.txt"):
            self.assertEqual(tracks.select([path]), ["living-mind"])

    def test_mixed_and_uncertain_changes(self):
        self.assertEqual(tracks.select(["Foundation.lean", "program/events/a.json"]), ["math", "governance"])
        self.assertEqual(tracks.select(["foundationctl"]), list(tracks.TRACKS))
        self.assertEqual(tracks.select(["Tools/OpaqueDefinitionAudit.lean"]), ["math", "living-mind"])
        for paths in ([], ["unknown"], ["ci/check.sh"], ["program/x", ".github/workflows/foundation-ci.yml"]):
            self.assertEqual(tracks.select(paths), list(tracks.TRACKS))

    def test_proof_handoff_metadata_does_not_start_experiments(self):
        handoff = ["Foundation/New.lean", "Foundation.lean", *tracks.VIEWS,
                   "program/events/decision.json", "generated/program_graph.json",
                   "generated/program_status.md", *tracks.GOVERNANCE_VIEWS]
        self.assertEqual(tracks.select(handoff), ["math", "governance"])
        for change in ("experiments/lm_core/organism/model.py", "program/living_mind/work_registry.json",
                       "experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py"):
            self.assertEqual(tracks.select([*handoff, change]), list(tracks.TRACKS))

    def test_real_git_rename_local_edits_and_unknown_base(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)

            def git(*args):
                subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)

            git("init", "-q")
            git("config", "user.name", "Verification Test")
            git("config", "user.email", "verification@example.invalid")
            (repo / "Foundation.lean").write_text("example")
            (repo / "lean-toolchain").write_text("old")
            git("add", ".")
            git("commit", "-qm", "base")
            git("branch", "base")
            (repo / "program").mkdir()
            git("mv", "Foundation.lean", "program/moved file")
            git("commit", "-qm", "move")
            (repo / "lean-toolchain").write_text("new")
            (repo / "experiments").mkdir()
            (repo / "experiments/new\nfile").touch()
            self.assertEqual(tracks.changed_paths("base", repo), {
                "Foundation.lean", "program/moved file", "lean-toolchain", "experiments/new\nfile",
            })
            with self.assertRaises(subprocess.CalledProcessError):
                tracks.changed_paths("absent", repo)

    def test_math_is_independent_and_checks_regeneration(self):
        commands = tracks.commands("math")
        binaries = {cmd[0] for cmd in commands}
        self.assertEqual(binaries, {"git", "lake", sys.executable})
        self.assertIn(("lake", "--no-cache", "build"), commands)
        self.assertLess(next(i for i, c in enumerate(commands) if "ci/lean_cache.py" in c),
                        commands.index(("lake", "--no-cache", "build")))
        self.assertEqual(commands[-1], ("lake", "env", sys.executable, "-I", "-S", "ci/check_math_views.py"))
        warm = tracks.commands("math", native=True)
        self.assertEqual(warm[:-2], commands[:-1])
        self.assertEqual(warm[-2], ("lake", "--no-cache", "build", "gen_views"))
        self.assertEqual(warm[-1], (*commands[-1], "--native"))
        self.assertEqual(tracks.VIEWS, tuple("generated/" + name for name in views.REPORTS))
        for cmd in warm:
            for unrelated in ("experiments/", "certs/", "unittest", "foundationctl", "researchctl"):
                self.assertNotIn(unrelated, " ".join(cmd))

    def test_compiled_imports_must_cover_the_source_tree(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "Foundation").mkdir()
            (root / "Foundation/Included.lean").touch()
            with mock.patch.object(views.subprocess, "check_output",
                                   return_value="module Foundation.Included\n"):
                views.check_imports(root, root)
                (root / "Foundation/Orphan.lean").touch()
                with self.assertRaisesRegex(SystemExit, "Foundation.Orphan"):
                    views.check_imports(root, root)

    def test_stale_reports_fail_without_writing_to_checkout(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "AXIOM_ALLOWLIST.txt").write_text("propext\n")
            (root / "generated").mkdir()
            for name in views.REPORTS:
                (root / "generated" / name).write_bytes(b"original\n")
            for stale in (*views.REPORTS, None):
                with self.subTest(stale=stale), tempfile.TemporaryDirectory() as tmp:
                    command = [sys.executable, "-I", "-S", "-c",
                               "from pathlib import Path\n"
                               "assert Path('AXIOM_ALLOWLIST.txt').read_text() == 'propext\\n'\n"
                               f"for name in {views.REPORTS!r}:\n"
                               f"    data = b'changed' if name == {stale!r} else b'original\\n'\n"
                               "    (Path('generated') / name).write_bytes(data)"]
                    if stale:
                        with self.assertRaisesRegex(SystemExit, stale):
                            views.check_reports(root, Path(tmp), command)
                    else:
                        views.check_reports(root, Path(tmp), command)
                    for name in views.REPORTS:
                        self.assertEqual((root / "generated" / name).read_bytes(), b"original\n")

    def test_research_tracks_do_not_build_lean(self):
        for track in ("governance", "living-mind"):
            for command in tracks.commands(track):
                self.assertNotIn(command[0], ("lake", "lean"))
                self.assertNotIn("ci/lean_cache.py", command)
        for command in tracks.commands("governance"):
            self.assertNotIn("run_exact_python", " ".join(command))
            self.assertNotIn("ci/run_living_mind_unittest.py", command)
        workflow = (ROOT / ".github/workflows/foundation-ci.yml").read_text()
        self.assertNotIn("cache-dependency-path: certs/requirements-certs.txt", workflow)
        self.assertIn("if: matrix.track == 'living-mind' || matrix.track == 'integration'\n"
                      "        run: python -m pip install --requirement certs/requirements-certs.txt", workflow)

    def test_failed_cache_stops_before_build(self):
        with mock.patch.object(tracks.subprocess, "run") as run:
            run.side_effect = [None, subprocess.CalledProcessError(1, "cache")]
            with self.assertRaises(subprocess.CalledProcessError):
                tracks.run("math")
            self.assertEqual(run.call_args.args[0][-2:], ("ci/lean_cache.py", "verify"))

    def test_track_commands_include_all_positive_suite_certificates(self):
        actual = {cmd[-1] for cmd in tracks.commands("living-mind") if cmd[-1].startswith("certs/")}
        expected = {line.split()[-1] for line in (ROOT / "ci/check.sh").read_text().splitlines()
                    if line.startswith("run_gate ") and " certs/" in line}
        self.assertTrue(expected)
        self.assertEqual(actual, expected)
        self.assertIn("run_exact_python.sh", tracks.commands("living-mind")[0][0])
        self.assertTrue(any("test_foundationctl*.py" in c for c in tracks.commands("governance")))

    def test_plan_is_read_only_json(self):
        out = subprocess.check_output([sys.executable, "-B", "ci/verify_tracks.py", "--track", "math", "--plan"],
                                      cwd=ROOT)
        self.assertEqual(json.loads(out), ["math"])

    def test_integration_keeps_all_four_suites(self):
        workflow = (ROOT / ".github/workflows/foundation-ci.yml").read_text()
        self.assertIn("branches: [main]", workflow)
        self.assertIn('--integration-base "$BEFORE_SHA"', workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn('tracks=\'["integration"]\'', workflow)
        for script in ("check", "negative_test", "rung_negative_test", "root_negative_test"):
            self.assertIn(f"if: matrix.track == 'integration'\n        run: bash ci/{script}.sh", workflow)
        self.assertIn("fail-fast: false", workflow)
