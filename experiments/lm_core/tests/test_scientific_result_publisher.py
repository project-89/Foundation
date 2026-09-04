from __future__ import annotations

from copy import deepcopy
import hashlib
import importlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from types import SimpleNamespace

from experiments.lm_core.command_center import research_executor
from experiments.lm_core.command_center import scientific_result_publisher as publisher
from experiments.lm_core.command_center import work_objects


PROJECT_ROOT = Path(__file__).resolve().parents[3]
SYNTHETIC_PROTOCOL = "SYNTHETIC_SCIENTIFIC_RESULT_PUBLISHER_TEST_V1"


class ScientificResultPublisherTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.canonical = self.root / "repo"
        self.repo = self.canonical
        self.coord = self.root / "coord"
        self.repo.mkdir()
        subprocess.run(
            ["git", "init", "-b", "main"], cwd=self.repo, check=True, capture_output=True
        )
        subprocess.run(
            ["git", "config", "user.name", "Publisher Test"], cwd=self.repo, check=True
        )
        subprocess.run(
            ["git", "config", "user.email", "publisher@example.invalid"],
            cwd=self.repo,
            check=True,
        )
        schema = self.repo / "program/living_mind/run_receipt.schema.json"
        schema.parent.mkdir(parents=True)
        shutil.copy(PROJECT_ROOT / "program/living_mind/run_receipt.schema.json", schema)
        input_path = self.repo / "experiments/synthetic/input.json"
        input_path.parent.mkdir(parents=True)
        input_path.write_text('{"input":true}\n', encoding="utf-8")
        authorization = (
            self.repo
            / "experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json"
        )
        authorization.parent.mkdir(parents=True)
        authorization.write_text('{"engineering_authority_only":true}\n', encoding="utf-8")
        common = self.repo / "experiments/lm_core/two_slot_delay_covariance_v4/common.py"
        shutil.copy(
            PROJECT_ROOT / "experiments/lm_core/two_slot_delay_covariance_v4/common.py",
            common,
        )
        subprocess.run(["git", "add", "-A"], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "commit", "-m", "synthetic authority"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        self.base = self.git("rev-parse", "HEAD")
        self.base_tree = self.git("rev-parse", "HEAD^{tree}")
        self.execution = self.root / "execution-worktree"
        subprocess.run(
            [
                "git",
                "worktree",
                "add",
                "-b",
                "codex/run-synthetic-result",
                str(self.execution),
                self.base,
            ],
            cwd=self.canonical,
            check=True,
            capture_output=True,
        )
        self.repo = self.execution
        self.work_id = "lmw2-" + "a" * 32
        self.run_id = "synthetic-run-001"
        profile = research_executor.safe_environment_profile()
        self.command = {
            "argv": ["python3", "synthetic-runner.py"],
            "command_id": "RUN_SYNTHETIC_SCIENCE",
            "cwd": ".",
            "environment_sha256": profile["sha256"],
        }
        self.spec = {
            "controls": {
                "require_immutable_run_receipt": True,
                "require_separate_executor": True,
                "required_review_kinds": ["contract", "prereg", "software", "result"],
            },
            "dependencies": [
                {
                    "decision_sha256": "d" * 64,
                    "work_id": "lmw2-" + "b" * 32,
                    "work_spec_sha256": "e" * 64,
                }
            ],
            "display_id": "SYNTHETIC_RESULT_PUBLISHER",
            "exact_commands": [self.command],
            "gate": "scientific",
            "generation": 0,
            "object_sha256": "1" * 64,
            "question": {"protocol_evidence_id": SYNTHETIC_PROTOCOL},
            "scope": {
                "read_paths": ["experiments/synthetic/input.json"],
                "write_paths": [
                    "experiments/synthetic/output",
                    "experiments/synthetic/lease.json",
                    f"{publisher.RECEIPT_ROOT}/{self.work_id}",
                ],
            },
            "work_id": self.work_id,
        }
        self.candidate = {
            "content_inventory": [
                {
                    "bytes": 1,
                    "change": "added",
                    "git_blob": "f" * 40,
                    "mode": "100644",
                    "path": "synthetic-runner.py",
                    "sha256": "f" * 64,
                }
            ],
            "object_sha256": "2" * 64,
            "producer": {
                "actor_id": "scientific-producer",
                "context_sha256": "3" * 64,
                "role": "producer",
                "session_id": "producer-session",
            },
        }
        self.output = self.repo / "experiments/synthetic/output"
        self.output.mkdir(parents=True)
        self.write_sealed(self.output / "result.json", b'{"credit":false,"status":"NEGATIVE"}\n')
        self.write_sealed(
            self.output / "source-manifest.json",
            b'{"credit":false,"files":["result.json"]}\n',
        )

        self.write_sealed(
            self.output / "COMPLETE.json",
            b'{"credit":false,"state":"complete"}\n',
        )
        self.claim = self.repo / "experiments/synthetic/lease.json"
        self.write_sealed(
            self.claim,
            json.dumps(
                {
                    "credit": False,
                    "run_id": self.run_id,
                    "work_id": self.work_id,
                    "work_spec_sha256": self.spec["object_sha256"],
                },
                sort_keys=True,
            ).encode()
            + b"\n",
        )
        event_core = {
            "actor": "scientific-executor",
            "at": "2026-08-21T12:00:00.500000Z",
            "branch": "codex/run-synthetic-result",
            "commit": self.base,
            "kind": "handoff",
            "packet": "LM-CORE-RIG",
            "payload": {
                "dirty_paths": [
                    "?? experiments/synthetic/lease.json",
                    "?? experiments/synthetic/output/",
                ],
                "model": "synthetic-model",
                "next_actions": [],
                "provider": "synthetic-provider",
                "role": "executor",
                "session": "executor-session",
                "status": "complete",
                "summary": f"researchctl run {self.run_id}: passed",
                "validation": [f"command={self.command['command_id']}"],
            },
            "schema_version": 1,
        }
        event_digest = hashlib.sha256(publisher._stable_bytes(event_core)).hexdigest()
        event_id = f"20260821T120000Z-LM-CORE-RIG-handoff-{event_digest[:12]}"
        event = {
            **event_core,
            "content_sha256": event_digest,
            "id": event_id,
        }
        self.event_relative = f"program/events/{event_id}.json"
        self.write_sealed(self.repo / self.event_relative, publisher._stable_bytes(event))
        subprocess.run(["git", "add", "--", self.event_relative], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "commit", "-m", f"research: close execution {self.run_id}"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        self.source_commit = self.git("rev-parse", "HEAD")
        self.source_tree = self.git("rev-parse", "HEAD^{tree}")
        self.run_dir = (
            self.coord / "research-runtime-v1/runs" / self.work_id / self.run_id
        )
        self.run_dir.mkdir(parents=True)
        self.write_sealed(self.run_dir / "stdout.txt", b"synthetic complete\n")
        self.write_sealed(self.run_dir / "stderr.txt", b"")
        self.receipt = self.operational_receipt(profile)
        self.write_operational_receipt(self.receipt)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args],
            cwd=self.repo,
            text=True,
            check=True,
            stdout=subprocess.PIPE,
        ).stdout.strip()

    @staticmethod
    def write_sealed(path: Path, raw: bytes) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        path.chmod(0o444)

    def operational_receipt(self, profile: dict) -> dict:
        stdout = self.run_dir / "stdout.txt"
        stderr = self.run_dir / "stderr.txt"
        value = {
            "actual_environment": profile,
            "argv": self.command["argv"],
            "authority_commit": self.base,
            "authority_tree": self.base_tree,
            "branch": "codex/run-synthetic-result",
            "candidate_seal": {"status": "not_attempted"},
            "cleanup": {"activity_stopped": True, "errors": [], "handoff": True},
            "command_id": self.command["command_id"],
            "command_outcome": "passed",
            "credit": False,
            "cwd": ".",
            "duration_seconds": 1.0,
            "execution_mode": "scientific_execution",
            "executor": {
                "actor_id": "scientific-executor",
                "context_sha256": "4" * 64,
                "execution_id": self.run_id,
                "role": "executor",
                "session_id": "executor-session",
            },
            "exit_code": 0,
            "expected_environment_sha256": profile["sha256"],
            "finished_at": "2026-08-21T12:00:01Z",
            "git_status": [
                "?? experiments/synthetic/lease.json",
                "?? experiments/synthetic/output/",
            ],
            "lean_cache": {"status": "not_required"},
            "lifecycle_errors": [],
            "model": "synthetic-model",
            "outcome": "passed",
            "provider": "synthetic-provider",
            "receipt_kind": "operational_execution_v2",
            "resources": {
                "cpu_seconds": 0.5,
                "peak_rss_bytes": 1024,
                "wall_seconds": 1.0,
            },
            "run_id": self.run_id,
            "schema_version": 2,
            "session_id": "executor-session",
            "signal": None,
            "source_commit_after": self.source_commit,
            "source_tree_after": self.source_tree,
            "started_at": "2026-08-21T12:00:00Z",
            "stderr": {
                "bytes": stderr.stat().st_size,
                "path": str(stderr),
                "sha256": publisher._sha256_file(stderr),
            },
            "stderr_truncated": False,
            "stdout": {
                "bytes": stdout.stat().st_size,
                "path": str(stdout),
                "sha256": publisher._sha256_file(stdout),
            },
            "stdout_truncated": False,
            "timeout_seconds": 60,
            "work_id": self.work_id,
            "work_spec_sha256": self.spec["object_sha256"],
            "worktree": str(self.repo),
        }
        value["cleanup"].update(
            {
                "handoff_event": self.event_relative,
                "handoff_event_committed": True,
            }
        )
        value["receipt_sha256"] = hashlib.sha256(publisher._stable_bytes(value)).hexdigest()
        return value

    def write_operational_receipt(self, value: dict) -> None:
        path = self.run_dir / "receipt.json"
        if path.exists():
            path.chmod(0o600)
        path.write_bytes(publisher._stable_bytes(value))
        path.chmod(0o444)

    def synthetic_adapter(self, worktree, spec, candidate, receipt, command):
        inventory = publisher._inventory_tree(
            self.output, "experiments/synthetic/output"
        )
        by_name = {row["relative_path"]: row for row in inventory}
        if set(by_name) != {"COMPLETE.json", "result.json", "source-manifest.json"}:
            raise publisher.PublicationError("synthetic corpus is partial or has extras")
        for name in by_name:
            publisher._strict_json_file(self.output / name, f"synthetic {name}")
        total = sum(row["bytes"] for row in inventory)
        if total > 4096:
            raise publisher.PublicationError("synthetic corpus is over quota")
        return publisher.ProtocolResult(
            output_directory="experiments/synthetic/output",
            lease_claim=publisher._artifact(
                worktree, "experiments/synthetic/lease.json"
            ),
            source_manifest=publisher._artifact(
                worktree, "experiments/synthetic/output/source-manifest.json"
            ),
            primary_result=publisher._artifact(
                worktree, "experiments/synthetic/output/result.json"
            ),
            completion=publisher._artifact(
                worktree, "experiments/synthetic/output/COMPLETE.json"
            ),
            corpus_inventory=tuple(inventory),
            corpus_bytes=total,
            max_output_bytes=4096,
            protocol_seals={"protocol_id": SYNTHETIC_PROTOCOL},
        )

    def governance(self, worktree, work_id, *, recover):
        return [], {self.work_id: {}}, self.spec, self.candidate

    def publish(self, *, recover: bool = False):
        checked = {
            "projection": {
                "blockers": ["missing_review:result"],
                "next_action": "review_result",
                "next_role": "result_reviewer",
                "stage": "receipt_submitted",
            },
            "verdict": "PASS",
        }
        proposed_validator = mock.Mock(return_value={"status": "admissible"})
        with (
            mock.patch.dict(
                publisher.PROTOCOL_ADAPTERS,
                {SYNTHETIC_PROTOCOL: self.synthetic_adapter},
                clear=False,
            ),
            mock.patch.object(publisher, "_load_governance", side_effect=self.governance),
            mock.patch.object(publisher, "_validate_authority_snapshot"),
            mock.patch.object(work_objects, "require_activation"),
            mock.patch.object(
                work_objects,
                "validate_proposed_object",
                side_effect=proposed_validator,
            ),
            mock.patch.object(work_objects, "check_work", return_value=checked),
        ):
            result = publisher.publish_result(
                repo_root=self.canonical,
                coord_home=self.coord,
                work_id=self.work_id,
                run_id=self.run_id,
                publisher_actor="result-publisher",
                recover=recover,
            )
        self.proposed_validation_calls = proposed_validator.call_count
        return result

    def test_run_receipt_uses_single_mutation_boundary_validation(self) -> None:
        self.publish()
        self.assertEqual(self.proposed_validation_calls, 1)

    def test_ep_v4_successor_alias_is_closed_and_identity_preserving(self) -> None:
        base = publisher.PROTOCOL_ADAPTERS[publisher.EP_V4_PROTOCOL_ID]
        successor = publisher.EP_V4_PROTOCOL_ID + "_SUCCESSOR_009_RECOVERY_ONCE"
        self.assertIs(publisher._protocol_adapter(successor), base)
        for invalid in (
            publisher.EP_V4_PROTOCOL_ID + "_SUCCESSOR_9_RECOVERY_ONCE",
            publisher.EP_V4_PROTOCOL_ID + "_SUCCESSOR_009_UNREVIEWED",
            "UNRELATED_SUCCESSOR_009_RECOVERY_ONCE",
        ):
            with self.assertRaisesRegex(
                publisher.PublicationError, "no reviewed result-publisher adapter"
            ):
                publisher._protocol_adapter(invalid)

    def test_nursery_ep_adapter_is_registered_directly(self) -> None:
        self.assertIs(
            publisher._protocol_adapter(publisher.NURSERY_EP_PROTOCOL_ID),
            publisher._validate_nursery_ep_v1,
        )

    def test_nursery_multiwell_adapter_is_registered_directly(self) -> None:
        self.assertIs(
            publisher._protocol_adapter(
                publisher.NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID
            ),
            publisher._validate_nursery_multiwell_append_recall_v1,
        )

    def test_nursery_multiwell_v2_adapter_is_registered_directly(self) -> None:
        self.assertIs(
            publisher._protocol_adapter(publisher.NURSERY_MULTIWELL_V2_PROTOCOL_ID),
            publisher._validate_nursery_multiwell_append_recall_v2,
        )
        with self.assertRaisesRegex(
            publisher.PublicationError, "no reviewed result-publisher adapter"
        ):
            publisher._protocol_adapter(
                publisher.NURSERY_MULTIWELL_V2_PROTOCOL_ID + "_SUCCESSOR"
            )

    def test_nursery_cue_v1_1_adapter_is_registered_directly(self) -> None:
        self.assertIs(
            publisher._protocol_adapter(
                publisher.NURSERY_CUE_ASSOCIATION_V1_1_PROTOCOL_ID
            ),
            publisher._validate_nursery_cue_association_frontier_v1_1,
        )
        binding = publisher.NURSERY_CUE_ASSOCIATION_V1_1_BINDING
        self.assertEqual(len(binding.required_dependencies), 6)
        self.assertEqual(
            binding.required_dependencies[-1],
            publisher.NURSERY_CUE_ASSOCIATION_CRM_ACTIVATION_DEPENDENCY,
        )
        with self.assertRaisesRegex(
            publisher.PublicationError, "no reviewed result-publisher adapter"
        ):
            publisher._protocol_adapter(
                publisher.NURSERY_CUE_ASSOCIATION_V1_1_PROTOCOL_ID + "_SUCCESSOR"
            )

    def test_nursery_cue_v1_2_adapter_is_registered_directly(self) -> None:
        self.assertIs(
            publisher._protocol_adapter(
                publisher.NURSERY_CUE_ASSOCIATION_V1_2_PROTOCOL_ID
            ),
            publisher._validate_nursery_cue_association_frontier_v1_2,
        )
        binding = publisher.NURSERY_CUE_ASSOCIATION_V1_2_BINDING
        self.assertEqual(len(binding.required_dependencies), 7)
        self.assertEqual(
            binding.required_dependencies[:-1],
            publisher.NURSERY_CUE_ASSOCIATION_V1_1_REQUIRED_DEPENDENCIES,
        )
        self.assertEqual(
            binding.required_dependencies[-1],
            publisher.NURSERY_CUE_ASSOCIATION_E20_ACTIVATION_DEPENDENCY,
        )
        self.assertEqual(
            binding.base_package,
            publisher.NURSERY_CUE_ASSOCIATION_V1_1_PACKAGE,
        )
        for relative in (
            "experiments/lm_core/nursery_cue_association_frontier_v1_2/model.py",
            "experiments/lm_core/nursery_cue_association_frontier_v1_1/model.py",
            "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
            "experiments/lm_core/nursery_multiwell_append_recall_v2/model.py",
        ):
            self.assertIn(relative, binding.executable_python_paths)
        authenticated_numpy = publisher._load_authenticated_nursery_multiwell_v2_numpy()
        with publisher._use_nursery_cue_association_binding(binding):
            with publisher._isolated_nursery_cue_association_validator(
                PROJECT_ROOT
            ) as validator:
                base_package = publisher.NURSERY_CUE_ASSOCIATION_V1_1_PACKAGE
                self.assertIs(
                    validator.model.v1,
                    sys.modules[f"{base_package}.model"],
                )
                self.assertIs(
                    validator.runner.v1,
                    sys.modules[f"{base_package}.runner"],
                )
                self.assertIs(
                    validator.v1,
                    sys.modules[f"{base_package}.validate_results"],
                )
                for module in (
                    validator,
                    validator.model,
                    validator.runner,
                    validator.model.v1,
                    validator.runner.v1,
                    validator.model.v2,
                ):
                    self.assertIs(module.np, authenticated_numpy)
        with self.assertRaisesRegex(
            publisher.PublicationError, "no reviewed result-publisher adapter"
        ):
            publisher._protocol_adapter(
                publisher.NURSERY_CUE_ASSOCIATION_V1_2_PROTOCOL_ID + "_SUCCESSOR"
            )

    def test_nursery_cue_v1_1_retains_only_authenticated_numpy(self) -> None:
        authenticated_numpy = (
            publisher._load_authenticated_nursery_multiwell_v2_numpy()
        )
        previous_path = list(sys.path)
        previous_experiments = {
            name: module
            for name, module in sys.modules.items()
            if name == "experiments" or name.startswith("experiments.")
        }
        hostile = self.root / "hostile-cue-numpy"
        hostile.mkdir()
        (hostile / "numpy.py").write_text(
            'raise RuntimeError("hostile cue NumPy shadow imported")\n',
            encoding="utf-8",
        )
        sys.path.insert(0, str(hostile))
        try:
            with publisher._use_nursery_cue_association_binding(
                publisher.NURSERY_CUE_ASSOCIATION_V1_1_BINDING
            ):
                with publisher._isolated_nursery_cue_association_validator(
                    PROJECT_ROOT
                ) as validator:
                    base_package = (
                        publisher.NURSERY_CUE_ASSOCIATION_BASE_PACKAGE
                    )
                    self.assertIsNotNone(base_package)
                    numpy_modules = (
                        validator,
                        validator.model,
                        validator.runner,
                        validator.model.v2,
                        sys.modules[f"{base_package}.model"],
                        sys.modules[f"{base_package}.runner"],
                    )
                    for module in numpy_modules:
                        self.assertIs(module.np, authenticated_numpy)
                    self.assertFalse(
                        hasattr(
                            sys.modules[f"{base_package}.validate_results"],
                            "np",
                        )
                    )
        finally:
            sys.path[:] = previous_path
        self.assertIs(sys.modules["numpy"], authenticated_numpy)
        observed_experiments = {
            name: module
            for name, module in sys.modules.items()
            if name == "experiments" or name.startswith("experiments.")
        }
        self.assertEqual(set(observed_experiments), set(previous_experiments))
        for name, module in previous_experiments.items():
            self.assertIs(observed_experiments[name], module)

        fake_numpy = SimpleNamespace(
            __file__=str(hostile / "numpy.py"),
            __version__="2.2.6",
        )
        with (
            mock.patch.dict(sys.modules, {"numpy": fake_numpy}),
            publisher._use_nursery_cue_association_binding(
                publisher.NURSERY_CUE_ASSOCIATION_V1_1_BINDING
            ),
            self.assertRaisesRegex(
                publisher.PublicationError,
                "authenticated NumPy identity changed",
            ),
        ):
            with publisher._isolated_nursery_cue_association_validator(
                PROJECT_ROOT
            ):
                self.fail("unauthenticated NumPy unexpectedly entered validator")

    def test_receipt_submitted_projection_requires_exact_result_review_handoff(
        self,
    ) -> None:
        exact = {
            "blockers": ["missing_review:result"],
            "next_action": "review_result",
            "next_role": "result_reviewer",
            "stage": "receipt_submitted",
        }
        self.assertTrue(
            publisher._is_exact_receipt_submitted_projection(exact, self.spec)
        )
        mutants = (
            {**exact, "blockers": []},
            {**exact, "blockers": ["missing_review:software"]},
            {
                **exact,
                "blockers": ["missing_review:result", "missing_review:software"],
            },
            {**exact, "next_action": "publish_decision"},
            {**exact, "next_role": "decision_maker"},
            {**exact, "stage": "decision_pending"},
        )
        for mutant in mutants:
            with self.subTest(mutant=mutant):
                self.assertFalse(
                    publisher._is_exact_receipt_submitted_projection(
                        mutant, self.spec
                    )
                )
        no_result_review = deepcopy(self.spec)
        no_result_review["controls"]["required_review_kinds"] = ["software"]
        self.assertFalse(
            publisher._is_exact_receipt_submitted_projection(
                exact, no_result_review
            )
        )

    def test_orphaned_receipt_requires_same_exact_result_review_handoff(
        self,
    ) -> None:
        receipt_path = (
            f"program/living_mind/work_objects/{self.work_id}/run_receipt/"
            f"{'9' * 64}.json"
        )
        record = {
            "execution": {"execution_id": self.run_id},
            "object_sha256": "9" * 64,
            "prepublication_commit": self.source_commit,
            "work_id": self.work_id,
        }
        closure = {
            "run_receipts": [record],
            "work_spec": self.spec,
        }
        exact = {
            "blockers": ["missing_review:result"],
            "next_action": "review_result",
            "next_role": "result_reviewer",
            "stage": "receipt_submitted",
        }
        def patched_work_objects():
            return mock.patch.multiple(
                work_objects,
                validate_record=mock.DEFAULT,
                object_relative_path=mock.DEFAULT,
                load_affected_objects=mock.DEFAULT,
                validate_dependency_closure=mock.DEFAULT,
                validate_introductions=mock.DEFAULT,
                validate_git_causality=mock.DEFAULT,
            )

        with patched_work_objects() as methods, mock.patch.object(
            work_objects, "project_work", return_value=exact
        ):
            methods["validate_record"].return_value = record
            methods["object_relative_path"].return_value = Path(receipt_path)
            methods["load_affected_objects"].return_value = [record]
            methods["validate_dependency_closure"].return_value = {
                self.work_id: closure
            }
            self.assertIs(
                publisher._validate_orphaned_receipt_record(
                    self.repo,
                    record,
                    work_id=self.work_id,
                    run_id=self.run_id,
                    evidence_commit=self.source_commit,
                    receipt_path=receipt_path,
                ),
                self.spec,
            )
        with (
            patched_work_objects() as methods,
            mock.patch.object(
                work_objects,
                "project_work",
                return_value={**exact, "blockers": []},
            ),
            self.assertRaisesRegex(
                publisher.PublicationError, "does not refine"
            ),
        ):
            methods["validate_record"].return_value = record
            methods["object_relative_path"].return_value = Path(receipt_path)
            methods["load_affected_objects"].return_value = [record]
            methods["validate_dependency_closure"].return_value = {
                self.work_id: closure
            }
            publisher._validate_orphaned_receipt_record(
                self.repo,
                record,
                work_id=self.work_id,
                run_id=self.run_id,
                evidence_commit=self.source_commit,
                receipt_path=receipt_path,
            )

    def test_nursery_multiwell_v2_adapter_enforces_hard_control_completion(
        self,
    ) -> None:
        prereg_relative = publisher.NURSERY_MULTIWELL_V2_PREREG
        prereg = json.loads(
            (PROJECT_ROOT / prereg_relative).read_text(encoding="utf-8")
        )
        self.write_sealed(
            self.repo / prereg_relative,
            publisher._stable_bytes(prereg),
        )
        for relative in publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS:
            destination = self.repo / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(PROJECT_ROOT / relative, destination)
        subprocess.run(
            [
                "git",
                "add",
                "--",
                prereg_relative,
                *publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS,
            ],
            cwd=self.repo,
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", "add synthetic multiwell V2 authority"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        authority_commit = self.git("rev-parse", "HEAD")
        prereg_path = self.repo / prereg_relative
        prereg_receipt = {
            "bytes": prereg_path.stat().st_size,
            "path": prereg_relative,
            "sha256": publisher._sha256_file(prereg_path),
        }
        spec = deepcopy(self.spec)
        spec["claim_ceiling"] = [prereg["claim"]]
        spec["question"] = {
            "protocol_evidence_id": publisher.NURSERY_MULTIWELL_V2_PROTOCOL_ID
        }
        spec["scope"]["write_paths"] = sorted(
            {
                publisher.NURSERY_MULTIWELL_V2_OUTPUT,
                publisher.NURSERY_MULTIWELL_V2_CLAIM,
                f"{publisher.RECEIPT_ROOT}/{spec['work_id']}",
            }
        )
        command = {
            "argv": [
                "experiments/lm_core/run_exact_python.sh",
                "experiments/lm_core/nursery_multiwell_append_recall_v2/runner.py",
                "--mode",
                "governed",
                "--out-dir",
                publisher.NURSERY_MULTIWELL_V2_OUTPUT,
                "--lease-claim",
                publisher.NURSERY_MULTIWELL_V2_CLAIM,
            ],
            "command_id": publisher.NURSERY_MULTIWELL_V2_COMMAND_ID,
            "cwd": ".",
        }
        receipt = deepcopy(self.receipt)
        receipt["authority_commit"] = authority_commit
        receipt["command_id"] = publisher.NURSERY_MULTIWELL_V2_COMMAND_ID
        self.write_sealed(
            self.repo / publisher.NURSERY_MULTIWELL_V2_CLAIM,
            publisher._stable_bytes(
                {
                    "credit": False,
                    "experiment_id": publisher.NURSERY_MULTIWELL_V2_EXPERIMENT_ID,
                    "output_directory": publisher.NURSERY_MULTIWELL_V2_OUTPUT,
                    "preregistration_sha256": prereg_receipt["sha256"],
                    "protocol_evidence_id": publisher.NURSERY_MULTIWELL_V2_PROTOCOL_ID,
                    "schema": "nursery-multiwell-append-recall-v2-execution-claim-v1",
                    "work_id": spec["work_id"],
                    "work_spec_sha256": spec["object_sha256"],
                }
            ),
        )
        output = self.repo / publisher.NURSERY_MULTIWELL_V2_OUTPUT
        output.mkdir(parents=True)
        predicates = {
            key: True
            for key in (
                "append_retention",
                "cue_withdrawal",
                "direct_return",
                "nonerasure",
                "source_capture",
                "specificity",
                "transverse_margin",
            )
        }

        def replace_sealed(path: Path, raw: bytes) -> None:
            if path.exists():
                path.chmod(0o600)
                path.unlink()
            self.write_sealed(path, raw)

        def write_corpus(token: str) -> None:
            result = {
                "claim_ceiling": prereg["claim_ceiling"],
                "configuration": {
                    "cue_duration": prereg["execution"]["cue_duration"],
                    "direct_duration": prereg["execution"]["direct_duration"],
                    "replicates": prereg["execution"]["direct_replicates"],
                    "rk4_dt": prereg["execution"]["rk4_dt"],
                    "seeds": prereg["execution"]["master_seeds"],
                    "withdrawal_duration": prereg["execution"][
                        "withdrawal_duration"
                    ],
                },
                "custody": {
                    "preregistration": prereg_receipt,
                    "work_id": spec["work_id"],
                    "work_spec_sha256": spec["object_sha256"],
                },
                "experiment_id": publisher.NURSERY_MULTIWELL_V2_EXPERIMENT_ID,
                "governed": True,
                "schema": "nursery-multiwell-append-recall-v2-result-v1",
                "scientific_credit": False,
                "status": "scientific_execution_complete",
                "summary": {
                    "passed": token == publisher.NURSERY_MULTIWELL_V2_POSITIVE,
                    "predicates": predicates,
                },
                "terminal_token": token,
                "units": [
                    {"seed": seed} for seed in prereg["execution"]["master_seeds"]
                ],
            }
            replace_sealed(output / "result.json", publisher._stable_bytes(result))
            replace_sealed(
                output / "EXPERIMENT_JOURNAL.md", b"# synthetic V2 journal\n"
            )
            rows = [
                {
                    "bytes": (output / name).stat().st_size,
                    "path": name,
                    "sha256": publisher._sha256_file(output / name),
                }
                for name in ("EXPERIMENT_JOURNAL.md", "result.json")
            ]
            manifest = {
                "covered_bytes": sum(row["bytes"] for row in rows),
                "credit": False,
                "exclusions": ["output-manifest.json", "COMPLETE.json"],
                "file_count": 2,
                "files": rows,
                "result_path": "result.json",
                "result_sha256": publisher._sha256_file(output / "result.json"),
                "schema": "nursery-multiwell-append-recall-v2-output-manifest-v1",
            }
            replace_sealed(
                output / "output-manifest.json", publisher._stable_bytes(manifest)
            )
            replace_sealed(
                output / "COMPLETE.json",
                publisher._stable_bytes(
                    {
                        "credit": False,
                        "output_manifest_sha256": publisher._sha256_file(
                            output / "output-manifest.json"
                        ),
                        "result_sha256": publisher._sha256_file(
                            output / "result.json"
                        ),
                        "schema": "nursery-multiwell-append-recall-v2-complete-v1",
                        "terminal_token": token,
                    }
                ),
            )
            stdout = publisher._nursery_multiwell_stdout_bytes(
                result_bytes=(output / "result.json").stat().st_size,
                result_sha256=publisher._sha256_file(output / "result.json"),
                terminal_token=token,
            )
            receipt["stdout"] = {
                "bytes": len(stdout),
                "path": self.receipt["stdout"]["path"],
                "sha256": hashlib.sha256(stdout).hexdigest(),
            }

        for token in (
            "MULTIWELL_BOTH_HARD_CONTROLS_FAILED",
            "MULTIWELL_OVERWRITE_CONTROL_FAILED",
            "MULTIWELL_SCRAMBLE_CONTROL_FAILED",
            "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN",
        ):
            with self.subTest(token=token):
                write_corpus(token)
                with mock.patch.object(
                    publisher, "_validate_nursery_multiwell_v2_numeric_projection"
                ) as numeric:
                    validated = publisher._validate_nursery_multiwell_append_recall_v2(
                        self.repo, spec, self.candidate, receipt, command
                    )
                self.assertEqual(
                    validated.output_directory,
                    publisher.NURSERY_MULTIWELL_V2_OUTPUT,
                )
                numeric.assert_called_once()

        write_corpus("INVALID_ASSAY")
        with self.assertRaisesRegex(
            publisher.PublicationError, "terminal vocabulary"
        ):
            publisher._validate_nursery_multiwell_append_recall_v2(
                self.repo, spec, self.candidate, receipt, command
            )

        write_corpus("MULTIWELL_OVERWRITE_CONTROL_FAILED")
        bad_command = {**command, "command_id": "RUN_WRONG"}
        with self.assertRaisesRegex(publisher.PublicationError, "command identity"):
            publisher._validate_nursery_multiwell_append_recall_v2(
                self.repo, spec, self.candidate, receipt, bad_command
            )

        broad_spec = deepcopy(spec)
        broad_spec["scope"]["write_paths"].append("experiments/lm_core")
        with self.assertRaisesRegex(publisher.PublicationError, "write scope"):
            publisher._validate_nursery_multiwell_append_recall_v2(
                self.repo, broad_spec, self.candidate, receipt, command
            )

        complete = json.loads((output / "COMPLETE.json").read_text(encoding="utf-8"))
        complete["result_sha256"] = "0" * 64
        replace_sealed(output / "COMPLETE.json", publisher._stable_bytes(complete))
        with (
            mock.patch.object(
                publisher, "_validate_nursery_multiwell_v2_numeric_projection"
            ),
            self.assertRaisesRegex(publisher.PublicationError, "result envelope"),
        ):
            publisher._validate_nursery_multiwell_append_recall_v2(
                self.repo, spec, self.candidate, receipt, command
            )

    def test_nursery_multiwell_v2_validator_chamber_is_authority_exact(self) -> None:
        for relative in publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS:
            destination = self.repo / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(PROJECT_ROOT / relative, destination)
        marker = b'\nAUTHORITY_IMPORT_SENTINEL = "multiwell-v2-authority"\n'
        for relative in publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS:
            path = self.repo / relative
            path.write_bytes(path.read_bytes() + marker)
        subprocess.run(
            [
                "git",
                "add",
                "--",
                *publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS,
            ],
            cwd=self.repo,
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", "add V2 authority import sentinels"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        authority = self.git("rev-parse", "HEAD")
        authenticated = publisher._authenticate_nursery_multiwell_v2_executable_python(
            self.repo, authority
        )
        self.assertEqual(
            set(authenticated),
            set(publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS),
        )
        previous_path = list(sys.path)
        previous_modules = {
            name: module
            for name, module in sys.modules.items()
            if name == "experiments" or name.startswith("experiments.")
        }
        package = "experiments.lm_core.nursery_multiwell_append_recall_v2"
        with publisher._isolated_nursery_multiwell_v2_validator(
            self.repo
        ) as validator:
            self.assertEqual(sys.path[0], str(self.repo.resolve()))
            self.assertIs(validator.np, sys.modules["numpy"])
            self.assertIs(validator.model.np, sys.modules["numpy"])
            self.assertIs(validator.runner.np, sys.modules["numpy"])
            self.assertEqual(sys.modules["numpy"].__version__, "2.2.6")
            self.assertEqual(
                [Path(row).resolve() for row in sys.modules["experiments"].__path__],
                [(self.repo / "experiments").resolve()],
            )
            for module, relative in (
                (sys.modules[package], f"{package.replace('.', '/')}/__init__.py"),
                (validator.model, f"{package.replace('.', '/')}/model.py"),
                (validator.runner, f"{package.replace('.', '/')}/runner.py"),
                (
                    validator,
                    "experiments/lm_core/nursery_multiwell_append_recall_v2/"
                    "validate_results.py",
                ),
            ):
                self.assertEqual(
                    Path(module.__file__).resolve(), (self.repo / relative).resolve()
                )
                self.assertEqual(
                    module.AUTHORITY_IMPORT_SENTINEL, "multiwell-v2-authority"
                )
        self.assertEqual(sys.path, previous_path)
        observed = {
            name: module
            for name, module in sys.modules.items()
            if name == "experiments" or name.startswith("experiments.")
        }
        self.assertEqual(set(observed), set(previous_modules))
        for name, module in previous_modules.items():
            self.assertIs(observed[name], module)

        hostile = self.repo / publisher.NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS[2]
        pristine = hostile.read_bytes()
        hostile.write_bytes(pristine + b"\n# hostile local edit\n")
        with self.assertRaisesRegex(
            publisher.PublicationError, "differs from authority"
        ):
            publisher._authenticate_nursery_multiwell_v2_executable_python(
                self.repo, authority
            )
        hostile.write_bytes(pristine)

        with (
            mock.patch.object(
                publisher.importlib.util,
                "spec_from_file_location",
                side_effect=RuntimeError("forced V2 isolated load failure"),
            ),
            self.assertRaisesRegex(
                publisher.PublicationError, "forced V2 isolated load failure"
            ),
        ):
            with publisher._isolated_nursery_multiwell_v2_validator(self.repo):
                self.fail("failed V2 validator load unexpectedly yielded")
        self.assertEqual(sys.path, previous_path)
        observed = {
            name: module
            for name, module in sys.modules.items()
            if name == "experiments" or name.startswith("experiments.")
        }
        self.assertEqual(set(observed), set(previous_modules))
        for name, module in previous_modules.items():
            self.assertIs(observed[name], module)

    def test_nursery_multiwell_v2_numpy_runtime_rejects_ambient_and_shadow(
        self,
    ) -> None:
        with (
            mock.patch.object(
                publisher.sys,
                "executable",
                str(self.repo / "ambient-python"),
            ),
            self.assertRaisesRegex(
                publisher.PublicationError, "run_exact_python.sh"
            ),
        ):
            publisher._load_authenticated_nursery_multiwell_v2_numpy()

        hostile = self.root / "hostile-import"
        hostile.mkdir()
        (hostile / "numpy.py").write_text(
            'raise RuntimeError("hostile NumPy shadow imported")\n',
            encoding="utf-8",
        )
        bootstrap = (
            "import pathlib,sys;"
            "root=pathlib.Path(sys.argv[1]).resolve();"
            "hostile=pathlib.Path(sys.argv[2]).resolve();"
            "sys.path.insert(0,str(root));"
            "from experiments.lm_core.command_center import "
            "scientific_result_publisher as p;"
            "sys.path.insert(0,str(hostile));"
            "n=p._load_authenticated_nursery_multiwell_v2_numpy();"
            "assert pathlib.Path(n.__file__).resolve()!=hostile/'numpy.py';"
            "assert n.__version__=='2.2.6';"
            "print('AUTHENTICATED_NUMPY_SHADOW_REJECTED')"
        )
        completed = subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                "-c",
                bootstrap,
                str(PROJECT_ROOT),
                str(hostile),
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(
            completed.stdout.strip(), "AUTHENTICATED_NUMPY_SHADOW_REJECTED"
        )

        injected = (
            "import pathlib,sys,types;"
            "root=pathlib.Path(sys.argv[1]).resolve();"
            "sys.path.insert(0,str(root));"
            "from experiments.lm_core.command_center import "
            "scientific_result_publisher as p;"
            "fake=types.ModuleType('numpy');"
            "fake.__file__=str(root/'numpy.py');"
            "fake.__version__='2.2.6';"
            "sys.modules['numpy']=fake;"
            "caught=False;"
            "\ntry:p._load_authenticated_nursery_multiwell_v2_numpy()"
            "\nexcept p.PublicationError as exc:"
            " caught='NumPy identity differs' in str(exc)"
            "\nassert caught;"
            "print('PRELOADED_NUMPY_REJECTED')"
        )
        completed = subprocess.run(
            [sys.executable, "-I", "-B", "-c", injected, str(PROJECT_ROOT)],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout.strip(), "PRELOADED_NUMPY_REJECTED")

    def test_nursery_multiwell_adapter_enforces_terminal_corpus_and_negative_completion(
        self,
    ) -> None:
        prereg_relative = publisher.NURSERY_MULTIWELL_APPEND_RECALL_PREREG
        prereg = json.loads((PROJECT_ROOT / prereg_relative).read_text(encoding="utf-8"))
        self.write_sealed(
            self.repo / prereg_relative,
            publisher._stable_bytes(prereg),
        )
        for relative in publisher.NURSERY_MULTIWELL_EXECUTABLE_PYTHON_PATHS:
            destination = self.repo / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(PROJECT_ROOT / relative, destination)
        subprocess.run(
            [
                "git",
                "add",
                "--",
                prereg_relative,
                *publisher.NURSERY_MULTIWELL_EXECUTABLE_PYTHON_PATHS,
            ],
            cwd=self.repo,
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", "add synthetic multiwell prereg authority"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        authority_commit = self.git("rev-parse", "HEAD")
        prereg_path = self.repo / prereg_relative
        prereg_receipt = {
            "bytes": prereg_path.stat().st_size,
            "path": prereg_relative,
            "sha256": publisher._sha256_file(prereg_path),
        }
        claim = prereg["claim"]
        spec = deepcopy(self.spec)
        spec["claim_ceiling"] = [claim]
        spec["question"] = {
            "protocol_evidence_id": publisher.NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID
        }
        spec["scope"]["write_paths"] = sorted(
            {
                publisher.NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
                publisher.NURSERY_MULTIWELL_APPEND_RECALL_CLAIM,
                f"{publisher.RECEIPT_ROOT}/{spec['work_id']}",
            }
        )
        command = {
            "argv": [
                "experiments/lm_core/run_exact_python.sh",
                "experiments/lm_core/nursery_multiwell_append_recall_v1/runner.py",
                "--mode",
                "governed",
                "--out-dir",
                publisher.NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
                "--lease-claim",
                publisher.NURSERY_MULTIWELL_APPEND_RECALL_CLAIM,
            ],
            "cwd": ".",
        }
        receipt = deepcopy(self.receipt)
        receipt["authority_commit"] = authority_commit
        self.write_sealed(
            self.repo / publisher.NURSERY_MULTIWELL_APPEND_RECALL_CLAIM,
            publisher._stable_bytes(
                {
                    "credit": False,
                    "experiment_id": publisher.NURSERY_MULTIWELL_APPEND_RECALL_EXPERIMENT_ID,
                    "output_directory": publisher.NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
                    "preregistration_sha256": prereg_receipt["sha256"],
                    "protocol_evidence_id": publisher.NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID,
                    "schema": "nursery-multiwell-append-recall-v1-execution-claim-v1",
                    "work_id": spec["work_id"],
                    "work_spec_sha256": spec["object_sha256"],
                }
            ),
        )
        output = self.repo / publisher.NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT
        output.mkdir(parents=True)

        predicate_names = (
            "append_retention",
            "cue_withdrawal",
            "direct_return",
            "nonerasure",
            "source_capture",
            "specificity",
            "transverse_margin",
        )

        def replace_sealed(path: Path, raw: bytes) -> None:
            if path.exists():
                path.chmod(0o600)
                path.unlink()
            self.write_sealed(path, raw)

        def seal_chain(token: str, *, bind_stdout: bool) -> None:
            rows = [
                {
                    "bytes": (output / name).stat().st_size,
                    "path": name,
                    "sha256": publisher._sha256_file(output / name),
                }
                for name in ("EXPERIMENT_JOURNAL.md", "result.json")
            ]
            manifest = {
                "covered_bytes": sum(row["bytes"] for row in rows),
                "credit": False,
                "exclusions": ["output-manifest.json", "COMPLETE.json"],
                "file_count": len(rows),
                "files": rows,
                "result_path": "result.json",
                "result_sha256": publisher._sha256_file(output / "result.json"),
                "schema": "nursery-multiwell-append-recall-v1-output-manifest-v1",
            }
            replace_sealed(
                output / "output-manifest.json", publisher._stable_bytes(manifest)
            )
            replace_sealed(
                output / "COMPLETE.json",
                publisher._stable_bytes(
                    {
                        "credit": False,
                        "output_manifest_sha256": publisher._sha256_file(
                            output / "output-manifest.json"
                        ),
                        "result_sha256": publisher._sha256_file(output / "result.json"),
                        "schema": "nursery-multiwell-append-recall-v1-complete-v1",
                        "terminal_token": token,
                    }
                ),
            )
            if bind_stdout:
                result_path = output / "result.json"
                stdout_raw = publisher._nursery_multiwell_stdout_bytes(
                    result_bytes=result_path.stat().st_size,
                    result_sha256=publisher._sha256_file(result_path),
                    terminal_token=token,
                )
                receipt["stdout"] = {
                    "bytes": len(stdout_raw),
                    "path": self.receipt["stdout"]["path"],
                    "sha256": hashlib.sha256(stdout_raw).hexdigest(),
                }

        def write_corpus(token: str, predicates: dict[str, bool]) -> None:
            result = {
                "claim_ceiling": prereg["claim_ceiling"],
                "configuration": {
                    "cue_duration": prereg["execution"]["cue_duration"],
                    "direct_duration": prereg["execution"]["direct_duration"],
                    "replicates": prereg["execution"]["direct_replicates"],
                    "rk4_dt": prereg["execution"]["rk4_dt"],
                    "seeds": prereg["execution"]["master_seeds"],
                    "withdrawal_duration": prereg["execution"][
                        "withdrawal_duration"
                    ],
                },
                "custody": {
                    "preregistration": prereg_receipt,
                    "work_id": spec["work_id"],
                    "work_spec_sha256": spec["object_sha256"],
                },
                "experiment_id": publisher.NURSERY_MULTIWELL_APPEND_RECALL_EXPERIMENT_ID,
                "governed": True,
                "schema": "nursery-multiwell-append-recall-v1-result-v1",
                "scientific_credit": False,
                "status": "scientific_execution_complete",
                "summary": {
                    "passed": token
                    == publisher.NURSERY_MULTIWELL_APPEND_RECALL_POSITIVE,
                    "predicates": predicates,
                },
                "terminal_token": token,
                "units": [
                    {"seed": seed} for seed in prereg["execution"]["master_seeds"]
                ],
            }
            replace_sealed(output / "result.json", publisher._stable_bytes(result))
            replace_sealed(output / "EXPERIMENT_JOURNAL.md", b"# synthetic journal\n")
            seal_chain(token, bind_stdout=True)

        all_pass = {name: True for name in predicate_names}
        write_corpus(publisher.NURSERY_MULTIWELL_APPEND_RECALL_POSITIVE, all_pass)
        with mock.patch.object(
            publisher, "_validate_nursery_multiwell_numeric_projection"
        ) as numeric:
            validated = publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )
        self.assertEqual(
            validated.output_directory,
            publisher.NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
        )
        numeric.assert_called_once()

        negative = dict(all_pass)
        negative["direct_return"] = False
        negative_token = "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN"
        write_corpus(negative_token, negative)
        with mock.patch.object(
            publisher, "_validate_nursery_multiwell_numeric_projection"
        ):
            validated = publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )
        self.assertEqual(validated.primary_result["path"].split("/")[-1], "result.json")

        write_corpus(negative_token, all_pass)
        with (
            mock.patch.object(
                publisher, "_validate_nursery_multiwell_numeric_projection"
            ),
            self.assertRaisesRegex(publisher.PublicationError, "terminal result envelope"),
        ):
            publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )

        write_corpus(negative_token, negative)
        complete = json.loads((output / "COMPLETE.json").read_text(encoding="utf-8"))
        complete["result_sha256"] = "0" * 64
        replace_sealed(output / "COMPLETE.json", publisher._stable_bytes(complete))
        with (
            mock.patch.object(
                publisher, "_validate_nursery_multiwell_numeric_projection"
            ),
            self.assertRaisesRegex(publisher.PublicationError, "completion chain"),
        ):
            publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )

        write_corpus(negative_token, negative)
        self.write_sealed(output / "unexpected.json", b"{}\n")
        with self.assertRaisesRegex(publisher.PublicationError, "path census"):
            publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )

        (output / "unexpected.json").chmod(0o600)
        (output / "unexpected.json").unlink()
        write_corpus(negative_token, negative)
        receipt["stdout"]["sha256"] = "0" * 64
        with (
            mock.patch.object(
                publisher, "_validate_nursery_multiwell_numeric_projection"
            ) as numeric,
            self.assertRaisesRegex(publisher.PublicationError, "stdout is not bound"),
        ):
            publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )
        numeric.assert_not_called()

        write_corpus(negative_token, negative)
        result_path = output / "result.json"
        tampered = json.loads(result_path.read_text(encoding="utf-8"))
        tampered["units"][0]["forged_correct"] = 16
        replace_sealed(result_path, publisher._stable_bytes(tampered))
        seal_chain(negative_token, bind_stdout=False)
        with (
            mock.patch.object(
                publisher, "_validate_nursery_multiwell_numeric_projection"
            ) as numeric,
            self.assertRaisesRegex(publisher.PublicationError, "stdout is not bound"),
        ):
            publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, spec, self.candidate, receipt, command
            )
        numeric.assert_not_called()

        write_corpus(negative_token, negative)
        broad_spec = deepcopy(spec)
        broad_spec["scope"]["write_paths"].append("experiments/lm_core")
        with (
            mock.patch.object(
                publisher, "_validate_nursery_multiwell_numeric_projection"
            ) as numeric,
            self.assertRaisesRegex(publisher.PublicationError, "write scope is not exact"),
        ):
            publisher._validate_nursery_multiwell_append_recall_v1(
                self.repo, broad_spec, self.candidate, receipt, command
            )
        numeric.assert_not_called()

        for relative in publisher.NURSERY_MULTIWELL_EXECUTABLE_PYTHON_PATHS:
            with self.subTest(dirty_executable=relative):
                write_corpus(negative_token, negative)
                path = self.repo / relative
                pristine = path.read_bytes()
                path.write_bytes(pristine + b"\n# hostile local edit\n")
                try:
                    with (
                        mock.patch.object(
                            publisher,
                            "_validate_nursery_multiwell_numeric_projection",
                        ) as numeric,
                        self.assertRaisesRegex(
                            publisher.PublicationError,
                            "executable source differs from authority",
                        ),
                    ):
                        publisher._validate_nursery_multiwell_append_recall_v1(
                            self.repo, spec, self.candidate, receipt, command
                        )
                    numeric.assert_not_called()
                finally:
                    path.write_bytes(pristine)

        package_name = "experiments.lm_core.nursery_multiwell_append_recall_v1"
        invoking_modules = {
            "experiments.lm_core": importlib.import_module("experiments.lm_core"),
            package_name: importlib.import_module(package_name),
            f"{package_name}.model": importlib.import_module(f"{package_name}.model"),
            f"{package_name}.runner": importlib.import_module(f"{package_name}.runner"),
        }
        marker_relatives = (
            "experiments/lm_core/__init__.py",
            f"{package_name.replace('.', '/')}/__init__.py",
            f"{package_name.replace('.', '/')}/model.py",
            f"{package_name.replace('.', '/')}/runner.py",
        )
        marker = b'\nAUTHORITY_IMPORT_SENTINEL = "authority-worktree"\n'
        for relative in marker_relatives:
            path = self.repo / relative
            path.write_bytes(path.read_bytes() + marker)
            self.assertNotEqual(
                path.read_bytes(),
                (PROJECT_ROOT / relative).read_bytes(),
            )
        subprocess.run(
            ["git", "add", "--", *marker_relatives], cwd=self.repo, check=True
        )
        subprocess.run(
            ["git", "commit", "-m", "add authority import sentinels"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        isolation_authority = self.git("rev-parse", "HEAD")
        authenticated = publisher._authenticate_nursery_multiwell_executable_python(
            self.repo, isolation_authority
        )
        self.assertEqual(
            set(authenticated),
            set(publisher.NURSERY_MULTIWELL_EXECUTABLE_PYTHON_PATHS),
        )

        previous_path = list(sys.path)
        previous_modules = {
            name: module
            for name, module in sys.modules.items()
            if name == "experiments" or name.startswith("experiments.")
        }

        def assert_import_state_restored() -> None:
            self.assertEqual(sys.path, previous_path)
            observed = {
                name: module
                for name, module in sys.modules.items()
                if name == "experiments" or name.startswith("experiments.")
            }
            self.assertEqual(set(observed), set(previous_modules))
            for name, module in previous_modules.items():
                self.assertIs(observed[name], module)

        with publisher._isolated_nursery_multiwell_validator(self.repo) as validator:
            self.assertEqual(sys.path[0], str(self.repo.resolve()))
            namespace_paths = [
                Path(row).resolve()
                for row in sys.modules["experiments"].__path__
            ]
            self.assertEqual(namespace_paths, [(self.repo / "experiments").resolve()])
            isolated = {
                "experiments.lm_core": sys.modules["experiments.lm_core"],
                package_name: sys.modules[package_name],
                f"{package_name}.model": validator.model,
                f"{package_name}.runner": validator.runner,
            }
            for name, module in isolated.items():
                relative = {
                    "experiments.lm_core": "experiments/lm_core/__init__.py",
                    package_name: f"{package_name.replace('.', '/')}/__init__.py",
                    f"{package_name}.model": f"{package_name.replace('.', '/')}/model.py",
                    f"{package_name}.runner": f"{package_name.replace('.', '/')}/runner.py",
                }[name]
                origin = Path(module.__file__).resolve()
                self.assertEqual(origin, (self.repo / relative).resolve())
                self.assertEqual(origin.read_bytes(), (self.repo / relative).read_bytes())
                self.assertEqual(
                    publisher._sha256_file(origin), authenticated[relative]["sha256"]
                )
                self.assertEqual(
                    module.AUTHORITY_IMPORT_SENTINEL, "authority-worktree"
                )
                self.assertIsNot(module, invoking_modules[name])
            self.assertEqual(
                Path(validator.__file__).resolve(),
                (
                    self.repo
                    / "experiments/lm_core/nursery_multiwell_append_recall_v1/validate_results.py"
                ).resolve(),
            )
        assert_import_state_restored()

        with (
            mock.patch.object(
                publisher.importlib.util,
                "spec_from_file_location",
                side_effect=RuntimeError("forced isolated load failure"),
            ),
            self.assertRaisesRegex(
                publisher.PublicationError, "forced isolated load failure"
            ),
        ):
            with publisher._isolated_nursery_multiwell_validator(self.repo):
                self.fail("failed validator load unexpectedly yielded")
        assert_import_state_restored()

    def test_bulk_corpus_is_refused_before_git_publication(self) -> None:
        protocol = self.synthetic_adapter(
            self.repo, self.spec, self.candidate, self.receipt, self.command
        )
        oversized = publisher.ProtocolResult(
            **{
                **protocol.__dict__,
                "corpus_bytes": publisher.MAX_GIT_CORPUS_BYTES + 1,
            }
        )
        with self.assertRaisesRegex(
            publisher.PublicationError, "Git is the authority ledger"
        ):
            publisher._require_git_sized_corpus(oversized)
        publisher._require_git_sized_corpus(protocol)

    def test_happy_path_commits_corpus_then_immutable_v2_receipt(self) -> None:
        result = self.publish()
        self.assertEqual(result["publication_status"], "receipt_submitted")
        self.assertFalse(result["credit"])
        self.assertEqual(self.git("rev-list", "--count", f"{self.source_commit}..HEAD"), "2")
        object_path = (
            self.repo
            / "program/living_mind/work_objects"
            / self.work_id
            / "run_receipt"
            / f"{result['run_receipt_sha256']}.json"
        )
        self.assertEqual(object_path.stat().st_mode & 0o222, 0)
        record = json.loads(object_path.read_text(encoding="utf-8"))
        self.assertEqual(work_objects.schema_errors(
            record,
            json.loads((self.repo / "program/living_mind/run_receipt.schema.json").read_text()),
        ), [])
        self.assertEqual(record["object_sha256"], work_objects.object_sha256(record))
        self.assertEqual(record["execution"]["environment_sha256"], self.command["environment_sha256"])
        self.assertTrue((self.run_dir / "scientific-result-publication-v1/30-sealed.json").is_file())
        self.assertEqual(self.git("status", "--porcelain"), "")
        with self.assertRaisesRegex(publisher.PublicationError, "replay refused"):
            self.publish()

    def test_exact_recovery_rolls_forward_after_evidence_commit(self) -> None:
        with (
            mock.patch.object(
                publisher,
                "_commit_run_receipt",
                side_effect=publisher.PublicationError("injected crash before receipt"),
            ),
            self.assertRaisesRegex(publisher.PublicationError, "injected crash"),
        ):
            self.publish()
        self.assertEqual(self.git("rev-list", "--count", f"{self.source_commit}..HEAD"), "1")
        publication_dir = self.run_dir / "scientific-result-publication-v1"
        self.assertTrue((publication_dir / "10-evidence-committed.json").is_file())
        self.assertFalse((publication_dir / "20-receipt-committed.json").exists())
        recovered = self.publish(recover=True)
        self.assertEqual(recovered["publication_status"], "receipt_submitted")
        self.assertEqual(self.git("rev-list", "--count", f"{self.source_commit}..HEAD"), "2")

    def test_recovery_reconstructs_after_plan_before_object_parent(self) -> None:
        original_journal = publisher._journal

        def crash_after_plan(path, value, *, recover):
            result = original_journal(path, value, recover=recover)
            if path.name == "15-receipt-plan.json":
                raise publisher.PublicationError("injected crash after receipt plan")
            return result

        with (
            mock.patch.object(publisher, "_journal", side_effect=crash_after_plan),
            self.assertRaisesRegex(publisher.PublicationError, "after receipt plan"),
        ):
            self.publish()
        publication = self.run_dir / "scientific-result-publication-v1"
        plan = json.loads((publication / "15-receipt-plan.json").read_text())
        destination = self.repo / plan["run_receipt_path"]
        self.assertFalse(destination.exists())
        recovered = self.publish(recover=True)
        self.assertEqual(recovered["publication_status"], "receipt_submitted")
        self.assertTrue(destination.is_file())

    def test_recovery_refuses_rehashed_but_cross_unbound_journal(self) -> None:
        original_journal = publisher._journal

        def crash_after_plan(path, value, *, recover):
            result = original_journal(path, value, recover=recover)
            if path.name == "15-receipt-plan.json":
                raise publisher.PublicationError("injected crash after receipt plan")
            return result

        with (
            mock.patch.object(publisher, "_journal", side_effect=crash_after_plan),
            self.assertRaisesRegex(publisher.PublicationError, "after receipt plan"),
        ):
            self.publish()
        prepared_path = (
            self.run_dir
            / "scientific-result-publication-v1"
            / "00-prepared.json"
        )
        prepared = json.loads(prepared_path.read_text())
        prepared.pop("record_sha256")
        prepared["manifest_sha256"] = "f" * 64
        prepared["record_sha256"] = hashlib.sha256(
            publisher._stable_bytes(prepared)
        ).hexdigest()
        prepared_path.chmod(0o600)
        prepared_path.write_bytes(publisher._stable_bytes(prepared))
        prepared_path.chmod(0o444)
        with self.assertRaisesRegex(publisher.PublicationError, "identity differs"):
            self.publish(recover=True)

    def test_recovery_rolls_forward_orphan_leaf_without_reinvoking_adapter(self) -> None:
        original_run = publisher._run

        def crash_before_receipt_add(argv, cwd, *, check=True, binary=False):
            if (
                list(argv[:3]) == ["git", "add", "--"]
                and any("/run_receipt/" in str(value) for value in argv[3:])
            ):
                raise publisher.PublicationError("injected crash after receipt leaf")
            return original_run(argv, cwd, check=check, binary=binary)

        with (
            mock.patch.object(publisher, "_run", side_effect=crash_before_receipt_add),
            self.assertRaisesRegex(publisher.PublicationError, "after receipt leaf"),
        ):
            self.publish()
        publication = self.run_dir / "scientific-result-publication-v1"
        plan = json.loads((publication / "15-receipt-plan.json").read_text())
        self.assertTrue((self.repo / plan["run_receipt_path"]).is_file())
        self.assertFalse((publication / "20-receipt-committed.json").exists())
        with (
            mock.patch.object(
                publisher,
                "_validate_orphaned_receipt_record",
                return_value=self.spec,
            ),
            mock.patch.object(
                self,
                "synthetic_adapter",
                side_effect=AssertionError("adapter must not run after receipt planning"),
            ),
        ):
            recovered = self.publish(recover=True)
        self.assertEqual(recovered["publication_status"], "receipt_submitted")
        self.assertTrue((publication / "30-sealed.json").is_file())

    def test_recovery_seals_writable_orphan_created_before_chmod(self) -> None:
        original_publish = work_objects.publish_object

        def publish_then_crash(root, record):
            original_publish(root, record)
            raise publisher.PublicationError("injected crash before orphan chmod")

        with (
            mock.patch.object(work_objects, "publish_object", side_effect=publish_then_crash),
            self.assertRaisesRegex(publisher.PublicationError, "before orphan chmod"),
        ):
            self.publish()
        publication = self.run_dir / "scientific-result-publication-v1"
        plan = json.loads((publication / "15-receipt-plan.json").read_text())
        orphan = self.repo / plan["run_receipt_path"]
        self.assertNotEqual(orphan.stat().st_mode & 0o222, 0)
        with (
            mock.patch.object(
                publisher,
                "_validate_orphaned_receipt_record",
                return_value=self.spec,
            ),
            mock.patch.object(
                self,
                "synthetic_adapter",
                side_effect=AssertionError("adapter must not run after receipt planning"),
            ),
        ):
            recovered = self.publish(recover=True)
        self.assertEqual(recovered["publication_status"], "receipt_submitted")
        self.assertEqual(orphan.stat().st_mode & 0o222, 0)

    def test_recovery_rolls_forward_receipt_commit_without_reinvoking_adapter(self) -> None:
        original_journal = publisher._journal

        def crash_before_twenty(path, value, *, recover):
            if path.name == "20-receipt-committed.json":
                raise publisher.PublicationError("injected crash before receipt journal")
            return original_journal(path, value, recover=recover)

        with (
            mock.patch.object(publisher, "_journal", side_effect=crash_before_twenty),
            self.assertRaisesRegex(publisher.PublicationError, "before receipt journal"),
        ):
            self.publish()
        publication = self.run_dir / "scientific-result-publication-v1"
        self.assertTrue((publication / "15-receipt-plan.json").is_file())
        self.assertFalse((publication / "20-receipt-committed.json").exists())
        with (
            mock.patch.object(
                publisher,
                "_load_committed_receipt_spec",
                return_value=self.spec,
            ),
            mock.patch.object(
                self,
                "synthetic_adapter",
                side_effect=AssertionError("HEAD-sensitive adapter must not rerun"),
            ),
        ):
            recovered = self.publish(recover=True)
        self.assertEqual(recovered["publication_status"], "receipt_submitted")
        self.assertTrue((publication / "20-receipt-committed.json").is_file())
        self.assertTrue((publication / "30-sealed.json").is_file())

    def test_forged_twenty_journal_cannot_finalize_recovery(self) -> None:
        original_journal = publisher._journal

        def crash_before_twenty(path, value, *, recover):
            if path.name == "20-receipt-committed.json":
                raise publisher.PublicationError("injected crash before twenty")
            return original_journal(path, value, recover=recover)

        with (
            mock.patch.object(publisher, "_journal", side_effect=crash_before_twenty),
            self.assertRaisesRegex(publisher.PublicationError, "before twenty"),
        ):
            self.publish()
        publication = self.run_dir / "scientific-result-publication-v1"
        plan = json.loads((publication / "15-receipt-plan.json").read_text())
        publisher._write_exclusive(
            publication / "20-receipt-committed.json",
            {
                "credit": False,
                "run_id": self.run_id,
                "run_receipt_commit": self.source_commit,
                "run_receipt_sha256": plan["run_receipt_sha256"],
                "run_receipt_tree": self.source_tree,
                "schema": publisher.JOURNAL_SCHEMA,
                "stage": "receipt_committed",
                "work_id": self.work_id,
            },
        )
        with (
            mock.patch.object(
                publisher,
                "_load_committed_receipt_spec",
                return_value=self.spec,
            ),
            self.assertRaisesRegex(publisher.PublicationError, "not exact execution HEAD"),
        ):
            self.publish(recover=True)
        self.assertFalse((publication / "30-sealed.json").exists())

    def test_recovery_refuses_tampered_evidence(self) -> None:
        with (
            mock.patch.object(
                publisher,
                "_commit_run_receipt",
                side_effect=publisher.PublicationError("injected crash before receipt"),
            ),
            self.assertRaisesRegex(
                publisher.PublicationError, "^injected crash before receipt$"
            ),
        ):
            self.publish()
        self.assertEqual(self.git("rev-list", "--count", f"{self.source_commit}..HEAD"), "1")
        publication_dir = self.run_dir / "scientific-result-publication-v1"
        self.assertTrue((publication_dir / "10-evidence-committed.json").is_file())
        self.assertFalse((publication_dir / "20-receipt-committed.json").exists())
        self.assertEqual(self.git("status", "--porcelain"), "")
        manifest = next(
            self.repo.glob(
                f"{publisher.RECEIPT_ROOT}/{self.work_id}/scientific-results/"
                f"{self.run_id}/publisher-manifest.json"
            )
        )
        manifest.chmod(0o600)
        manifest.write_text('{"tampered":true}\n', encoding="utf-8")
        manifest.chmod(0o444)
        with self.assertRaisesRegex(publisher.PublicationError, "mutable or partial"):
            self.publish(recover=True)
        self.assertEqual(self.git("rev-list", "--count", f"{self.source_commit}..HEAD"), "1")

    def assert_refused_with_incident(self) -> None:
        with self.assertRaises(publisher.PublicationError):
            self.publish()
        incident = self.run_dir / "scientific-result-incident.json"
        self.assertTrue(incident.is_file())
        self.assertEqual(incident.stat().st_mode & 0o222, 0)
        self.assertFalse(json.loads(incident.read_text())["credit"])

    def test_truncated_runtime_is_preserved_as_credit_false_incident(self) -> None:
        self.receipt["stdout_truncated"] = True
        inner = dict(self.receipt)
        inner.pop("receipt_sha256")
        self.receipt["receipt_sha256"] = hashlib.sha256(
            publisher._stable_bytes(inner)
        ).hexdigest()
        self.write_operational_receipt(self.receipt)
        self.assert_refused_with_incident()

    def test_unexplained_post_authority_source_commit_is_refused(self) -> None:
        source = self.repo / "experiments/synthetic/input.json"
        source.write_text('{"input":"drifted"}\n', encoding="utf-8")
        subprocess.run(["git", "add", "--", str(source.relative_to(self.repo))], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "commit", "-m", "unreviewed source drift"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        self.receipt["source_commit_after"] = self.git("rev-parse", "HEAD")
        self.receipt["source_tree_after"] = self.git("rev-parse", "HEAD^{tree}")
        inner = dict(self.receipt)
        inner.pop("receipt_sha256")
        self.receipt["receipt_sha256"] = hashlib.sha256(
            publisher._stable_bytes(inner)
        ).hexdigest()
        self.write_operational_receipt(self.receipt)
        with self.assertRaisesRegex(publisher.PublicationError, "direct authority child"):
            self.publish()

    def test_runtime_credit_and_symbolic_git_seals_are_refused(self) -> None:
        for mutation, message in (
            (("credit", True), "custody v2"),
            (("authority_commit", "HEAD"), "exact object ID"),
        ):
            value = deepcopy(self.receipt)
            value[mutation[0]] = mutation[1]
            inner = dict(value)
            inner.pop("receipt_sha256")
            value["receipt_sha256"] = hashlib.sha256(
                publisher._stable_bytes(inner)
            ).hexdigest()
            self.write_operational_receipt(value)
            with self.assertRaisesRegex(publisher.PublicationError, message):
                publisher._validate_operational_receipt(
                    self.run_dir, self.work_id, self.run_id, self.spec, self.candidate
                )

    def test_operational_numeric_and_executor_envelopes_are_exact(self) -> None:
        mutations = []
        exit_bool = deepcopy(self.receipt)
        exit_bool["exit_code"] = False
        mutations.append(exit_bool)
        empty_actor = deepcopy(self.receipt)
        empty_actor["executor"]["actor_id"] = ""
        mutations.append(empty_actor)
        extra_executor = deepcopy(self.receipt)
        extra_executor["executor"]["unexpected"] = "smuggled"
        mutations.append(extra_executor)
        stream_bool = deepcopy(self.receipt)
        stream_bool["stderr"]["bytes"] = False
        mutations.append(stream_bool)
        for value in mutations:
            inner = dict(value)
            inner.pop("receipt_sha256")
            value["receipt_sha256"] = hashlib.sha256(
                publisher._stable_bytes(inner)
            ).hexdigest()
            self.write_operational_receipt(value)
            with self.assertRaises(publisher.PublicationError):
                publisher._validate_operational_receipt(
                    self.run_dir, self.work_id, self.run_id, self.spec, self.candidate
                )

    def test_status_never_treats_corrupt_terminal_journal_as_complete(self) -> None:
        publication = self.run_dir / "scientific-result-publication-v1"
        publication.mkdir()
        self.write_sealed(publication / "30-sealed.json", b'{"truncated":')
        status = publisher.publication_status(self.coord, self.work_id, self.run_id)
        self.assertFalse(status["publication_complete"])
        self.assertTrue(status["diagnostics"])

    def test_status_cross_binds_completed_journal(self) -> None:
        self.publish()
        prepared_path = (
            self.run_dir
            / "scientific-result-publication-v1"
            / "00-prepared.json"
        )
        prepared = json.loads(prepared_path.read_text())
        prepared.pop("record_sha256")
        prepared["manifest_sha256"] = "f" * 64
        prepared["record_sha256"] = hashlib.sha256(
            publisher._stable_bytes(prepared)
        ).hexdigest()
        prepared_path.chmod(0o600)
        prepared_path.write_bytes(publisher._stable_bytes(prepared))
        prepared_path.chmod(0o444)
        status = publisher.publication_status(self.coord, self.work_id, self.run_id)
        self.assertFalse(status["publication_complete"])
        self.assertIn("not cross-bound", status["diagnostics"][0])

    def test_stream_snapshot_cannot_be_swapped_during_publication(self) -> None:
        original = (self.run_dir / "stdout.txt").read_bytes()
        original_adapter = self.synthetic_adapter

        def mutating_adapter(*args):
            protocol = original_adapter(*args)
            path = self.run_dir / "stdout.txt"
            path.chmod(0o600)
            path.write_bytes(b"swapped after validation\n")
            path.chmod(0o444)
            return protocol

        with mock.patch.object(self, "synthetic_adapter", side_effect=mutating_adapter):
            result = self.publish()
        evidence_stdout = (
            self.repo
            / publisher.RECEIPT_ROOT
            / self.work_id
            / "scientific-results"
            / self.run_id
            / "stdout.txt"
        )
        self.assertEqual(evidence_stdout.read_bytes(), original)
        self.assertEqual(result["publication_status"], "receipt_submitted")

    def test_mutable_corpus_is_preserved_as_credit_false_incident(self) -> None:
        (self.output / "result.json").chmod(0o644)
        self.assert_refused_with_incident()

    def test_partial_corpus_is_preserved_as_credit_false_incident(self) -> None:
        (self.output / "COMPLETE.json").chmod(0o600)
        (self.output / "COMPLETE.json").unlink()
        self.assert_refused_with_incident()

    def test_overquota_corpus_is_preserved_as_credit_false_incident(self) -> None:
        self.write_sealed(self.output / "large.json", b"x" * 5000)
        self.assert_refused_with_incident()

    def test_inventory_and_parser_reject_hostile_files_and_json(self) -> None:
        hostile_root = self.root / "hostile"
        hostile_root.mkdir()
        target = hostile_root / "target.json"
        self.write_sealed(target, b"{}\n")
        os.symlink(target, hostile_root / "link.json")
        with self.assertRaisesRegex(publisher.PublicationError, "symlink"):
            publisher._inventory_tree(hostile_root, "experiments/hostile")
        (hostile_root / "link.json").unlink()
        os.link(target, hostile_root / "hardlink.json")
        with self.assertRaisesRegex(publisher.PublicationError, "linked or mutable"):
            publisher._inventory_tree(hostile_root, "experiments/hostile")
        with self.assertRaisesRegex(publisher.PublicationError, "strict JSON"):
            publisher._strict_json_bytes(b'{"a":1,"a":2}\n', "duplicate")
        with self.assertRaisesRegex(publisher.PublicationError, "strict JSON"):
            publisher._strict_json_bytes(b'{"a":NaN}\n', "nonfinite")

    def test_run_directory_refuses_intermediate_symlink_escape(self) -> None:
        coord = self.root / "hostile-coord"
        runs = coord / "research-runtime-v1/runs"
        runs.mkdir(parents=True)
        outside = self.root / "outside-runs"
        (outside / self.run_id).mkdir(parents=True)
        os.symlink(outside, runs / self.work_id)
        with self.assertRaisesRegex(publisher.PublicationError, "unsafe custody"):
            publisher._run_directory(coord, self.work_id, self.run_id)

    def test_fence_is_exclusive_and_exact_recovery_identity_is_required(self) -> None:
        directory = publisher._publication_directory(self.run_dir)
        receipt_sha = publisher._sha256_file(self.run_dir / "receipt.json")
        descriptor = publisher._acquire_fence(
            directory,
            work_id=self.work_id,
            run_id=self.run_id,
            runtime_file_sha256=receipt_sha,
            recover=False,
        )
        try:
            with self.assertRaisesRegex(publisher.PublicationError, "owns the exact run fence"):
                publisher._acquire_fence(
                    directory,
                    work_id=self.work_id,
                    run_id=self.run_id,
                    runtime_file_sha256=receipt_sha,
                    recover=True,
                )
            with self.assertRaisesRegex(publisher.PublicationError, "identity mismatch"):
                publisher._acquire_fence(
                    directory,
                    work_id=self.work_id,
                    run_id=self.run_id,
                    runtime_file_sha256="f" * 64,
                    recover=True,
                )
        finally:
            os.close(descriptor)

    def test_ep_v4_adapter_validates_only_sealed_authority_and_terminal_corpus(self) -> None:
        def jcs(value):
            return json.dumps(
                value,
                sort_keys=True,
                separators=(",", ":"),
                ensure_ascii=False,
                allow_nan=False,
            ).encode("utf-8")

        nonce = "9" * 64
        dependency = self.spec["dependencies"][0]
        output_relative = f"{publisher.EP_V4_OUTPUT_ROOT}/{nonce}"
        output = self.repo / output_relative
        output.mkdir(parents=True)
        scientific_statement = "One governed synthetic scientific execution."
        freeze_claim_ceiling = {
            "maximum": "One synthetic terminal result.",
            "forbidden": [],
        }
        freeze_relative = "experiments/synthetic/freeze.json"
        self.write_sealed(
            self.repo / freeze_relative,
            publisher._stable_bytes({"claim_ceiling": freeze_claim_ceiling}),
        )
        result = {
            "authorization_sha256": "",
            "claim_ceiling": freeze_claim_ceiling,
            "comparisons": None,
            "decision_sha256": dependency["decision_sha256"],
            "ep_refinement_status": "UNASSESSED",
            "family_pass": None,
            "freeze_sha256": publisher._sha256_file(self.repo / freeze_relative),
            "gate_receipts": {},
            "hostile_contract_mutants_rejected": 36,
            "scientific_credit": False,
            "schema": "two-slot-delay-covariance-v4-results-v1",
            "seed_manifest_sha256": "2" * 64,
            "seed_rows_consumed": None,
            "terminal_status": "NEGATIVE",
            "unit_metrics": None,
            "validation_failure": None,
            "validator_sentinels": None,
            "work_id": self.work_id,
            "work_spec_sha256": self.spec["object_sha256"],
        }
        authorization_relative = (
            "experiments/lm_core/two_slot_delay_covariance_v4/"
            "engineering_authority_envelope.json"
        )
        authorization_sha = publisher._sha256_file(self.repo / authorization_relative)
        result["authorization_sha256"] = authorization_sha
        self.write_sealed(
            output / "payload.json", b'{"credit":false,"value":1}\n'
        )
        result_raw = jcs(result) + b"\n"
        self.write_sealed(output / "terminal-results.json", result_raw)
        source_rows = []
        for name in ("payload.json", "terminal-results.json"):
            path = output / name
            source_rows.append(
                {"bytes": path.stat().st_size, "path": name, "sha256": publisher._sha256_file(path)}
            )
        source_manifest = {
            "covered_bytes": sum(row["bytes"] for row in source_rows),
            "credit": False,
            "exclusions": ["output-manifest.json", "COMPLETE.json"],
            "file_count": len(source_rows),
            "files": source_rows,
            "result_path": "terminal-results.json",
            "result_sha256": publisher._sha256_file(output / "terminal-results.json"),
            "schema": "two-slot-delay-covariance-v4-output-manifest-v1",
        }
        manifest_raw = jcs(source_manifest) + b"\n"
        self.write_sealed(output / "output-manifest.json", manifest_raw)
        complete = {
            "credit": False,
            "output_manifest_sha256": publisher._sha256_file(output / "output-manifest.json"),
            "result_sha256": publisher._sha256_file(output / "terminal-results.json"),
            "schema": "two-slot-delay-covariance-v4-complete-v1",
            "terminal_status": "NEGATIVE",
        }
        self.write_sealed(output / "COMPLETE.json", jcs(complete) + b"\n")
        claim_relative = f"{publisher.EP_V4_LEASE_ROOT}/{nonce}.json"
        claim = self.repo / claim_relative
        self.write_sealed(
            claim,
            publisher._stable_bytes(
                {
                    "authorization_sha256": authorization_sha,
                    "engineering_decision_sha256": dependency["decision_sha256"],
                    "engineering_work_id": dependency["work_id"],
                    "engineering_work_spec_sha256": dependency["work_spec_sha256"],
                    "lease_id": f"ep-v4-{nonce}",
                    "lease_nonce": nonce,
                    "output_directory": output_relative,
                    "work_id": self.work_id,
                    "work_spec_sha256": self.spec["object_sha256"],
                }
            ),
        )
        launch = {
            "EP_V4_ENGINEERING_DECISION_SHA256": dependency["decision_sha256"],
            "EP_V4_SCIENTIFIC_DISPLAY_ID": "LMEXP_EP_V4_SYNTHETIC_ADAPTER_TEST",
            "EP_V4_LEASE_ID": f"ep-v4-{nonce}",
            "EP_V4_LEASE_NONCE": nonce,
            "EP_V4_LEASE_NOT_BEFORE_UTC": "2026-08-21T11:59:00Z",
            "EP_V4_LEASE_EXPIRES_AT_UTC": "2026-08-21T13:00:00Z",
            "OMP_NUM_THREADS": "1",
            "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1",
            "VECLIB_MAXIMUM_THREADS": "1",
            "NUMEXPR_NUM_THREADS": "1",
        }
        command = {
            "argv": [
                "/usr/bin/env",
                *(f"{key}={value}" for key, value in launch.items()),
                "experiments/lm_core/run_exact_python.sh",
                "-c",
                "synthetic launcher; never executed",
                authorization_relative,
                authorization_sha,
                output_relative,
            ],
            "command_id": "RUN_EP_V4_SCIENTIFIC_EXACT",
            "cwd": ".",
            "environment_sha256": self.command["environment_sha256"],
        }
        spec = deepcopy(self.spec)
        spec["display_id"] = "LMEXP_EP_V4_SYNTHETIC_ADAPTER_TEST"
        spec["exact_commands"] = [command]
        spec["claim_ceiling"] = [{
            "claim_id": "synthetic-scientific-execution",
            "max_rung": 0,
            "statement": scientific_statement,
        }]
        receipt = deepcopy(self.receipt)
        receipt["argv"] = command["argv"]
        receipt["command_id"] = command["command_id"]
        fake_authorization = SimpleNamespace(
            decision={"object_sha256": dependency["decision_sha256"]},
            value={
                "bindings": {
                    "freeze_path": freeze_relative,
                    "freeze_sha256": publisher._sha256_file(self.repo / freeze_relative),
                    "max_output_bytes": 1_000_000,
                    "seed_manifest_sha256": "2" * 64,
                },
                "claim_ceiling": {
                    "engineering_maximum": "synthetic engineering only",
                    "scientific_maximum": scientific_statement,
                    "forbidden": [],
                },
            },
            work_spec=spec,
        )
        fake_common = SimpleNamespace(
            jcs_bytes=jcs,
            validate_authorization=mock.Mock(return_value=fake_authorization)
        )
        with mock.patch.object(publisher, "_load_module", return_value=fake_common):
            validated = publisher._validate_ep_v4(
                self.repo, spec, self.candidate, receipt, command
            )
        self.assertEqual(validated.output_directory, output_relative)
        self.assertEqual(validated.protocol_seals["protocol_id"], publisher.EP_V4_PROTOCOL_ID)
        self.assertFalse(result["scientific_credit"])
        fake_common.validate_authorization.assert_called_once()

        complete["result_sha256"] = "0" * 64
        (output / "COMPLETE.json").chmod(0o600)
        self.write_sealed(output / "COMPLETE.json", jcs(complete) + b"\n")
        with (
            mock.patch.object(publisher, "_load_module", return_value=fake_common),
            self.assertRaisesRegex(publisher.PublicationError, "chain mismatch"),
        ):
            publisher._validate_ep_v4(self.repo, spec, self.candidate, receipt, command)


if __name__ == "__main__":
    unittest.main()
