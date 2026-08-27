from __future__ import annotations

import hashlib
import importlib.machinery
import importlib.util
import json
import datetime as dt
from pathlib import Path
import shutil
import tempfile
import subprocess
import sys
import unittest
from unittest import mock

from experiments.lm_core.command_center import research_executor
from experiments.lm_core.command_center import research_backlog
from experiments.lm_core.command_center import research_hypotheses
from experiments.lm_core.command_center import research_registration as registration
from experiments.lm_core.command_center import research_runtime as runtime
from experiments.lm_core.command_center import work_objects


PROJECT_ROOT = Path(__file__).resolve().parents[3]


def load_researchctl_entrypoint():
    path = PROJECT_ROOT / "researchctl"
    loader = importlib.machinery.SourceFileLoader(
        "foundation_researchctl_entrypoint_test", str(path)
    )
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise AssertionError("could not load researchctl entrypoint")
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


class ResearchCtlEntrypointTests(unittest.TestCase):
    def test_isolated_python_imports_researchctl_from_its_checkout(self) -> None:
        completed = subprocess.run(
            [sys.executable, "-I", "-B", str(PROJECT_ROOT / "researchctl"), "--help"],
            cwd=PROJECT_ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("publish-result", completed.stdout)

    def test_ambient_publication_reexecs_before_foundation_imports(self) -> None:
        probe = """
import json
import runpy
import sys

entrypoint = runpy.run_path(sys.argv[1], run_name="researchctl_ambient_probe")
namespace = entrypoint["main"].__globals__

def loaded():
    return sorted(
        name for name in sys.modules
        if name == "experiments" or name.startswith("experiments.")
    )

before = loaded()
namespace["_runtime_process_state"] = lambda: {
    "dont_write_bytecode": 0,
    "executable": sys.executable,
    "isolated": 1,
    "no_user_site": 1,
    "version_info": (3, 12, 11),
}

def dispatch_forbidden():
    raise AssertionError("Foundation dispatch reached before exact reexec")

namespace["_load_foundation_commands"] = dispatch_forbidden

def intercept(path, argv):
    print(json.dumps({"argv": argv, "before": before, "at_exec": loaded()}))
    raise SystemExit(29)

namespace["os"].execv = intercept
entrypoint["main"]([
    "publish-result",
    "--work", "lmw2-" + "7" * 32,
    "--run", "sealed-run-ambient",
    "--actor", "publisher",
    "--timeout", "19.5",
])
"""
        completed = subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                "-c",
                probe,
                str(PROJECT_ROOT / "researchctl"),
            ],
            cwd=PROJECT_ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 29, completed.stderr)
        observed = json.loads(completed.stdout)
        self.assertEqual(observed["before"], [])
        self.assertEqual(observed["at_exec"], [])
        self.assertEqual(
            observed["argv"][1:],
            [
                str(PROJECT_ROOT / "researchctl"),
                "publish-result",
                "--work",
                "lmw2-" + "7" * 32,
                "--run",
                "sealed-run-ambient",
                "--actor",
                "publisher",
                "--timeout",
                "19.5",
            ],
        )

    def test_publication_commands_reexec_once_with_argv_unchanged(self) -> None:
        entrypoint = load_researchctl_entrypoint()
        work_id = "lmw2-" + "9" * 32
        for command in ("publish-result", "recover-result"):
            with self.subTest(command=command):
                argv = [
                    "--repo-root",
                    str(PROJECT_ROOT),
                    command,
                    "--work",
                    work_id,
                    "--run",
                    "sealed-run-001",
                    "--actor",
                    "publisher",
                    "--timeout",
                    "73.25",
                    "--json",
                ]
                with (
                    mock.patch.object(
                        entrypoint,
                        "_running_under_exact_research_python",
                        return_value=False,
                    ),
                    mock.patch.object(
                        entrypoint.os,
                        "execv",
                        side_effect=RuntimeError("exec boundary reached"),
                    ) as execute,
                    mock.patch.object(
                        entrypoint, "_load_foundation_commands"
                    ) as load_commands,
                    self.assertRaisesRegex(RuntimeError, "exec boundary reached"),
                ):
                    entrypoint.main(argv)
                wrapper = str(entrypoint.EXACT_RUNTIME_WRAPPER)
                execute.assert_called_once_with(
                    wrapper,
                    [wrapper, str(PROJECT_ROOT / "researchctl"), *argv],
                )
                load_commands.assert_not_called()

    def test_exact_executable_with_any_runtime_flag_wrong_reexecs(self) -> None:
        entrypoint = load_researchctl_entrypoint()
        with tempfile.TemporaryDirectory() as directory:
            common_dir = Path(directory)
            exact_python = common_dir / entrypoint.EXACT_RUNTIME_RELATIVE_PYTHON
            exact_python.parent.mkdir(parents=True)
            exact_python.write_bytes(b"identity-only test fixture")
            exact = {
                "dont_write_bytecode": 1,
                "executable": str(exact_python),
                "isolated": 1,
                "no_user_site": 1,
                "version_info": (3, 12, 11),
            }
            hostiles = {
                "wrong_version": {**exact, "version_info": (3, 12, 10)},
                "not_isolated": {**exact, "isolated": 0},
                "user_site_enabled": {**exact, "no_user_site": 0},
                "bytecode_enabled": {**exact, "dont_write_bytecode": 0},
            }
            argv = [
                "publish-result",
                "--work",
                "lmw2-" + "6" * 32,
                "--run",
                "sealed-run-hostile",
                "--actor",
                "publisher",
            ]
            for label, state in hostiles.items():
                with self.subTest(label=label):
                    with (
                        mock.patch.object(
                            entrypoint, "_git_common_dir", return_value=common_dir
                        ),
                        mock.patch.object(
                            entrypoint, "_runtime_process_state", return_value=state
                        ),
                        mock.patch.object(
                            entrypoint.os,
                            "execv",
                            side_effect=RuntimeError("exec boundary reached"),
                        ) as execute,
                        mock.patch.object(
                            entrypoint, "_load_foundation_commands"
                        ) as load_commands,
                        self.assertRaisesRegex(
                            RuntimeError, "exec boundary reached"
                        ),
                    ):
                        entrypoint.main(argv)
                    execute.assert_called_once()
                    load_commands.assert_not_called()

    def test_exact_publication_runtime_imports_and_dispatches_once(self) -> None:
        entrypoint = load_researchctl_entrypoint()
        with tempfile.TemporaryDirectory() as directory:
            common_dir = Path(directory)
            exact_python = common_dir / entrypoint.EXACT_RUNTIME_RELATIVE_PYTHON
            exact_python.parent.mkdir(parents=True)
            exact_python.write_bytes(b"identity-only test fixture")
            exact = {
                "dont_write_bytecode": 1,
                "executable": str(exact_python),
                "isolated": 1,
                "no_user_site": 1,
                "version_info": (3, 12, 11),
            }
            argv = [
                "recover-result",
                "--work",
                "lmw2-" + "8" * 32,
                "--run",
                "sealed-run-002",
                "--actor",
                "publisher",
                "--timeout",
                "41",
            ]
            intake_command = mock.Mock()
            runtime_command = mock.Mock()
            runtime_command.main.return_value = 37
            with (
                mock.patch.object(
                    entrypoint, "_git_common_dir", return_value=common_dir
                ),
                mock.patch.object(
                    entrypoint, "_runtime_process_state", return_value=exact
                ),
                mock.patch.object(entrypoint.os, "execv") as execute,
                mock.patch.object(
                    entrypoint,
                    "_load_foundation_commands",
                    return_value=(intake_command, runtime_command),
                ) as load_commands,
            ):
                self.assertEqual(entrypoint.main(argv), 37)
            execute.assert_not_called()
            load_commands.assert_called_once_with()
            runtime_command.main.assert_called_once_with(argv)

    def test_ordinary_command_dispatch_is_unchanged(self) -> None:
        entrypoint = load_researchctl_entrypoint()
        argv = ["--repo-root", str(PROJECT_ROOT), "status", "--json"]
        intake_command = mock.Mock()
        runtime_command = mock.Mock()
        runtime_command.main.return_value = 23
        with (
            mock.patch.object(
                entrypoint,
                "_running_under_exact_research_python",
            ) as exact_runtime,
            mock.patch.object(entrypoint.os, "execv") as execute,
            mock.patch.object(
                entrypoint,
                "_load_foundation_commands",
                return_value=(intake_command, runtime_command),
            ) as load_commands,
        ):
            self.assertEqual(entrypoint.main(argv), 23)
        exact_runtime.assert_not_called()
        execute.assert_not_called()
        load_commands.assert_called_once_with()
        runtime_command.main.assert_called_once_with(argv)


class ResearchRuntimeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.coord = self.root / "coord"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_nursery_multiwell_protocol_has_reviewed_completion_route(self) -> None:
        self.assertIn(
            "NURSERY_MULTIWELL_APPEND_RECALL_V1_GOVERNED",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )

    def test_nursery_multiwell_v2_protocol_has_reviewed_completion_route(self) -> None:
        self.assertIn(
            "NURSERY_MULTIWELL_APPEND_RECALL_V2_GOVERNED",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )

    def test_nursery_cue_v1_1_protocol_has_reviewed_completion_route(self) -> None:
        self.assertIn(
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )
        self.assertNotIn(
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED_SUCCESSOR",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )
        self.assertNotIn(
            "NURSERY_MULTIWELL_APPEND_RECALL_V2_GOVERNED_SUCCESSOR",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )

    def test_nursery_cue_v1_2_protocol_has_reviewed_completion_route(self) -> None:
        self.assertIn(
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )
        self.assertNotIn(
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED_SUCCESSOR",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )

    def test_run_command_id_does_not_replace_subcommand_dispatch(self) -> None:
        args = runtime.build_parser().parse_args([
            "run", "--work", "lmw2-" + "9" * 32, "--command", "FOCUSED_PASS"
        ])
        self.assertEqual(args.command, "run")
        self.assertEqual(args.command_id, "FOCUSED_PASS")

    def test_registered_launch_preflight_binds_engineering_retry_capability(self) -> None:
        work_id = "lmw2-" + "9" * 32
        spec_sha = "a" * 64
        capability = {
            "actor": "builder",
            "allow_new_attempt": True,
            "authority_commit": "b" * 40,
            "authority_tree": "c" * 40,
            "command_id": "FOCUSED_PASS",
            "credit": False,
            "dispatch_authorized": False,
            "no_seal_candidate": False,
            "readiness_candidate": False,
            "schema_version": 1,
            "work_id": work_id,
            "work_spec_sha256": spec_sha,
        }
        raw = (
            json.dumps(
                capability,
                sort_keys=True,
                separators=(",", ":"),
                ensure_ascii=False,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
        capability["preflight_sha256"] = hashlib.sha256(raw).hexdigest()
        with mock.patch.object(
            runtime, "foundation_json", return_value=capability
        ) as foundation:
            result = runtime.registered_launch_preflight(
                self.root,
                work_id=work_id,
                work_spec_sha256=spec_sha,
                command_id="FOCUSED_PASS",
                actor="builder",
                authority_commit="b" * 40,
                authority_tree="c" * 40,
                min_free_gb=1.5,
                allow_new_attempt=True,
                readiness_candidate=False,
                no_seal_candidate=False,
            )
        self.assertEqual(result, capability)
        invoked = foundation.call_args.args
        self.assertEqual(invoked[0], self.root)
        self.assertIn("--work-spec-sha", invoked)
        self.assertIn("--allow-new-attempt", invoked)
        self.assertNotIn("--no-seal-candidate", invoked)

        forged = dict(capability)
        forged["preflight_sha256"] = "0" * 64
        with mock.patch.object(runtime, "foundation_json", return_value=forged), self.assertRaisesRegex(
            runtime.ResearchRuntimeError, "mismatched capability"
        ):
            runtime.registered_launch_preflight(
                self.root,
                work_id=work_id,
                work_spec_sha256=spec_sha,
                command_id="FOCUSED_PASS",
                actor="builder",
                authority_commit="b" * 40,
                authority_tree="c" * 40,
                min_free_gb=1.5,
                allow_new_attempt=True,
                readiness_candidate=False,
                no_seal_candidate=False,
            )

    def test_scientific_result_publication_commands_have_exact_identity_only(self) -> None:
        work_id = "lmw2-" + "9" * 32
        for command in ("publish-result", "recover-result"):
            args = runtime.build_parser().parse_args([
                command,
                "--work",
                work_id,
                "--run",
                "sealed-run-001",
                "--actor",
                "result-publisher",
            ])
            self.assertEqual(args.command, command)
            self.assertEqual(args.work, work_id)
            self.assertEqual(args.run, "sealed-run-001")
            self.assertFalse(hasattr(args, "path"))
            self.assertFalse(hasattr(args, "sha256"))

    def test_backlog_compiles_creditless_content_addressed_proposal(self) -> None:
        proposal = {
            "domain_id": "geometric_compression",
            "subdomain_id": "transformer_dynamics",
            "work_kind": "formal",
            "priority": "P1",
            "title": "Tangential attention correspondence",
            "summary": "Prove the exact algebraic field correspondence.",
            "hypothesis_ids": ["LMHYP-0022"],
            "success_criteria": ["The tangent-field identity elaborates."],
            "risks": ["Do not claim exact continuous integration."],
            "suggested_read_paths": ["Foundation/Rung0_Substrate"],
            "suggested_write_paths": [
                "Foundation/Rung0_Substrate/GeneralizedDirectedLoheField.lean"
            ],
        }
        path = self.root / "proposal.json"
        path.write_text(json.dumps(proposal), encoding="utf-8")
        result = research_backlog.add_proposal(
            PROJECT_ROOT, path, actor="agent", provider="openai", dry_run=True
        )
        self.assertRegex(result["proposal_id"], r"^RSCH-[0-9a-f]{20}$")
        self.assertEqual(result["status"], "dry_run")
        self.assertFalse((PROJECT_ROOT / result["path"]).exists())

        proposal["suggested_write_paths"] = ["../escape"]
        path.write_text(json.dumps(proposal), encoding="utf-8")
        with self.assertRaisesRegex(research_backlog.BacklogError, "unsafe"):
            research_backlog.add_proposal(
                PROJECT_ROOT, path, actor="agent", provider="openai", dry_run=True
            )

    def test_backlog_cli_is_a_distinct_nonexecuting_command(self) -> None:
        args = runtime.build_parser().parse_args(["backlog", "check", "--json"])
        self.assertEqual(args.command, "backlog")
        self.assertEqual(args.backlog_command, "check")

    def test_status_surfaces_backlog_without_making_it_executable(self) -> None:
        with (
            mock.patch.object(runtime, "default_coord_home", return_value=self.coord),
            mock.patch.object(runtime, "all_latest_states", return_value={}),
            mock.patch.object(
                research_executor, "execution_status", return_value={"runs": []}
            ),
            mock.patch.object(
                research_backlog,
                "snapshot",
                return_value={
                    "count": 6,
                    "authority": "unadjudicated_only",
                    "execution_authorized": False,
                    "proposals": [],
                },
            ),
            mock.patch.object(runtime, "_print") as emit,
        ):
            self.assertEqual(runtime.main(["--repo-root", str(PROJECT_ROOT), "status"]), 0)
        value = emit.call_args.args[0]
        self.assertEqual(value["research_backlog"]["count"], 6)
        self.assertFalse(value["research_backlog"]["execution_authorized"])

    def test_registration_compiles_small_manifest_to_valid_single_command_spec(self) -> None:
        manifest = {
            "claim": {
                "claim_id": "small-effect",
                "max_rung": 1,
                "statement": "The treatment beats the matched null.",
            },
            "command": {
                "argv": ["python3", "experiments/toy/run.py"],
                "command_id": "RUN_TOY",
                "cwd": ".",
            },
            "dependencies": [],
            "display_id": "TOY_SMALL_EFFECT_001",
            "experiment_type": "toy",
            "protocol_evidence_id": None,
            "question": "Does the small treatment beat its matched null?",
            "question_key": "toy-small-effect-v1",
            "read_paths": ["experiments/toy"],
            "scheduling": {
                "concurrency_group": "toy",
                "conflicts_with": [],
                "priority": "P2",
                "resource_class": "experiment",
            },
            "hypothesis_links": [{
                "hypothesis_id": "LMHYP-0004",
                "hypothesis_definition_sha256": "838e577be98bd6ca092761bfccd3ef97c40ecec2e778868d08f07ad93a3cc588",
                "relation": "test",
                "role": "primary",
            }],
            "schema_version": 2,
            "write_paths": ["experiments/toy"],
        }
        spec, projection = registration.compile_work_spec(
            manifest,
            repo_root=PROJECT_ROOT,
            authority_commit="a" * 40,
            authority_tree="b" * 40,
            actor="author",
            session_id="session",
        )
        self.assertEqual(spec["work_id"], registration.manifest_identity(manifest)[0])
        self.assertEqual(len(spec["exact_commands"]), 1)
        self.assertEqual(
            spec["exact_commands"][0]["environment_sha256"],
            research_executor.safe_environment_profile()["sha256"],
        )
        self.assertIn(projection["receipt_root"], spec["scope"]["write_paths"])
        self.assertEqual(spec["controls"]["required_review_kinds"], ["software"])

    def test_hypothesis_spine_validates_and_never_auto_promotes(self) -> None:
        snapshot = research_hypotheses.snapshot(
            PROJECT_ROOT, hypothesis_id="LMHYP-0004"
        )
        self.assertEqual(snapshot["count"], 1)
        self.assertEqual(snapshot["hypotheses"][0]["state"], "open")
        self.assertIn("never promotes", snapshot["state_semantics"])

    def test_committed_manifest_is_bound_to_exact_work_spec_context(self) -> None:
        work_id = "lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b"
        manifest_path = (
            PROJECT_ROOT / "experiments/lm_core/research_manifests" / f"{work_id}.json"
        )
        manifest_sha256 = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
        records = research_hypotheses._load_affected_work_records(PROJECT_ROOT, work_id)
        selected = research_hypotheses._validate_manifest_work_spec_binding(
            work_id, manifest_sha256, records
        )
        self.assertEqual(selected["generation"], 1)
        self.assertEqual(
            selected["object_sha256"],
            "ac3ae6d835363e323a3b9603a255b7e187d533616420722f9b2419fcd0de3d96",
        )

    def test_manifest_binding_rejects_work_spec_forks_gaps_and_stale_authority(self) -> None:
        work_id = "lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b"
        manifest_path = (
            PROJECT_ROOT / "experiments/lm_core/research_manifests" / f"{work_id}.json"
        )
        manifest_sha256 = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
        records = research_hypotheses._load_affected_work_records(PROJECT_ROOT, work_id)
        active = max(
            (row for row in records if row.get("object_type") == "work_spec"),
            key=lambda row: row["generation"],
        )

        fork = json.loads(json.dumps(active))
        fork["question"]["statement"] += " Hostile same-generation fork."
        fork["object_sha256"] = work_objects.object_sha256(fork)
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "same-generation WorkSpec fork"
        ):
            research_hypotheses._validate_manifest_work_spec_binding(
                work_id, manifest_sha256, [*records, fork]
            )

        without_founder = [
            row
            for row in records
            if not (
                row.get("object_type") == "work_spec" and row.get("generation") == 0
            )
        ]
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "WorkSpec generation gap"
        ):
            research_hypotheses._validate_manifest_work_spec_binding(
                work_id, manifest_sha256, without_founder
            )

        stale_successor = json.loads(json.dumps(active))
        stale_successor["authorizing_decision_sha256"] = "0" * 64
        stale_successor["object_sha256"] = work_objects.object_sha256(stale_successor)
        without_active = [row for row in records if row is not active]
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError,
            "successor lacks correcting/superseding Decision",
        ):
            research_hypotheses._validate_manifest_work_spec_binding(
                work_id, manifest_sha256, [*without_active, stale_successor]
            )

    def test_manifest_binding_is_frozen_to_founder_context(self) -> None:
        work_id = "lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b"
        manifest_path = (
            PROJECT_ROOT / "experiments/lm_core/research_manifests" / f"{work_id}.json"
        )
        manifest_sha256 = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
        records = research_hypotheses._load_affected_work_records(PROJECT_ROOT, work_id)
        founder = next(
            json.loads(json.dumps(row))
            for row in records
            if row.get("object_type") == "work_spec" and row.get("generation") == 0
        )
        founder["author"]["context_sha256"] = "0" * 64
        founder["object_sha256"] = work_objects.object_sha256(founder)
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "context mismatch"
        ):
            research_hypotheses._validate_manifest_work_spec_binding(
                work_id, manifest_sha256, [founder]
            )

    def test_affected_work_loader_ignores_foreign_poison_but_rejects_local_malformed(self) -> None:
        work_id = "lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b"
        living_mind = self.root / "program/living_mind"
        living_mind.mkdir(parents=True)
        for source in (PROJECT_ROOT / "program/living_mind").glob("*.schema.json"):
            shutil.copy2(source, living_mind / source.name)
        object_root = living_mind / "work_objects"
        shutil.copytree(
            PROJECT_ROOT / "program/living_mind/work_objects" / work_id,
            object_root / work_id,
        )

        foreign = object_root / ("lmw2-" + "f" * 32) / "hostile-global-poison"
        foreign.mkdir(parents=True)
        records = research_hypotheses._load_affected_work_records(self.root, work_id)
        self.assertEqual(
            max(
                row["generation"]
                for row in records
                if row.get("object_type") == "work_spec"
            ),
            1,
        )

        malformed_path = object_root / work_id / "candidate" / ("0" * 64 + ".json")
        malformed_path.write_text(
            json.dumps(
                {
                    "object_sha256": "0" * 64,
                    "object_type": "candidate",
                    "work_id": work_id,
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "invalid affected Work closure"
        ):
            research_hypotheses._load_affected_work_records(self.root, work_id)

    def test_unadjudicated_formal_links_do_not_promote_hypotheses(self) -> None:
        snapshot = research_hypotheses.snapshot(PROJECT_ROOT)
        self.assertEqual(
            [row["hypothesis_id"] for row in snapshot["hypotheses"] if row["state"] == "supported"],
            [],
        )

    def test_manifest_v2_requires_one_known_primary_hypothesis(self) -> None:
        manifest = json.loads(
            (PROJECT_ROOT / "experiments/lm_core/research_manifest.example.json").read_text()
        )
        research_hypotheses.validate_manifest_links(manifest, PROJECT_ROOT)
        manifest["hypothesis_links"] = [
            {"hypothesis_id": "LMHYP-9999", "hypothesis_definition_sha256": "0" * 64, "relation": "test", "role": "primary"}
        ]
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "unknown hypothesis_ids"
        ):
            research_hypotheses.validate_manifest_links(manifest, PROJECT_ROOT)
        manifest["hypothesis_links"] = [
            {"hypothesis_id": "LMHYP-0004", "hypothesis_definition_sha256": "838e577be98bd6ca092761bfccd3ef97c40ecec2e778868d08f07ad93a3cc588", "relation": "test", "role": "secondary"}
        ]
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "exactly one primary"
        ):
            research_hypotheses.validate_manifest_links(manifest, PROJECT_ROOT)

    def test_manifest_hypothesis_identity_is_content_bound_and_unique(self) -> None:
        manifest = json.loads(
            (PROJECT_ROOT / "experiments/lm_core/research_manifest.example.json").read_text()
        )
        manifest["hypothesis_links"][0]["hypothesis_definition_sha256"] = "0" * 64
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "definition digest mismatch"
        ):
            research_hypotheses.validate_manifest_links(manifest, PROJECT_ROOT)

        manifest = json.loads(
            (PROJECT_ROOT / "experiments/lm_core/research_manifest.example.json").read_text()
        )
        manifest["hypothesis_links"].append(dict(manifest["hypothesis_links"][0]))
        with self.assertRaisesRegex(
            research_hypotheses.HypothesisError, "repeats a hypothesis_id"
        ):
            research_hypotheses.validate_manifest_links(manifest, PROJECT_ROOT)

    def test_v1_manifest_cannot_smuggle_hypothesis_links(self) -> None:
        manifest = json.loads(
            (PROJECT_ROOT / "experiments/lm_core/research_manifest.example.json").read_text()
        )
        manifest["schema_version"] = 1
        path = self.root / "manifest.json"
        path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(registration.RegistrationError, "v1 forbids hypothesis_links"):
            registration.load_manifest(path, PROJECT_ROOT)

    def test_hypothesis_filters_fail_closed(self) -> None:
        with self.assertRaisesRegex(research_hypotheses.HypothesisError, "unknown domain"):
            research_hypotheses.snapshot(PROJECT_ROOT, domain="bogus")
        with self.assertRaisesRegex(research_hypotheses.HypothesisError, "unknown subdomain"):
            research_hypotheses.snapshot(PROJECT_ROOT, subdomain="bogus")

    def test_hypotheses_cli_filter_is_available(self) -> None:
        args = runtime.build_parser().parse_args([
            "hypotheses", "--domain", "living_mind", "--state", "open", "--json"
        ])
        self.assertEqual(args.command, "hypotheses")
        self.assertEqual(args.domain, "living_mind")
        self.assertEqual(args.state, "open")

    def test_scientific_manifest_gets_full_review_and_executor_boundary(self) -> None:
        manifest = json.loads(
            (PROJECT_ROOT / "experiments/lm_core/research_manifest.example.json").read_text()
        )
        manifest["experiment_type"] = "scientific"
        spec, projection = registration.compile_work_spec(
            manifest,
            repo_root=PROJECT_ROOT,
            authority_commit="c" * 40,
            authority_tree="d" * 40,
            actor="author",
            session_id="session",
        )
        self.assertEqual(spec["gate"], "scientific")
        self.assertEqual(
            spec["controls"]["required_review_kinds"],
            ["contract", "prereg", "software", "result"],
        )
        self.assertTrue(spec["controls"]["require_separate_executor"])
        self.assertFalse(projection["scientific_completion_supported"])
        manifest["protocol_evidence_id"] = next(
            iter(registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS)
        )
        _, supported = registration.compile_work_spec(
            manifest,
            repo_root=PROJECT_ROOT,
            authority_commit="c" * 40,
            authority_tree="d" * 40,
            actor="author",
            session_id="session",
        )
        self.assertTrue(supported["scientific_completion_supported"])

    def test_nursery_ep_protocol_has_a_reviewed_completion_route(self) -> None:
        self.assertIn(
            "NURSERY_EP_ASSOCIATIVE_COMMIT_V1_GOVERNED",
            registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )

    def test_formal_manifest_binds_elan_environment(self) -> None:
        manifest = json.loads(
            (PROJECT_ROOT / "experiments/lm_core/research_manifest.example.json").read_text()
        )
        manifest["experiment_type"] = "formal"
        manifest["scheduling"]["resource_class"] = "formalization"
        manifest["scheduling"]["concurrency_group"] = "formalization"
        spec, _ = registration.compile_work_spec(
            manifest,
            repo_root=PROJECT_ROOT,
            authority_commit="e" * 40,
            authority_tree="f" * 40,
            actor="author",
            session_id="session",
        )
        self.assertEqual(
            spec["exact_commands"][0]["environment_sha256"],
            research_executor.safe_environment_profile(formal=True)["sha256"],
        )

        for experiment_type, resource_class in (
            ("formal", "experiment_light"),
            ("toy", "formalization"),
        ):
            malformed = dict(manifest)
            malformed["experiment_type"] = experiment_type
            malformed["scheduling"] = dict(manifest["scheduling"])
            malformed["scheduling"]["resource_class"] = resource_class
            with self.assertRaisesRegex(
                registration.RegistrationError, "must be selected together"
            ):
                registration.compile_work_spec(
                    malformed,
                    repo_root=PROJECT_ROOT,
                    authority_commit="e" * 40,
                    authority_tree="f" * 40,
                    actor="author",
                    session_id="session",
                )

    def add_review(self, work_id: str, digest: str, kind: str, verdict: str) -> None:
        path = self.root / "program/living_mind/work_objects" / work_id / "review" / f"{digest}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps({"work_id": work_id, "review_kind": kind, "verdict": verdict}),
            encoding="utf-8",
        )

    def test_default_plan_selects_nothing_and_auto_is_bounded(self) -> None:
        ids = [f"lmw2-{index:032x}" for index in range(1, 6)]
        raw = {"plan_sha256": "a" * 64, "launch_candidates": [{"work_id": item} for item in ids]}
        default = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=False,
            auto_limit=3,
        )
        self.assertEqual(default["dispatch_mode"], "explicit_required")
        self.assertEqual(default["launch_candidates"], [])
        self.assertEqual(len(default["available_candidates"]), 5)

        automatic = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=2,
        )
        self.assertEqual(automatic["dispatch_mode"], "automatic_opt_in")
        self.assertEqual([row["work_id"] for row in automatic["launch_candidates"]], ids[:2])

    def test_capacity_is_reapplied_after_compatibility_selection(self) -> None:
        registry = self.root / "program/living_mind/work_registry.json"
        registry.parent.mkdir(parents=True)
        registry.write_text(json.dumps({
            "concurrency_limits": {"formalization": 2},
            "max_active_claims": 8,
            "resource_limits": {"experiment_heavy": 1, "experiment_light": 4},
        }))
        ids = [f"lmw2-{index:032x}" for index in range(10, 15)]
        rows = [
            {"work_id": ids[0], "concurrency_group": "heavy-a", "resource_class": "experiment_heavy"},
            {"work_id": ids[1], "concurrency_group": "heavy-b", "resource_class": "experiment_heavy"},
            {"work_id": ids[2], "concurrency_group": "same-protocol", "resource_class": "experiment_light"},
            {"work_id": ids[3], "concurrency_group": "same-protocol", "resource_class": "experiment_light"},
            {"work_id": ids[4], "concurrency_group": "independent", "resource_class": "experiment_light"},
        ]
        raw = {
            "active_work_ids": [],
            "launch_candidates": [{"work_id": work_id} for work_id in ids],
            "work": rows,
        }
        plan = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=8,
        )
        self.assertEqual(
            [row["work_id"] for row in plan["launch_candidates"]],
            [ids[0], ids[2], ids[4]],
        )
        capacity = {
            row["work_id"]: row["dimension"]
            for row in plan["suppressed_candidates"]
            if row.get("reason") == "capacity_saturated"
        }
        self.assertEqual(capacity[ids[1]], "resource_class:experiment_heavy")
        self.assertEqual(capacity[ids[3]], "concurrency_group:same-protocol")

        explicit = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=ids[1],
            automatic=False,
            auto_limit=1,
        )
        self.assertEqual(
            [row["work_id"] for row in explicit["launch_candidates"]],
            [ids[1]],
        )
        self.assertFalse(any(
            row.get("work_id") == ids[1] and row.get("reason") == "capacity_saturated"
            for row in explicit["suppressed_candidates"]
        ))

        rowless = runtime.bounded_plan(
            {
                "active_work_ids": [ids[0]],
                "launch_candidates": [{"work_id": "lmw2-" + "f" * 32}],
                "work": [rows[0]],
            },
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=8,
        )
        self.assertEqual(rowless["launch_candidates"], [])
        self.assertEqual(rowless["suppressed_candidates"][0]["reason"], "missing_capacity_metadata")

        with self.assertRaisesRegex(runtime.ResearchRuntimeError, "active schedule occupancy"):
            runtime.bounded_plan(
                {
                    "active_work_ids": ["lmw2-" + "e" * 32],
                    "launch_candidates": [{"work_id": ids[4]}],
                    "work": [rows[4]],
                },
                repo_root=self.root,
                coord_home=self.coord,
                selected_work=None,
                automatic=True,
                auto_limit=8,
            )

    def test_grandfather_acknowledgement_cannot_bypass_capacity(self) -> None:
        registry = self.root / "program/living_mind/work_registry.json"
        registry.parent.mkdir(parents=True)
        registry.write_text(json.dumps({
            "concurrency_limits": {"experiment": 3},
            "max_active_claims": 1,
            "resource_limits": {"experiment_light": 4},
        }))
        active = "lmw2-" + "1" * 32
        selected = "lmw2-" + "2" * 32
        raw = {
            "active_work_ids": [active],
            "launch_candidates": [],
            "work": [
                {
                    "work_id": active,
                    "concurrency_group": "active-group",
                    "resource_class": "experiment_light",
                },
                {
                    "work_id": selected,
                    "concurrency_group": "selected-group",
                    "resource_class": "experiment_light",
                    "readiness_reasons": ["intersects_frozen_grandfather"],
                    "active_conflict_ids": [],
                    "incomplete_dependency_ids": [],
                },
            ],
        }
        with self.assertRaisesRegex(runtime.ResearchRuntimeError, "capacity_saturated"):
            runtime.bounded_plan(
                raw,
                repo_root=self.root,
                coord_home=self.coord,
                selected_work=selected,
                automatic=False,
                auto_limit=1,
                acknowledge_grandfather=True,
            )

    def test_agent_worktree_resolves_unique_clean_symbolic_main(self) -> None:
        main = self.root / "main-repo"
        agent = self.root / "agent-worktree"
        main.mkdir()
        subprocess.run(["git", "init", "-b", "main"], cwd=main, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=main, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=main, check=True)
        (main / "marker").write_text("base\n")
        subprocess.run(["git", "add", "marker"], cwd=main, check=True)
        subprocess.run(["git", "commit", "-m", "base"], cwd=main, check=True, capture_output=True)
        subprocess.run(
            ["git", "worktree", "add", "-b", "agent/test", str(agent), "main"],
            cwd=main,
            check=True,
            capture_output=True,
        )
        self.assertEqual(registration.canonical_main_root(agent), main.resolve())
        (main / "dirty").write_text("not clean\n")
        with self.assertRaisesRegex(registration.RegistrationError, "clean main"):
            registration.canonical_main_root(agent)

    def test_nondry_registration_uses_canonical_schema_not_agent_schema(self) -> None:
        manifest_path = self.root / "agent/manifest.json"
        manifest_path.parent.mkdir(parents=True)
        manifest_path.write_text("{}\n")
        canonical = self.root / "canonical"
        canonical.mkdir()
        with mock.patch.object(
            registration, "canonical_main_root", return_value=canonical
        ), mock.patch.object(
            registration,
            "load_manifest",
            side_effect=registration.RegistrationError("canonical schema rejected manifest"),
        ) as load:
            with self.assertRaisesRegex(registration.RegistrationError, "canonical schema"):
                registration.register_manifest(
                    repo_root=manifest_path.parent,
                    manifest_path=manifest_path,
                    actor=None,
                    provider="other",
                    model="test",
                    dry_run=False,
                )
        load.assert_called_once_with(manifest_path, canonical)

    def test_explicit_plan_selects_only_requested_ready_work(self) -> None:
        first = "lmw2-" + "1" * 32
        second = "lmw2-" + "2" * 32
        raw = {"launch_candidates": [{"work_id": first}, {"work_id": second}]}
        plan = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=second,
            automatic=False,
            auto_limit=3,
        )
        self.assertEqual(plan["dispatch_mode"], "explicit")
        self.assertEqual(plan["launch_candidates"], [{"work_id": second}])

    def test_explicit_operator_may_acknowledge_only_a_grandfather_only_block(self) -> None:
        work_id = "lmw2-" + "6" * 32
        raw = {
            "launch_candidates": [],
            "work": [{
                "work_id": work_id,
                "stage": "registered",
                "readiness": "forensic_required",
                "readiness_reasons": ["intersects_frozen_grandfather"],
                "active_conflict_ids": [],
                "incomplete_dependency_ids": [],
                "next_role": "producer",
            }],
        }
        plan = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=work_id,
            automatic=False,
            auto_limit=3,
            acknowledge_grandfather=True,
        )
        self.assertEqual(plan["launch_candidates"][0]["work_id"], work_id)
        self.assertEqual(plan["operator_override"]["scope"], "explicit_single_work_only")

        raw["work"][0]["active_conflict_ids"] = ["lmw2-" + "7" * 32]
        with self.assertRaises(runtime.ResearchRuntimeError):
            runtime.bounded_plan(
                raw,
                repo_root=self.root,
                coord_home=self.coord,
                selected_work=work_id,
                automatic=False,
                auto_limit=3,
                acknowledge_grandfather=True,
            )
        with self.assertRaisesRegex(
            runtime.ResearchRuntimeError, "requires one explicit --work"
        ):
            runtime.bounded_plan(
                raw,
                repo_root=self.root,
                coord_home=self.coord,
                selected_work=None,
                automatic=True,
                auto_limit=3,
                acknowledge_grandfather=True,
            )

    def test_dormant_grandfather_is_nonoccupying_but_live_claim_blocks(self) -> None:
        work_id = "lmw2-" + "8" * 32
        legacy_id = "LMWORK-0002"
        raw = {
            "launch_candidates": [],
            "work": [{
                "work_id": work_id,
                "stage": "registered",
                "priority": "P1",
                "readiness": "forensic_required",
                "readiness_reasons": ["intersects_frozen_grandfather"],
                "active_conflict_ids": [],
                "grandfather_conflict_ids": [legacy_id],
                "incomplete_dependency_ids": [],
                "next_action": "publish_candidate",
                "next_role": "producer",
            }],
        }
        released = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=3,
            release_dormant_grandfathers=True,
            legacy_active_ids=set(),
        )
        self.assertEqual(released["launch_candidates"][0]["work_id"], work_id)
        self.assertEqual(
            released["grandfather_cleanup"]["released_grandfather_ids"], [legacy_id]
        )

        held = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=3,
            release_dormant_grandfathers=True,
            legacy_active_ids={legacy_id},
        )
        self.assertEqual(held["launch_candidates"], [])
        self.assertEqual(held["suppressed_candidates"][0]["reason"], "live_legacy_claim")

    def test_legacy_claim_projection_is_read_only_and_fail_closed(self) -> None:
        claims = self.coord / "work_claims"
        claims.mkdir(parents=True)
        now = dt.datetime(2026, 8, 15, 12, tzinfo=dt.timezone.utc)
        (claims / "active.json").write_text(json.dumps({
            "expires_at": "2026-08-15T13:00:00Z",
            "status": "active",
            "work_id": "LMWORK-0002",
        }))
        (claims / "expired.json").write_text(json.dumps({
            "expires_at": "2026-08-15T11:00:00Z",
            "status": "active",
            "work_id": "LMWORK-0003",
        }))
        (claims / "closed.json").write_text(json.dumps({
            "expires_at": "2026-08-15T13:00:00Z",
            "status": "complete",
            "work_id": "LMWORK-0004",
        }))
        self.assertEqual(
            runtime.legacy_active_work_ids(self.coord, observed_at=now),
            {"LMWORK-0002"},
        )
        self.assertEqual(json.loads((claims / "expired.json").read_text())["status"], "active")
        (claims / "malformed.json").write_text("not-json")
        with self.assertRaisesRegex(runtime.ResearchRuntimeError, "malformed"):
            runtime.legacy_active_work_ids(self.coord, observed_at=now)

    def test_two_reviews_per_kind_then_budget_closes(self) -> None:
        work_id = "lmw2-" + "3" * 32
        self.add_review(work_id, "a" * 64, "software", "FATAL")
        first = runtime.review_budget(self.root, work_id)
        self.assertTrue(first["kinds"]["software"]["allowed"])
        self.assertEqual(first["kinds"]["software"]["remaining"], 1)

        self.add_review(work_id, "b" * 64, "software", "PASS")
        second = runtime.review_budget(self.root, work_id)
        self.assertFalse(second["kinds"]["software"]["allowed"])
        self.assertEqual(second["kinds"]["software"]["remaining"], 0)
        self.assertTrue(second["kinds"]["contract"]["allowed"])

    def test_completed_command_is_not_automatically_scheduled_after_main_moves(self) -> None:
        work_id = "lmw2-" + "a" * 32
        run_dir = self.coord / "research-runtime-v1" / "runs" / work_id / "run-1"
        run_dir.mkdir(parents=True)
        (run_dir / "receipt.json").write_text(
            json.dumps({
                "authority_commit": "0" * 40,
                "command_id": "EXPERIMENT",
                "outcome": "passed",
                "work_id": work_id,
            }),
            encoding="utf-8",
        )
        raw = {"launch_candidates": [{"work_id": work_id}]}
        plan = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=3,
        )
        self.assertEqual(plan["launch_candidates"], [])
        self.assertEqual(plan["suppressed_candidates"], [{
            "work_id": work_id,
            "reason": "command_already_executed",
            "command_ids": ["EXPERIMENT"],
        }])

        explicit_retry = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=work_id,
            automatic=False,
            auto_limit=1,
            allow_executed=True,
        )
        self.assertEqual(explicit_retry["launch_candidates"], [{"work_id": work_id}])

    @mock.patch.object(runtime, "foundation_json", return_value={"verdict": "PASS"})
    @mock.patch.object(runtime, "git_value", side_effect=["c" * 40, "d" * 40])
    def test_withdrawal_is_append_only_and_suppresses_schedule(self, _git, _show) -> None:
        work_id = "lmw2-" + "4" * 32
        event = runtime.append_work_state(
            self.root,
            self.coord,
            work_id=work_id,
            state="withdrawn",
            reason="pre-candidate contract is impossible",
            actor="coordinator",
        )
        path = Path(event["path"])
        self.assertTrue(path.is_file())
        on_disk = json.loads(path.read_text(encoding="utf-8"))
        digest = on_disk.pop("event_sha256")
        self.assertEqual(digest, hashlib.sha256(runtime.stable_json(on_disk).encode()).hexdigest())

        plan = runtime.bounded_plan(
            {"launch_candidates": [{"work_id": work_id}]},
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=3,
        )
        self.assertEqual(plan["launch_candidates"], [])
        self.assertEqual(plan["suppressed_candidates"][0]["reason"], "operationally_withdrawn")

    @mock.patch.object(runtime, "foundation_json", return_value={"verdict": "PASS"})
    @mock.patch.object(runtime, "git_value", side_effect=["c" * 40, "d" * 40, "e" * 40, "f" * 40])
    def test_resume_preserves_withdrawal_history(self, _git, _show) -> None:
        work_id = "lmw2-" + "5" * 32
        first = runtime.append_work_state(
            self.root, self.coord, work_id=work_id, state="withdrawn", reason="stop", actor="a"
        )
        second = runtime.append_work_state(
            self.root, self.coord, work_id=work_id, state="active", reason="corrected", actor="b"
        )
        self.assertNotEqual(first["path"], second["path"])
        self.assertEqual(len(list(Path(first["path"]).parent.glob("*.json"))), 2)
        self.assertEqual(runtime.latest_work_state(self.coord, work_id)["state"], "active")


if __name__ == "__main__":
    unittest.main()
