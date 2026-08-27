"""Focused and hostile synthetic-only tests for the cue-association donor."""

from __future__ import annotations

import copy
import inspect
import json
from pathlib import Path
import tempfile
import time
import unittest
from unittest import mock

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1 import model, runner
from experiments.lm_core.nursery_cue_association_frontier_v1 import validate_results


class CueAssociationCustodyTests(unittest.TestCase):
    def test_governed_claim_is_exact_sealed_and_exclusive(self) -> None:
        activity = {
            "spec": {
                "object_sha256": "d" * 64,
                "work_id": "lmw2-" + "c" * 32,
            }
        }
        with tempfile.TemporaryDirectory(prefix="cue-association-claim-test-") as temporary:
            claim_path = Path(temporary) / "lease" / "claim.json"
            claim = runner.write_governed_claim(
                claim_path,
                activity,
                preregistration_sha256="e" * 64,
            )
            expected = {
                "credit": False,
                "experiment_id": model.EXPERIMENT_ID,
                "output_directory": runner.GOVERNED_OUTPUT.as_posix(),
                "preregistration_sha256": "e" * 64,
                "protocol_evidence_id": model.PROTOCOL_ID,
                "schema": "nursery-cue-association-frontier-v1-execution-claim-v1",
                "work_id": "lmw2-" + "c" * 32,
                "work_spec_sha256": "d" * 64,
            }
            self.assertEqual(claim, expected)
            self.assertEqual(json.loads(claim_path.read_bytes()), expected)
            self.assertEqual(len(claim), 8)
            info = claim_path.stat(follow_symlinks=False)
            self.assertEqual(info.st_mode & 0o222, 0)
            self.assertEqual(info.st_nlink, 1)
            sealed = claim_path.read_bytes()
            with self.assertRaisesRegex(model.AssociationError, "already exists"):
                runner.write_governed_claim(
                    claim_path,
                    activity,
                    preregistration_sha256="e" * 64,
                )
            self.assertEqual(claim_path.read_bytes(), sealed)

    def test_readiness_refusal_and_synthetic_claim_are_side_effect_free(self) -> None:
        with tempfile.TemporaryDirectory(prefix="cue-association-refusal-test-") as temporary:
            root = Path(temporary)
            governed_argv = [
                "runner.py",
                "--mode",
                "governed",
                "--out-dir",
                runner.GOVERNED_OUTPUT.as_posix(),
                "--lease-claim",
                runner.GOVERNED_CLAIM.as_posix(),
            ]
            with (
                mock.patch.object(runner, "ROOT", root),
                mock.patch.object(runner.sys, "argv", governed_argv),
                mock.patch.object(
                    runner,
                    "require_governed_executor_custody",
                    side_effect=model.AssociationError("readiness refusal"),
                ),
            ):
                with self.assertRaisesRegex(model.AssociationError, "readiness refusal"):
                    runner.main()
            self.assertEqual(list(root.rglob("*")), [])

            synthetic_out = root / "synthetic"
            hostile_claim = root / "hostile-claim.json"
            synthetic_argv = [
                "runner.py",
                "--mode",
                "synthetic",
                "--out-dir",
                str(synthetic_out),
                "--lease-claim",
                str(hostile_claim),
            ]
            with mock.patch.object(runner.sys, "argv", synthetic_argv):
                with self.assertRaisesRegex(model.AssociationError, "cannot issue"):
                    runner.main()
            self.assertFalse(synthetic_out.exists())
            self.assertFalse(hostile_claim.exists())

    def test_claim_exists_before_seed_conversion_and_dynamics(self) -> None:
        prereg_raw = (runner.ROOT / runner.PREREG_RELATIVE).read_bytes()
        activity = {
            "spec": {
                "object_sha256": "b" * 64,
                "work_id": "lmw2-" + "a" * 32,
            }
        }
        with tempfile.TemporaryDirectory(prefix="cue-association-order-test-") as temporary:
            root = Path(temporary)
            prereg_path = root / runner.PREREG_RELATIVE
            prereg_path.parent.mkdir(parents=True)
            prereg_path.write_bytes(prereg_raw)
            claim_path = root / runner.GOVERNED_CLAIM
            governed_argv = [
                "runner.py",
                "--mode",
                "governed",
                "--out-dir",
                runner.GOVERNED_OUTPUT.as_posix(),
                "--lease-claim",
                runner.GOVERNED_CLAIM.as_posix(),
            ]

            def stop_at_seed(*, executor_custody: bool) -> tuple[int, ...]:
                self.assertTrue(executor_custody)
                self.assertTrue(claim_path.is_file())
                claim = json.loads(claim_path.read_bytes())
                self.assertEqual(claim["work_id"], activity["spec"]["work_id"])
                self.assertEqual(
                    claim["preregistration_sha256"],
                    runner.sha256_file(prereg_path),
                )
                self.assertEqual(claim_path.stat().st_mode & 0o222, 0)
                raise model.AssociationError("stop at seed gate")

            with (
                mock.patch.object(runner, "ROOT", root),
                mock.patch.object(runner.sys, "argv", governed_argv),
                mock.patch.object(
                    runner,
                    "require_governed_executor_custody",
                    return_value=activity,
                ),
                mock.patch.object(
                    runner.model,
                    "scientific_seed_values",
                    side_effect=stop_at_seed,
                ),
                mock.patch.object(runner, "build_result") as build_result,
            ):
                with self.assertRaisesRegex(model.AssociationError, "stop at seed gate"):
                    runner.main()
            build_result.assert_not_called()
            self.assertFalse((root / runner.GOVERNED_OUTPUT).exists())


class CueAssociationMechanicsTests(unittest.TestCase):
    def test_v2_carrier_is_imported_directly(self) -> None:
        self.assertIs(model.Carrier, model.v2.Carrier)
        self.assertIs(model.MemoryBank, model.v2.MemoryBank)
        self.assertIs(model.evolve_rk4, model.v2.evolve_rk4)
        self.assertEqual(model.graph_census(), model.v2.graph_census())
        self.assertEqual(
            model.EXPECTED_STRUCTURAL_CENSUS_SHA256,
            model.v2.EXPECTED_STRUCTURAL_CENSUS_SHA256,
        )

    def test_seed_custody_and_pairing_are_fail_closed(self) -> None:
        with self.assertRaises(model.AssociationError):
            model.scientific_seed_values(executor_custody=False)
        self.assertEqual(len(model.SCIENTIFIC_SEED_TEXT), 4)
        self.assertTrue(all(type(value) is str and value.isdigit() for value in model.SCIENTIFIC_SEED_TEXT))
        left = model.pair_perturbation(model.SYNTHETIC_SEED, 1, 2)
        right = model.pair_perturbation(model.SYNTHETIC_SEED, 1, 2)
        self.assertEqual(model.digest_float64(left), model.digest_float64(right))
        self.assertAlmostEqual(float(np.sqrt(np.mean(left**2))), 0.10, places=13)
        for forbidden in ("arm", "prefix", "outcome", "terminal", "passed", "failed"):
            with self.assertRaises(model.AssociationError):
                model.stable_seed(model.SYNTHETIC_SEED, forbidden)

    def test_association_path_changes_only_output_coordinates(self) -> None:
        state = np.linspace(-1.2, 1.1, model.N, dtype=np.float64)[None, :]
        carrier = model.shared_carrier(2)
        row, active, additive = model.padded_carrier(carrier)
        carrier_rows = row[None, ...]
        carrier_active = active[None, ...]
        carrier_additive = np.asarray([additive], dtype=bool)
        base = model.v2.batched_carrier_drift(
            state, carrier_rows, carrier_active, carrier_additive
        )
        changed = model.association_drift_batched(
            state,
            carrier_rows,
            carrier_active,
            carrier_additive,
            np.full((1, model.N_OUTPUT, model.N_SOURCE), 1.0j, dtype=np.complex128),
            cue_targets=state.copy(),
            cue_strengths=np.zeros(1),
            source_masks=np.ones((1, model.N_SOURCE)),
            association_strengths=np.asarray([model.ASSOCIATION_DRIVE_STRENGTH]),
        )
        np.testing.assert_array_equal(
            changed[:, : model.N_SOURCE], base[:, : model.N_SOURCE]
        )
        self.assertGreater(
            float(np.max(np.abs(changed[:, model.N_SOURCE :] - base[:, model.N_SOURCE :]))),
            1e-6,
        )

    def test_frozen_training_is_deterministic_and_preserves_carrier(self) -> None:
        carrier_before = model.shared_carrier(3).bank.digest()
        first, first_receipt = model.train_association(3)
        second, second_receipt = model.train_association(3)
        self.assertEqual(model.association_digest(first), model.association_digest(second))
        self.assertEqual(first_receipt, second_receipt)
        self.assertEqual(carrier_before, model.shared_carrier(3).bank.digest())
        self.assertTrue(first_receipt["carrier_bytes_preserved"])
        self.assertEqual(first_receipt["target_clamp_schedule"], [8.0, 4.0, 2.0, 1.0])
        self.assertEqual(first_receipt["presentation_count"], 12)
        self.assertEqual(model.TRAIN_COMPLETION_DURATION, model.RELEASE_DURATION)

    def test_endpoint_receipt_contains_every_prefix_center(self) -> None:
        receipt = model.endpoint_receipt(model.harmonic_state(2), 5, 2)
        self.assertEqual(receipt["addresses"], [1, 2, 3, 4, 5])
        self.assertEqual(len(receipt["full_distance_by_address"]), 5)
        self.assertEqual(len(receipt["output_distance_by_address"]), 5)
        self.assertEqual(receipt["output_closest_address"], 2)
        self.assertEqual(receipt["output_requested_rank"], 1)
        self.assertTrue(receipt["requested_output_correct"])


class CompletionGatedRunningMeanRepairTests(unittest.TestCase):
    OLD_TRANSIENT_RUNNING_MEAN_SHA256 = (
        "c0af8eaae2c726a50677ba8777e34737d91a1ce6e108b58ea9f02b0e62d15865"
    )
    COMPLETION_GATED_RUNNING_MEAN_SHA256 = (
        "0750fd2b94f75f6881fb029385e6e229bbe52acfed374a255e34b93ad6841aea"
    )

    @staticmethod
    def _transient_running_mean() -> np.ndarray:
        """Exact pre-repair P2 rule, retained only as an engineering control."""

        carrier = model.shared_carrier(2)
        association = model.zero_association()
        presentation = 0
        row, active, additive = model.padded_carrier(carrier)
        for clamp_strength in model.TRAIN_TARGET_CLAMP_SCHEDULE:
            for target in (1, 2):
                initial = model.cue_initial_state(
                    target,
                    3 - target,
                    np.zeros(model.N, dtype=np.float64),
                )
                transient = model.evolve_association_rk4_batched(
                    initial[None, :],
                    row[None, ...],
                    active[None, ...],
                    np.asarray([additive], dtype=bool),
                    association[None, ...],
                    duration=model.TRAIN_STAGE_DURATION,
                    cue_targets=model.harmonic_state(target)[None, :],
                    cue_strengths=np.asarray([model.CUE_STRENGTH]),
                    source_masks=np.ones((1, model.N_SOURCE), dtype=np.float64),
                    association_strengths=np.asarray(
                        [model.ASSOCIATION_DRIVE_STRENGTH]
                    ),
                    output_targets=model.harmonic_state(target)[None, :],
                    output_clamp_strengths=np.asarray([clamp_strength]),
                )[0]
                presentation += 1
                observation = model.local_correlation(transient)
                association += (observation - association) / presentation
        return association

    @staticmethod
    def _p2_transport(
        associations: dict[str, np.ndarray],
    ) -> dict[str, dict[int, dict[str, object]]]:
        cells = [
            (name, target, association)
            for target in (1, 2)
            for name, association in associations.items()
        ]
        initial = np.stack(
            [
                model.cue_initial_state(
                    target,
                    3 - target,
                    np.zeros(model.N, dtype=np.float64),
                )
                for _name, target, _association in cells
            ]
        )
        cue_targets = np.stack(
            [model.harmonic_state(target) for _name, target, _association in cells]
        )
        matrices = np.stack([association for _name, _target, association in cells])
        row, active, additive = model.padded_carrier(model.shared_carrier(2))
        count = len(cells)
        rows = np.repeat(row[None, ...], count, axis=0)
        active_rows = np.repeat(active[None, ...], count, axis=0)
        additive_rows = np.full(count, additive, dtype=bool)
        cue_end = model.evolve_association_rk4_batched(
            initial,
            rows,
            active_rows,
            additive_rows,
            matrices,
            duration=model.CUE_DURATION,
            cue_targets=cue_targets,
            cue_strengths=np.full(count, model.CUE_STRENGTH),
            source_masks=np.ones((count, model.N_SOURCE), dtype=np.float64),
            association_strengths=np.full(
                count, model.ASSOCIATION_DRIVE_STRENGTH
            ),
        )
        release_end = model.v2.evolve_rk4_batched_carriers(
            cue_end,
            rows,
            active_rows,
            additive_rows,
            duration=model.RELEASE_DURATION,
            dt=model.DT,
        )
        result: dict[str, dict[int, dict[str, object]]] = {
            name: {} for name in associations
        }
        for index, (name, target, _association) in enumerate(cells):
            cue_receipt = model.endpoint_receipt(cue_end[index], 2, target)
            release_receipt = model.endpoint_receipt(release_end[index], 2, target)

            def passed(receipt: dict[str, object]) -> bool:
                return bool(
                    receipt["output_unique"]
                    and receipt["output_closest_address"] == target
                    and float(receipt["output_requested_error"])
                    <= model.CUE_OUTPUT_ERROR_MAX
                )

            result[name][target] = {
                "cue_error": cue_receipt["output_requested_error"],
                "cue_pass": passed(cue_receipt),
                "release_error": release_receipt["output_requested_error"],
                "release_pass": passed(release_receipt),
            }
        return result

    def test_gate_order_is_teacher_then_carrier_only_completion_then_label(self) -> None:
        events: list[str] = []
        teacher_associations: list[np.ndarray] = []
        transient = np.zeros(model.N, dtype=np.float64)
        completed = np.ones(model.N, dtype=np.float64)
        original_correlation = model.local_correlation

        def fake_teacher(*args: object, **_kwargs: object) -> np.ndarray:
            events.append("teacher")
            teacher_associations.append(
                np.asarray(args[4], dtype=np.complex128)[0].copy()
            )
            return transient[None, :]

        def fake_completion(
            initial: np.ndarray, carrier: model.Carrier, **kwargs: object
        ) -> np.ndarray:
            events.append("completion")
            np.testing.assert_array_equal(initial, transient)
            self.assertIsInstance(carrier, model.Carrier)
            self.assertEqual(
                kwargs,
                {
                    "deadline": None,
                    "dt": model.DT,
                    "duration": model.TRAIN_COMPLETION_DURATION,
                },
            )
            return completed.copy()

        def fake_correlation(state: np.ndarray) -> np.ndarray:
            events.append("label")
            np.testing.assert_array_equal(state, completed)
            return original_correlation(state)

        with (
            mock.patch.object(
                model, "evolve_association_rk4_batched", side_effect=fake_teacher
            ),
            mock.patch.object(model, "evolve_rk4", side_effect=fake_completion),
            mock.patch.object(
                model, "local_correlation", side_effect=fake_correlation
            ),
        ):
            association, receipt = model.train_association(1)

        self.assertEqual(events, ["teacher", "completion", "label"] * 4)
        np.testing.assert_array_equal(teacher_associations[0], model.zero_association())
        for observed in teacher_associations[1:]:
            np.testing.assert_allclose(observed, original_correlation(completed))
        np.testing.assert_allclose(association, original_correlation(completed))
        self.assertEqual(
            [row["endpoint_sha256"] for row in receipt["endpoint_receipts"]],
            [model.digest_float64(transient)] * 4,
        )
        self.assertEqual(receipt["learning_rule"], model.TRAINING_LEARNING_RULE)

    def test_gate_has_no_target_bank_inverse_or_oracle_surface(self) -> None:
        signature = inspect.signature(model.completion_gated_observation)
        self.assertEqual(
            tuple(signature.parameters),
            ("transient_endpoint", "carrier", "deadline"),
        )
        source = inspect.getsource(model.completion_gated_observation)
        training_source = inspect.getsource(model.train_association)
        for forbidden in (
            "harmonic_state",
            "target_oracle_carrier",
            "MemoryBank",
            "desired_gap_row",
            "np.linalg",
            "pinv",
            "lstsq",
            "solve(",
        ):
            self.assertNotIn(forbidden, source)
        for forbidden in (
            "target_oracle_carrier",
            "MemoryBank",
            "desired_gap_row",
            "np.linalg",
            "pinv",
            "lstsq",
            "association_by_target",
        ):
            self.assertNotIn(forbidden, training_source)
        self.assertEqual(training_source.count("association = zero_association()"), 1)
        self.assertIn("association += (observation - association) / presentations", training_source)

    def test_exact_seedless_p2_reproduces_trm_failure_and_crm_repair(self) -> None:
        transient = self._transient_running_mean()
        completed, _receipt = model.train_association(2)
        self.assertEqual(
            model.association_digest(transient),
            self.OLD_TRANSIENT_RUNNING_MEAN_SHA256,
        )
        self.assertNotEqual(
            model.association_digest(completed),
            model.association_digest(transient),
        )
        self.assertEqual(
            model.association_digest(completed),
            self.COMPLETION_GATED_RUNNING_MEAN_SHA256,
        )
        transport = self._p2_transport({"TRM": transient, "CRM": completed})
        self.assertEqual(
            [transport["TRM"][target]["cue_pass"] for target in (1, 2)],
            [False, False],
        )
        self.assertEqual(
            [transport["CRM"][target]["cue_pass"] for target in (1, 2)],
            [True, True],
        )
        for rule in ("TRM", "CRM"):
            self.assertEqual(
                [transport[rule][target]["release_pass"] for target in (1, 2)],
                [True, True],
            )


class CueAssociationTerminalTests(unittest.TestCase):
    def classify(
        self,
        *,
        direct: bool = True,
        oracle_entry: bool = True,
        oracle_retention: bool = True,
        wrong: bool = True,
        entry: tuple[bool, ...] = (True, True, True, True),
        retained: tuple[bool, ...] = (True, True, True, True),
    ) -> str:
        return model.classify_terminal(
            direct_passed=direct,
            oracle_entry_passed=oracle_entry,
            oracle_retention_passed=oracle_retention,
            wrong_cue_passed=wrong,
            entry_pass=entry,
            retained_entry_pass=retained,
        )

    def test_control_precedence_is_exact(self) -> None:
        self.assertEqual(self.classify(direct=False), model.TERMINAL_TOKENS[0])
        self.assertEqual(self.classify(oracle_entry=False), model.TERMINAL_TOKENS[1])
        self.assertEqual(self.classify(oracle_retention=False), model.TERMINAL_TOKENS[2])
        self.assertEqual(self.classify(wrong=False), model.TERMINAL_TOKENS[3])

    def test_frontier_vocabulary_is_exhaustive(self) -> None:
        self.assertEqual(
            self.classify(entry=(False, True, False, False), retained=(False,) * 4),
            model.TERMINAL_TOKENS[4],
        )
        self.assertEqual(
            self.classify(entry=(False,) * 4, retained=(False,) * 4),
            model.TERMINAL_TOKENS[5],
        )
        self.assertEqual(
            self.classify(entry=(True, False, False, False), retained=(False,) * 4),
            model.TERMINAL_TOKENS[6],
        )
        patterns = (
            (True, False, False, False),
            (True, True, False, False),
            (True, True, True, False),
            (True, True, True, True),
        )
        for offset, pattern in enumerate(patterns, start=7):
            self.assertEqual(self.classify(entry=pattern, retained=pattern), model.TERMINAL_TOKENS[offset])
        with self.assertRaises(model.AssociationError):
            self.classify(entry=(False,) * 4, retained=(True, False, False, False))


class CueAssociationSyntheticCorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        prereg = json.loads((runner.ROOT / runner.PREREG_RELATIVE).read_text(encoding="utf-8"))
        cls.result = runner.build_result(
            (model.SYNTHETIC_SEED,),
            governed=False,
            pulse_duration=0.02,
            release_duration=0.02,
            direct_duration=0.02,
            direct_replicates=2,
            deadline=time.monotonic() + 120.0,
            activity=None,
            prereg=prereg,
        )

    def test_synthetic_result_and_four_file_corpus_validate(self) -> None:
        validate_results.validate_result(copy.deepcopy(self.result), governed=False)
        with tempfile.TemporaryDirectory(prefix="cue-association-frontier-test-") as temporary:
            out = Path(temporary) / "corpus"
            runner.write_corpus(out, self.result, elapsed=0.0)
            validated = validate_results.validate_corpus(out, governed=False)
            self.assertEqual(validated["summary"], self.result["summary"])
            self.assertEqual(sorted(path.name for path in out.iterdir()), sorted(runner.OUTPUT_FILES))

    def test_hostile_endpoint_arithmetic_mutation_is_rejected(self) -> None:
        hostile = copy.deepcopy(self.result)
        endpoint = hostile["units"][0]["prefixes"]["2"]["targets"]["1"]["distractors"]["2"]["arms"]["learned_correct"]["cue_end"]
        endpoint["output_requested_error"] += 0.125
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile, governed=False)

    def test_hostile_cross_prefix_pairing_mutation_is_rejected(self) -> None:
        hostile = copy.deepcopy(self.result)
        pair = hostile["units"][0]["prefixes"]["3"]["targets"]["1"]["distractors"]["2"]
        pair["perturbation_sha256"] = "0" * 64
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile, governed=False)

    def test_hostile_training_rule_and_terminal_mutations_are_rejected(self) -> None:
        hostile_rule = copy.deepcopy(self.result)
        hostile_rule["training"]["2"]["learning_rule"] = "searched"
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile_rule, governed=False)
        hostile_terminal = copy.deepcopy(self.result)
        hostile_terminal["summary"]["terminal_token"] = model.TERMINAL_TOKENS[-1]
        if hostile_terminal["summary"]["terminal_token"] == self.result["summary"]["terminal_token"]:
            hostile_terminal["summary"]["terminal_token"] = model.TERMINAL_TOKENS[0]
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile_terminal, governed=False)


if __name__ == "__main__":
    unittest.main()
