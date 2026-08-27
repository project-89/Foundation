"""Runtime-boundary controls for the scientific result-publisher suite."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import unittest


REPO_ROOT = Path(__file__).resolve().parents[3]
EXACT_WRAPPER = REPO_ROOT / "experiments/lm_core/run_exact_python.sh"
EXACT_TEST_RUNNER = REPO_ROOT / "ci/run_exact_publisher_unittest.py"


class ScientificResultPublisherRuntimeTests(unittest.TestCase):
    def test_hostile_runtime_identity_cannot_run_publisher_suite(self) -> None:
        probe = (
            "import runpy,sys;"
            "sys.executable=sys.argv[2];"
            "entry=runpy.run_path(sys.argv[1],run_name='publisher_runner_probe');"
            "raise SystemExit(entry['main']([]))"
        )
        completed = subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                "-c",
                probe,
                str(EXACT_TEST_RUNNER),
                str(REPO_ROOT / "hostile-python"),
            ],
            cwd=REPO_ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 42, completed.stderr)
        self.assertIn("authenticated isolated CPython 3.12.11", completed.stderr)

    def test_exact_publisher_suite(self) -> None:
        completed = subprocess.run(
            [str(EXACT_WRAPPER), str(EXACT_TEST_RUNNER)],
            cwd=REPO_ROOT,
            check=False,
        )
        self.assertEqual(completed.returncode, 0)
