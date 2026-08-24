#!/usr/bin/env python3
"""Synthetic-only hostile tests for the joint BKT runner and result custody.

Preregistered unit, trajectory, calibration, and analysis seeds are inspected as
frozen data only.  No test initializes an RNG with them, derives an official
science plan, spends a lease, or invokes the 360-trajectory experiment.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from experiments.lm_core.critical_memory_bkt import joint_analysis as analysis
from experiments.lm_core.critical_memory_bkt import joint_runner as runner
from experiments.lm_core.critical_memory_bkt import validate_result as validator


DEV_SEED_A = 424242
DEV_SEED_B = 515151


def calibration_authorization() -> dict[str, dict[str, object]]:
    names = (
        "preregistration", "preregistration_schema", "preregistration_checker",
        "implementation_contract", "authorization_schema", "runner", "analysis",
        "result_validator", "environment",
    )
    return {
        name: {"path": f"fixture/{name}", "bytes": 1, "sha256": f"{index:064x}"}
        for index, name in enumerate(names, start=1)
    }


def passing_calibration_receipt(authorization: dict[str, dict[str, object]]) -> dict[str, object]:
    seeds = list(runner.SCIENCE_CALIBRATION_SEEDS)
    return {
        "schema_version": runner.CALIBRATION_RECEIPT_VERSION,
        "authority": "governed-synthetic-calibration-only-no-scientific-claim-credit",
        "status": "PASS",
        "preregistration_sha256": authorization["preregistration"]["sha256"],
        "preregistration_schema_sha256": authorization["preregistration_schema"]["sha256"],
        "preregistration_checker_sha256": authorization["preregistration_checker"]["sha256"],
        "implementation_contract_sha256": authorization["implementation_contract"]["sha256"],
        "authorization_schema_sha256": authorization["authorization_schema"]["sha256"],
        "runner_sha256": authorization["runner"]["sha256"],
        "analysis_sha256": authorization["analysis"]["sha256"],
        "result_validator_sha256": authorization["result_validator"]["sha256"],
        "environment_sha256": authorization["environment"]["sha256"],
        "synthetic_calibration_seeds": seeds,
        "synthetic_calibration_seed_census_sha256": runner.sha256_bytes(runner.canonical_bytes(seeds)),
        "unregistered_rng_seeds": [],
        "scientific_unit_or_trajectory_rng_initializations": 0,
        "scientific_outputs_examined": False,
        "completed_before_execution_decision": True,
        "checks": {
            "all_passed": True,
            "exact_registered_seed_set": True,
            "spatial_nested_offset_bidirectional": True,
            "spatial_nested_cutoff_bidirectional": True,
            "spatial_site_permutation_rejects_power": True,
            "temporal_nested_cutoff_bidirectional": True,
            "signed_negative_values_preserved": True,
            "low_magnetization_gauge_failures_recovered": True,
            "helicity_anti_smuggling_amplitudes_recovered": True,
            "temporal_correct_family_rate": {"value": 0.95, "minimum": 0.90, "passed": True},
            "temporal_power_exponent_max_absolute_error": {"value": 0.04, "maximum": 0.05, "passed": True},
            "temporal_time_shuffle_false_power_rate": {"value": 0.05, "maximum": 0.10, "passed": True},
        },
    }


def observation(value: float = 0.0) -> dict[str, float]:
    return {
        "energy": value,
        "vortex_density": 0.0,
        "helicity_cos_x": 1.0,
        "helicity_sin_x": 0.0,
        "helicity_cos_y": 1.0,
        "helicity_sin_y": 0.0,
        "global_order_real": 1.0,
        "global_order_imag": 0.0,
        "magnetization_magnitude": 1.0,
    }


def build_small_complete_chain(root: Path, key: str = "a" * 64) -> Path:
    trajectory = root / key
    chain = runner.ChunkChain(trajectory, key)
    frame = [0.0, 0.1, 0.2, 0.3]
    frames = [frame] * 250
    observations = [observation()] * 250
    for index in range(48):
        start = index * 250
        raw = runner.encode_chunk(
            trajectory_key_sha256=key,
            chunk_index=index,
            sample_start=start,
            frames=frames,
            observables=observations,
            L=2,
        )
        chain.append(raw, sample_start=start, sample_stop=start + 250)
    chain.seal()
    return trajectory


class StaticContractTests(unittest.TestCase):
    def test_static_successor_contract_and_preregistration_validate(self) -> None:
        contract, prereg = runner.load_and_validate_static_contract()
        self.assertEqual(contract["rng"]["engine"], "SHA256-CTR-U64-BOX-MULLER-v1")
        self.assertEqual(contract["anneal"]["beta_at_step_j"], "0.5 + (beta_target-0.5)*j/30000")
        self.assertFalse(prereg["execution_authorized"])
        self.assertEqual(prereg["prereg_id"], "LM-BKT-ST-JOINT-2026-08-20-V3")
        self.assertEqual(
            prereg["pre_execution_design_correction"]["science_seed_rng_initializations_before_correction"],
            0,
        )

    def test_projection_is_exact_and_constructs_no_rng(self) -> None:
        _, prereg = runner.load_and_validate_static_contract()
        with mock.patch.object(runner.CounterRNG, "__init__", side_effect=AssertionError("RNG touched")):
            projected = runner.runtime_projection(prereg)
        self.assertEqual(projected["science_trajectories"], 360)
        self.assertEqual(projected["science_euler_maruyama_steps"], 137_520_000)
        self.assertEqual(projected["science_site_updates"], 1_200_844_800_000)
        self.assertEqual(
            projected["execution_plus_validator_dynamics_site_updates"],
            2_401_689_600_000,
        )
        self.assertEqual(projected["science_raw_chunks"], 17_280)
        self.assertEqual(projected["minimum_phase_payload_bytes"], 228_261_888_000)
        self.assertEqual(
            projected[
                "execution_plus_validator_estimator_site_pair_terms_max_if_all_cells_admitted"
            ],
            13_468_583_682_048,
        )
        self.assertTrue(projected["validator_replays_complete_analysis"])
        self.assertTrue(
            projected["official_wall_clock_requires_separate_measured_analysis_benchmark"]
        )
        self.assertIsNone(projected["wall_clock_seconds"])

    def test_seed_receipt_separates_new_list_from_full_census_digest(self) -> None:
        _, prereg = runner.load_and_validate_static_contract()
        provenance = prereg["provenance_and_freshness"]
        digests = runner.seed_census_digests(
            provenance, provenance["all_new_seed_values"]
        )
        self.assertEqual(
            digests["prior_seed_universe_sha256"],
            provenance["prior_seed_universe"]["expanded_sha256"],
        )
        self.assertEqual(
            digests["full_seed_census_sha256"], provenance["seed_census_sha256"]
        )
        self.assertNotEqual(
            digests["all_new_seed_values_sha256"],
            digests["full_seed_census_sha256"],
        )

    def test_projection_wall_clock_requires_explicit_positive_rate(self) -> None:
        _, prereg = runner.load_and_validate_static_contract()
        projected = runner.runtime_projection(prereg, 2_000_000.0)
        self.assertAlmostEqual(projected["wall_clock_seconds"], 600422.4)
        self.assertAlmostEqual(
            projected["wall_clock_execution_plus_validator_dynamics_seconds"],
            1200844.8,
        )
        with self.assertRaisesRegex(runner.RunnerError, "positive"):
            runner.runtime_projection(prereg, 0.0)

    def test_cli_has_no_seed_retry_resume_overwrite_or_threshold_surface(self) -> None:
        parser = runner.build_parser()
        for forbidden in ("--seed", "--retry", "--resume", "--overwrite", "--threshold"):
            with self.subTest(forbidden=forbidden), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    parser.parse_args(["execute", "--authorization", "/tmp/a", forbidden, "1"])


class DeterministicNumericsTests(unittest.TestCase):
    def test_counter_rng_is_reproducible_and_domain_separated(self) -> None:
        first = runner.CounterRNG(DEV_SEED_A, "synthetic-a")
        second = runner.CounterRNG(DEV_SEED_A, "synthetic-a")
        third = runner.CounterRNG(DEV_SEED_A, "synthetic-b")
        values = [first.uint64() for _ in range(6)]
        self.assertEqual(values, [second.uint64() for _ in range(6)])
        self.assertNotEqual(values, [third.uint64() for _ in range(6)])

    def test_uniform_midpoint_mapping_never_reaches_zero_or_one(self) -> None:
        rng = runner.CounterRNG(DEV_SEED_A, "uniform-endpoints")
        with mock.patch.object(rng, "uint64", side_effect=[0, 2**64 - 1]):
            low = rng.uniform()
            high = rng.uniform()
        self.assertGreater(low, 0.0)
        self.assertLess(high, 1.0)
        self.assertLess(low, high)

    def test_every_frozen_seed_domain_is_guarded_in_development(self) -> None:
        representatives = (101, 2001, 271, 271001, 880001, 99082001)
        for seed in representatives:
            with self.subTest(seed=seed), self.assertRaisesRegex(runner.RunnerError, "frozen predecessor|science seed"):
                runner.CounterRNG(seed, "synthetic")

    def test_constructed_science_capability_does_not_unlock_a_frozen_seed(self) -> None:
        forged=runner._ScienceCapability("f"*64)
        with self.assertRaisesRegex(runner.RunnerError,"science seed"):
            runner.CounterRNG(271,"synthetic",science_capability=forged)

    def test_even_active_capability_rejects_an_unregistered_seed(self) -> None:
        capability=runner._ScienceCapability("f"*64)
        runner._ACTIVE_SCIENCE_CAPABILITIES.add(capability)
        try:
            with self.assertRaisesRegex(runner.RunnerError,"unregistered RNG seed"):
                runner.CounterRNG(
                    DEV_SEED_A,"synthetic",science_capability=capability
                )
        finally:
            runner._ACTIVE_SCIENCE_CAPABILITIES.discard(capability)

    def test_forged_execution_gate_cannot_issue_science_capability(self) -> None:
        forged_gate = mock.Mock(authorization_sha256="f" * 64)
        with self.assertRaisesRegex(runner.PreflightRefusal, "freshly validated"):
            runner._issue_science_capability(forged_gate)

    def test_mutating_a_validated_gate_revokes_science_capability(self) -> None:
        authorization = {"sealed": True}
        gate = runner.ExecutionGate(
            authorization=authorization,
            authorization_sha256="f" * 64,
            lease={"sealed": True},
            authorization_work_spec={"sealed": True},
            scientific_work_spec={"sealed": True},
            authorization_candidate={"sealed": True},
            scientific_candidate={"sealed": True},
            decision={"sealed": True},
            calibration_receipt={"sealed": True},
            prereg={"sealed": True},
            contract={"sealed": True},
            output=Path("/output/fixture"),
        )
        runner._VALIDATED_EXECUTION_GATES[id(gate)] = (
            gate, runner._gate_snapshot_sha256(gate)
        )
        authorization["sealed"] = False
        with self.assertRaisesRegex(runner.PreflightRefusal, "unchanged"):
            runner._issue_science_capability(gate)

    def test_euler_step_is_deterministic_periodic_and_wrapped(self) -> None:
        state = [-math.pi, -1.0, 0.0, math.pi - 1e-12] * 4
        first = runner.euler_maruyama_step(state, 4, 1.1, 0.02, runner.CounterRNG(DEV_SEED_A, "step"))
        second = runner.euler_maruyama_step(state, 4, 1.1, 0.02, runner.CounterRNG(DEV_SEED_A, "step"))
        self.assertEqual(first, second)
        self.assertTrue(all(-math.pi <= value < math.pi for value in first))

    def test_ordered_and_disordered_initializations_are_exact(self) -> None:
        common = dict(L=3, beta=1.1, unit_seed=17, anneal_seed=DEV_SEED_A, production_seed=DEV_SEED_B, dt=0.02, anneal_steps=2, burn_steps=2, production_samples=8, sample_stride=1, chunk_samples=4)
        ordered = runner.TrajectoryPlan(initialization="ordered", **common)
        disordered = runner.TrajectoryPlan(initialization="disordered", **common)
        self.assertEqual(runner._initial_state(ordered, runner.CounterRNG(DEV_SEED_A, "ordered")), [0.0] * 9)
        values = runner._initial_state(disordered, runner.CounterRNG(DEV_SEED_A, "disordered"))
        self.assertEqual(len(values), 9)
        self.assertTrue(all(-math.pi <= value < math.pi for value in values))

    def test_dynamics_replay_rejects_a_self_consistent_but_unseeded_phase_history(self) -> None:
        plan = runner.TrajectoryPlan(
            L=2, beta=1.1, unit_seed=17, initialization="ordered",
            anneal_seed=DEV_SEED_A, production_seed=DEV_SEED_B,
            dt=0.02, anneal_steps=2, burn_steps=2,
            production_samples=4, sample_stride=1, chunk_samples=2,
        )
        key = runner.sha256_bytes(runner.canonical_bytes(
            plan.primary_key("replay-prereg", "replay-code", "replay-environment")
        ))
        anneal_rng = runner.CounterRNG(
            plan.anneal_seed, f"trajectory:{key}:anneal"
        )
        state = runner._initial_state(plan, anneal_rng)
        for step in range(1, plan.anneal_steps + 1):
            beta_step = 0.5 + (plan.beta - 0.5) * step / plan.anneal_steps
            state = runner.euler_maruyama_step(
                state, plan.L, beta_step, plan.dt, anneal_rng
            )
        for _ in range(plan.burn_steps):
            state = runner.euler_maruyama_step(
                state, plan.L, plan.beta, plan.dt, anneal_rng
            )
        production_rng = runner.CounterRNG(
            plan.production_seed, f"trajectory:{key}:production"
        )
        frames = []
        for _ in range(plan.production_samples):
            state = runner.euler_maruyama_step(
                state, plan.L, plan.beta, plan.dt, production_rng
            )
            frames.append(list(state))
        self.assertTrue(runner.replay_recorded_dynamics(plan, frames)["passed"])
        mutant = [list(frame) for frame in frames]
        mutant[2][1] += 1e-9
        with self.assertRaisesRegex(runner.RunnerError, "deterministic dynamics"):
            runner.replay_recorded_dynamics(plan, mutant)

    def test_synthetic_dev_trajectory_is_byte_deterministic_without_science_seeds(self) -> None:
        plan = runner.TrajectoryPlan(
            L=4,
            beta=1.1,
            unit_seed=17,
            initialization="ordered",
            anneal_seed=DEV_SEED_A,
            production_seed=DEV_SEED_B,
            dt=0.02,
            anneal_steps=2,
            burn_steps=2,
            production_samples=16,
            sample_stride=1,
            chunk_samples=4,
        )
        primary = plan.primary_key("p" * 64, "c" * 64, "e" * 64)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = runner.simulate_trajectory(
                plan,
                trajectory_dir=root / "first",
                primary_key=primary,
                temporal_lags=[0, 1],
                science_capability=None,  # development seeds require no capability
            )
            second = runner.simulate_trajectory(
                plan,
                trajectory_dir=root / "second",
                primary_key=primary,
                temporal_lags=[0, 1],
                science_capability=None,
            )
            self.assertEqual(
                runner.canonical_bytes(first), runner.canonical_bytes(second)
            )
            self.assertEqual(first["chunk_count"], 4)
            for index in range(4):
                self.assertEqual(
                    (root / "first" / f"chunk-{index:04d}.bkt").read_bytes(),
                    (root / "second" / f"chunk-{index:04d}.bkt").read_bytes(),
                )


class ObservableAndAnalysisTests(unittest.TestCase):
    def test_spatial_estimator_is_signed_and_uses_both_axes(self) -> None:
        frame = [
            (math.pi if (x + y) % 2 else 0.0)
            for y in range(4)
            for x in range(4)
        ]
        result = analysis.spatial_correlation([frame], 4, max_r=1)
        self.assertLess(result["signed_G"][0], 0.0)
        self.assertAlmostEqual(result["torus_chord"][0], 4/math.pi*math.sin(math.pi/4))

    def test_temporal_estimator_retains_negative_values_and_exact_origin_counts(self) -> None:
        frames = []
        for index in range(8):
            shift = 0.0 if index % 2 == 0 else math.pi
            # Nonzero global order keeps the gauge defined while the alternating
            # local pattern creates a signed correlation.
            frames.append([shift, shift, shift + 0.1, shift - 0.1])
        result = analysis.temporal_correlation(frames, 2, max_lag=2, r_gauge_min=0.1)
        self.assertEqual(result["gauge_valid_origins"], [8, 7, 6])
        self.assertTrue(all(math.isfinite(value) for value in result["signed_C"]))

    def test_sparse_temporal_grid_and_origin_bootstrap_preserve_true_endpoints(self) -> None:
        frames = [
            [0.03 * index, 0.03 * index + 0.2, 0.03 * index - 0.1, 0.03 * index + 0.4]
            for index in range(12)
        ]
        lags = [0, 2, 5]
        contributions = analysis.temporal_origin_contributions(
            frames, 2, lags=lags, r_gauge_min=0.1
        )
        indices = [7, 8, 9, 0, 1, 2, 10, 11, 3, 4, 5, 6]
        receipt = analysis.temporal_correlation_from_contributions(
            contributions, lags, resample_indices=indices
        )
        self.assertEqual(receipt["lag_samples"], lags)
        for position, lag in enumerate(lags):
            raw = contributions[lag]
            selected = [raw[index % len(raw)] for index in indices[:len(raw)]]
            expected = analysis.mean([float(value) for value in selected if value is not None])
            self.assertAlmostEqual(receipt["signed_C"][position], expected)

    def test_temporal_lags_share_normalized_block_starts_on_true_origin_domains(self) -> None:
        contributions = {
            0: [float(index) for index in range(12)],
            5: [float(index + 100) for index in range(7)],
        }
        starts = [9, 2, 6, 0]
        receipt = analysis.temporal_correlation_from_contributions(
            contributions,
            [0, 5],
            resample_block_starts=starts,
            resample_reference_length=12,
            resample_block_length=3,
        )
        for position, lag in enumerate((0, 5)):
            raw = contributions[lag]
            indices = analysis.moving_block_indices_from_reference_starts(
                len(raw),
                3,
                reference_length=12,
                reference_starts=starts,
            )
            self.assertAlmostEqual(
                receipt["signed_C"][position],
                analysis.mean([raw[index] for index in indices]),
            )
        self.assertEqual(
            analysis.moving_block_indices_from_reference_starts(
                7, 3, reference_length=12, reference_starts=starts
            )[:3],
            [5, 6, 0],
        )

    def test_stationarity_tau_is_receipted_in_integration_step_units(self) -> None:
        series = [math.sin(index / 7.0) for index in range(40)]
        receipt = analysis.trajectory_stationarity(
            {"energy": series}, sample_stride=10
        )["diagnostics"]["energy"]
        self.assertEqual(receipt["tau_int_units"], "Euler-Maruyama integration steps")
        self.assertAlmostEqual(
            receipt["tau_int"], 10 * receipt["tau_int_sample_units"]
        )

    def test_helicity_stationarity_contribution_contains_current_fluctuation(self) -> None:
        record = observation()
        record["helicity_sin_x"] = 4.0
        record["helicity_sin_y"] = 2.0
        observed = analysis.helicity_stationarity_contribution(record, 4, 1.2)
        expected = 1.0 - 1.2 * 0.5 * (16.0 + 4.0) / 16.0
        self.assertAlmostEqual(observed, expected)

    def test_centered_helicity_stationarity_mean_equals_reported_helicity(self) -> None:
        records = []
        for x_current, y_current in ((4.0, 1.0), (2.0, -1.0), (-3.0, 2.0)):
            record = observation()
            record["helicity_sin_x"] = x_current
            record["helicity_sin_y"] = y_current
            records.append(record)
        series = analysis.helicity_stationarity_series(records, 4, 1.2)
        self.assertAlmostEqual(
            analysis.mean(series), analysis.helicity_from_moments(records, 4, 1.2)
        )

    def test_spatial_block_resampling_uses_precomputed_frame_contributions(self) -> None:
        frames = [
            [0.05 * index + 0.2 * (x + y) for y in range(4) for x in range(4)]
            for index in range(6)
        ]
        contributions = [
            analysis.spatial_frame_contribution(frame, 4) for frame in frames
        ]
        indices = [3, 4, 5, 0, 1, 2]
        precomputed = analysis.spatial_correlation_from_contributions(
            contributions, 4, resample_indices=indices
        )
        direct = analysis.spatial_correlation([frames[index] for index in indices], 4)
        self.assertEqual(precomputed, direct)

    def test_gauge_failure_is_not_filled_or_absolutized(self) -> None:
        frame = [0.0, math.pi, 0.5*math.pi, -0.5*math.pi]
        result = analysis.temporal_correlation([frame] * 5, 2, max_lag=1, r_gauge_min=0.1)
        self.assertEqual(result["gauge_valid_origins"], [0, 0])
        self.assertIsNone(result["signed_C"][0])

    def test_original_scale_gls_recovers_a_planted_power_family(self) -> None:
        x = [float(index) for index in range(1, 13)]
        y = [0.8 * value**-0.25 for value in x]
        covariance = [[1e-6 if i == j else 0.0 for j in range(len(x))] for i in range(len(x))]
        receipt = analysis.compare_models(x, y, covariance, channel="spatial")
        self.assertEqual(receipt["winner"], "POWER")
        self.assertGreater(receipt["power_margin_against_best_alternative"], 0.0)
        self.assertGreater(receipt["power_margin_against_best_nonnested_alternative"], 6.0)
        self.assertTrue(receipt["original_scale"])

    def test_low_converged_bootstrap_is_typed_unresolved_not_run_invalid(self) -> None:
        vectors = [[1.0, 0.8, 0.7] for _ in range(2000)]
        comparison = {
            "channel":"spatial", "original_scale":True,
            "shared_covariance":True, "models":[],
            "power_margin_against_best_nonnested_alternative":7.0,
            "nonnested_models_all_converged":True,
        }
        with (
            mock.patch.object(
                analysis, "covariance_matrix",
                return_value=[[1.0,0.0,0.0],[0.0,1.0,0.0],[0.0,0.0,1.0]],
            ),
            mock.patch.object(analysis, "compare_models", return_value=comparison),
            mock.patch.object(
                analysis, "fit_named_model",
                return_value={"model":"POWER", "converged":False},
            ),
        ):
            bootstrap, unresolved_comparison = runner._window_bootstrap_receipt(
                x=[1.0,2.0,3.0], point=[1.0,0.8,0.7],
                bootstrap_vectors=vectors, indices=[0,1,2], channel="spatial",
            )
        self.assertEqual(bootstrap["valid_replicates"],0)
        self.assertEqual(
            bootstrap["unresolved_reason"], "bootstrap-valid-fraction-below-0.9"
        )
        self.assertFalse(unresolved_comparison["nonnested_models_all_converged"])

    def test_v3_nested_offset_calibration_is_bidirectional(self) -> None:
        pure = analysis.nested_offset_equivalence_receipt(
            [-0.005 + 0.0005*index for index in range(21)]
        )
        positive = analysis.nested_offset_equivalence_receipt(
            [0.055 + 0.0005*index for index in range(21)]
        )
        negative = analysis.nested_offset_equivalence_receipt(
            [-0.065 + 0.0005*index for index in range(21)]
        )
        self.assertTrue(pure["passed"])
        self.assertFalse(positive["passed"])
        self.assertFalse(negative["passed"])
        self.assertGreater(positive["offset_ci"][0], 0.0)
        self.assertLess(negative["offset_ci"][1], 0.0)

    def test_planted_offset_selects_the_nested_family_without_weakening_power_control(self) -> None:
        x = [float(index) for index in range(1, 13)]
        covariance = [[1e-6 if i == j else 0.0 for j in range(len(x))] for i in range(len(x))]
        for planted in (-0.06, 0.06):
            with self.subTest(planted=planted):
                y = [0.8*value**-0.25 + planted for value in x]
                receipt = analysis.compare_models(x, y, covariance, channel="spatial")
                self.assertEqual(receipt["winner"], "POWER_WITH_OFFSET")
                fitted = receipt["nested_power_with_offset"]["parameters"]["c"]
                self.assertGreater(fitted*planted, 0.0)
                self.assertGreater(abs(fitted), 0.03)

    def test_equivalent_nested_winner_does_not_reenter_the_nonnested_aicc_gate(self) -> None:
        x = [float(index) for index in range(1, 9)]
        point = [0.8*value**-0.25 for value in x]
        bootstrap = [
            [value + ((replicate % 11)-5)*1e-6 for value in point]
            for replicate in range(2000)
        ]
        comparison = {
            "winner": "POWER_WITH_OFFSET",
            "models": [
                {"model": "POWER", "converged": True, "parameters": {"eta": 0.25}},
            ],
            "nonnested_models_all_converged": True,
            "power_margin_against_best_nonnested_alternative": 8.0,
        }

        def fitted(*args: object, **kwargs: object) -> dict[str, object]:
            name = str(kwargs["model_name"])
            parameters = (
                {"eta": 0.25} if name == "POWER" else
                {"kappa": 0.0} if name == "POWER_WITH_CUTOFF" else
                {"c": 0.01}
            )
            return {"model": name, "converged": True, "parameters": parameters}

        with (
            mock.patch.object(analysis, "compare_models", return_value=comparison),
            mock.patch.object(analysis, "fit_named_model", side_effect=fitted),
        ):
            receipt, observed = runner._window_bootstrap_receipt(
                x=x, point=point, bootstrap_vectors=bootstrap,
                indices=list(range(len(x))), channel="spatial",
            )
        self.assertEqual(observed["winner"], "POWER_WITH_OFFSET")
        self.assertTrue(receipt["nested_offset_equivalence"]["passed"])
        self.assertTrue(receipt["nested_cutoff_equivalence"]["passed"])
        self.assertTrue(receipt["passed"])

    def test_v3_zero_cutoff_boundary_and_planted_cutoffs_are_bidirectional(self) -> None:
        x = [float(index) for index in range(1, 13)]
        covariance = [[1e-6 if i == j else 0.0 for j in range(len(x))] for i in range(len(x))]
        for channel in ("spatial", "temporal"):
            with self.subTest(channel=channel, attenuation=0.0):
                pure = (
                    [0.8*value**-0.25 for value in x]
                    if channel == "spatial"
                    else [0.8*(1.0+value)**-0.25 for value in x]
                )
                receipt = analysis.compare_models(x, pure, covariance, channel=channel)
                self.assertEqual(receipt["winner"], "POWER")
                self.assertAlmostEqual(
                    receipt["nested_power_with_cutoff"]["parameters"]["kappa"], 0.0, places=12
                )
                equivalence = analysis.nested_cutoff_equivalence_receipt(
                    [0.00001*index/20.0 for index in range(21)],
                    window_max=max(x),
                    channel=channel,
                )
                self.assertTrue(equivalence["passed"])
            for attenuation in (0.08, 0.16):
                with self.subTest(channel=channel, attenuation=attenuation):
                    base = (
                        [0.8*value**-0.25 for value in x]
                        if channel == "spatial"
                        else [0.8*(1.0+value)**-0.25 for value in x]
                    )
                    planted = [
                        value*math.exp(-attenuation*point/max(x))
                        for point, value in zip(x, base)
                    ]
                    receipt = analysis.compare_models(x, planted, covariance, channel=channel)
                    self.assertEqual(receipt["winner"], "POWER_WITH_CUTOFF")
                    fitted = receipt["nested_power_with_cutoff"]["parameters"]["kappa"]*max(x)
                    self.assertGreater(fitted, 0.03)
                    center = attenuation/max(x)
                    equivalence = analysis.nested_cutoff_equivalence_receipt(
                        [center+(index-10)*0.0001/max(x) for index in range(21)],
                        window_max=max(x),
                        channel=channel,
                    )
                    self.assertFalse(equivalence["passed"])
                    self.assertGreater(equivalence["attenuation_ci"][0], 0.03)

    def test_crossing_is_interval_or_right_censored_never_cap_imputed(self) -> None:
        crossed = analysis.crossing_interval([0, 1, 2, 3], [1.0, 0.9, 0.4, 0.2], 0.6)
        self.assertEqual(crossed["kind"], "interval")
        censored = analysis.crossing_interval([0, 1, 2], [1.0, 0.9, 0.8], 0.6)
        self.assertEqual(censored, {"kind": "right-censored", "lower": 2.0, "upper": None, "estimate": None})

    def test_shared_z_fit_recovers_planted_dynamic_exponent(self) -> None:
        rows={}
        for level,amplitude in (("0.8",0.1),("0.6",0.2),("0.36787944117144233",0.3)):
            rows[level]=[
                {
                    "L":L,"kind":"interval","lower":0.99*amplitude*L**2,
                    "upper":1.01*amplitude*L**2,"estimate":amplitude*L**2,
                }
                for L in (32,48,64,96,128)
            ]
        receipt=analysis.fit_shared_dynamic_exponent(rows)
        self.assertTrue(receipt["converged"])
        self.assertAlmostEqual(receipt["shared_z"],2.0,places=12)
        self.assertTrue(receipt["right_censoring_preserved"])
        self.assertTrue(receipt["interval_bounds_used"])
        self.assertTrue(receipt["right_censor_survival_terms_used"])

    def test_shared_z_likelihood_accepts_a_zero_lower_interval_bound(self) -> None:
        by_level = {
            "0.8": [
                {
                    "L": L,
                    "kind": "interval",
                    "lower": 0.0 if L == 32 else 0.9 * L**1.5,
                    "upper": 1.1 * L**1.5,
                    "estimate": 0.5 * 1.1 * L**1.5 if L == 32 else L**1.5,
                }
                for L in (32, 48, 64, 96)
            ]
        }
        receipt = analysis.fit_shared_dynamic_exponent(by_level)
        self.assertTrue(receipt["converged"])
        self.assertTrue(receipt["interval_bounds_used"])
        self.assertEqual(
            receipt["likelihood"], "joint-lognormal-interval-right-censored-v1"
        )

    def test_paired_dynamic_equivalence_uses_signed_delta_distribution(self) -> None:
        passing=analysis.dynamic_equivalence_receipt(
            [0.125]*100,[0.25]*100,[2.0]*100
        )
        failing=analysis.dynamic_equivalence_receipt(
            [0.4]*100,[0.25]*100,[2.0]*100
        )
        self.assertTrue(passing["passed"])
        self.assertFalse(failing["passed"])

    def test_free_amplitude_helicity_surface_recovers_planted_location(self) -> None:
        rows=[]
        for L in (32,48,64,96,128):
            for beta in (1.05,1.1,1.12,1.14,1.18):
                value=0.64*(1+1/(2*(math.log(L)+4.0)))+1.2*(beta-1.12)-0.5*(beta-1.12)**2
                rows.append({"L":L,"beta":beta,"g":value})
        receipt=analysis.fit_helicity_surface(rows)
        self.assertTrue(receipt["converged"])
        self.assertAlmostEqual(receipt["parameters"]["Acrit"],0.64,delta=0.01)
        self.assertAlmostEqual(receipt["parameters"]["beta_c"],1.12,delta=0.01)
        self.assertEqual(receipt["optimizer_initial_amplitudes"], [0.45, 0.65, 0.85])
        self.assertTrue(receipt["optimizer_initial_amplitudes_executed"])
        self.assertTrue(receipt["profiled_linear_grid_guard_executed"])
        self.assertTrue(all(
            abs(value - 2 / math.pi) > 1e-12
            for value in receipt["optimizer_initial_amplitudes"]
        ))

    def test_helicity_surface_rejects_three_size_alias(self) -> None:
        rows = [
            {"L": L, "beta": beta, "g": 0.6}
            for L in (32, 48, 64)
            for beta in (0.8, 0.95, 1.05, 1.1, 1.12, 1.14, 1.18)
        ]
        with self.assertRaisesRegex(analysis.AnalysisError, "four lattice sizes"):
            analysis.fit_helicity_surface(rows)

    def test_terminal_partition_is_exact_and_selects_minimum_witness(self) -> None:
        true_map = {key: True for key in ("1.10", "1.12", "1.14", "1.18")}
        receipt = analysis.adjudicate(
            invalid_reasons=[], spatial_by_beta=true_map, temporal_by_beta=true_map,
            has_spatial_power_global=True, has_temporal_power_global=True,
            z_resolved_by_beta=true_map, dynamic_by_beta=true_map,
            helicity_locations=[1.13], critical_censor_count=0,
        )
        self.assertEqual(receipt["terminal_token"], "JOINT-COMPATIBLE")
        self.assertEqual(receipt["joint_witness_beta_or_null"], 1.1)
        self.assertEqual(sum(receipt["scientific_predicate_truth"].values()), 1)

    def test_invalid_adjudication_retains_all_17_fields_without_science_credit(self) -> None:
        false_map = {key: False for key in ("1.10", "1.12", "1.14", "1.18")}
        receipt = analysis.adjudicate(
            invalid_reasons=["INVALID-CENSOR-CAP"],
            spatial_by_beta=false_map,
            temporal_by_beta=false_map,
            has_spatial_power_global=False, has_temporal_power_global=False,
            z_resolved_by_beta=false_map,
            dynamic_by_beta=false_map,
            helicity_locations=[],
            critical_censor_count=6,
        )
        self.assertEqual(set(receipt), validator.ADJUDICATION_FIELDS)
        self.assertEqual(receipt["terminal_token"], "INVALID-CENSOR-CAP")
        self.assertFalse(any(receipt["scientific_predicate_truth"].values()))

    def test_global_channel_flag_preserves_cold_only_spatial_power(self) -> None:
        false_map = {key: False for key in ("1.10", "1.12", "1.14", "1.18")}
        receipt = analysis.adjudicate(
            invalid_reasons=[], spatial_by_beta=false_map,
            temporal_by_beta=false_map,
            has_spatial_power_global=True, has_temporal_power_global=False,
            z_resolved_by_beta=false_map, dynamic_by_beta=false_map,
            helicity_locations=[], critical_censor_count=0,
        )
        self.assertEqual(receipt["terminal_token"], "SPATIAL-ONLY")
        self.assertTrue(receipt["has_spatial_power"])


class ChunkCustodyTests(unittest.TestCase):
    def test_nested_terminal_basename_is_still_manifest_sealed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            nested = root / "nested"
            nested.mkdir()
            (nested / "run_manifest.json").write_bytes(b"nested\n")
            (nested / "RUN_COMPLETE.json").write_bytes(b"nested-complete\n")
            manifest = runner.seal_manifest(root)
            paths = {item["path"] for item in manifest["files"]}
            self.assertIn("nested/run_manifest.json", paths)
            self.assertIn("nested/RUN_COMPLETE.json", paths)

    def test_manifest_sealing_rejects_symlinks_and_special_entries(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "literal").write_bytes(b"sealed")
            (root / "alias").symlink_to(root / "literal")
            with self.assertRaisesRegex(runner.RunnerError, "nonliteral"):
                runner.seal_manifest(root)

    def test_chunk_codec_round_trips_binary64_without_nonfinite_values(self) -> None:
        raw = runner.encode_chunk(
            trajectory_key_sha256="b"*64,
            chunk_index=0,
            sample_start=0,
            frames=[[0.0, 0.1, 0.2, 0.3]],
            observables=[observation(0.25)],
            L=2,
        )
        header, arrays = runner.decode_chunk(raw)
        self.assertEqual(header["sample_stop_exclusive"], 1)
        self.assertEqual(arrays["phase_frames"], [0.0, 0.1, 0.2, 0.3])
        header_length = int.from_bytes(
            raw[len(runner.CHUNK_MAGIC):len(runner.CHUNK_MAGIC) + 4], "little"
        )
        header_start = len(runner.CHUNK_MAGIC) + 4
        padded_header = b" " + raw[header_start:header_start + header_length]
        noncanonical = (
            runner.CHUNK_MAGIC
            + len(padded_header).to_bytes(4, "little")
            + padded_header
            + raw[header_start + header_length:]
        )
        with self.assertRaisesRegex(runner.RunnerError, "canonical JSON"):
            runner.decode_chunk(noncanonical)
        header["element_counts"]["energy"] += 1
        surplus_header = runner.canonical_bytes(header)
        surplus = (
            runner.CHUNK_MAGIC
            + len(surplus_header).to_bytes(4, "little")
            + surplus_header
            + raw[header_start + header_length:]
            + (0).to_bytes(8, "little")
        )
        with self.assertRaisesRegex(runner.RunnerError, "field counts"):
            runner.decode_chunk(surplus)
        with self.assertRaisesRegex(runner.RunnerError, "nonfinite"):
            runner.encode_chunk(
                trajectory_key_sha256="b"*64, chunk_index=0, sample_start=0,
                frames=[[math.nan, 0.1, 0.2, 0.3]], observables=[observation()], L=2,
            )

    def test_complete_chain_validates(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            trajectory = build_small_complete_chain(Path(temporary))
            receipt = validator._verify_chain(trajectory, "a"*64)
            self.assertEqual(receipt["chunk_count"], 48)
            self.assertEqual(receipt["sample_count"], 12000)

    def test_mutated_payload_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            trajectory = build_small_complete_chain(Path(temporary))
            path = trajectory / "chunk-0017.bkt"
            raw = bytearray(path.read_bytes())
            raw[-1] ^= 1
            os.chmod(path, 0o600)
            path.write_bytes(raw)
            with self.assertRaisesRegex(validator.ResultValidationError, "digest"):
                validator._verify_chain(trajectory, "a"*64)

    def test_reordered_chain_record_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            trajectory = build_small_complete_chain(Path(temporary))
            path = trajectory / "chunk_chain.jsonl"
            lines = path.read_bytes().splitlines(keepends=True)
            lines[5], lines[6] = lines[6], lines[5]
            os.chmod(path, 0o600)
            path.write_bytes(b"".join(lines))
            with self.assertRaisesRegex(validator.ResultValidationError, "index|predecessor"):
                validator._verify_chain(trajectory, "a"*64)

    def test_truncated_payload_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            trajectory = build_small_complete_chain(Path(temporary))
            path = trajectory / "chunk-0047.bkt"
            raw = path.read_bytes()[:-8]
            os.chmod(path, 0o600)
            path.write_bytes(raw)
            with self.assertRaisesRegex(validator.ResultValidationError, "byte count|digest"):
                validator._verify_chain(trajectory, "a"*64)

    def test_extra_chunk_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            trajectory = build_small_complete_chain(Path(temporary))
            (trajectory / "chunk-9999.bkt").write_bytes(b"attack")
            with self.assertRaisesRegex(validator.ResultValidationError, "extra"):
                validator._verify_chain(trajectory, "a"*64)

    def test_incomplete_analysis_pipeline_is_rejected_before_adjudication_credit(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)
            (root/"analysis.json").write_bytes(runner.canonical_bytes({
                "schema_version":"critical-memory-bkt-cohort-analysis-v1",
                "same_chain":True,
                "signed_original_scale":True,
                "analysis_pipeline_complete":False,
            })+b"\n")
            (root/"adjudication.json").write_bytes(runner.canonical_bytes({"terminal_token":"NULL"})+b"\n")
            with self.assertRaisesRegex(validator.ResultValidationError,"pipeline"):
                validator._verify_analysis_and_adjudication(root)

    def test_full_cohort_replay_is_mandatory_and_byte_exact(self) -> None:
        false_map = {key: False for key in ("1.10", "1.12", "1.14", "1.18")}
        fake_provenance = {
            "all_new_seed_values": [2],
            "seed_census_sha256": runner.sha256_bytes(runner.canonical_bytes({
                "prior_seed_values": [1], "all_new_seed_values": [2],
            })),
            "prior_seed_universe": {
                "literal_values": [1],
                "dynamic_ranges": [],
                "expanded_sha256": runner.sha256_bytes(runner.canonical_bytes([1])),
            },
        }
        fake_digests = runner.seed_census_digests(fake_provenance, [2])
        all_beta_false = {
            key: False for key in (
                "0.80", "0.95", "1.05", "1.10", "1.12", "1.14", "1.18",
                "1.30", "1.60",
            )
        }
        analysis_receipt = {
            "schema_version": "critical-memory-bkt-cohort-analysis-v1",
            "same_chain": True,
            "signed_original_scale": True,
            "trajectory_count": 360,
            "required_receipt_index": dict(validator.REQUIRED_RECEIPT_INDEX),
            "provenance_receipt": {
                "trajectory_primary_keys_unique": True,
                "complete_frozen_grid": True,
                "prereg_sha256": "p" * 64,
                "code_sha256": "c" * 64,
                "environment_sha256": "e" * 64,
                "calibration_receipt_sha256": "f" * 64,
                "passed": True,
            },
            "seed_census_receipt": {
                "collision_count": 0,
                "passed": True,
                "initialized_analysis_streams": [
                    "spatial_block_bootstrap", "temporal_block_bootstrap",
                    "paired_dynamic_bootstrap", "helicity_bootstrap",
                ],
                "registered_but_uninstantiated_analysis_streams": [
                    "stationarity", "connected_task_null_bootstrap",
                ],
                **fake_digests,
            },
            "same_chain_receipt": {
                "all_channels_coupled": True,
                "all_model_inputs_come_from_embedded_trajectory_receipts": True,
                "passed": True,
            },
            "stationarity_receipt": {
                "initialization_pair_count": 180,
                "pair_receipts_embedded_in_cells": True,
            },
            "gauge_receipt": {
                "trajectory_count": 360,
                "signed_values_preserved": True,
            },
            "coupled_censor_receipt": {"all_channels_coupled": True},
            "model_comparison_receipt": {
                "cell_count": 45,
                "original_scale_correlated_gls": True,
                "nonnested_aicc_and_nested_equivalence_separated": True,
                "cell_receipts_embedded": True,
            },
            "critical_censor_count": 0,
            "critical_censor_fraction": 0.0,
            "cells": {},
            "spatial_power_all_betas": all_beta_false,
            "temporal_power_all_betas": all_beta_false,
            "has_spatial_power_global": False,
            "has_temporal_power_global": False,
            "spatial_power_by_beta": false_map,
            "temporal_power_by_beta": false_map,
            "Z_RESOLVED_V2_by_beta": false_map,
            "dynamic_equivalence_by_beta": false_map,
            "Z_RESOLVED_V2_receipts": {key: {} for key in false_map},
            "paired_dynamic_equivalence_receipts": {key: {} for key in false_map},
            "helicity_compatibility_locations": [],
            "helicity_compatibility_receipt": {},
            "off_critical_control_receipt": {
                "control_outcomes_are_reported_not_relabelled": True,
                "hot": {"0.80": {}, "0.95": {}},
                "cold": {"1.30": {}, "1.60": {}},
            },
            "negative_instrument_control_receipt": {
                "enters_primary_token": False,
                "site_permutation": {"passed": True},
            },
            "connected_task_signal_receipt": {
                "status": "NOT_INSTANTIATED_NO_REGISTERED_TASK_ARTIFACT",
                "terminal_token": "NO-CONNECTED-TASK-SIGNAL",
                "enters_primary_token": False,
            },
            "secondary_observables_receipt": {
                "enters_primary_token": False,
                "heterogeneous_scalar_interpretation_forbidden": True,
            },
            "analysis_pipeline_complete": True,
        }
        adjudication = analysis.adjudicate(
            invalid_reasons=[], spatial_by_beta=false_map,
            temporal_by_beta=false_map,
            has_spatial_power_global=False, has_temporal_power_global=False,
            z_resolved_by_beta=false_map,
            dynamic_by_beta=false_map, helicity_locations=[], critical_censor_count=0,
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "analysis.json").write_bytes(runner.canonical_bytes(analysis_receipt) + b"\n")
            (root / "adjudication.json").write_bytes(runner.canonical_bytes(adjudication) + b"\n")
            gate = mock.Mock(
                prereg={
                    "provenance_and_freshness": fake_provenance,
                    "fresh_cohort": {"betas": [
                        0.80, 0.95, 1.05, 1.10, 1.12, 1.14, 1.18, 1.30, 1.60,
                    ]},
                },
                calibration_receipt={},
                authorization={
                    "preregistration": {"sha256": "p" * 64},
                    "environment": {"sha256": "e" * 64},
                    "calibration_receipt": {"sha256": "f" * 64},
                },
            )
            with (
                mock.patch.object(runner, "build_cohort_analysis", return_value=analysis_receipt) as replay,
                mock.patch.object(runner, "bound_code_sha256", return_value="c" * 64),
            ):
                observed = validator._verify_analysis_and_adjudication(
                    root, gate, science_capability=object()
                )
            self.assertEqual(observed["terminal_token"], "NULL")
            replay.assert_called_once()
            mismatch = dict(analysis_receipt)
            mismatch["trajectory_count"] = 359
            with (
                mock.patch.object(runner, "build_cohort_analysis", return_value=mismatch),
                mock.patch.object(runner, "bound_code_sha256", return_value="c" * 64),
                self.assertRaisesRegex(validator.ResultValidationError, "raw-chain replay"),
            ):
                validator._verify_analysis_and_adjudication(
                    root, gate, science_capability=object()
                )

    def test_terminal_invalid_receipt_precludes_result_validation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary).resolve()
            (root/"RUN_INVALID.json").write_bytes(b"{}\n")
            with self.assertRaisesRegex(validator.ResultValidationError,"RUN_INVALID"):
                validator.validate_output(root)


class AuthorizationGateOrderTests(unittest.TestCase):
    def test_trusted_external_file_reader_rejects_symlink_ancestry(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            real = root / "real"
            real.mkdir()
            (real / "bound.json").write_bytes(b"{}\n")
            alias = root / "alias"
            alias.symlink_to(real, target_is_directory=True)
            with self.assertRaisesRegex(runner.RunnerError, "symlink"):
                runner._literal_absolute_file_bytes(
                    alias / "bound.json", "hostile external file"
                )

    def test_global_claim_custody_rejects_a_symlink_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            common = Path(temporary)
            target = common / "target"
            target.mkdir(mode=0o700)
            (common / "foundation_joint_bkt_one_shot_claims").symlink_to(
                target, target_is_directory=True
            )
            gate = mock.Mock(
                authorization_sha256="a" * 64,
                lease={
                    "authorization_work_id": "lmw2-" + "a" * 32,
                    "authorization_decision_object_sha256": "b" * 64,
                    "scientific_work_id": "lmw2-" + "c" * 32,
                    "scientific_work_spec_object_sha256": "d" * 64,
                    "scientific_candidate_object_sha256": "e" * 64,
                    "volume_id": "f" * 64,
                    "execution_id": "fixture",
                    "nonce_sha256": "1" * 64,
                },
            )
            with (
                mock.patch.object(runner, "_git_common_directory", return_value=common),
                self.assertRaisesRegex(runner.RunnerError, "private literal"),
            ):
                runner.spend_global_lease(gate)

    def test_candidate_sealed_request_binds_exact_output_and_one_shot_lease(self) -> None:
        identity_names = (
            "authorization_schema", "scientific_work_spec", "scientific_candidate",
            "preregistration", "preregistration_schema", "preregistration_checker",
            "implementation_contract", "runner", "analysis", "result_validator",
        )
        authorization: dict[str, object] = {
            "work_id": "lmw2-" + "a" * 32,
            "scientific_work_id": "lmw2-" + "b" * 32,
            "output": {
                "absolute_path": "/output/lmw2-" + "b" * 32 + "/joint-bkt/" + "c" * 64,
                "volume_id": "c" * 64,
                "must_be_absent": True,
            },
            "lease": {
                "trusted_path": str(runner.TRUSTED_LEASE_PATH),
                "execution_id": "fixture-execution",
                "nonce_sha256": "c" * 64,
                "expires_utc": "2099-01-01T00:00:00Z",
                "executions_per_lease": 1,
            },
            "v2_closure_inputs": [],
            "calibration_receipt": {"path": "/run/calibration", "bytes": 1, "sha256": "d" * 64},
            "environment": {"path": "/run/environment", "bytes": 1, "sha256": "e" * 64},
        }
        for index, name in enumerate(identity_names, start=1):
            authorization[name] = {
                "path": f"fixture/{name}", "bytes": 1, "sha256": f"{index:064x}"
            }
        baseline = runner.execution_request_payload(authorization)
        self.assertNotIn("decision", baseline)
        self.assertNotIn("authorization_decision", json.dumps(baseline))
        request_identity = {
            "path": "fixture/execution-request.json",
            "bytes": 123,
            "sha256": "a" * 64,
        }
        candidate = {
            "content_inventory": [{
                **request_identity,
                "mode": "100644",
            }]
        }
        runner._validate_candidate_sealed_request(
            baseline, candidate, request_identity, authorization
        )
        changed_output = json.loads(json.dumps(authorization))
        changed_output["output"]["volume_id"] = "f" * 64
        changed_lease = json.loads(json.dumps(authorization))
        changed_lease["lease"]["nonce_sha256"] = "f" * 64
        self.assertNotEqual(
            baseline, runner.execution_request_payload(changed_output)
        )
        self.assertNotEqual(
            baseline, runner.execution_request_payload(changed_lease)
        )
        with self.assertRaisesRegex(runner.PreflightRefusal, "exactly project"):
            runner._validate_candidate_sealed_request(
                baseline, candidate, request_identity, changed_output
            )
        missing_inventory = {"content_inventory": []}
        with self.assertRaisesRegex(runner.PreflightRefusal, "Git-bind"):
            runner._validate_candidate_sealed_request(
                baseline, missing_inventory, request_identity, authorization
            )

    def test_predecision_volume_id_uses_only_pre_request_identities(self) -> None:
        authorization_work_id = "lmw2-" + "a" * 32
        scientific_work_id = "lmw2-" + "b" * 32
        scientific_work_spec = "c" * 64
        scientific_candidate = "d" * 64
        execution_id = "fixture-execution"
        nonce = "e" * 64
        expected = runner.sha256_bytes("\0".join((
            authorization_work_id,
            scientific_work_id,
            scientific_work_spec,
            scientific_candidate,
            execution_id,
            nonce,
        )).encode("utf-8"))
        self.assertEqual(
            runner.expected_volume_id(
                authorization_work_id,
                scientific_work_id,
                scientific_work_spec,
                scientific_candidate,
                execution_id,
                nonce,
            ),
            expected,
        )
        formula = runner.load_and_validate_static_contract()[0]["execution_gate"]
        self.assertNotIn("authorization_decision", formula["volume_id_formula"])
        self.assertIn("pre-request identities", formula["noncircular_volume_rule"])

    def test_v2_execution_objects_have_one_canonical_repository_path(self) -> None:
        work_id = "lmw2-" + "a" * 32
        digest = "b" * 64
        self.assertEqual(
            runner.canonical_work_object_path(work_id, "decision", digest),
            f"program/living_mind/work_objects/{work_id}/decision/{digest}.json",
        )
        with self.assertRaisesRegex(runner.RunnerError, "unsupported"):
            runner.canonical_work_object_path(work_id, "run_receipt", digest)

    def test_result_authorization_reuses_full_gate_in_completed_output_mode(self) -> None:
        authorization = Path("/run/foundation-executor/joint-bkt-authorization.json")
        output = Path("/output/lmw2-" + "a" * 32 + "/joint-bkt/" + "b" * 64)
        sentinel = object()
        with mock.patch.object(runner, "validate_execution_gate", return_value=sentinel) as gate:
            self.assertIs(validator.validate_result_authorization(authorization, output), sentinel)
        gate.assert_called_once_with(authorization, completed_output=output)

    def test_spent_global_claim_binds_both_work_closures_and_authorization(self) -> None:
        lease = {
            "authorization_work_id": "lmw2-" + "a" * 32,
            "authorization_decision_object_sha256": "b" * 64,
            "scientific_work_id": "lmw2-" + "c" * 32,
            "scientific_work_spec_object_sha256": "d" * 64,
            "scientific_candidate_object_sha256": "e" * 64,
            "volume_id": "f" * 64,
            "execution_id": "fixture-execution",
            "nonce_sha256": "1" * 64,
        }
        gate = mock.Mock(lease=lease, authorization_sha256="2" * 64)
        with tempfile.TemporaryDirectory() as temporary:
            common = Path(temporary)
            claim_path = common / "foundation_joint_bkt_one_shot_claims" / (
                lease["volume_id"] + ".claim.json"
            )
            claim_path.parent.mkdir(mode=0o700)
            claim = {
                "schema_version": "critical-memory-bkt-global-claim-v1",
                "authority": "one-shot-default-invalid",
                "authorization_sha256": gate.authorization_sha256,
                **lease,
                "default_terminal": "RUN_INVALID",
            }
            claim_path.write_bytes(runner.canonical_bytes(claim) + b"\n")
            os.chmod(claim_path,0o444)
            started = {
                "global_claim_path_sha256": runner.sha256_bytes(
                    str(claim_path).encode("utf-8")
                )
            }
            with mock.patch.object(runner, "_git_common_directory", return_value=common):
                validator._verify_spent_global_claim(gate, started)
            mutant = dict(claim)
            mutant["authorization_decision_object_sha256"] = "3" * 64
            os.chmod(claim_path,0o600)
            claim_path.write_bytes(runner.canonical_bytes(mutant) + b"\n")
            os.chmod(claim_path,0o444)
            with (
                mock.patch.object(runner, "_git_common_directory", return_value=common),
                self.assertRaisesRegex(validator.ResultValidationError, "differs"),
            ):
                validator._verify_spent_global_claim(gate, started)

    def test_result_validator_rejects_symlinked_or_public_claim_custody(self) -> None:
        lease = {
            "authorization_work_id": "lmw2-" + "a" * 32,
            "authorization_decision_object_sha256": "b" * 64,
            "scientific_work_id": "lmw2-" + "c" * 32,
            "scientific_work_spec_object_sha256": "d" * 64,
            "scientific_candidate_object_sha256": "e" * 64,
            "volume_id": "f" * 64,
            "execution_id": "fixture-execution",
            "nonce_sha256": "1" * 64,
        }
        gate = mock.Mock(lease=lease, authorization_sha256="2" * 64)
        started = {"global_claim_path_sha256":"0"*64}
        with tempfile.TemporaryDirectory() as temporary:
            common = Path(temporary)
            target = common / "target"
            target.mkdir(mode=0o700)
            (common / "foundation_joint_bkt_one_shot_claims").symlink_to(
                target, target_is_directory=True
            )
            with (
                mock.patch.object(runner,"_git_common_directory",return_value=common),
                self.assertRaisesRegex(validator.ResultValidationError,"private literal"),
            ):
                validator._verify_spent_global_claim(gate,started)
        with tempfile.TemporaryDirectory() as temporary:
            common = Path(temporary)
            custody = common / "foundation_joint_bkt_one_shot_claims"
            custody.mkdir(mode=0o755)
            os.chmod(custody,0o755)
            with (
                mock.patch.object(runner,"_git_common_directory",return_value=common),
                self.assertRaisesRegex(validator.ResultValidationError,"mode-0700"),
            ):
                validator._verify_spent_global_claim(gate,started)

    def test_governed_calibration_receipt_is_required_and_exact_before_science(self) -> None:
        authorization = calibration_authorization()
        receipt = passing_calibration_receipt(authorization)
        with mock.patch.object(runner.CounterRNG, "__init__", side_effect=AssertionError("RNG touched")):
            validated = runner._validate_calibration_receipt(runner.canonical_bytes(receipt), authorization)
        self.assertEqual(validated["status"], "PASS")

        hostile = []
        changed_seed = json.loads(json.dumps(receipt))
        changed_seed["synthetic_calibration_seeds"][0] = 123456
        hostile.append(changed_seed)
        crossed_blind = json.loads(json.dumps(receipt))
        crossed_blind["scientific_unit_or_trajectory_rng_initializations"] = 1
        hostile.append(crossed_blind)
        failed_nested = json.loads(json.dumps(receipt))
        failed_nested["checks"]["spatial_nested_offset_bidirectional"] = False
        hostile.append(failed_nested)
        failed_site_permutation = json.loads(json.dumps(receipt))
        failed_site_permutation["checks"]["spatial_site_permutation_rejects_power"] = False
        hostile.append(failed_site_permutation)
        failed_helicity_anti_smuggling = json.loads(json.dumps(receipt))
        failed_helicity_anti_smuggling["checks"][
            "helicity_anti_smuggling_amplitudes_recovered"
        ] = False
        hostile.append(failed_helicity_anti_smuggling)
        weak_family_rate = json.loads(json.dumps(receipt))
        weak_family_rate["checks"]["temporal_correct_family_rate"]["value"] = 0.89
        hostile.append(weak_family_rate)
        wrong_code = json.loads(json.dumps(receipt))
        wrong_code["analysis_sha256"] = "f"*64
        hostile.append(wrong_code)
        for index, mutant in enumerate(hostile):
            with self.subTest(index=index), self.assertRaises(runner.PreflightRefusal):
                runner._validate_calibration_receipt(runner.canonical_bytes(mutant), authorization)

    def test_missing_external_authorization_refuses_before_rng_output_or_lease(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing-authorization.json"
            with (
                mock.patch.object(runner, "TRUSTED_AUTHORIZATION_PATH", missing),
                mock.patch.object(runner.CounterRNG, "__init__", side_effect=AssertionError("RNG touched")),
                mock.patch.object(runner, "spend_global_lease", side_effect=AssertionError("lease spent")),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                code = runner.main(["execute", "--authorization", str(missing)])
            self.assertEqual(code, 125)
            self.assertFalse(any(Path(temporary).iterdir()))

    def test_unknown_authorization_field_refuses_before_identity_or_rng(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            authorization = Path(temporary) / "authorization.json"
            authorization.write_text(json.dumps({"schema_version": runner.AUTHORIZATION_VERSION, "attack": True}))
            with (
                mock.patch.object(runner, "TRUSTED_AUTHORIZATION_PATH", authorization),
                mock.patch.object(runner.CounterRNG, "__init__", side_effect=AssertionError("RNG touched")),
                mock.patch.object(runner, "_validate_identity", side_effect=AssertionError("identity read")),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                code = runner.main(["execute", "--authorization", str(authorization)])
            self.assertEqual(code, 125)

    def test_preflight_parser_requires_authorization(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            runner.build_parser().parse_args(["execute"])


if __name__ == "__main__":
    unittest.main()
