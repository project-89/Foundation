from __future__ import annotations

import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

from experiments.lm_core.runtime_prepared_transaction import prepare as P
from experiments.lm_core.runtime_prepared_transaction import verify as V


ROOT = Path(__file__).resolve().parents[3]
FIXTURES = ROOT / "experiments/lm_core/runtime_prepared_transaction/fixtures"
TASK_PATH = FIXTURES / "phase39_task_v1.json"
PRECOMMIT_PATH = FIXTURES / "phase39_task_v1.precommit.json"
MANIFEST_PATH = ROOT / "experiments/lm_core/runtime_prepared_transaction/implementation_manifest.json"
AUTHORITY_PATH = ROOT / "experiments/lm_core/runtime_prepared_transaction/authority.json"
MANIFEST_SHA = "a" * 64


def fresh_task() -> dict[str, object]:
    return copy.deepcopy(json.loads(TASK_PATH.read_text(encoding="ascii")))


def committed(value: dict[str, object]) -> tuple[bytes, bytes]:
    raw = P.canonical_json_bytes(value)
    precommit = {
        "artifact_id": "ptask-" + hashlib.sha256(
            b"osr-prepared-clr-task-v1\0" + raw
        ).hexdigest(),
        "commitment_scope": "prospective-task-controller-binding-only-no-chronology-claim",
        "input_bytes": len(raw),
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "schema_id": P.PRECOMMIT_SCHEMA,
    }
    return raw, P.canonical_json_bytes(precommit)


def first_stage(value: dict[str, object]):
    task = P.validate_task(value)
    selected, selection = P._selection(task, task.initial_field)
    phase, action = P._apply_action(task.initial_phase, task.actions[selected], task.phase_count)
    field, writes = P._apply_mask(task, phase, task.initial_field, selected)
    next_selected, next_selection = P._selection(task, field)
    return task, selected, selection, phase, action, field, writes, next_selected, next_selection


class RuntimePreparedTransactionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.task_raw = TASK_PATH.read_bytes()
        self.precommit_raw = PRECOMMIT_PATH.read_bytes()

    def candidate(self) -> dict[str, object]:
        return P.prepare_candidate(
            self.task_raw,
            self.precommit_raw,
            implementation_manifest_sha256=MANIFEST_SHA,
        )

    def test_committed_candidate_recomputes_exact_two_stage_chain(self) -> None:
        receipt = self.candidate()
        self.assertEqual(receipt["status"], "candidate_unsealed")
        self.assertIn("no event occurrence", receipt["claim_scope"])
        self.assertEqual(
            [stage["selection"]["selected_address"] for stage in receipt["stages"]],
            ["left", "right"],
        )
        self.assertEqual(receipt["stages"][0]["action"]["proposed_phase"], [0, 0, 0, 0])
        self.assertEqual(receipt["stages"][1]["action"]["proposed_phase"], [0, 0, 1, 0])
        self.assertEqual(
            [write["alignment"] for write in receipt["stages"][0]["writes"]],
            [1, 1],
        )
        self.assertEqual(
            [write["alignment"] for write in receipt["stages"][1]["writes"]],
            [0, 0],
        )
        half = {"basis": "rho2", "coefficients": [{"d": "2", "n": "1"}]}
        minus_drop = {
            "basis": "rho2",
            "coefficients": [{"d": "8", "n": "5"}, {"d": "4", "n": "-5"}],
        }
        self.assertTrue(all(row["drift"] == half for row in receipt["stages"][0]["writes"]))
        self.assertTrue(all(row["drift"] == minus_drop for row in receipt["stages"][1]["writes"]))

    def test_independent_raw_verifier_is_explicitly_noncertifying(self) -> None:
        raw = P.canonical_json_bytes(self.candidate())
        result = V.verify_candidate(self.task_raw, self.precommit_raw, raw, MANIFEST_SHA)
        self.assertEqual(result["status"], "candidate_recomputed_noncertifying")
        self.assertEqual(result["input_sha256"], hashlib.sha256(self.task_raw).hexdigest())

    def test_replay_is_byte_deterministic(self) -> None:
        first = P.canonical_json_bytes(self.candidate())
        second = P.canonical_json_bytes(self.candidate())
        self.assertEqual(first, second)
        self.assertNotIn(b"executed", first)
        self.assertNotIn("runtime_receipt", self.candidate())

    def test_target_mutation_after_commitment_is_rejected(self) -> None:
        task = fresh_task()
        task["tasks"][0]["desired_readout"] = {"d": "1", "n": "13"}
        mutated = P.canonical_json_bytes(task)
        with self.assertRaisesRegex(P.PreparedTransactionError, "precommit"):
            P.prepare_candidate(mutated, self.precommit_raw, implementation_manifest_sha256=MANIFEST_SHA)

    def test_target_swap_changes_first_address(self) -> None:
        task = fresh_task()
        left = task["tasks"][0]["desired_readout"]
        right = task["tasks"][1]["desired_readout"]
        task["tasks"][0]["desired_readout"] = right
        task["tasks"][1]["desired_readout"] = left
        parsed = P.validate_task(task)
        selected, _trace = P._selection(parsed, parsed.initial_field)
        self.assertEqual(selected, "right")

    def test_shared_write_deletion_kills_collateral_and_switch(self) -> None:
        task = fresh_task()
        task["masks"][0]["edges"] = ["0-1"]
        parsed, selected, _selection, _phase, _action, field, writes, next_selected, next_trace = first_stage(task)
        self.assertEqual(selected, "left")
        self.assertEqual([row["edge"] for row in writes], ["0-1"])
        self.assertEqual(field[(1, 2)], parsed.initial_field[(1, 2)])
        self.assertEqual(next_selected, "left")
        right = next(row for row in next_trace["candidates"] if row["address_id"] == "right")
        self.assertEqual(right["error"], {"basis": "rho2", "coefficients": [{"d": "4", "n": "-7"}]})

    def test_norm_matched_orthogonal_control_writes_but_does_not_switch(self) -> None:
        task = fresh_task()
        task["masks"][0]["edges"] = ["0-1", "0-2"]
        parsed, selected, _selection, _phase, _action, field, writes, next_selected, _next = first_stage(task)
        self.assertEqual(selected, "left")
        self.assertTrue(all(row["changed"] for row in writes))
        self.assertEqual(field[(1, 2)], parsed.initial_field[(1, 2)])
        self.assertEqual(next_selected, "left")

    def test_zero_eta_and_zero_step_do_not_switch(self) -> None:
        for key in ("eta", "euler_step"):
            with self.subTest(key=key):
                task = fresh_task()
                task["clr"][key] = {"d": "1", "n": "0"}
                _parsed, selected, _selection, _phase, _action, _field, writes, next_selected, _next = first_stage(task)
                self.assertEqual(selected, "left")
                self.assertFalse(any(row["changed"] for row in writes))
                self.assertEqual(next_selected, "left")

    def test_zero_addressed_error_does_not_gate_physical_clr(self) -> None:
        task = fresh_task()
        task["tasks"][0]["desired_readout"] = {"d": "1", "n": "8"}
        task["tasks"][1]["desired_readout"] = {"d": "1", "n": "9"}
        _parsed, selected, selection, _phase, _action, _field, writes, _next_selected, _next = first_stage(task)
        self.assertEqual(selected, "left")
        self.assertTrue(selection["tie_branch"])
        self.assertTrue(all(row["changed"] for row in writes))
        self.assertTrue(all(row["drift"] == {"basis": "rho2", "coefficients": [{"d": "2", "n": "1"}]} for row in writes))

    def test_reverse_supported_action_has_a_different_clr_write(self) -> None:
        task = fresh_task()
        task["phase_actions"][0]["destination"] = 2
        parsed = P.validate_task(task)
        selected, _trace = P._selection(parsed, parsed.initial_field)
        phase, action = P._apply_action(parsed.initial_phase, parsed.actions[selected], 4)
        _field, writes = P._apply_mask(parsed, phase, parsed.initial_field, selected)
        self.assertEqual(action["direction"], "forward")
        self.assertEqual([row["alignment"] for row in writes], [-1, -1])
        self.assertNotEqual(writes[0]["drift"], {"basis": "rho2", "coefficients": [{"d": "2", "n": "1"}]})

    def test_diagonal_and_non_neighbor_actions_reject_before_write(self) -> None:
        for destination, message in ((1, "diagonal"), (3, "nearest-neighbor")):
            with self.subTest(destination=destination):
                task = fresh_task()
                task["phase_actions"][0]["destination"] = destination
                parsed = P.validate_task(task)
                with self.assertRaisesRegex(P.PreparedTransactionError, message):
                    P._apply_action(parsed.initial_phase, parsed.actions["left"], 4)

    def test_duplicate_noncanonical_float_and_unknown_expected_output_reject(self) -> None:
        attacks = [
            self.task_raw.replace(b'"n":4', b'"n":4,"n":4', 1),
            b" " + self.task_raw,
            self.task_raw.replace(b'"n":4', b'"n":4.0', 1),
        ]
        task = fresh_task()
        task["expected_post_field"] = []
        attacks.append(P.canonical_json_bytes(task))
        for raw in attacks:
            with self.subTest(prefix=raw[:30]):
                with self.assertRaises(P.PreparedTransactionError):
                    P.parse_canonical_json(raw, "task") if raw != attacks[-1] else P.validate_task(P.parse_canonical_json(raw, "task"))

    def test_malformed_rationals_repeated_and_out_of_range_edges_reject(self) -> None:
        mutations = []
        zero_denominator = fresh_task()
        zero_denominator["clr"]["eta"] = {"d": "0", "n": "1"}
        mutations.append(zero_denominator)
        leading_zero = fresh_task()
        leading_zero["tasks"][0]["desired_readout"] = {"d": "1", "n": "012"}
        mutations.append(leading_zero)
        repeated = fresh_task()
        repeated["initial_coupling"][1]["edge"] = "0-1"
        mutations.append(repeated)
        out_of_range = fresh_task()
        out_of_range["masks"][0]["edges"] = ["0-1", "1-4"]
        mutations.append(out_of_range)
        for value in mutations:
            with self.subTest(value=value):
                with self.assertRaises(P.PreparedTransactionError):
                    P.validate_task(value)

    def test_tampered_trace_rejected_even_with_recomputed_self_hash(self) -> None:
        receipt = self.candidate()
        receipt["stages"][0]["selection"]["selected_address"] = "right"
        body = {key: value for key, value in receipt.items() if key != "candidate_sha256"}
        receipt["candidate_sha256"] = hashlib.sha256(P.canonical_json_bytes(body)).hexdigest()
        with self.assertRaisesRegex(V.VerificationError, "independent recomputation"):
            V.verify_candidate(self.task_raw, self.precommit_raw, P.canonical_json_bytes(receipt), MANIFEST_SHA)

    def test_tampered_postfield_rejected_even_with_recomputed_self_hash(self) -> None:
        receipt = self.candidate()
        receipt["stages"][0]["post_state"]["coupling"][0]["value"] = {
            "basis": "rho2",
            "coefficients": [{"d": "1", "n": "99"}],
        }
        body = {key: value for key, value in receipt.items() if key != "candidate_sha256"}
        receipt["candidate_sha256"] = hashlib.sha256(P.canonical_json_bytes(body)).hexdigest()
        with self.assertRaisesRegex(V.VerificationError, "independent recomputation"):
            V.verify_candidate(self.task_raw, self.precommit_raw, P.canonical_json_bytes(receipt), MANIFEST_SHA)

    def test_manifest_identity_change_rejects(self) -> None:
        raw = P.canonical_json_bytes(self.candidate())
        with self.assertRaisesRegex(V.VerificationError, "independent recomputation"):
            V.verify_candidate(self.task_raw, self.precommit_raw, raw, "b" * 64)

    def test_alternate_valid_protected_bond_exercises_generic_code(self) -> None:
        task = fresh_task()
        task["initial_coupling"][2]["value"] = {"d": "2", "n": "3"}
        raw, precommit = committed(task)
        receipt = P.prepare_candidate(raw, precommit, implementation_manifest_sha256=MANIFEST_SHA)
        self.assertEqual(
            [stage["selection"]["selected_address"] for stage in receipt["stages"]],
            ["left", "right"],
        )
        protected = next(row for row in receipt["final_state"]["coupling"] if row["edge"] == "0-3")
        self.assertEqual(
            protected["value"],
            {"basis": "rho2", "coefficients": [{"d": "2", "n": "3"}]},
        )
        result = V.verify_candidate(raw, precommit, P.canonical_json_bytes(receipt), MANIFEST_SHA)
        self.assertEqual(result["status"], "candidate_recomputed_noncertifying")

    def test_non_rho2_bessel_request_fails_closed(self) -> None:
        task = fresh_task()
        task["initial_coupling"][0]["value"] = {"d": "1", "n": "3"}
        raw, precommit = committed(task)
        with self.assertRaisesRegex(P.PreparedTransactionError, r"R0\(K\)"):
            P.prepare_candidate(raw, precommit, implementation_manifest_sha256=MANIFEST_SHA)

    def test_committed_implementation_manifest_is_independently_validated(self) -> None:
        raw = MANIFEST_PATH.read_bytes()
        expected = hashlib.sha256(raw).hexdigest()
        self.assertEqual(P.validate_implementation_manifest(raw, ROOT), expected)
        self.assertEqual(V.verify_manifest(raw, ROOT), expected)

    def test_manifest_missing_binding_hash_drift_and_false_ancestor_reject(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="ascii"))
        attacks = []
        missing = copy.deepcopy(manifest)
        missing["bindings"].pop()
        attacks.append(missing)
        drift = copy.deepcopy(manifest)
        drift["bindings"][0]["sha256"] = "0" * 64
        attacks.append(drift)
        false_ancestor = copy.deepcopy(manifest)
        false_ancestor["precommit_commit"] = "0" * 40
        attacks.append(false_ancestor)
        for attack in attacks:
            raw = P.canonical_json_bytes(attack)
            with self.subTest(attack=attack):
                with self.assertRaises(P.PreparedTransactionError):
                    P.validate_implementation_manifest(raw, ROOT)
                with self.assertRaises(V.VerificationError):
                    V.verify_manifest(raw, ROOT)

    def test_manifest_path_escape_rejects(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="ascii"))
        manifest["bindings"][0]["path"] = "../escape"
        raw = P.canonical_json_bytes(manifest)
        with self.assertRaises(P.PreparedTransactionError):
            P.validate_implementation_manifest(raw, ROOT)
        with self.assertRaises(V.VerificationError):
            V.verify_manifest(raw, ROOT)

    def test_rejection_artifact_is_noncertifying_and_contains_no_state(self) -> None:
        rejection = P.rejection_receipt(self.task_raw, self.precommit_raw, "synthetic guard failure")
        self.assertEqual(rejection["status"], "rejected_noncertifying")
        encoded = P.canonical_json_bytes(rejection)
        self.assertNotIn(b'"phase"', encoded)
        self.assertNotIn(b'"coupling"', encoded)
        with self.assertRaises(V.VerificationError):
            V.verify_candidate(self.task_raw, self.precommit_raw, encoded, MANIFEST_SHA)

    def _prepare_command(
        self,
        task: Path,
        precommit: Path,
        out: Path,
        rejection: Path,
        *,
        executable: Path | None = None,
    ) -> list[str]:
        return [
            sys.executable,
            str(executable or (ROOT / P.PREPARE_REL)),
            "--root", str(ROOT),
            "--implementation-manifest", str(MANIFEST_PATH),
            "--authority", str(AUTHORITY_PATH),
            "--task", str(task),
            "--precommit", str(precommit),
            "--out", str(out),
            "--rejection-out", str(rejection),
        ]

    def test_authoritative_clis_are_the_only_promoting_surface(self) -> None:
        self.assertFalse(hasattr(P, "_promote_candidate"))
        self.assertFalse(hasattr(V, "_verify_prepared_with_custody"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            out = root / "prepared.json"
            rejection = root / "rejected.json"
            prepared = subprocess.run(
                self._prepare_command(TASK_PATH, PRECOMMIT_PATH, out, rejection),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertEqual(prepared.returncode, 0, prepared.stderr.decode())
            self.assertTrue(out.is_file())
            self.assertFalse(rejection.exists())
            receipt = json.loads(out.read_text(encoding="ascii"))
            self.assertEqual(receipt["status"], "prepared")
            verified = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / P.VERIFY_REL),
                    "--root", str(ROOT),
                    "--implementation-manifest", str(MANIFEST_PATH),
                    "--authority", str(AUTHORITY_PATH),
                    "--task", str(TASK_PATH),
                    "--precommit", str(PRECOMMIT_PATH),
                    "--receipt", str(out),
                ],
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertEqual(verified.returncode, 0, verified.stderr.decode())
            self.assertEqual(json.loads(verified.stdout)["status"], "verified_prepared_candidate")

    def test_equal_output_paths_replace_stale_success_with_rejection(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            shared = Path(directory) / "shared.json"
            shared.write_text('{"status":"prepared","stale":true}\n', encoding="ascii")
            result = subprocess.run(
                self._prepare_command(TASK_PATH, PRECOMMIT_PATH, shared, shared),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertNotEqual(result.returncode, 0)
            rejected = json.loads(shared.read_text(encoding="ascii"))
            self.assertEqual(rejected["status"], "rejected_noncertifying")
            self.assertNotIn("stale", rejected)
            self.assertNotIn("phase", rejected)
            self.assertNotIn("coupling", rejected)

    def test_tampered_prepared_receipt_rejects_after_recomputed_hash(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            receipt_path = root / "prepared.json"
            rejection_path = root / "rejected.json"
            prepared = subprocess.run(
                self._prepare_command(
                    TASK_PATH, PRECOMMIT_PATH, receipt_path, rejection_path
                ),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertEqual(prepared.returncode, 0, prepared.stderr.decode())
            receipt = json.loads(receipt_path.read_text(encoding="ascii"))
            receipt["stages"][0]["selection"]["selected_address"] = "right"
            body = {
                key: value for key, value in receipt.items() if key != "receipt_sha256"
            }
            receipt["receipt_sha256"] = hashlib.sha256(
                P.canonical_json_bytes(body)
            ).hexdigest()
            receipt_path.write_bytes(P.canonical_json_bytes(receipt))
            verified = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / P.VERIFY_REL),
                    "--root", str(ROOT),
                    "--implementation-manifest", str(MANIFEST_PATH),
                    "--authority", str(AUTHORITY_PATH),
                    "--task", str(TASK_PATH),
                    "--precommit", str(PRECOMMIT_PATH),
                    "--receipt", str(receipt_path),
                ],
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertNotEqual(verified.returncode, 0)
            self.assertIn(b"independent recomputation", verified.stderr)

    def test_fabricated_task_and_matching_local_precommit_cannot_borrow_authority(self) -> None:
        task = fresh_task()
        task["initial_coupling"][2]["value"] = {"d": "2", "n": "3"}
        raw, precommit = committed(task)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task_path = root / "task.json"
            precommit_path = root / "precommit.json"
            task_path.write_bytes(raw)
            precommit_path.write_bytes(precommit)
            out, rejection = root / "prepared.json", root / "rejected.json"
            result = subprocess.run(
                self._prepare_command(task_path, precommit_path, out, rejection),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(out.exists())
            self.assertEqual(json.loads(rejection.read_text())["status"], "rejected_noncertifying")

    def test_failed_rerun_removes_stale_success_before_writing_rejection(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bad_task = root / "bad-task.json"
            bad_task.write_bytes(self.task_raw.replace(b'"n":4', b'"n":4,"n":4', 1))
            out, rejection = root / "prepared.json", root / "rejected.json"
            out.write_text("stale-success", encoding="ascii")
            result = subprocess.run(
                self._prepare_command(bad_task, PRECOMMIT_PATH, out, rejection),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(out.exists())
            rejected = json.loads(rejection.read_text(encoding="ascii"))
            self.assertEqual(rejected["status"], "rejected_noncertifying")
            self.assertNotIn("phase", rejected)
            self.assertNotIn("coupling", rejected)

    def test_outputs_cannot_alias_inputs_and_copied_executor_cannot_promote(self) -> None:
        before = TASK_PATH.read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rejection = root / "rejected.json"
            alias = subprocess.run(
                self._prepare_command(TASK_PATH, PRECOMMIT_PATH, TASK_PATH, rejection),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertNotEqual(alias.returncode, 0)
            self.assertEqual(TASK_PATH.read_bytes(), before)
            copied = root / "copied-prepare.py"
            shutil.copyfile(ROOT / P.PREPARE_REL, copied)
            out = root / "prepared.json"
            copied_result = subprocess.run(
                self._prepare_command(
                    TASK_PATH, PRECOMMIT_PATH, out, rejection, executable=copied
                ),
                cwd=ROOT,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.assertNotEqual(copied_result.returncode, 0)
            self.assertFalse(out.exists())

    def test_custody_is_strict_and_implementation_was_absent_at_precommit(self) -> None:
        manifest_raw = MANIFEST_PATH.read_bytes()
        authority_raw = AUTHORITY_PATH.read_bytes()
        producer = P.validate_custody(
            manifest_raw, authority_raw, ROOT, expected_entrypoint=P.PREPARE_REL
        )
        verifier = V.verify_custody(
            manifest_raw, authority_raw, ROOT, expected_entrypoint=V.VERIFY_REL
        )
        self.assertEqual(producer, P.Custody(**verifier.__dict__))
        self.assertNotEqual(producer.precommit_commit, producer.implementation_commit)
        self.assertNotEqual(producer.implementation_commit, producer.repository_head)
        for path in P.IMPLEMENTATION_ONLY_PATHS:
            self.assertIsNone(P._git_show(ROOT, producer.precommit_commit, path))

    def test_git_lookup_errors_are_not_treated_as_path_absence(self) -> None:
        with self.assertRaises(P.PreparedTransactionError):
            P._git_show(ROOT, "0" * 40, P.PREPARE_REL)
        with self.assertRaises(V.VerificationError):
            V.git_show(ROOT, "0" * 40, P.PREPARE_REL)

    def test_ci_checkouts_preserve_runtime_custody_history(self) -> None:
        for relative in (
            ".github/workflows/foundation-ci.yml",
            ".github/workflows/foundation-forensic.yml",
        ):
            workflow = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("fetch-depth: 0", workflow)


if __name__ == "__main__":
    unittest.main()
