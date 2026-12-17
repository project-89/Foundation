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


class VerificationTracks(unittest.TestCase):
    def test_single_domain_changes(self):
        for path in (*tracks.MATH_INPUTS, "Foundation/New.lean", "Tools/GenViews.lean"):
            self.assertEqual(tracks.select([path]), ["math"])
        self.assertEqual(tracks.select(["program/policy.json", "tests/test_foundationctl.py"]), ["governance"])
        self.assertEqual(tracks.select(["experiments/lm_core/organism/model.py"]), ["living-mind"])

    def test_mixed_and_uncertain_changes(self):
        self.assertEqual(tracks.select(["Foundation.lean", "program/events/a.json"]), ["math", "governance"])
        self.assertEqual(tracks.select(["foundationctl"]), ["governance", "living-mind"])
        self.assertEqual(tracks.select(["Tools/OpaqueDefinitionAudit.lean"]), ["math", "living-mind"])
        for paths in ([], ["unknown"], ["ci/check.sh"], ["program/x", ".github/workflows/foundation-ci.yml"]):
            self.assertEqual(tracks.select(paths), list(tracks.TRACKS))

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
        self.assertIn("Tools/GenViews.lean", commands[-2])
        self.assertEqual(commands[-1], ("git", "diff", "--exit-code", "--", *tracks.VIEWS))
        self.assertFalse(any("unittest" in cmd for cmd in commands))

    def test_failed_cache_stops_before_build(self):
        with mock.patch.object(tracks.subprocess, "run") as run:
            run.side_effect = [None, None, subprocess.CalledProcessError(1, "cache")]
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
        self.assertIn('tracks=\'["integration"]\'', workflow)
        for script in ("check", "negative_test", "rung_negative_test", "root_negative_test"):
            self.assertIn(f"if: matrix.track == 'integration'\n        run: bash ci/{script}.sh", workflow)
        self.assertIn("fail-fast: false", workflow)
