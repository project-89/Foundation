from __future__ import annotations

from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_multiwell_append_recall_v2 import model, runner
from experiments.lm_core.nursery_multiwell_append_recall_v2 import validate_results
from experiments.lm_core.command_center import scientific_result_publisher as publisher


class MultiwellModelTests(unittest.TestCase):
    seed = 990207

    def test_exact_graph_degree_color_and_scramble(self) -> None:
        model.validate_graph()
        census = model.graph_census()
        self.assertEqual(census["edge_count"], 30)
        self.assertEqual(census["degree_vector"], list(model.DEGREE_VECTOR))
        self.assertTrue(census["proper_z7"])
        bank = model.MemoryBank.prefix(5)
        scrambled = model.scramble_bank(bank)
        permutation = [(23 * index + 25) % 30 for index in range(30)]
        for source, destination in enumerate(permutation):
            np.testing.assert_array_equal(scrambled.rows[:, destination], bank.rows[:, source])
        self.assertFalse(np.array_equal(scrambled.rows, bank.rows))

    def test_append_preserves_exact_prefix_bytes_and_rows(self) -> None:
        pre = model.MemoryBank.prefix(4)
        post = pre.append(5)
        self.assertEqual(post.addresses, (1, 2, 3, 4, 5))
        self.assertEqual(
            np.ascontiguousarray(pre.rows, dtype="<f8").tobytes(),
            np.ascontiguousarray(post.rows[:4], dtype="<f8").tobytes(),
        )
        self.assertEqual(pre.row_receipts(), post.row_receipts()[:4])

    def test_full_prefix_structural_census_and_helmert(self) -> None:
        rows = model.validate_structural_census()
        self.assertEqual(
            model.sha256_bytes(model.stable_json_bytes(rows)),
            model.EXPECTED_STRUCTURAL_CENSUS_SHA256,
        )
        observed = min(rows, key=lambda row: row["transverse_min_eigenvalue"])
        self.assertEqual((observed["prefix"], observed["address"]), (3, 2))
        self.assertAlmostEqual(
            observed["transverse_min_eigenvalue"],
            model.EXPECTED_GLOBAL_TRANSVERSE_MIN,
            places=12,
        )
        final = min(
            row["transverse_min_eigenvalue"] for row in rows if row["prefix"] == 5
        )
        self.assertAlmostEqual(final, model.EXPECTED_FINAL_TRANSVERSE_MIN, places=12)
        np.testing.assert_allclose(model.HELMERT.T @ model.HELMERT, np.eye(13), atol=1e-14)
        np.testing.assert_allclose(model.HELMERT.T @ np.ones(14), 0.0, atol=1e-14)

    def test_gradient_force_sign_and_hessian_finite_differences(self) -> None:
        receipt = model.validate_force_sign()
        self.assertLess(receipt["finite_difference_max_abs_error"], 2e-7)
        self.assertLess(receipt["small_step_energy_after"], receipt["small_step_energy_before"])
        carrier = model.Carrier("product", model.MemoryBank.prefix(5))
        state = model.wrap(model.harmonic_state(4) + np.linspace(-0.11, 0.13, model.N))
        epsilon = 2e-6
        numeric = np.empty((model.N, model.N))
        for column in range(model.N):
            direction = np.zeros(model.N)
            direction[column] = epsilon
            plus = -model.carrier_drift(model.wrap(state + direction), carrier)
            minus = -model.carrier_drift(model.wrap(state - direction), carrier)
            numeric[:, column] = (plus - minus) / (2.0 * epsilon)
        np.testing.assert_allclose(model.hessian(state, carrier), numeric, atol=2e-7, rtol=2e-7)

    def test_heterogeneous_batch_matches_scalar_product_additive_and_cue(self) -> None:
        carriers = (
            model.Carrier("product", model.MemoryBank.prefix(3)),
            model.Carrier("additive", model.MemoryBank.prefix(5)),
        )
        states = np.stack(
            [
                model.wrap(model.harmonic_state(2) + np.linspace(-0.07, 0.09, model.N)),
                model.wrap(model.harmonic_state(4) + np.linspace(0.08, -0.06, model.N)),
            ]
        )
        envelopes = [model.padded_carrier(carrier) for carrier in carriers]
        rows = np.stack([row[0] for row in envelopes])
        active = np.stack([row[1] for row in envelopes])
        additive = np.asarray([row[2] for row in envelopes])
        targets = np.stack((model.harmonic_state(2), model.harmonic_state(4)))
        observed = model.batched_carrier_drift(
            states,
            rows,
            active,
            additive,
            cue_target=targets,
            cue_strength=model.CUE_STRENGTH,
        )
        expected = np.stack(
            [
                model.carrier_drift(
                    state,
                    carrier,
                    cue_target=target,
                    cue_strength=model.CUE_STRENGTH,
                )
                for state, carrier, target in zip(states, carriers, targets, strict=True)
            ]
        )
        np.testing.assert_allclose(observed, expected, atol=1e-14, rtol=0.0)
        batch_terminal = model.evolve_rk4_batched_carriers(
            states,
            rows,
            active,
            additive,
            duration=0.02,
            cue_target=targets,
            cue_strength=model.CUE_STRENGTH,
        )
        scalar_terminal = np.stack(
            [
                model.evolve_rk4(
                    state,
                    carrier,
                    duration=0.02,
                    cue_target=target,
                    cue_strength=model.CUE_STRENGTH,
                )
                for state, carrier, target in zip(states, carriers, targets, strict=True)
            ]
        )
        np.testing.assert_allclose(batch_terminal, scalar_terminal, atol=1e-13, rtol=0.0)

    def test_rng_pairing_nesting_and_forbidden_purposes(self) -> None:
        purpose = "target=3/distractor=4/stream=cue-initial"
        first = model.exact_rms_perturbations(self.seed, purpose, 16, 0.20)
        long = model.exact_rms_perturbations(self.seed, purpose, 32, 0.20)
        np.testing.assert_array_equal(first, long[:16])
        np.testing.assert_array_equal(first, model.exact_rms_perturbations(self.seed, purpose, 16, 0.20))
        with self.assertRaisesRegex(model.MultiwellError, "forbidden factor"):
            model.rng_for(self.seed, "target=3/arm=bad/stream=noise")
        with self.assertRaisesRegex(model.MultiwellError, "forbidden factor"):
            model.rng_for(self.seed, "target=3/outcome=bad/stream=noise")
        with self.assertRaisesRegex(model.MultiwellError, "forbidden factor"):
            model.rng_for(self.seed, "prefix=4/target=3/stream=noise")

    def test_append_streams_are_byte_paired_across_prefixes(self) -> None:
        carrier4 = model.Carrier("product", model.MemoryBank.prefix(4))
        carrier5 = model.Carrier("product", model.MemoryBank.prefix(5))
        deadline = __import__("time").monotonic() + 30.0
        rows = runner.run_scenario_batch(
            (self.seed,),
            {
                "p4": {
                    "carrier": carrier4,
                    "cue": True,
                    "scores": (1, 2, 3, 4),
                    "targets": (1,),
                },
                "p5": {
                    "carrier": carrier5,
                    "cue": True,
                    "scores": (1, 2, 3, 4, 5),
                    "targets": (1,),
                },
            },
            direct_duration=0.02,
            cue_duration=0.02,
            withdrawal_duration=0.02,
            dt=model.DT,
            replicates=16,
            deadline=deadline,
        )
        p4 = rows["p4"][str(self.seed)]["cells"]["1"]
        p5 = rows["p5"][str(self.seed)]["cells"]["1"]
        self.assertEqual(
            p4["direct"]["perturbation_sha256"],
            p5["direct"]["perturbation_sha256"],
        )
        p4_perturb = np.concatenate(
            [
                model.exact_rms_perturbations(
                    self.seed,
                    f"target=1/distractor={distractor}/stream=cue-initial",
                    1,
                    0.10,
                )
                for distractor in (2, 3, 4)
            ]
        )
        p5_existing = np.concatenate(
            [
                model.exact_rms_perturbations(
                    self.seed,
                    f"target=1/distractor={distractor}/stream=cue-initial",
                    1,
                    0.10,
                )
                for distractor in (2, 3, 4)
            ]
        )
        np.testing.assert_array_equal(p4_perturb, p5_existing)

    def test_gauge_invariance_and_tie_rejection(self) -> None:
        target = model.harmonic_state(2)
        shifted = model.wrap(target + 1.234)
        self.assertLess(float(model.relational_error(shifted, target)), 1e-14)
        self.assertLess(float(model.output_error(shifted, target)), 1e-14)
        correct, error = model.classify_modes(
            target,
            (2, 2),
            output_only=False,
            requested=2,
        )
        self.assertFalse(bool(correct))
        self.assertLess(float(error), 1e-14)
        correct, _ = model.classify_modes(
            target,
            model.STORED_ADDRESSES,
            output_only=False,
            requested=2,
        )
        self.assertTrue(bool(correct))

    def test_small_synthetic_direct_return_and_energy_monotonicity(self) -> None:
        carrier = model.Carrier("product", model.MemoryBank.prefix(3))
        target = model.harmonic_state(2)
        perturb = model.exact_rms_perturbations(
            self.seed, "target=2/stream=micro-initial", 4, 0.02
        )
        initial = model.wrap(target[None, :] + perturb)
        before = model.carrier_energy(initial, carrier)
        terminal = model.evolve_rk4(initial, carrier, duration=0.20)
        after = model.carrier_energy(terminal, carrier)
        self.assertTrue(np.all(after < before))
        self.assertLess(
            float(np.median(model.relational_error(terminal, target))),
            float(np.median(model.relational_error(initial, target))),
        )

    def test_terminal_classifier_precedence(self) -> None:
        keys = (
            "append_retention",
            "cue_withdrawal",
            "direct_return",
            "nonerasure",
            "source_capture",
            "specificity",
            "transverse_margin",
        )
        passed_controls = {
            "both_failed": False,
            "evaluated": True,
            "overwrite_passed": True,
            "scramble_full_stack_passed": False,
            "scramble_passed": True,
        }
        unit = {
            "hard_control_diagnostics": passed_controls,
            "predicates": {key: True for key in keys},
        }
        self.assertEqual(
            runner.classify([unit]), "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL"
        )
        expected = (
            ("nonerasure", "MULTIWELL_NONERASURE_FAILURE"),
            ("transverse_margin", "STATIONARY_WITHOUT_TRANSVERSE_MARGIN"),
            ("direct_return", "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN"),
            ("source_capture", "SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE"),
            ("cue_withdrawal", "SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL"),
            ("append_retention", "SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED"),
            ("specificity", "SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC"),
        )
        for key, token in expected:
            row = {
                "hard_control_diagnostics": passed_controls,
                "predicates": {name: True for name in keys},
            }
            row["predicates"][key] = False
            self.assertEqual(runner.classify([row]), token)
        overwrite_failed = {**passed_controls, "overwrite_passed": False}
        scramble_failed = {
            **passed_controls,
            "scramble_full_stack_passed": True,
            "scramble_passed": False,
        }
        both_failed = {
            **scramble_failed,
            "both_failed": True,
            "overwrite_passed": False,
        }
        self.assertEqual(
            runner.classify([{**unit, "hard_control_diagnostics": both_failed}]),
            "MULTIWELL_BOTH_HARD_CONTROLS_FAILED",
        )
        self.assertEqual(
            runner.classify(
                [{**unit, "hard_control_diagnostics": overwrite_failed}]
            ),
            "MULTIWELL_OVERWRITE_CONTROL_FAILED",
        )
        self.assertEqual(
            runner.classify(
                [{**unit, "hard_control_diagnostics": scramble_failed}]
            ),
            "MULTIWELL_SCRAMBLE_CONTROL_FAILED",
        )

    def test_short_full_control_assembly_recomputes_fail_closed(self) -> None:
        units = runner.run_units_batched(
            (self.seed,),
            direct_duration=0.02,
            cue_duration=0.02,
            withdrawal_duration=0.02,
            dt=model.DT,
            replicates=16,
            deadline=__import__("time").monotonic() + 60.0,
            include_controls=True,
        )
        self.assertEqual(len(units), 1)
        controls = units[0]["controls"]
        self.assertEqual(
            set(controls),
            {
                "additive_pairwise",
                "edge_label_scramble",
                "nested_ep",
                "overwrite",
                "supported_oracle",
                "unwritten",
            },
        )
        recomputed = validate_results.recompute_evidence(units, governed=True)
        self.assertEqual(recomputed["terminal_token"], runner.classify(units))
        self.assertEqual(
            recomputed["hard_control_diagnostics"],
            {
                "both_failed": (
                    not controls["overwrite"]["passed"]
                    and controls["edge_label_scramble"]["full_stack_passed"]
                ),
                "evaluated": True,
                "overwrite_passed": controls["overwrite"]["passed"],
                "scramble_full_stack_passed": controls[
                    "edge_label_scramble"
                ]["full_stack_passed"],
                "scramble_passed": not controls["edge_label_scramble"][
                    "full_stack_passed"
                ],
            },
        )
        self.assertIs(
            recomputed["predicates"]["specificity"],
            controls["unwritten"]["passed"],
        )

        hostile: list[tuple[str, list[dict[str, object]], str]] = []
        missing_controls = deepcopy(units)
        missing_controls[0]["controls"] = {}
        missing_controls[0]["predicates"]["specificity"] = True
        hostile.append(("missing-controls", missing_controls, "six-control census"))

        bad_count = deepcopy(units)
        bad_count[0]["prefixes"]["5"]["dynamic"]["cells"]["1"]["direct"][
            "correct"
        ] = 17
        hostile.append(("direct-count", bad_count, "correct-count range"))

        bad_distractors = deepcopy(units)
        bad_distractors[0]["prefixes"]["5"]["dynamic"]["cells"]["1"][
            "cue_withdrawal"
        ]["per_distractor_perturbation_sha256"].pop("2")
        hostile.append(("cue-distractors", bad_distractors, "distractor-key census"))

        bad_structural = deepcopy(units)
        bad_structural[0]["prefixes"]["3"]["structural"]["cells"]["2"][
            "transverse_min_eigenvalue"
        ] += 0.01
        hostile.append(("structural", bad_structural, "structural metric recomputation"))

        typed_structural = deepcopy(units)
        typed_structural[0]["prefixes"]["1"]["structural"]["cells"]["1"][
            "energy_abs"
        ] = False
        hostile.append(
            (
                "structural-type",
                typed_structural,
                "structural metric recomputation",
            )
        )

        bad_rng = deepcopy(units)
        bad_rng[0]["prefixes"]["5"]["dynamic"]["cells"]["1"]["direct"][
            "perturbation_sha256"
        ] = "0" * 64
        hostile.append(("rng-digest", bad_rng, "direct RNG digest"))

        bad_hard_control = deepcopy(units)
        bad_hard_control[0]["hard_control_diagnostics"][
            "overwrite_passed"
        ] = not bad_hard_control[0]["hard_control_diagnostics"][
            "overwrite_passed"
        ]
        hostile.append(
            (
                "hard-control-diagnostic",
                bad_hard_control,
                "hard-control diagnostic projection",
            )
        )

        for label, mutant, message in hostile:
            with self.subTest(label=label), self.assertRaisesRegex(
                model.MultiwellError, message
            ):
                validate_results.recompute_evidence(mutant, governed=True)
            with self.subTest(publisher_label=label), self.assertRaisesRegex(
                publisher.PublicationError, "numeric evidence does not recompute"
            ):
                publisher._validate_nursery_multiwell_v2_numeric_projection(
                    ROOT, {"units": mutant}, {}, "INVALID_ASSAY"
                )

    def test_bulk_payload_keys_are_rejected(self) -> None:
        self.assertEqual(
            validate_results._forbidden_key({"nested": {"trajectories": []}}),
            "trajectories",
        )
        self.assertIsNone(validate_results._forbidden_key({"compact": [1.0, 2.0]}))


class SyntheticRunnerTests(unittest.TestCase):
    def test_synthetic_runner_emits_only_compact_two_file_source_check(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "synthetic-result"
            command = [
                str(ROOT / "experiments/lm_core/run_exact_python.sh"),
                str(HERE / "runner.py"),
                "--mode",
                "synthetic",
                "--out-dir",
                str(out),
            ]
            completed = subprocess.run(
                command,
                cwd=ROOT,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=120,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(sorted(path.name for path in out.iterdir()), [
                "EXPERIMENT_JOURNAL.md",
                "result.json",
            ])
            result = validate_results.validate_result(out / "result.json", governed=False)
            expected_stdout = (
                json.dumps(
                    {
                        "result_bytes": (out / "result.json").stat().st_size,
                        "result_sha256": runner.sha256_file(out / "result.json"),
                        "terminal_token": result["terminal_token"],
                    },
                    sort_keys=True,
                )
                + "\n"
            )
            self.assertEqual(completed.stdout, expected_stdout)
            self.assertEqual(result["configuration"]["seeds"], [990207])
            self.assertLess(sum(path.stat().st_size for path in out.iterdir()), 5_000_000)
            self.assertNotIn("trajectories", (out / "result.json").read_text())

            guard_tamper = json.loads(json.dumps(result))
            guard_tamper["source_guards"]["structural_census"][0][
                "transverse_min_eigenvalue"
            ] += 0.01
            result_path = out / "result.json"
            result_path.chmod(0o600)
            result_path.write_bytes(model.stable_json_bytes(guard_tamper))
            result_path.chmod(0o444)
            with self.assertRaisesRegex(model.MultiwellError, "source-guard receipt"):
                validate_results.validate_result(result_path, governed=False)

            predicate_tamper = json.loads(json.dumps(result))
            predicate_tamper["units"][0]["predicates"]["direct_return"] = not predicate_tamper[
                "units"
            ][0]["predicates"]["direct_return"]
            with self.assertRaisesRegex(model.MultiwellError, "predicate projection"):
                validate_results.recompute_evidence(
                    predicate_tamper["units"], governed=False
                )

            numeric_tamper = json.loads(json.dumps(result))
            numeric_tamper["units"][0]["prefixes"]["1"]["dynamic"]["cells"]["1"][
                "direct"
            ]["fidelity"] = 0.123
            with self.assertRaisesRegex(model.MultiwellError, "fidelity arithmetic"):
                validate_results.recompute_evidence(
                    numeric_tamper["units"], governed=False
                )
            with self.assertRaisesRegex(
                publisher.PublicationError, "numeric evidence does not recompute"
            ):
                publisher._validate_nursery_multiwell_v2_numeric_projection(
                    ROOT,
                    numeric_tamper,
                    numeric_tamper["summary"]["predicates"],
                    numeric_tamper["terminal_token"],
                )


if __name__ == "__main__":
    unittest.main()
