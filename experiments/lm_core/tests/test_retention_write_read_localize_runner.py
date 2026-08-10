"""Custody tests for the write/read localization runner; no scoring runs."""

from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from experiments.lm_core.adapters import retention_write_read_localize_runner as runner


class StrictInputTests(unittest.TestCase):
    def test_duplicate_key_is_rejected(self) -> None:
        with self.assertRaisesRegex(runner.RunnerError, "duplicate JSON key"):
            runner.strict_json(b'{"a":1,"a":2}\n', "fixture")

    def test_nonfinite_json_is_rejected(self) -> None:
        with self.assertRaisesRegex(runner.RunnerError, "non-finite"):
            runner.strict_json(b'{"a":NaN}\n', "fixture")

    def test_noncanonical_json_is_rejected(self) -> None:
        with self.assertRaisesRegex(runner.RunnerError, "canonical"):
            runner.strict_json(b'{"b": 1, "a": 2}\n', "fixture")


class SurfaceTests(unittest.TestCase):
    def test_cli_has_no_seed_pilot_resume_or_overwrite(self) -> None:
        parser = runner.build_parser()
        for flag in ("--seed", "--pilot", "--resume", "--overwrite"):
            with self.subTest(flag=flag), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    parser.parse_args(["--run", flag, "1"])

    def test_frozen_seed_roles_are_disjoint(self) -> None:
        self.assertNotIn(runner.QUALIFICATION_SEED, runner.SCORING_SEEDS)
        self.assertEqual(len(set(runner.SCORING_SEEDS)), 3)

    def test_source_cohort_contains_runner_and_both_tests(self) -> None:
        self.assertIn(runner.RUNNER_PATH, runner.SOURCE_PATHS)
        self.assertIn(
            "experiments/lm_core/tests/test_retention_write_read_localize.py",
            runner.SOURCE_PATHS,
        )
        self.assertIn(
            "experiments/lm_core/tests/test_retention_write_read_localize_runner.py",
            runner.SOURCE_PATHS,
        )
        self.assertIn(
            "experiments/lm_core/adapters/retention_reader.py", runner.SOURCE_PATHS
        )
        self.assertIn(
            "experiments/lm_core/adapters/u1_substrate_seam.py", runner.SOURCE_PATHS
        )
        self.assertIn("experiments/lm_core/__init__.py", runner.SOURCE_PATHS)
        self.assertIn("experiments/lm_core/adapters/__init__.py", runner.SOURCE_PATHS)

    def test_scientific_cohort_identity_is_deterministic(self) -> None:
        first = runner.scientific_cohort_id()
        second = runner.scientific_cohort_id()
        self.assertEqual(first, second)
        self.assertRegex(first, r"^[0-9a-f]{64}$")


class PublicationTests(unittest.TestCase):
    def test_new_file_is_exclusive_and_exact_mode(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "receipt.json"
            runner._write_new(path, {"ok": True}, 0o444)
            self.assertEqual(path.read_bytes(), b'{"ok":true}\n')
            self.assertEqual(path.stat().st_mode & 0o777, 0o444)
            with self.assertRaises(FileExistsError):
                runner._write_new(path, {"ok": False}, 0o444)

    def test_manifest_writer_refuses_existing_output_before_generation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "manifest.json"
            path.write_text("occupied", encoding="utf-8")
            with self.assertRaisesRegex(runner.RunnerError, "absent frozen path"):
                runner.write_manifest(path)

    def test_output_path_is_external_and_currently_absent_during_build(self) -> None:
        self.assertTrue(runner.OUTPUT_PATH.is_absolute())
        with self.assertRaises(ValueError):
            runner.OUTPUT_PATH.relative_to(runner.ROOT)

    def test_wrong_source_identity_is_rejected(self) -> None:
        commit = runner._git("rev-parse", "HEAD").decode().strip()
        relative = "experiments/lm_core/dev/RETENTION_WRITE_READ_LOCALIZE_1_PREREG.md"
        identity = runner._identity_at(commit, relative)
        identity["sha256"] = "0" * 64
        with self.assertRaisesRegex(runner.RunnerError, "identity drift"):
            runner._validate_identity(identity, commit=commit)

    def test_reused_scoring_output_and_claim_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "official"
            output.mkdir()
            with self.assertRaisesRegex(runner.RunnerError, "absent frozen"):
                runner._require_absent_output(output, output)
            claim = Path(temporary) / "claim.json"
            runner._write_new(claim, {"claimed": True}, 0o444)
            with self.assertRaises(FileExistsError):
                runner._write_new(claim, {"claimed": True}, 0o444)

    def test_unsealed_output_is_rejected_and_exact_seal_passes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "output"
            output.mkdir(mode=0o700)
            path = output / "payload.json"
            path.write_bytes(b'{"ok":true}\n')
            inventory = [
                {
                    "path": "payload.json",
                    "bytes": len(path.read_bytes()),
                    "sha256": runner.sha256_bytes(path.read_bytes()),
                    "mode": "0444",
                }
            ]
            with self.assertRaisesRegex(runner.RunnerError, "sealed output file"):
                runner._validate_sealed_tree(output, inventory)
            os.chmod(path, 0o444)
            os.chmod(output, 0o555)
            try:
                runner._validate_sealed_tree(output, inventory)
            finally:
                os.chmod(output, 0o700)
                os.chmod(path, 0o644)


if __name__ == "__main__":
    unittest.main()
