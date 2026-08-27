"""Direct publisher and registration-route tests using synthetic seed 990307 only."""

from __future__ import annotations

from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiments.lm_core.command_center import research_registration as registration
from experiments.lm_core.command_center import scientific_result_publisher as publisher
from experiments.lm_core.nursery_cue_association_frontier_v1 import model, runner


class CueAssociationFrontierRouteTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(
            prefix="cue-association-route-test-"
        )
        self.repo = Path(self.temporary.name) / "repo"
        self.repo.mkdir()
        subprocess.run(
            ["git", "init", "-b", "main"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        subprocess.run(
            ["git", "config", "user.name", "Cue Route Test"],
            cwd=self.repo,
            check=True,
        )
        subprocess.run(
            ["git", "config", "user.email", "cue-route@example.invalid"],
            cwd=self.repo,
            check=True,
        )
        authority_paths = {
            *runner.SOURCE_PATHS,
            *publisher.NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS,
        }
        for relative in sorted(authority_paths):
            destination = self.repo / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(PROJECT_ROOT / relative, destination)
        subprocess.run(["git", "add", "-A"], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "commit", "-m", "synthetic cue-association authority"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        self.authority_commit = self.git("rev-parse", "HEAD")
        self.prereg = json.loads(
            (PROJECT_ROOT / runner.PREREG_RELATIVE).read_text(encoding="utf-8")
        )
        self.work_id = "lmw2-" + "c" * 32
        self.work_spec_sha256 = "d" * 64
        self.spec = {
            "claim_ceiling": [
                {
                    "claim_id": (
                        "nursery-cue-association-frontier-v1-scientific-execution"
                    ),
                    "max_rung": 0,
                    "statement": self.prereg["claim_ceiling"],
                }
            ],
            "dependencies": [
                dict(publisher.NURSERY_CUE_ASSOCIATION_V2_RESULT_DEPENDENCY),
                dict(publisher.NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY),
                dict(
                    publisher.NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY
                ),
            ],
            "object_sha256": self.work_spec_sha256,
            "question": {
                "protocol_evidence_id": publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
            },
            "scope": {
                "write_paths": sorted(
                    {
                        publisher.NURSERY_CUE_ASSOCIATION_OUTPUT,
                        publisher.NURSERY_CUE_ASSOCIATION_CLAIM,
                        f"{publisher.RECEIPT_ROOT}/{self.work_id}",
                    }
                )
            },
            "work_id": self.work_id,
        }
        self.command = {
            "argv": [
                "experiments/lm_core/run_exact_python.sh",
                "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py",
                "--mode",
                "governed",
                "--out-dir",
                publisher.NURSERY_CUE_ASSOCIATION_OUTPUT,
                "--lease-claim",
                publisher.NURSERY_CUE_ASSOCIATION_CLAIM,
            ],
            "command_id": publisher.NURSERY_CUE_ASSOCIATION_COMMAND_ID,
            "cwd": ".",
        }
        result = runner.build_result(
            (model.SYNTHETIC_SEED,),
            governed=False,
            pulse_duration=0.02,
            release_duration=0.02,
            direct_duration=0.02,
            direct_replicates=2,
            deadline=time.monotonic() + 120.0,
            activity=None,
            prereg=self.prereg,
        )
        # Only the outer publisher envelope is under test here. The actual
        # authority validator remains hostile-tested below and rejects this
        # one-unit synthetic corpus when governed=True.
        result["governed"] = True
        result["status"] = "scientific_execution_complete"
        result["configuration"]["unit_count"] = 4
        result["configuration"]["master_seed_text"] = self.prereg["execution"][
            "master_seed_text"
        ]
        result["custody"]["work_id"] = self.work_id
        result["custody"]["work_spec_sha256"] = self.work_spec_sha256
        self.result = result
        self.output = self.repo / publisher.NURSERY_CUE_ASSOCIATION_OUTPUT
        runner.write_corpus(self.output, result, elapsed=0.0)
        prereg_path = self.repo / publisher.NURSERY_CUE_ASSOCIATION_PREREG
        claim = {
            "credit": False,
            "experiment_id": publisher.NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID,
            "output_directory": publisher.NURSERY_CUE_ASSOCIATION_OUTPUT,
            "preregistration_sha256": publisher._sha256_file(prereg_path),
            "protocol_evidence_id": publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
            "schema": "nursery-cue-association-frontier-v1-execution-claim-v1",
            "work_id": self.work_id,
            "work_spec_sha256": self.work_spec_sha256,
        }
        self.write_sealed(
            self.repo / publisher.NURSERY_CUE_ASSOCIATION_CLAIM,
            publisher._stable_bytes(claim),
        )
        token = result["summary"]["terminal_token"]
        stdout = publisher._nursery_cue_association_stdout_bytes(
            result_sha256=publisher._sha256_file(self.output / "result.json"),
            terminal_token=token,
        )
        self.receipt = {
            "authority_commit": self.authority_commit,
            "command_id": publisher.NURSERY_CUE_ASSOCIATION_COMMAND_ID,
            "stdout": {
                "bytes": len(stdout),
                "sha256": hashlib.sha256(stdout).hexdigest(),
            },
        }

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args],
            cwd=self.repo,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
        ).stdout.strip()

    @staticmethod
    def write_sealed(path: Path, raw: bytes) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        path.chmod(0o444)

    @contextmanager
    def mocked_numeric_chamber(self, _worktree: Path):
        class Validator:
            def __init__(self, result: dict) -> None:
                self.result = result

            def validate_corpus(self, _output: Path, *, governed: bool) -> dict:
                if governed is not True:
                    raise AssertionError("publisher did not request governed validation")
                return self.result

        yield Validator(self.result)

    def invoke(self) -> publisher.ProtocolResult:
        with mock.patch.object(
            publisher,
            "_isolated_nursery_cue_association_validator",
            self.mocked_numeric_chamber,
        ):
            return publisher._validate_nursery_cue_association_frontier_v1(
                self.repo,
                self.spec,
                {},
                self.receipt,
                self.command,
            )

    def test_protocol_is_registered_directly_in_both_routes(self) -> None:
        self.assertIn(
            publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )
        self.assertIs(
            publisher._protocol_adapter(
                publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
            ),
            publisher._validate_nursery_cue_association_frontier_v1,
        )
        with self.assertRaises(publisher.PublicationError):
            publisher._protocol_adapter(
                publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID + "_SUCCESSOR"
            )

    def test_outer_adapter_binds_decisions_corpus_and_stdout(self) -> None:
        validated = self.invoke()
        self.assertEqual(
            validated.output_directory,
            publisher.NURSERY_CUE_ASSOCIATION_OUTPUT,
        )
        self.assertEqual(len(validated.corpus_inventory), 4)
        self.assertEqual(
            validated.protocol_seals["v2_result_authority"],
            publisher.NURSERY_CUE_ASSOCIATION_V2_RESULT_DEPENDENCY,
        )
        self.assertEqual(
            validated.protocol_seals["publisher_source_authority"],
            publisher.NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY,
        )
        self.assertEqual(
            validated.protocol_seals["publisher_activation_authority"],
            publisher.NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY,
        )

    def test_missing_dependency_and_broad_write_scope_fail_closed(self) -> None:
        required = [
            dict(row)
            for row in publisher.NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES
        ]
        for label, omitted in (
            (
                "publisher-source",
                publisher.NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY,
            ),
            (
                "publisher-activation",
                publisher.NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY,
            ),
        ):
            with self.subTest(omitted_dependency=label):
                incomplete = json.loads(json.dumps(self.spec))
                incomplete["dependencies"] = [
                    row for row in required if row != omitted
                ]
                self.assertNotIn(omitted, incomplete["dependencies"])
                with self.assertRaisesRegex(
                    publisher.PublicationError,
                    r"lacks an exact required Decision$",
                ):
                    publisher._validate_nursery_cue_association_frontier_v1(
                        self.repo,
                        incomplete,
                        {},
                        self.receipt,
                        self.command,
                    )
        broad = json.loads(json.dumps(self.spec))
        self.assertEqual(broad["dependencies"], required)
        broad["scope"]["write_paths"].append("experiments/lm_core")
        with self.assertRaisesRegex(publisher.PublicationError, "write scope"):
            publisher._validate_nursery_cue_association_frontier_v1(
                self.repo,
                broad,
                {},
                self.receipt,
                self.command,
            )

    def test_real_numeric_chamber_rejects_synthetic_corpus_as_governed(self) -> None:
        with self.assertRaisesRegex(
            publisher.PublicationError,
            "numeric evidence does not recompute",
        ):
            publisher._validate_nursery_cue_association_frontier_v1(
                self.repo,
                self.spec,
                {},
                self.receipt,
                self.command,
            )

    def test_executable_byte_drift_is_rejected_before_numeric_validation(self) -> None:
        hostile = self.repo / publisher.NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS[2]
        hostile.write_bytes(hostile.read_bytes() + b"\n# hostile drift\n")
        with self.assertRaisesRegex(publisher.PublicationError, "differs from authority"):
            publisher._validate_nursery_cue_association_frontier_v1(
                self.repo,
                self.spec,
                {},
                self.receipt,
                self.command,
            )

    def test_scientific_manifest_compiles_to_supported_separated_route(self) -> None:
        manifest = {
            "claim": self.spec["claim_ceiling"][0],
            "command": self.command,
            "dependencies": self.spec["dependencies"],
            "display_id": "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SCIENTIFIC",
            "experiment_type": "scientific",
            "hypothesis_links": [
                {
                    "hypothesis_definition_sha256": (
                        "cda21674dea107abe61cc2c4cc2704ef484e493aa004b1165b3653bee1691073"
                    ),
                    "hypothesis_id": "LMHYP-0035",
                    "relation": "test",
                    "role": "primary",
                }
            ],
            "protocol_evidence_id": publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
            "question": self.prereg["question"],
            "question_key": "nursery-cue-association-frontier-v1",
            "read_paths": [
                "experiments/lm_core/nursery_cue_association_frontier_v1",
                "experiments/lm_core/protocols/NURSERY_CUE_ASSOCIATION_FRONTIER_V1_DESIGN_2026-08-26.md",
            ],
            "scheduling": {
                "concurrency_group": "nursery-cue-association-frontier-v1",
                "conflicts_with": [],
                "priority": "P1",
                "resource_class": "experiment",
            },
            "schema_version": 2,
            "write_paths": [
                publisher.NURSERY_CUE_ASSOCIATION_OUTPUT,
                publisher.NURSERY_CUE_ASSOCIATION_CLAIM,
            ],
        }
        spec, projection = registration.compile_work_spec(
            manifest,
            repo_root=PROJECT_ROOT,
            authority_commit="a" * 40,
            authority_tree="b" * 40,
            actor="source-route-test",
            session_id="synthetic-route-test",
        )
        self.assertTrue(projection["scientific_completion_supported"])
        self.assertTrue(spec["controls"]["require_separate_executor"])
        self.assertEqual(
            spec["controls"]["required_review_kinds"],
            ["contract", "prereg", "software", "result"],
        )


if __name__ == "__main__":
    unittest.main()
