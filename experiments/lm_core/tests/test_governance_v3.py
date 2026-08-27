from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from experiments.lm_core.command_center import governance_v3 as V3


ROOT = Path(__file__).resolve().parents[3]


class GovernanceV3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._keys_temp = tempfile.TemporaryDirectory(prefix="governance-v3-keys-")
        cls.keys: dict[str, Path] = {}
        for name in (
            "author", "decision", "engineering", "prereg", "result", "software",
            "other",
        ):
            path = Path(cls._keys_temp.name) / name
            result = subprocess.run(
                [
                    "ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", name,
                    "-f", str(path),
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=False,
            )
            if result.returncode != 0:
                raise RuntimeError(result.stderr)
            cls.keys[name] = path

    @classmethod
    def tearDownClass(cls) -> None:
        cls._keys_temp.cleanup()

    def setUp(self) -> None:
        self._root_temp = tempfile.TemporaryDirectory(prefix="governance-v3-root-")
        self.root = Path(self._root_temp.name)
        evidence = self.root / "artifacts"
        evidence.mkdir(parents=True)
        (evidence / "focused.txt").write_text("focused pass\n", encoding="utf-8")
        (evidence / "prereg.txt").write_text("preregistered\n", encoding="utf-8")
        (evidence / "software.txt").write_text("software pass\n", encoding="utf-8")
        (evidence / "result.txt").write_text("negative result\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._root_temp.cleanup()

    def engineering_signers(self) -> dict[str, V3.SignerInput]:
        return {
            "author": V3.SignerInput("agent-author", self.keys["author"]),
            "engineering_reviewer": V3.SignerInput(
                "agent-engineering-reviewer", self.keys["engineering"]
            ),
            "decision_maker": V3.SignerInput("agent-decider", self.keys["decision"]),
        }

    def scientific_signers(self) -> dict[str, V3.SignerInput]:
        return {
            "author": V3.SignerInput("agent-author", self.keys["author"]),
            "prereg_reviewer": V3.SignerInput("agent-prereg", self.keys["prereg"]),
            "result_reviewer": V3.SignerInput("agent-result", self.keys["result"]),
            "software_reviewer": V3.SignerInput(
                "agent-software", self.keys["software"]
            ),
            "decision_maker": V3.SignerInput("agent-decider", self.keys["decision"]),
        }

    def close_engineering(self, **overrides: object) -> V3.CloseResult:
        arguments: dict[str, object] = {
            "root": self.root,
            "lane": "engineering",
            "title": "Small repair",
            "summary": "Repair one deterministic engineering defect.",
            "affected_paths": ["src/z.py", "src/a.py"],
            "evidence": ["test=artifacts/focused.txt"],
            "signers": self.engineering_signers(),
            "conclusion": "Focused test passes.",
            "credit": "not_applicable",
            "capability_operation": "apply",
            "capability_paths": ["src/z.py", "src/a.py"],
            "audit": {
                "handoffs": ["missing/handoff.json"],
                "reports": ["missing/report.md"],
                "sessions": ["session-that-does-not-exist"],
                "notes": ["audit only"],
            },
        }
        arguments.update(overrides)
        return V3.close_work(**arguments)  # type: ignore[arg-type]

    def test_one_command_constructs_seals_validates_and_publishes(self) -> None:
        result = self.close_engineering()
        self.assertRegex(result.work_id, V3.WORK_ID_RE)
        self.assertIsNotNone(result.capability_token)
        self.assertNotIn(result.capability_token, result.path.read_text(encoding="utf-8"))
        manifest = V3.read_work_closure(self.root, result.work_id)
        self.assertEqual(manifest["closure_sha256"], result.closure_sha256)
        self.assertEqual(manifest["index"]["generation"], 1)
        self.assertEqual(
            manifest["signed_core"]["transaction"]["candidate"]["affected_paths"],
            ["src/a.py", "src/z.py"],
        )
        self.assertEqual(len(manifest["attestations"]), 3)
        self.assertEqual(manifest["audit"]["reports"], ["missing/report.md"])
        self.assertEqual(
            result.path.read_bytes(), V3.stable_json_bytes(manifest)
        )
        schema_path = ROOT / "program/living_mind/governance_v3/work_closure.schema.json"
        schema = V3._parse_stable_json(schema_path.read_bytes(), str(schema_path))
        self.assertEqual(V3._canonical.schema_errors(manifest, schema), [])

    def test_cli_has_no_manual_json_or_digest_input(self) -> None:
        option_strings = {
            option
            for action in V3.build_parser()._actions
            for option in action.option_strings
        }
        self.assertNotIn("--object-sha256", option_strings)
        self.assertNotIn("--input-json", option_strings)
        command = subprocess.run(
            [str(ROOT / "governancectl"), "--root", str(self.root), "close", "--object-sha256", "0" * 64],
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        self.assertEqual(command.returncode, 2)
        self.assertFalse((self.root / V3.STORE_RELATIVE).exists())

    def test_cli_close_is_the_single_successful_construction_command(self) -> None:
        command = subprocess.run(
            [
                str(ROOT / "governancectl"),
                "--root", str(self.root),
                "close",
                "--lane", "engineering",
                "--title", "CLI repair",
                "--summary", "Construct the closure without input JSON.",
                "--affected", "src/repair.py",
                "--evidence", "test=artifacts/focused.txt",
                "--signer", f"author=agent-author={self.keys['author']}",
                "--signer", (
                    "engineering_reviewer=agent-engineering-reviewer="
                    f"{self.keys['engineering']}"
                ),
                "--signer", f"decision_maker=agent-decider={self.keys['decision']}",
                "--conclusion", "Focused test passes.",
                "--capability-operation", "apply",
                "--capability-path", "src/repair.py",
                "--audit-report", "missing/report.md",
            ],
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        self.assertEqual(command.returncode, 0, command.stderr)
        output = json.loads(command.stdout)
        manifest = V3.read_work_closure(self.root, output["work_id"])
        self.assertEqual(manifest["closure_sha256"], output["closure_sha256"])
        self.assertEqual(manifest["audit"]["reports"], ["missing/report.md"])
        self.assertIsInstance(output["capability_token"], str)

    def test_role_collision_rejected_without_closure(self) -> None:
        work_id = "lmw3-11111111111111111111111111111111"
        signers = self.engineering_signers()
        signers["engineering_reviewer"] = V3.SignerInput(
            "agent-author", self.keys["author"]
        )
        with self.assertRaisesRegex(V3.GovernanceV3Error, "cannot occupy two"):
            self.close_engineering(work_id=work_id, signers=signers)
        self.assertFalse((self.root / V3.STORE_RELATIVE / f"{work_id}.json").exists())

    def test_unsorted_inputs_are_normalized_and_manual_unsorted_bytes_fail(self) -> None:
        result = self.close_engineering()
        manifest = copy.deepcopy(result.manifest)
        candidate = manifest["signed_core"]["transaction"]["candidate"]
        candidate["affected_paths"] = ["src/z.py", "src/a.py"]
        manifest["signed_core_sha256"] = V3._digest(manifest["signed_core"])
        manifest["index"]["signed_core_sha256"] = manifest["signed_core_sha256"]
        del manifest["closure_sha256"]
        manifest["closure_sha256"] = V3._digest(manifest)
        with self.assertRaisesRegex(V3.GovernanceV3Error, "sorted and unique"):
            V3.validate_manifest(manifest)

    def test_foreign_work_poison_is_not_read(self) -> None:
        result = self.close_engineering()
        poison_id = "lmw3-22222222222222222222222222222222"
        poison = self.root / V3.STORE_RELATIVE / f"{poison_id}.json"
        poison.write_bytes(b'{"closure_sha256":"poison"}\n')
        self.assertEqual(
            V3.read_work_closure(self.root, result.work_id)["closure_sha256"],
            result.closure_sha256,
        )
        with self.assertRaises(V3.GovernanceV3Error):
            V3.read_work_closure(self.root, poison_id)

    def test_failed_preflight_does_not_consume_capability(self) -> None:
        result = self.close_engineering()
        before = result.path.read_bytes()
        with self.assertRaisesRegex(V3.GovernanceV3Error, "does not cover"):
            V3.preflight_capability(
                self.root,
                work_id=result.work_id,
                token=str(result.capability_token),
                operation="apply",
                requested_paths=["src/foreign.py"],
            )
        self.assertEqual(result.path.read_bytes(), before)
        preflight = V3.preflight_capability(
            self.root,
            work_id=result.work_id,
            token=str(result.capability_token),
            operation="apply",
            requested_paths=["src/a.py"],
        )
        self.assertTrue(preflight["valid"])
        self.assertFalse(preflight["consumed"])
        self.assertEqual(
            V3.read_work_closure(self.root, result.work_id)["signed_core"]["capability"]["state"],
            "issued",
        )

    def test_all_or_nothing_on_signing_failure_and_cas_conflict(self) -> None:
        work_id = "lmw3-33333333333333333333333333333333"
        signers = self.engineering_signers()
        signers["decision_maker"] = V3.SignerInput(
            "agent-decider", self.root / "missing-private-key"
        )
        with self.assertRaisesRegex(V3.GovernanceV3Error, "derive public key"):
            self.close_engineering(work_id=work_id, signers=signers)
        path = self.root / V3.STORE_RELATIVE / f"{work_id}.json"
        self.assertFalse(path.exists())

        first = self.close_engineering(work_id=work_id)
        before = path.read_bytes()
        with self.assertRaisesRegex(V3.GovernanceV3Error, "stale Work closure"):
            self.close_engineering(
                work_id=work_id,
                expected_previous="0" * 64,
                summary="A conflicting update.",
            )
        self.assertEqual(path.read_bytes(), before)
        second = self.close_engineering(
            work_id=work_id,
            expected_previous=first.closure_sha256,
            summary="The CAS-authorized update.",
        )
        self.assertEqual(second.generation, 2)
        self.assertEqual(
            second.manifest["signed_core"]["previous_closure_sha256"],
            first.closure_sha256,
        )

    def test_scientific_lane_is_stricter_than_engineering(self) -> None:
        work_id = "lmw3-44444444444444444444444444444444"
        common = {
            "root": self.root,
            "lane": "scientific",
            "title": "Scientific closure",
            "summary": "A preregistered negative result.",
            "affected_paths": ["experiments/trial.py"],
            "signers": self.scientific_signers(),
            "conclusion": "Result is valid and does not support the hypothesis.",
            "credit": "denied",
            "capability_operation": "successor",
            "capability_paths": ["experiments/successor.py"],
            "work_id": work_id,
        }
        with self.assertRaisesRegex(V3.GovernanceV3Error, "lacks evidence labels"):
            V3.close_work(
                evidence=["result=artifacts/result.txt"],
                **common,
            )
        self.assertFalse((self.root / V3.STORE_RELATIVE / f"{work_id}.json").exists())
        result = V3.close_work(
            evidence=[
                "software_test=artifacts/software.txt",
                "result=artifacts/result.txt",
                "preregistration=artifacts/prereg.txt",
            ],
            **common,
        )
        manifest = V3.read_work_closure(self.root, result.work_id)
        self.assertEqual(manifest["signed_core"]["lane"], "scientific")
        self.assertEqual(
            [row["role"] for row in manifest["attestations"]],
            sorted(V3.LANE_ROLES["scientific"]),
        )

    def test_signature_tamper_is_rejected_even_with_resealed_digest(self) -> None:
        result = self.close_engineering()
        manifest = copy.deepcopy(result.manifest)
        manifest["signed_core"]["transaction"]["decision"]["conclusion"] = "Tampered."
        manifest["signed_core_sha256"] = V3._digest(manifest["signed_core"])
        manifest["index"]["signed_core_sha256"] = manifest["signed_core_sha256"]
        del manifest["closure_sha256"]
        manifest["closure_sha256"] = V3._digest(manifest)
        with self.assertRaisesRegex(V3.GovernanceV3Error, "statement_sha256 mismatch"):
            V3.validate_manifest(manifest)


if __name__ == "__main__":
    unittest.main()
