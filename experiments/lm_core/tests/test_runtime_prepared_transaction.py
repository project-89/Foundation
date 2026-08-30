from __future__ import annotations

import copy
import hashlib
import json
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

    def receipt(self) -> dict[str, object]:
        return P.prepare_receipt(
            self.task_raw,
            self.precommit_raw,
            implementation_manifest_sha256=MANIFEST_SHA,
        )

    def test_committed_candidate_recomputes_exact_two_stage_chain(self) -> None:
        receipt = self.receipt()
        self.assertEqual(receipt["status"], "prepared")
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

    def test_independent_verifier_accepts_exact_candidate(self) -> None:
        raw = P.canonical_json_bytes(self.receipt())
        result = V.verify(self.task_raw, self.precommit_raw, raw, MANIFEST_SHA)
        self.assertEqual(result["status"], "verified_prepared_candidate")
        self.assertEqual(result["input_sha256"], hashlib.sha256(self.task_raw).hexdigest())

    def test_replay_is_byte_deterministic(self) -> None:
        first = P.canonical_json_bytes(self.receipt())
        second = P.canonical_json_bytes(self.receipt())
        self.assertEqual(first, second)
        self.assertNotIn(b"executed", first)
        self.assertNotIn("runtime_receipt", self.receipt())

    def test_target_mutation_after_commitment_is_rejected(self) -> None:
        task = fresh_task()
        task["tasks"][0]["desired_readout"] = {"d": "1", "n": "13"}
        mutated = P.canonical_json_bytes(task)
        with self.assertRaisesRegex(P.PreparedTransactionError, "precommit"):
            P.prepare_receipt(mutated, self.precommit_raw, implementation_manifest_sha256=MANIFEST_SHA)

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
        receipt = self.receipt()
        receipt["stages"][0]["selection"]["selected_address"] = "right"
        body = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
        receipt["receipt_sha256"] = hashlib.sha256(P.canonical_json_bytes(body)).hexdigest()
        with self.assertRaisesRegex(V.VerificationError, "independent recomputation"):
            V.verify(self.task_raw, self.precommit_raw, P.canonical_json_bytes(receipt), MANIFEST_SHA)

    def test_tampered_postfield_rejected_even_with_recomputed_self_hash(self) -> None:
        receipt = self.receipt()
        receipt["stages"][0]["post_state"]["coupling"][0]["value"] = {
            "basis": "rho2",
            "coefficients": [{"d": "1", "n": "99"}],
        }
        body = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
        receipt["receipt_sha256"] = hashlib.sha256(P.canonical_json_bytes(body)).hexdigest()
        with self.assertRaisesRegex(V.VerificationError, "independent recomputation"):
            V.verify(self.task_raw, self.precommit_raw, P.canonical_json_bytes(receipt), MANIFEST_SHA)

    def test_manifest_identity_change_rejects(self) -> None:
        raw = P.canonical_json_bytes(self.receipt())
        with self.assertRaisesRegex(V.VerificationError, "independent recomputation"):
            V.verify(self.task_raw, self.precommit_raw, raw, "b" * 64)

    def test_alternate_valid_protected_bond_exercises_generic_code(self) -> None:
        task = fresh_task()
        task["initial_coupling"][2]["value"] = {"d": "2", "n": "3"}
        raw, precommit = committed(task)
        receipt = P.prepare_receipt(raw, precommit, implementation_manifest_sha256=MANIFEST_SHA)
        self.assertEqual(
            [stage["selection"]["selected_address"] for stage in receipt["stages"]],
            ["left", "right"],
        )
        protected = next(row for row in receipt["final_state"]["coupling"] if row["edge"] == "0-3")
        self.assertEqual(
            protected["value"],
            {"basis": "rho2", "coefficients": [{"d": "2", "n": "3"}]},
        )
        V.verify(raw, precommit, P.canonical_json_bytes(receipt), MANIFEST_SHA)

    def test_non_rho2_bessel_request_fails_closed(self) -> None:
        task = fresh_task()
        task["initial_coupling"][0]["value"] = {"d": "1", "n": "3"}
        raw, precommit = committed(task)
        with self.assertRaisesRegex(P.PreparedTransactionError, r"R0\(K\)"):
            P.prepare_receipt(raw, precommit, implementation_manifest_sha256=MANIFEST_SHA)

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
            V.verify(self.task_raw, self.precommit_raw, encoded, MANIFEST_SHA)


if __name__ == "__main__":
    unittest.main()
