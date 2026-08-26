from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_npd_capacity_surface_v1 import model as base
from experiments.lm_core.nursery_plm_contrast_convergence_v1 import model
from experiments.lm_core.nursery_plm_contrast_convergence_v1 import (
    source_contract_check as contract,
)


SYNTHETIC_SEED = 990002


class ContrastConvergenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.carrier = model.build_carrier(SYNTHETIC_SEED)
        self.custody = model.edge_custody(self.carrier.edge_mask)
        self.sources, self.targets = model.balanced_codes(SYNTHETIC_SEED)

    def test_batched_drift_is_exact_base_convention(self) -> None:
        rng = model.rng_for(SYNTHETIC_SEED, "synthetic/batched-drift")
        states = rng.standard_normal((5, model.N))
        observed = model._drift_batch(states, self.carrier.coupling)
        expected = np.asarray(
            [base.drift(state, self.carrier.coupling) for state in states]
        )
        self.assertLess(float(np.max(np.abs(observed - expected))), 1e-16)

    def test_edge_roles_are_disjoint_complete_unique_upper_custody(self) -> None:
        counts = self.custody.counts()
        self.assertEqual(counts["ALL"], 128)
        self.assertEqual(counts["NONSS"], counts["SO"] + counts["OO"])
        self.assertEqual(
            counts["ALL"], counts["SS"] + counts["SO"] + counts["OO"]
        )
        for role in model.ROLES:
            self.assertGreater(counts[role], 0)
            self.assertFalse(np.any(np.diag(self.custody.role_masks[role])))

    def test_source_census_allows_only_the_one_result_after_execution(self) -> None:
        sources = set(contract.SOURCE_PATHS)
        contract.check_package_path_census(sources, allow_result=False)
        with_result = sources | {contract.RESULT_RELATIVE}
        contract.check_package_path_census(with_result, allow_result=True)
        with self.assertRaisesRegex(RuntimeError, "unreviewed paths"):
            contract.check_package_path_census(with_result, allow_result=False)
        with self.assertRaisesRegex(RuntimeError, "unreviewed paths"):
            contract.check_package_path_census(
                with_result | {"experiments/lm_core/nursery_plm_contrast_convergence_v1/extra.bin"},
                allow_result=True,
            )

    def test_recovery_preserves_historical_source_custody(self) -> None:
        sealed = {path: "a" * 64 for path in contract.SOURCE_PATHS}
        current = dict(sealed)
        for index, path in enumerate(sorted(contract.RECOVERY_CHANGED_SOURCE_PATHS)):
            current[path] = str(index + 1) * 64
        contract.check_recovery_source_transition(sealed, current)

        nonvalidator = next(
            path
            for path in contract.SOURCE_PATHS
            if path not in contract.RECOVERY_CHANGED_SOURCE_PATHS
        )
        current[nonvalidator] = "f" * 64
        with self.assertRaisesRegex(RuntimeError, "exceed"):
            contract.check_recovery_source_transition(sealed, current)

    def test_trajectory_stream_prefix_and_purpose_custody(self) -> None:
        initial, free, signed, digests = model.generate_streams(
            SYNTHETIC_SEED,
            chains=4,
            max_free=8,
            max_signed=12,
        )
        self.assertEqual(initial.shape, (16, model.N))
        self.assertEqual(free.shape, (8, 16, model.N))
        self.assertEqual(signed.shape, (12, 16, model.N))
        self.assertEqual(len(set(digests)), 16)
        purpose = model.trajectory_purpose(SYNTHETIC_SEED, 0, 0, "free")
        prefix = model.rng_for(SYNTHETIC_SEED, purpose).standard_normal((4, model.N))
        self.assertTrue(np.array_equal(prefix, free[:4, 0]))
        purposes = [
            model.trajectory_purpose(SYNTHETIC_SEED, 0, 0, kind)
            for kind in ("initial", "free", "signed")
        ]
        for candidate in purposes:
            for forbidden in ("sign", "horizon", "role", "arm"):
                self.assertNotIn(forbidden, candidate)

    def test_tiny_ensemble_preserves_three_frozen_factor_names(self) -> None:
        contrasts, digests = model.contrast_ensemble(
            SYNTHETIC_SEED,
            self.carrier,
            chains=4,
            free_burns=(4, 8),
            signed_burns=(4, 8),
            collection_steps=8,
            stride=2,
        )
        self.assertEqual(set(contrasts), {"LL", "FL", "LS"})
        for value in contrasts.values():
            self.assertEqual(value.shape, (16, 128))
            self.assertTrue(np.isfinite(value).all())
        self.assertEqual(len(digests), 16)
        summary, means = model.summarize_cell_ensemble(
            contrasts, self.custody, 0, chains=4
        )
        self.assertEqual(set(summary["configurations"]), {"LL", "FL", "LS"})
        self.assertEqual(set(summary["horizons"]), set(model.ROLES))
        self.assertEqual(means["LL/ALL"].shape, (128,))

    def test_batched_free_and_signed_paths_match_scalar_dynamics(self) -> None:
        rng = model.rng_for(SYNTHETIC_SEED, "synthetic/scalar-path-equivalence")
        initial = rng.standard_normal((2, model.N))
        free_noise = rng.standard_normal((12, 2, model.N))
        source_codes = np.repeat(self.sources[:1], 2, axis=0)
        snapshots = model._evolve_free_batch(
            initial,
            self.carrier.coupling,
            free_noise,
            source_codes,
            (4, 12),
        )
        for row in range(2):
            expected, _ = base.evolve(
                initial[row],
                self.carrier.coupling,
                free_noise[:, row],
                source_code=source_codes[row],
                clamp_strength=model.CLAMP_STRENGTH,
            )
            self.assertLess(
                float(np.max(np.abs(model.wrap(snapshots[12][row] - expected)))),
                1e-14,
            )

        signed_noise = rng.standard_normal((12, 2, model.N))
        target_codes = np.repeat(self.targets[:1], 2, axis=0)
        observed = model._evolve_signed_pair(
            snapshots[4],
            self.carrier.coupling,
            signed_noise,
            source_codes,
            target_codes,
            self.custody.upper_i,
            self.custody.upper_j,
            (4,),
            collection_steps=8,
            stride=2,
        )[4]
        for row in range(2):
            _, attractive = base.evolve(
                snapshots[4][row],
                self.carrier.coupling,
                signed_noise[:, row],
                source_code=source_codes[row],
                clamp_strength=model.CLAMP_STRENGTH,
                target_code=target_codes[row],
                signed_nudge=model.NUDGE,
                sample_count=4,
                sample_stride=2,
            )
            _, repulsive = base.evolve(
                snapshots[4][row],
                self.carrier.coupling,
                signed_noise[:, row],
                source_code=source_codes[row],
                clamp_strength=model.CLAMP_STRENGTH,
                target_code=target_codes[row],
                signed_nudge=-model.NUDGE,
                sample_count=4,
                sample_stride=2,
            )
            expected = (
                base.mean_observable(attractive)[
                    self.custody.upper_i, self.custody.upper_j
                ]
                - base.mean_observable(repulsive)[
                    self.custody.upper_i, self.custody.upper_j
                ]
            ) / (2.0 * model.NUDGE)
            self.assertLess(float(np.max(np.abs(observed[row] - expected))), 1e-13)

    def test_normalized_update_has_exact_unique_edge_norm_and_support(self) -> None:
        values = np.linspace(-1.0, 1.0, 128)
        update, vector = model.normalized_update(values, self.custody, "NONSS")
        self.assertAlmostEqual(float(np.linalg.norm(vector)), model.RHO, places=14)
        self.assertTrue(np.array_equal(update, update.T))
        self.assertFalse(np.any(update[~self.custody.role_masks["NONSS"]]))
        self.assertTrue(np.array_equal(np.diag(update), np.zeros(model.N)))

    def test_horizon_cosine_cannot_rescue_invalid_split_half(self) -> None:
        valid_ensemble = {
            "valid": True,
            "half_cosine": 1.0,
            "snr": 10.0,
        }
        valid_horizon = {"valid": True, "cosine": 1.0}
        summary = {
            "configurations": {
                configuration: {
                    role: dict(valid_ensemble) for role in model.ROLES
                }
                for configuration in model.CONFIGURATIONS
            },
            "horizons": {
                role: {
                    "free_FL_LL": dict(valid_horizon),
                    "signed_LS_LL": dict(valid_horizon),
                }
                for role in model.ROLES
            },
        }
        summary["configurations"]["FL"]["NONSS"]["valid"] = False
        gates = model.role_gates(summary)
        self.assertTrue(gates["NONSS"]["sampling"])
        self.assertFalse(gates["NONSS"]["free"])
        self.assertTrue(gates["NONSS"]["signed"])
        summary["configurations"]["FL"]["NONSS"]["valid"] = True
        summary["configurations"]["LS"]["NONSS"]["valid"] = False
        gates = model.role_gates(summary)
        self.assertTrue(gates["NONSS"]["free"])
        self.assertFalse(gates["NONSS"]["signed"])

    def test_dense_oracle_identity_and_sparse_association_three_range_failure(self) -> None:
        target = model.joint_state(self.sources[3], self.targets[3])
        sparse = model.stationarity_oracle(
            target,
            self.carrier.coupling,
            self.custody.role_masks["NONSS"],
        )
        dense = model.stationarity_oracle(
            target,
            self.carrier.coupling,
            model.complete_graph_mask(),
            dense_all_pair=True,
        )
        self.assertFalse(sparse.evidence["affine_range_feasible"])
        self.assertEqual(sparse.evidence["infeasibility_reason"], "affine_range")
        self.assertIsNone(sparse.update)
        self.assertEqual(dense.evidence["variable_edge_count"], 496)
        self.assertEqual(dense.evidence["matrix_rank"], 31)
        self.assertEqual(dense.evidence["matrix_nullity"], 465)
        self.assertTrue(dense.evidence["fixed_sphere_feasible"])
        self.assertLess(dense.evidence["affine_residual_l2"], 1e-10)
        self.assertLess(dense.evidence["residual_drift_l2"], 1e-10)
        self.assertAlmostEqual(
            dense.evidence["selected_metrics"]["unique_edge_norm"],
            model.RHO,
            places=12,
        )

    def test_dense_all_pair_drift_identity_for_all_four_associations(self) -> None:
        design_norms = (
            0.02263139952103983,
            0.026937623710052337,
            0.027368312342883696,
            0.026952407901088684,
        )
        mask = model.complete_graph_mask()
        for association, expected_norm in enumerate(design_norms):
            target = model.joint_state(
                self.sources[association], self.targets[association]
            )
            design, upper_i, upper_j = model.drift_map(target, mask)
            base_vector = self.carrier.coupling[upper_i, upper_j]
            self.assertLess(
                float(
                    np.linalg.norm(
                        base.drift(target, self.carrier.coupling)
                        - design @ base_vector
                    )
                ),
                1e-15,
            )
            oracle = model.stationarity_oracle(
                target,
                self.carrier.coupling,
                mask,
                dense_all_pair=True,
            )
            self.assertEqual(oracle.evidence["matrix_rank"], 31)
            self.assertEqual(oracle.evidence["matrix_nullity"], 465)
            self.assertTrue(oracle.evidence["fixed_sphere_feasible"])
            self.assertAlmostEqual(
                oracle.evidence["minimum_stationarity_correction_norm"],
                expected_norm,
                places=13,
            )

    def test_energy_and_hessian_match_exact_dynamics_conventions(self) -> None:
        target = model.joint_state(self.sources[0], self.targets[0])
        rng = model.rng_for(SYNTHETIC_SEED, "synthetic/energy-hessian")
        upper_i, upper_j = np.where(np.triu(self.carrier.edge_mask, 1))
        vector = 0.01 * rng.standard_normal(len(upper_i))
        update = model.vector_to_matrix(vector, upper_i, upper_j)
        energy_delta = model.kuramoto_energy(
            target, self.carrier.coupling + update
        ) - model.kuramoto_energy(target, self.carrier.coupling)
        descent = np.cos(target[upper_j] - target[upper_i])
        self.assertLess(abs(energy_delta + float(np.dot(descent, vector))), 1e-14)

        hessian = model.tangent_hessian(target, self.carrier.coupling)
        epsilon = 1e-6
        jacobian = np.empty_like(hessian)
        for column in range(model.N):
            shift = np.zeros(model.N)
            shift[column] = epsilon
            jacobian[:, column] = (
                base.drift(target + shift, self.carrier.coupling)
                - base.drift(target - shift, self.carrier.coupling)
            ) / (2.0 * epsilon)
        self.assertLess(float(np.max(np.abs(jacobian + hessian))), 1e-10)
        self.assertLess(
            float(
                np.max(
                    np.abs(
                        model.TRANSVERSE_BASIS.T @ model.TRANSVERSE_BASIS
                        - np.eye(model.N - 1)
                    )
                )
            ),
            1e-12,
        )

    def test_reduced_hessian_keeps_negative_mode_before_gauge(self) -> None:
        coupling = np.zeros((model.N, model.N))
        coupling[0, 1] = coupling[1, 0] = -1.0
        state = np.zeros(model.N)
        unreduced = np.linalg.eigvalsh(model.tangent_hessian(state, coupling))
        reduced_min = model.tangent_hessian_min(state, coupling)
        self.assertAlmostEqual(reduced_min, -2.0)
        self.assertAlmostEqual(unreduced[1], 0.0)

    def test_contraction_ratio_is_paired_gauge_removed_terminal_statistic(self) -> None:
        target = model.joint_state(self.sources[0], self.targets[0])
        result = model.contraction_assay(
            SYNTHETIC_SEED,
            0,
            target,
            np.zeros((model.N, model.N)),
            replicates=2,
            steps=8,
            sample_count=2,
            sample_stride=2,
        )
        self.assertAlmostEqual(result["terminal_contraction_ratio_mean"], 1.0)
        self.assertAlmostEqual(
            result["terminal_target_error_mean"],
            result["initial_target_error_mean"],
        )
        self.assertAlmostEqual(result["window_contraction_ratio_mean"], 1.0)
        self.assertAlmostEqual(
            result["window_target_error_mean"], result["initial_target_error_mean"]
        )
        self.assertAlmostEqual(result["phase_lock_mean"], 1.0)

    def test_contraction_is_gauge_invariant_shared_and_terminal_gated(self) -> None:
        target = model.joint_state(self.sources[0], self.targets[0])
        shifted_state = model.wrap(target + np.linspace(-0.2, 0.2, model.N))
        self.assertAlmostEqual(
            model.relational_error(shifted_state + 1.7, target - 0.4),
            model.relational_error(shifted_state, target),
        )
        zero = np.zeros((model.N, model.N))
        first = model.contraction_assay(
            SYNTHETIC_SEED,
            0,
            target,
            zero,
            replicates=2,
            steps=8,
            sample_count=2,
            sample_stride=2,
        )
        second = model.contraction_assay(
            SYNTHETIC_SEED,
            0,
            target,
            self.carrier.coupling,
            replicates=2,
            steps=8,
            sample_count=2,
            sample_stride=2,
        )
        self.assertEqual(
            first["displacement_digest_sha256"],
            second["displacement_digest_sha256"],
        )
        metrics = {
            "initial_target_error_mean": 1.0,
            "terminal_target_error_mean": 0.8,
            "terminal_contraction_ratio_mean": 0.95,
            "window_contraction_ratio_mean": 0.1,
            "phase_lock_mean": 1.0,
        }
        unwritten = {
            "terminal_target_error_mean": 1.0,
            "terminal_contraction_ratio_mean": 1.0,
        }
        gate = model.contraction_gate(metrics, unwritten)
        self.assertFalse(gate["incremental_contraction_better_than_unwritten"])

    def test_classifier_names_sparse_affine_floor_before_basin_geometry(self) -> None:
        role_pass = {
            role: {"all": True, "free": True, "sampling": True, "signed": True}
            for role in model.ROLES
        }
        arms = {
            arm: {
                "affine_range_all_cells": True,
                "feasible_all_cells": True,
                "global_pass": False,
                "norm_feasible_all_cells": True,
            }
            for arm in model.ARMS
        }
        arms["sparse_stationary_oracle"]["affine_range_all_cells"] = False
        arms["sparse_stationary_oracle"]["feasible_all_cells"] = False
        arms["dense_stationary_oracle"]["global_pass"] = True
        result = {
            "arms": arms,
            "gates": {"by_role": role_pass, "sign_all_cells": True},
            "validity_passed": True,
        }
        self.assertEqual(
            model.classifier(result),
            ("SPARSE_SUPPORT_AFFINE_RANGE_FLOOR", None),
        )

    def test_classifier_frozen_earliest_cause_order(self) -> None:
        def baseline() -> dict[str, object]:
            roles = {
                role: {
                    "all": True,
                    "free": True,
                    "sampling": True,
                    "signed": True,
                }
                for role in model.ROLES
            }
            arms = {
                arm: {
                    "affine_range_all_cells": True,
                    "feasible_all_cells": True,
                    "global_pass": False,
                    "norm_feasible_all_cells": True,
                }
                for arm in model.ARMS
            }
            return {
                "arms": arms,
                "gates": {"by_role": roles, "sign_all_cells": True},
                "validity_passed": True,
            }

        cases: list[tuple[str, object]] = []
        invalid = baseline()
        invalid["validity_passed"] = False
        cases.append(("INVALID_ASSAY", invalid))
        oo_sampling = baseline()
        oo_sampling["gates"]["by_role"]["NONSS"]["sampling"] = False
        oo_sampling["gates"]["by_role"]["OO"]["sampling"] = False
        cases.append(("OUTPUT_OUTPUT_SAMPLING_VARIANCE", oo_sampling))
        so_sampling = baseline()
        so_sampling["gates"]["by_role"]["NONSS"]["sampling"] = False
        so_sampling["gates"]["by_role"]["SO"]["sampling"] = False
        cases.append(("SOURCE_OUTPUT_SAMPLING_VARIANCE", so_sampling))
        multiphase = baseline()
        multiphase["gates"]["by_role"]["NONSS"]["free"] = False
        multiphase["gates"]["by_role"]["NONSS"]["signed"] = False
        cases.append(("MULTIPHASE_SETTLING_LIMITED", multiphase))
        free_only = baseline()
        free_only["gates"]["by_role"]["NONSS"]["free"] = False
        cases.append(("FREE_SETTLING_LIMITED", free_only))
        signed_only = baseline()
        signed_only["gates"]["by_role"]["NONSS"]["signed"] = False
        cases.append(("SIGNED_BRANCH_VARIANCE_OR_DECOHERENCE", signed_only))
        sign = baseline()
        sign["gates"]["sign_all_cells"] = False
        cases.append(("WRITE_DIRECTION_OR_OBSERVABLE_MISMATCH", sign))
        ep = baseline()
        ep["arms"]["ep_nonss_plus"]["global_pass"] = True
        cases.append(("CONVERGED_CONTRACTIVE_EP_UPDATE", ep))
        sparse = baseline()
        sparse["arms"]["sparse_stationary_oracle"]["global_pass"] = True
        cases.append(("EP_UPDATE_ALIGNMENT_BOTTLENECK", sparse))
        sparse_norm = baseline()
        sparse_norm["arms"]["sparse_stationary_oracle"].update(
            feasible_all_cells=False,
            norm_feasible_all_cells=False,
        )
        sparse_norm["arms"]["dense_stationary_oracle"]["global_pass"] = True
        cases.append(("SPARSE_SUPPORT_NORM_FLOOR", sparse_norm))
        sparse_basin = baseline()
        sparse_basin["arms"]["dense_stationary_oracle"]["global_pass"] = True
        cases.append(("SPARSE_SUPPORT_BASIN_GEOMETRY_BOTTLENECK", sparse_basin))
        dense_norm = baseline()
        dense_norm["arms"]["dense_stationary_oracle"].update(
            feasible_all_cells=False,
            norm_feasible_all_cells=False,
        )
        cases.append(("ONE_STEP_NORM_BUDGET_BELOW_STATIONARITY_FLOOR", dense_norm))
        cases.append(("ONE_STEP_VEHICLE_BASIN_BOTTLENECK", baseline()))
        for expected, value in cases:
            with self.subTest(expected=expected):
                observed, _ = model.classifier(copy.deepcopy(value))
                self.assertEqual(observed, expected)


if __name__ == "__main__":
    unittest.main()
