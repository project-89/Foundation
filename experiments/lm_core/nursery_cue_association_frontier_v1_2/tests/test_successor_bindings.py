"""Hostiles for the V1.2 decaying-trace production repair and custody shell."""

from __future__ import annotations

import inspect
import json
import math
from pathlib import Path
from statistics import median
import tempfile
import time
import unittest
from unittest import mock

import numpy as np

from experiments.lm_core.command_center import research_registration
from experiments.lm_core.command_center import scientific_result_publisher as publisher
from experiments.lm_core.nursery_cue_association_frontier_v1 import (
    model as runtime_model,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import (
    model as v1_model,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import (
    runner as v1_runner,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import (
    validate_results as v1_validator,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import model, runner
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import validate_results


class SuccessorBindingTests(unittest.TestCase):
    def test_identity_and_text_commitments_are_exact(self) -> None:
        self.assertEqual(model.EXPERIMENT_ID, "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2")
        self.assertEqual(
            model.PROTOCOL_ID,
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED",
        )
        self.assertEqual(
            model.COMMAND_ID,
            "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_SCIENTIFIC",
        )
        self.assertEqual(
            tuple(model.seed_commitment(value) for value in model.SCIENTIFIC_SEED_TEXT),
            (
                "3a7440738ea25ffe21061e0e689979c330c8886fa8a736ec8f5e3b2b321f865b",
                "6efcd08bc5737a9e7b11394d587b16d09d4ff89842256429e07f83b76c01f290",
                "afffbae255cb1cc48f5125cb872dfd6070b67a86f1bdb1dbf824e1c6d16ae133",
                "8d204daa2c6a67bda559f8bb6fe1b2f52db11edad937a03dfb5081624483adbf",
            ),
        )
    def test_production_trainer_is_local_and_inference_remains_delegated(self) -> None:
        self.assertIsNot(model.train_association, v1_model.train_association)
        self.assertIs(
            model.completion_gated_observation,
            v1_model.completion_gated_observation,
        )
        self.assertIs(model.Carrier, v1_model.Carrier)
        self.assertIs(model.association_drift_batched, v1_model.association_drift_batched)
        self.assertIs(model.endpoint_receipt, v1_model.endpoint_receipt)
        self.assertEqual(model.TRAIN_COMPLETION_DURATION, 20.0)
        self.assertEqual(model.OUTPUT_TEACHER_TRACE_HALF_LIFE, 20.0)
        self.assertEqual(model.OUTPUT_TEACHER_TRACE_STRENGTH, 8.0)
        self.assertEqual(
            model.OUTPUT_TEACHER_TRACE_TAU,
            20.0 / math.log(2.0),
        )
        self.assertEqual(
            model.OUTPUT_TEACHER_TRACE_RHO,
            2.0 ** (-model.DT / 20.0),
        )

    def test_trace_amplitude_and_phase_are_exact_at_all_four_audit_times(self) -> None:
        teacher = np.linspace(-1.1, 2.3, model.N, dtype=np.float64)
        captured = model.capture_output_teacher_trace(teacher)
        for seconds in (0.0, 5.0, 10.0, 20.0):
            steps = int(round(seconds / model.DT))
            trace = captured * model.OUTPUT_TEACHER_TRACE_RHO**steps
            amplitude = 2.0 ** (-seconds / model.OUTPUT_TEACHER_TRACE_HALF_LIFE)
            np.testing.assert_allclose(
                np.abs(trace),
                np.full(model.N_OUTPUT, amplitude),
                atol=model.ALGEBRA_TOLERANCE,
                rtol=0.0,
            )
            np.testing.assert_allclose(
                trace,
                amplitude * captured,
                atol=model.ALGEBRA_TOLERANCE,
                rtol=0.0,
            )

    def test_trace_helpers_have_no_phase_recovery_or_modulus_normalization(self) -> None:
        helpers = (
            model.capture_output_teacher_trace,
            model._decay_output_teacher_trace,
            model._output_teacher_drive,
            model._rk4_decaying_trace_step,
        )
        source = "\n".join(inspect.getsource(function) for function in helpers)
        for forbidden in (
            "np.abs",
            "np.angle",
            "harmonic_state",
            "MemoryBank",
            "pinv",
            "lstsq",
            "solve",
        ):
            self.assertNotIn(forbidden, source)
        for function in helpers:
            self.assertNotIn("target", inspect.signature(function).parameters)

    def test_rk4_trace_substages_use_exact_analytic_half_steps(self) -> None:
        state = np.zeros((1, model.N), dtype=np.float64)
        trace = np.exp(1j * np.linspace(-0.7, 0.9, model.N_OUTPUT))
        observed: list[np.ndarray] = []

        def zero_drift(value: np.ndarray, local_trace: np.ndarray) -> np.ndarray:
            observed.append(local_trace.copy())
            return np.zeros_like(value)

        terminal, end_trace = model._rk4_decaying_trace_step(
            state, trace, zero_drift
        )
        np.testing.assert_array_equal(terminal, state)
        self.assertEqual(len(observed), 4)
        np.testing.assert_allclose(observed[0], trace, atol=0.0, rtol=0.0)
        np.testing.assert_allclose(
            observed[1],
            model.OUTPUT_TEACHER_TRACE_RHO_HALF * trace,
            atol=0.0,
            rtol=0.0,
        )
        np.testing.assert_allclose(observed[2], observed[1], atol=0.0, rtol=0.0)
        np.testing.assert_allclose(
            observed[3],
            model.OUTPUT_TEACHER_TRACE_RHO * trace,
            atol=0.0,
            rtol=0.0,
        )
        np.testing.assert_allclose(end_trace, observed[3], atol=0.0, rtol=0.0)

    def test_output_teacher_drive_has_the_exact_phase_detector_sign(self) -> None:
        state = np.zeros((1, model.N), dtype=np.float64)
        state[0, model.N_SOURCE :] = np.linspace(-0.4, 0.8, model.N_OUTPUT)
        trace = np.exp(1j * np.linspace(0.2, 1.4, model.N_OUTPUT))
        expected = model.OUTPUT_TEACHER_TRACE_STRENGTH * np.imag(
            trace * np.exp(-1j * state[0, model.N_SOURCE :])
        )
        actual = model._output_teacher_drive(state, trace)
        np.testing.assert_allclose(actual[0], expected, atol=0.0, rtol=0.0)
        positive = model._output_teacher_drive(state * 0.0, np.full(model.N_OUTPUT, 1j))
        negative = model._output_teacher_drive(state * 0.0, np.full(model.N_OUTPUT, -1j))
        np.testing.assert_array_equal(
            positive, np.full((1, model.N_OUTPUT), model.OUTPUT_TEACHER_TRACE_STRENGTH)
        )
        np.testing.assert_array_equal(
            negative, np.full((1, model.N_OUTPUT), -model.OUTPUT_TEACHER_TRACE_STRENGTH)
        )

    def test_completion_holds_source_and_disables_association_drive(self) -> None:
        calls: list[tuple[tuple[object, ...], dict[str, object]]] = []
        drift_outputs: list[np.ndarray] = []

        def base_drift(*args: object, **kwargs: object) -> np.ndarray:
            calls.append((args, kwargs))
            return np.zeros((1, model.N), dtype=np.float64)

        def one_step(
            state: np.ndarray, trace: np.ndarray, drift: object
        ) -> tuple[np.ndarray, np.ndarray]:
            drift_outputs.append(drift(state, trace))
            return state, model.OUTPUT_TEACHER_TRACE_RHO * trace

        row = np.zeros((1, model.N), dtype=np.float64)
        mask = np.ones(1, dtype=bool)
        source = np.linspace(-0.6, 0.8, model.N_SOURCE)
        trace = np.full(model.N_OUTPUT, 1j, dtype=np.complex128)
        with (
            mock.patch.object(
                model, "TRAIN_COMPLETION_DURATION", v1_model.DT
            ),
            mock.patch.object(
                v1_model, "padded_carrier", return_value=(row, mask, False)
            ),
            mock.patch.object(
                v1_model, "association_drift_batched", side_effect=base_drift
            ),
            mock.patch.object(
                model, "_rk4_decaying_trace_step", side_effect=one_step
            ),
        ):
            terminal = model._source_held_trace_completion(
                np.zeros(model.N), object(), source, trace
            )

        np.testing.assert_array_equal(terminal, np.zeros(model.N))
        self.assertEqual(len(calls), 1)
        args, kwargs = calls[0]
        np.testing.assert_array_equal(args[4], np.zeros((1, model.N_OUTPUT, model.N_SOURCE)))
        np.testing.assert_array_equal(
            kwargs["cue_targets"][0, : model.N_SOURCE], source
        )
        np.testing.assert_array_equal(
            kwargs["cue_strengths"], np.asarray([model.CUE_STRENGTH])
        )
        np.testing.assert_array_equal(
            kwargs["source_masks"], np.ones((1, model.N_SOURCE))
        )
        np.testing.assert_array_equal(
            kwargs["association_strengths"], np.asarray([0.0])
        )
        self.assertNotIn("output_targets", kwargs)
        np.testing.assert_array_equal(
            drift_outputs[0][0, model.N_SOURCE :],
            np.full(model.N_OUTPUT, model.OUTPUT_TEACHER_TRACE_STRENGTH),
        )

    def test_literal_cnlms_is_complex_nonsymmetric_and_interpolates(self) -> None:
        grid = np.arange(model.N_OUTPUT * model.N_SOURCE, dtype=np.float64).reshape(
            model.N_OUTPUT, model.N_SOURCE
        )
        association = 0.003 * grid + 0.002j * np.flip(grid, axis=1)
        self.assertFalse(np.allclose(association, association.T))
        state = np.linspace(-1.7, 2.1, model.N, dtype=np.float64)
        source = np.exp(1j * state[: model.N_SOURCE])
        output = np.exp(1j * state[model.N_SOURCE :])
        prediction = association @ source / model.N_SOURCE
        denominator = float(np.vdot(source, source).real)
        expected = association + (
            model.N_SOURCE
            * np.outer(output - prediction, np.conj(source))
            / denominator
        )
        actual = model._literal_cnlms_update(association, state)
        np.testing.assert_allclose(actual, expected, atol=0.0, rtol=0.0)
        residual = np.linalg.norm(actual @ source / model.N_SOURCE - output) / math.sqrt(
            model.N_OUTPUT
        )
        self.assertLessEqual(float(residual), model.ALGEBRA_TOLERANCE)

    def test_training_event_order_feedback_and_receipt_surface_are_exact(self) -> None:
        events: list[tuple[str, float]] = []
        associations_seen: list[np.ndarray] = []

        class Bank:
            @staticmethod
            def digest() -> str:
                return "carrier-preserved"

        class InertCarrier:
            bank = Bank()

        def transient(*args: object, **kwargs: object) -> np.ndarray:
            association = np.asarray(args[4])[0].copy()
            associations_seen.append(association)
            strength = float(np.asarray(kwargs["output_clamp_strengths"])[0])
            events.append(("transient", strength))
            return np.full((1, model.N), float(len(associations_seen)))

        def capture(teacher: np.ndarray) -> np.ndarray:
            events.append(("capture", float(teacher[0])))
            return np.ones(model.N_OUTPUT, dtype=np.complex128)

        def complete(
            transient_endpoint: np.ndarray,
            carrier: object,
            source_cue: np.ndarray,
            captured_trace: np.ndarray,
            *,
            deadline: float | None,
        ) -> np.ndarray:
            del carrier, source_cue, captured_trace, deadline
            events.append(("complete", float(transient_endpoint[0])))
            return transient_endpoint.copy()

        def update(association: np.ndarray, state: np.ndarray) -> np.ndarray:
            events.append(("update", float(state[0])))
            return association + 1.0

        row = np.zeros((1, model.N), dtype=np.float64)
        mask = np.ones(1, dtype=bool)
        with (
            mock.patch.object(v1_model, "TRAIN_TARGET_CLAMP_SCHEDULE", (8.0, 4.0)),
            mock.patch.object(v1_model, "prefix_addresses", return_value=(1, 2)),
            mock.patch.object(v1_model, "shared_carrier", return_value=InertCarrier()),
            mock.patch.object(v1_model, "padded_carrier", return_value=(row, mask, False)),
            mock.patch.object(v1_model, "evolve_association_rk4_batched", side_effect=transient),
            mock.patch.object(model, "capture_output_teacher_trace", side_effect=capture),
            mock.patch.object(model, "_source_held_trace_completion", side_effect=complete),
            mock.patch.object(model, "_literal_cnlms_update", side_effect=update),
        ):
            association, receipt = model.train_association(2)

        self.assertEqual(
            [name for name, _value in events],
            ["transient", "capture", "complete", "update"] * 4,
        )
        for index, seen in enumerate(associations_seen):
            np.testing.assert_array_equal(seen, np.full_like(seen, float(index)))
        np.testing.assert_array_equal(association, np.full_like(association, 4.0))
        self.assertEqual(
            set(receipt),
            {
                "association_sha256",
                "carrier_bytes_preserved",
                "endpoint_receipts",
                "learning_rule",
                "presentation_count",
                "target_clamp_schedule",
                "target_order",
            },
        )
        self.assertEqual(receipt["presentation_count"], 4)
        self.assertEqual(receipt["target_clamp_schedule"], [8.0, 4.0])
        self.assertEqual(receipt["target_order"], [1, 2])
        self.assertEqual(
            [
                (row["clamp_strength"], row["target"], row["presentation"])
                for row in receipt["endpoint_receipts"]
            ],
            [(8.0, 1, 1), (8.0, 2, 2), (4.0, 1, 3), (4.0, 2, 4)],
        )
        self.assertTrue(
            all(
                set(row) == {"clamp_strength", "endpoint_sha256", "presentation", "target"}
                for row in receipt["endpoint_receipts"]
            )
        )

    def test_runner_binding_is_exact_and_restores_v1(self) -> None:
        observed: dict[str, object] = {}
        runtime_runner = v1_runner.v1

        def inert(seed_values: object, **kwargs: object) -> dict[str, object]:
            observed.update(
                model=runtime_runner.model,
                output=runtime_runner.GOVERNED_OUTPUT,
                result_schema=runtime_runner.RESULT_SCHEMA,
                seeds=seed_values,
                kwargs=kwargs,
            )
            return {"inert": True}

        with mock.patch.object(runtime_runner, "build_result", side_effect=inert):
            self.assertEqual(
                runner.build_result((), governed=False),
                {"inert": True},
            )
        self.assertIs(observed["model"], model)
        self.assertEqual(observed["output"], runner.GOVERNED_OUTPUT)
        self.assertEqual(observed["result_schema"], runner.RESULT_SCHEMA)
        self.assertIs(runner.v1, v1_runner)
        self.assertIs(runtime_runner.model, runtime_model)
        self.assertEqual(
            runtime_runner.RESULT_SCHEMA,
            runtime_runner.V1_RUNTIME_BINDING.result_schema,
        )

    def test_validator_binding_is_exact_and_restores_v1(self) -> None:
        observed: dict[str, object] = {}
        runtime_validator = v1_validator.v1

        def inert(value: object, *, governed: bool) -> dict[str, object]:
            observed.update(
                model=runtime_validator.model,
                runner=runtime_validator.runner,
                governed=governed,
                value=value,
            )
            return {"inert": True}

        with mock.patch.object(runtime_validator, "validate_result", side_effect=inert):
            self.assertEqual(
                validate_results.validate_result({"old": "rejected"}, governed=True),
                {"inert": True},
            )
        self.assertIs(observed["model"], model)
        self.assertIs(observed["runner"], runner)
        self.assertIs(validate_results.v1, v1_validator)
        self.assertIs(runtime_validator.model, runtime_model)
        self.assertIs(runtime_validator.runner, v1_runner.v1)

    def test_execution_claim_versions_every_identity(self) -> None:
        activity = {
            "spec": {
                "object_sha256": "b" * 64,
                "work_id": "lmw2-" + "a" * 32,
            }
        }
        with tempfile.TemporaryDirectory(prefix="cue-v1-2-claim-") as temporary:
            path = Path(temporary) / "claim.json"
            claim = runner.write_governed_claim(
                path,
                activity,
                preregistration_sha256="c" * 64,
            )
            self.assertEqual(claim["experiment_id"], model.EXPERIMENT_ID)
            self.assertEqual(claim["protocol_evidence_id"], model.PROTOCOL_ID)
            self.assertEqual(claim["schema"], runner.CLAIM_SCHEMA)
            self.assertEqual(
                claim["output_directory"],
                runner.GOVERNED_OUTPUT.as_posix(),
            )
            self.assertEqual(json.loads(path.read_bytes()), claim)
            self.assertEqual(path.stat().st_mode & 0o222, 0)

    def test_publisher_binding_requires_all_seven_decisions_and_restores(self) -> None:
        original = publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
        binding = publisher.NURSERY_CUE_ASSOCIATION_V1_2_BINDING
        with publisher._use_nursery_cue_association_binding(binding):
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
                model.PROTOCOL_ID,
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES,
                publisher.NURSERY_CUE_ASSOCIATION_V1_2_REQUIRED_DEPENDENCIES,
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS,
                publisher.NURSERY_CUE_ASSOCIATION_V1_2_EXECUTABLE_PYTHON_PATHS,
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_E20_ACTIVATION_DEPENDENCY,
                binding.required_dependencies[-1],
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_CRM_ACTIVATION_DEPENDENCY,
                binding.required_dependencies[-2],
            )
        self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID, original)

    def test_registration_and_adapter_are_direct_not_successor_aliases(self) -> None:
        self.assertIn(model.PROTOCOL_ID, research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS)
        self.assertIs(
            publisher._protocol_adapter(model.PROTOCOL_ID),
            publisher._validate_nursery_cue_association_frontier_v1_2,
        )
        with self.assertRaisesRegex(
            publisher.PublicationError,
            "no reviewed result-publisher adapter",
        ):
            publisher._protocol_adapter(model.PROTOCOL_ID + "_SUCCESSOR")

    def test_preregistration_versions_schema_question_and_label_timing(self) -> None:
        prereg = json.loads((runner.ROOT / runner.PREREG_RELATIVE).read_text())
        self.assertEqual(prereg["experiment_id"], model.EXPERIMENT_ID)
        self.assertEqual(prereg["protocol_evidence_id"], model.PROTOCOL_ID)
        self.assertEqual(prereg["execution"]["command_id"], model.COMMAND_ID)
        self.assertEqual(
            prereg["execution"]["master_seed_text"],
            list(model.SCIENTIFIC_SEED_TEXT),
        )
        self.assertEqual(
            prereg["question_key"],
            "SCIENTIFIC:NURSERY:CUE_ASSOCIATION_FRONTIER:FINITE_FOUR_SEED:V1_2",
        )
        self.assertFalse(prereg["training"]["plasticity_at_transient_endpoint"])
        self.assertEqual(
            prereg["training"]["completion_duration"],
            model.TRAIN_COMPLETION_DURATION,
        )
        self.assertTrue(prereg["training"]["next_transient_uses_updated_association"])
        self.assertIn("7*outer", prereg["training"]["learning_rule"])
        trace = prereg["training"]["output_teacher_trace"]
        self.assertEqual(trace["half_life"], model.OUTPUT_TEACHER_TRACE_HALF_LIFE)
        self.assertEqual(trace["rho"], model.OUTPUT_TEACHER_TRACE_RHO)
        self.assertEqual(trace["strength"], model.OUTPUT_TEACHER_TRACE_STRENGTH)
        self.assertTrue(trace["discarded_before_cnlms_and_recall"])
        self.assertEqual(len(prereg["authority_dependencies"]), 7)
        self.assertEqual(
            prereg["authority_dependencies"][-1],
            {
                **publisher.NURSERY_CUE_ASSOCIATION_E20_ACTIVATION_DEPENDENCY,
                "role": "e20_trace_mechanism_activation",
            },
        )

    def test_seedless_closed_loop_p2_p4_qualification_passes_exact_e20_gates(
        self,
    ) -> None:
        deadline = time.monotonic() + 120.0
        with (
            mock.patch.object(
                model,
                "scientific_seed_values",
                side_effect=AssertionError("qualification converted scientific seeds"),
            ),
            mock.patch.object(
                model,
                "rng_for",
                side_effect=AssertionError("qualification invoked V1.2 RNG"),
            ),
            mock.patch.object(
                v1_model,
                "rng_for",
                side_effect=AssertionError("qualification invoked V1 RNG"),
            ),
        ):
            associations = {
                prefix: model.train_association(prefix, deadline=deadline)[0]
                for prefix in (2, 4)
            }

            initial: list[np.ndarray] = []
            carriers: list[model.Carrier] = []
            matrices: list[np.ndarray] = []
            cue_targets: list[np.ndarray] = []
            cue_strengths: list[float] = []
            metadata: list[tuple[int, int, int, str]] = []
            for prefix in (2, 4):
                for target in range(1, prefix + 1):
                    for distractor in range(1, prefix + 1):
                        if target == distractor:
                            continue
                        state = model.harmonic_state(distractor).copy()
                        self.assertLessEqual(
                            float(
                                model.relational_error(
                                    state, model.harmonic_state(distractor)
                                )
                            ),
                            model.ALGEBRA_TOLERANCE,
                        )
                        initial.append(state)
                        carriers.append(model.shared_carrier(prefix))
                        matrices.append(associations[prefix])
                        cue_targets.append(model.harmonic_state(target))
                        cue_strengths.append(model.CUE_STRENGTH)
                        metadata.append((prefix, target, distractor, "correct"))
                for distractor in range(1, prefix + 1):
                    state = model.harmonic_state(distractor).copy()
                    initial.append(state)
                    carriers.append(model.shared_carrier(prefix))
                    matrices.append(associations[prefix])
                    cue_targets.append(np.zeros(model.N, dtype=np.float64))
                    cue_strengths.append(0.0)
                    metadata.append((prefix, distractor, distractor, "no_cue"))

            self.assertEqual(len(metadata), 20)
            self.assertEqual(
                sum(condition == "correct" for *_rest, condition in metadata),
                14,
            )
            self.assertEqual(
                sum(condition == "no_cue" for *_rest, condition in metadata),
                6,
            )
            carrier_rows: list[np.ndarray] = []
            carrier_active: list[np.ndarray] = []
            carrier_additive: list[bool] = []
            for carrier in carriers:
                row, active, additive = model.padded_carrier(carrier)
                carrier_rows.append(row)
                carrier_active.append(active)
                carrier_additive.append(bool(additive))
            pulse = model.evolve_association_rk4_batched(
                np.stack(initial),
                np.stack(carrier_rows),
                np.stack(carrier_active),
                np.asarray(carrier_additive, dtype=bool),
                np.stack(matrices),
                duration=20.0,
                cue_targets=np.stack(cue_targets),
                cue_strengths=np.asarray(cue_strengths, dtype=np.float64),
                source_masks=np.ones((len(metadata), model.N_SOURCE), dtype=np.float64),
                association_strengths=np.full(
                    len(metadata),
                    model.ASSOCIATION_DRIVE_STRENGTH,
                    dtype=np.float64,
                ),
                deadline=deadline,
            )
            release = model.v2.evolve_rk4_batched_carriers(
                pulse,
                np.stack(carrier_rows),
                np.stack(carrier_active),
                np.asarray(carrier_additive, dtype=bool),
                duration=20.0,
                dt=model.DT,
                deadline=deadline,
            )

        cells: list[dict[str, object]] = []
        for (prefix, requested, distractor, condition), pulse_state, release_state in zip(
            metadata, pulse, release, strict=True
        ):
            cells.append(
                {
                    "prefix": prefix,
                    "requested": requested,
                    "distractor": distractor,
                    "condition": condition,
                    "pulse": model.endpoint_receipt(pulse_state, prefix, requested),
                    "release": model.endpoint_receipt(
                        release_state, prefix, requested
                    ),
                }
            )

        def selected_error(receipt: dict[str, object], selected: int) -> float:
            addresses = [int(value) for value in receipt["addresses"]]
            distances = [float(value) for value in receipt["output_distance_by_address"]]
            return distances[addresses.index(selected)]

        def selected_pass(receipt: dict[str, object], selected: int) -> bool:
            return bool(
                receipt["output_unique"]
                and int(receipt["output_closest_address"]) == selected
                and selected_error(receipt, selected) <= model.CUE_OUTPUT_ERROR_MAX
            )

        for prefix in (2, 4):
            correct = [
                row
                for row in cells
                if row["prefix"] == prefix and row["condition"] == "correct"
            ]
            no_cue = [
                row
                for row in cells
                if row["prefix"] == prefix and row["condition"] == "no_cue"
            ]
            no_cue_by_distractor = {
                int(row["distractor"]): row for row in no_cue
            }
            pulse_pass = [
                selected_pass(row["pulse"], int(row["requested"])) for row in correct
            ]
            release_pass = [
                selected_pass(row["release"], int(row["requested"]))
                for row in correct
            ]
            pulse_errors = [
                selected_error(row["pulse"], int(row["requested"]))
                for row in correct
            ]
            release_errors = [
                selected_error(row["release"], int(row["requested"]))
                for row in correct
            ]
            advantages = [
                1.0
                - selected_error(row["pulse"], int(row["requested"]))
                / max(
                    selected_error(
                        no_cue_by_distractor[int(row["distractor"])]["pulse"],
                        int(row["requested"]),
                    ),
                    1e-15,
                )
                for row in correct
            ]
            pulse_fidelity = sum(pulse_pass) / len(pulse_pass)
            release_fidelity = sum(release_pass) / len(release_pass)
            self.assertGreaterEqual(pulse_fidelity, model.CUE_FIDELITY_MIN)
            self.assertLessEqual(median(pulse_errors), model.CUE_OUTPUT_ERROR_MAX)
            self.assertGreaterEqual(release_fidelity, model.RELEASE_FIDELITY_MIN)
            self.assertLessEqual(median(release_errors), model.RELEASE_OUTPUT_ERROR_MAX)
            self.assertLessEqual(
                pulse_fidelity - release_fidelity,
                model.RELEASE_FIDELITY_DROP_MAX,
            )
            self.assertGreaterEqual(
                median(advantages), model.CUE_COMPARATOR_ADVANTAGE_MIN
            )

            no_cue_pulse = [
                selected_pass(row["pulse"], int(row["distractor"]))
                for row in no_cue
            ]
            no_cue_release = [
                selected_pass(row["release"], int(row["distractor"]))
                for row in no_cue
            ]
            no_cue_pulse_errors = [
                selected_error(row["pulse"], int(row["distractor"]))
                for row in no_cue
            ]
            no_cue_release_errors = [
                selected_error(row["release"], int(row["distractor"]))
                for row in no_cue
            ]
            false_targets = [
                selected_pass(row["release"], target)
                for row in no_cue
                for target in range(1, prefix + 1)
                if target != int(row["distractor"])
            ]
            self.assertGreaterEqual(
                sum(no_cue_pulse) / len(no_cue_pulse), model.CUE_FIDELITY_MIN
            )
            self.assertLessEqual(
                median(no_cue_pulse_errors), model.CUE_OUTPUT_ERROR_MAX
            )
            self.assertGreaterEqual(
                sum(no_cue_release) / len(no_cue_release),
                model.RELEASE_FIDELITY_MIN,
            )
            self.assertLessEqual(
                median(no_cue_release_errors), model.RELEASE_OUTPUT_ERROR_MAX
            )
            self.assertLessEqual(
                sum(false_targets) / len(false_targets),
                model.WRONG_CUE_TARGET_FIDELITY_MAX,
            )


if __name__ == "__main__":
    unittest.main()
