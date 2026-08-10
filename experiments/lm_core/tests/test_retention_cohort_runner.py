#!/usr/bin/env python3
"""Synthetic-only tests for the one-shot RETENTION cohort runner.

No test invokes the causal seam, and no scoring seed reaches any build path.
The frozen scoring tuple is inspected as data only; execution-gate tests stop
before output ownership or cohort dispatch.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from experiments.lm_core.adapters import retention_cohort_runner as runner
from experiments.lm_core.adapters import retention_causal_seam as seam
from experiments.lm_core.adapters.retention_manifest import build_manifest


OID = "1" * 40
TREE = "2" * 40
DIGEST = "3" * 64
IDENTITY = {
    "path": "experiments/lm_core/dev/synthetic.json",
    "blob": "4" * 40,
    "bytes": 17,
    "sha256": "5" * 64,
}


def qualification() -> dict:
    return {
        "schema_version": 1,
        "kind": runner.QUALIFICATION_KIND,
        "verdict": "PASS",
        "authority": runner.QUALIFICATION_AUTHORITY,
        "actor": "synthetic-qualifier",
        "session_id": "synthetic-qualification-session",
        "qualified_commit": OID,
        "qualified_tree": TREE,
        "manifest": dict(IDENTITY),
        "qualification_evidence": dict(IDENTITY),
        "qualification_fixture": {
            **IDENTITY,
            "compression": "gzip-mtime-zero-v1",
            "raw_bytes": 17,
            "raw_sha256": "6" * 64,
            "record_sha256": "7" * 64,
            "root_seed": 1729,
        },
        "source_cohort_sha256": DIGEST,
        "qualification": {
            "fixture_only": True,
            "synthetic_control_passed": True,
            "required_mutants_rejected": True,
            "scoring_seed_execution_count": 0,
            "mandatory_clause_count": 18,
            "executed_attack_count": 19,
            "attack_inventory_sha256": "8" * 64,
            "control_sha256": "9" * 64,
        },
    }


def built_review() -> dict:
    return {
        "schema_version": 1,
        "kind": runner.BUILT_REVIEW_KIND,
        "verdict": "PASS",
        "authority": runner.REVIEW_AUTHORITY,
        "reviewer": {
            "actor": "synthetic-reviewer",
            "session_id": "synthetic-review-session",
        },
        "reviewed_head": OID,
        "reviewed_tree": TREE,
        "manifest": dict(IDENTITY),
        "qualification_receipt": dict(IDENTITY),
        "qualification_evidence": dict(IDENTITY),
        "qualification_fixture": dict(IDENTITY),
        "source_cohort_sha256": DIGEST,
        "review": {
            "fresh_context": True,
            "independent": True,
            "static_audit_passed": True,
            "scoring_seed_execution_count_before_review": 0,
        },
        "findings": [],
        "punches": [],
    }


def good_seed_summary() -> dict[str, dict[str, int]]:
    return {
        "correct_functional": {"trials": 120, "successes": 75, "nonconverged": 0},
        "correct_direct": {"trials": 120, "successes": 75, "nonconverged": 0},
        "no_write_functional": {"trials": 120, "successes": 20, "nonconverged": 0},
        "theta_snapshot": {"trials": 120, "successes": 20, "nonconverged": 0},
        "wrong_content_functional": {
            "trials": 120,
            "successes": 20,
            "nonconverged": 0,
        },
    }


def cohort() -> dict[str, dict[str, dict[str, int]]]:
    return {str(seed): good_seed_summary() for seed in runner.SCORING_SEEDS}


def execution_gate() -> runner.ExecutionGate:
    manifest = {"sources": {"synthetic": dict(IDENTITY)}}
    return runner.ExecutionGate(
        head=OID,
        tree=TREE,
        source_commit="a" * 40,
        qualification_commit="b" * 40,
        manifest=manifest,
        manifest_identity=dict(IDENTITY),
        qualification_identity=dict(IDENTITY),
        qualification_evidence_identity=dict(IDENTITY),
        qualification_fixture_identity=dict(IDENTITY),
        built_review_identity=dict(IDENTITY),
        qualification=qualification(),
        qualification_evidence={},
        built_review=built_review(),
    )


class ReceiptShapeTests(unittest.TestCase):
    def test_scoped_receipts_pass_shape_checks(self) -> None:
        runner._validate_qualification_shape(qualification())
        runner._validate_built_review_shape(built_review())

    def test_qualification_rejects_any_prior_scoring(self) -> None:
        value = qualification()
        value["qualification"]["scoring_seed_execution_count"] = 1
        with self.assertRaisesRegex(runner.RetentionCohortError, "scoring-free"):
            runner._validate_qualification_shape(value)

    def test_review_rejects_punch_or_nonfresh_context(self) -> None:
        value = built_review()
        value["punches"] = ["open"]
        with self.assertRaisesRegex(runner.RetentionCohortError, "unpunched"):
            runner._validate_built_review_shape(value)
        value = built_review()
        value["review"]["fresh_context"] = False
        with self.assertRaisesRegex(runner.RetentionCohortError, "fresh"):
            runner._validate_built_review_shape(value)


class GateOrderTests(unittest.TestCase):
    def test_failed_gate_creates_no_output_and_never_dispatches(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "must-remain-absent"
            with (
                mock.patch.object(
                    runner,
                    "_validate_execution_gate",
                    side_effect=runner.RetentionCohortError("synthetic gate stop"),
                ),
                mock.patch.object(runner, "_claim_output") as claim,
                mock.patch.object(runner, "_execute_cohort") as execute,
            ):
                with self.assertRaisesRegex(runner.RetentionCohortError, "gate stop"):
                    runner.run(
                        manifest_path=Path("manifest"),
                        qualification_path=Path("qualification"),
                        qualification_evidence_path=Path("evidence"),
                        qualification_fixture_path=Path("fixture"),
                        built_review_path=Path("review"),
                        output=output,
                    )
            claim.assert_not_called()
            execute.assert_not_called()
            self.assertFalse(output.exists())

    def test_cli_has_no_seed_pilot_resume_or_overwrite_surface(self) -> None:
        parser = runner.build_parser()
        base = [
            "--manifest", "m", "--qualification-receipt", "q",
            "--qualification-evidence", "e", "--qualification-fixture", "f",
            "--built-review-receipt", "r", "--output-dir", "/tmp/o",
        ]
        for forbidden in ("--seed", "--pilot", "--resume", "--overwrite"):
            with self.subTest(forbidden=forbidden), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    parser.parse_args([*base, forbidden, "1"])

    def test_scoring_tuple_is_frozen_in_order(self) -> None:
        self.assertEqual(runner.SCORING_SEEDS, (1618033, 2718281, 1414213))

    def test_standalone_seam_refuses_nonqualification_seed_before_inputs(self) -> None:
        with (
            mock.patch.object(seam, "load_manifest") as load,
            mock.patch.object(seam, "generate_inputs") as generate,
            self.assertRaisesRegex(seam.RetentionSeamError, "runner authorization"),
        ):
            seam._build_seed_record(
                root_seed=runner.SCORING_SEEDS[0],
                process_nonce="a" * 64,
                manifest_path=Path("never-read"),
            )
        load.assert_not_called()
        generate.assert_not_called()

    def test_constructed_internal_authorization_is_rejected_before_inputs(self) -> None:
        nonce = "a" * 64
        self.assertFalse(hasattr(seam, "_ConsumedExecutionAuthorization"))
        self.assertFalse(hasattr(seam, "_authorization_tag"))
        self.assertFalse(hasattr(seam, "_PROCESS_AUTHORIZATION_KEY"))
        forged = object()
        with (
            mock.patch.object(seam, "load_manifest") as load,
            mock.patch.object(seam, "generate_inputs") as generate,
            self.assertRaisesRegex(seam.RetentionSeamError, "not issued by this process"),
        ):
            seam._build_seed_record(
                root_seed=runner.SCORING_SEEDS[0],
                process_nonce=nonce,
                manifest_path=Path("/never-read-manifest"),
                execution_authorization=forged,
            )
        load.assert_not_called()
        generate.assert_not_called()

    def test_standalone_seam_cli_has_no_seed_surface(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            seam.main(
                [
                    "--seed", str(runner.SCORING_SEEDS[0]),
                    "--process-nonce", "a" * 64,
                    "--manifest", "m",
                    "--output", "o",
                    "--qualification-fixture",
                ]
            )

    def test_scoring_mode_cannot_use_uncommitted_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary).resolve() / "absent.json"
            with (
                mock.patch.object(seam, "_authorize_scoring_execution") as authorize,
                self.assertRaisesRegex(seam.RetentionSeamError, "exact committed manifest"),
            ):
                seam.main(
                    [
                        "--process-nonce", "a" * 64,
                        "--manifest", "m",
                        "--output", str(output),
                        "--execution-grant", "g",
                        "--authorization-fd", "3",
                        "--allow-uncommitted-fixture-manifest",
                    ]
                )
            authorize.assert_not_called()

    def test_global_claim_is_independent_of_output_and_exactly_once(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            with mock.patch.object(runner, "_git_common_directory", return_value=common):
                runner._claim_global_cohort(
                    gate, output=root / "first", run_nonce="c" * 64
                )
                with self.assertRaisesRegex(runner.RetentionCohortError, "already claimed"):
                    runner._claim_global_cohort(
                        gate, output=root / "second", run_nonce="d" * 64
                    )

    def test_claim_write_failure_never_publishes_partial_claim(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            with (
                mock.patch.object(runner, "_git_common_directory", return_value=common),
                mock.patch.object(runner, "_write_immutable", side_effect=OSError("write stop")),
                self.assertRaises(runner.RetentionCohortError),
            ):
                runner._claim_global_cohort(
                    gate, output=root / "output", run_nonce="e" * 64
                )
            self.assertEqual(list(common.rglob("*.claim.json")), [])

    def test_final_terminal_is_append_only(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            with mock.patch.object(runner, "_git_common_directory", return_value=common):
                claim = runner._claim_global_cohort(
                    gate, output=root / "output", run_nonce="f" * 64
                )
            terminal = runner._terminal_record(
                gate=gate,
                claim=claim,
                run_nonce="f" * 64,
                phase="failed",
                outcome_token_value="RUN_INVALID",
                payload=None,
                failure={"error_type": "Synthetic", "error": "stop", "detail": None},
                inventory=None,
            )
            runner._publish_global_terminal(claim, terminal)
            with self.assertRaises(FileExistsError):
                runner._publish_global_terminal(claim, terminal)

    def test_terminal_postlink_directory_fsync_error_is_classified(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            with mock.patch.object(runner, "_git_common_directory", return_value=common):
                claim = runner._claim_global_cohort(
                    gate, output=root / "output", run_nonce="1" * 64
                )
            terminal = runner._terminal_record(
                gate=gate,
                claim=claim,
                run_nonce="1" * 64,
                phase="failed",
                outcome_token_value="RUN_INVALID",
                payload=None,
                failure={"error_type": "Synthetic", "error": "stop", "detail": None},
                inventory=None,
            )
            with mock.patch.object(
                runner, "_fsync_directory", side_effect=OSError("post-link stop")
            ):
                actual = runner._publish_global_terminal(claim, terminal)
            self.assertEqual(actual, terminal)
            self.assertEqual(claim.final_path.stat().st_mode & 0o777, 0o444)

    def test_invalid_positive_is_rejected_before_terminal_publication(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            with mock.patch.object(runner, "_git_common_directory", return_value=common):
                claim = runner._claim_global_cohort(
                    gate, output=root / "unsealed-output", run_nonce="2" * 64
                )
            terminal = runner._terminal_record(
                gate=gate,
                claim=claim,
                run_nonce="2" * 64,
                phase="completed",
                outcome_token_value="K_RETAINS_STATIC",
                payload={"path": "cohort_payload.json", "bytes": 1, "sha256": "3" * 64},
                failure=None,
                inventory=[],
            )
            with self.assertRaises((FileNotFoundError, runner.RetentionCohortError)):
                runner._publish_global_terminal(claim, terminal)
            self.assertFalse(claim.final_path.exists())

    def test_postclaim_failure_has_one_authoritative_run_invalid_terminal(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            output = root / "partial-output"

            def partial_claim(path: Path, _gate: runner.ExecutionGate, _nonce: str) -> None:
                path.mkdir()
                raise OSError("synthetic post-mkdir failure")

            with (
                mock.patch.object(runner, "_validate_execution_gate", return_value=gate),
                mock.patch.object(runner, "_git_common_directory", return_value=common),
                mock.patch.object(runner, "_claim_output", side_effect=partial_claim),
                self.assertRaises(runner.RetentionCohortError),
            ):
                runner.run(
                    manifest_path=Path("m"),
                    qualification_path=Path("q"),
                    qualification_evidence_path=Path("e"),
                    qualification_fixture_path=Path("f"),
                    built_review_path=Path("r"),
                    output=output,
                )
            terminals = list(common.rglob("*.terminal.json"))
            self.assertEqual(len(terminals), 1)
            terminal = json.loads(terminals[0].read_text())
            self.assertEqual(terminal["phase"], "failed")
            self.assertEqual(terminal["outcome_token"], "RUN_INVALID")
            self.assertIsNone(terminal["payload"])

    def test_positive_terminal_is_published_only_after_sealed_payload(self) -> None:
        gate = execution_gate()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            common = root / "common"
            common.mkdir()
            output = root / "success-output"
            payload = {
                "schema_version": 1,
                "kind": runner.PAYLOAD_KIND,
                "candidate_outcome_token": "K_RETAINS_STATIC",
                "head": gate.head,
                "tree": gate.tree,
            }
            old_umask = os.umask(0o077)
            try:
                with (
                    mock.patch.object(runner, "_validate_execution_gate", return_value=gate),
                    mock.patch.object(runner, "_git_common_directory", return_value=common),
                    mock.patch.object(runner, "_execute_cohort", return_value=payload),
                    mock.patch.object(
                        runner,
                        "_validate_final_terminal",
                        side_effect=OSError("a post-link read must not govern publication"),
                    ) as post_validate,
                ):
                    terminal = runner.run(
                        manifest_path=Path("m"),
                        qualification_path=Path("q"),
                        qualification_evidence_path=Path("e"),
                        qualification_fixture_path=Path("f"),
                        built_review_path=Path("r"),
                        output=output,
                    )
            finally:
                os.umask(old_umask)
            post_validate.assert_not_called()
            self.assertEqual(terminal["phase"], "completed")
            self.assertEqual(terminal["outcome_token"], "K_RETAINS_STATIC")
            self.assertEqual(output.stat().st_mode & 0o777, 0o555)
            self.assertTrue(all(path.stat().st_mode & 0o777 == 0o444 for path in output.rglob("*") if path.is_file()))

    def test_exact_coordinator_module_imports_from_manifest_cwd(self) -> None:
        manifest = build_manifest()
        runtime = manifest["runtime"]
        completed = subprocess.run(
            [runtime["interpreter"]["executable"], "-m", "adapters.retention_causal_seam", "--help"],
            cwd=runtime["cwd"],
            env=runtime["environment"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr.decode())
        self.assertIn(b"--process-nonce", completed.stdout)


class SummaryAndPrecedenceTests(unittest.TestCase):
    def test_raw_score_summary_is_mechanical(self) -> None:
        events = []
        for arm_index, arm in enumerate(runner.ARMS):
            for trial in range(runner.TRIALS):
                success = trial < 10 + arm_index
                converged = not (arm in runner.FUNCTIONAL_ARMS and trial < arm_index)
                events.append(
                    {
                        "kind": "state_write",
                        "state_key": f"score.{trial:03d}.{arm}",
                        "payload": {
                            "value": {
                                "arm": arm,
                                "trial_index": trial,
                                "true_class": 0,
                                "predicted_class": 0,
                                "success": success,
                                "reader_converged": converged,
                            }
                        },
                    }
                )
        summary = runner._summarize_record({"root_seed": 1729, "events": events}, 1729)
        for index, arm in enumerate(runner.ARMS):
            self.assertEqual(summary[arm]["successes"], 10 + index)
            expected_nonconverged = index if arm in runner.FUNCTIONAL_ARMS else 0
            self.assertEqual(summary[arm]["nonconverged"], expected_nonconverged)
            self.assertEqual(summary[arm]["trials"], 120)

    def test_exact_total_precedence(self) -> None:
        self.assertEqual(runner.outcome_token({}, structural_valid=False), "RUN_INVALID")

        cases = []
        value = cohort()
        value[str(runner.SCORING_SEEDS[0])]["no_write_functional"]["successes"] = 31
        cases.append((value, "READ_NOT_CARRIER_NATIVE"))
        value = cohort()
        value[str(runner.SCORING_SEEDS[0])]["wrong_content_functional"]["successes"] = 31
        cases.append((value, "READ_NOT_CONTENT_SPECIFIC"))
        value = cohort()
        value[str(runner.SCORING_SEEDS[0])]["correct_functional"]["nonconverged"] = 7
        cases.append((value, "INCONCLUSIVE_NONCONVERGENCE"))
        value = cohort()
        value[str(runner.SCORING_SEEDS[0])]["correct_direct"]["successes"] = 94
        cases.append((value, "DECODER_SPLIT_INCONCLUSIVE"))
        value = cohort()
        value[str(runner.SCORING_SEEDS[0])]["correct_functional"]["successes"] = 59
        cases.append((value, "K_DOES_NOT_RETAIN"))
        cases.append((cohort(), "K_RETAINS_STATIC"))

        for value, expected in cases:
            with self.subTest(expected=expected):
                self.assertEqual(
                    runner.outcome_token(value, structural_valid=True), expected
                )

    def test_replay_counts_must_equal_raw_event_counts(self) -> None:
        summary = good_seed_summary()
        replay = {
            "accepted": True,
            "detail": {
                "successes": {arm: summary[arm]["successes"] for arm in runner.ARMS},
                "nonconverged": {
                    arm: summary[arm]["nonconverged"] for arm in runner.ARMS
                },
            },
        }
        runner._crosscheck_replay(replay, summary)
        replay["detail"]["successes"]["correct_functional"] += 1
        with self.assertRaisesRegex(runner.RetentionCohortError, "disagrees"):
            runner._crosscheck_replay(replay, summary)


if __name__ == "__main__":
    unittest.main()
