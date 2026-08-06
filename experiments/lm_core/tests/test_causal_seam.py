"""Tests for the online causal substrate seam (prereg v2 + v2.1 + A4).

Development lane.  These tests demonstrate harness, grammar and replay
behaviour; they grant no claim, capability credit, rung credit, or
evidence-ledger entry.

Every fixture here uses a BURNED seed (1729 / 20260805 / 104729).  The scoring
seeds 271828 / 3141593 / 6180340 belong to the frozen cohort and are never run
from a test.
"""

from __future__ import annotations

import copy
import json
import math
import secrets
import sys
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
LM_CORE = HERE.parents[0]
sys.path.insert(0, str(LM_CORE))
sys.path.insert(0, str(HERE))

from adapters import causal_cohort_runner as runner  # noqa: E402
from adapters import u1_causal_seam, u1_substrate_seam  # noqa: E402
from adapters.u1_body import runtime_drift  # noqa: E402
from adapters.u1_causal_replay import two_stage_replay  # noqa: E402
from causal_trace_walker import inspect as walk  # noqa: E402  (independent walker)
from rig import (  # noqa: E402
    CAUSAL_BACKEND,
    KeyedRNGFactory,
    LivingMindRig,
    RigConfig,
    RigError,
    SUBSTRATE_BACKEND,
    SUBSTRATE_COUPLING_KEY,
    SUBSTRATE_STEP_KEY,
    load_architecture,
    validate_record,
)


BURNED_SEED = 1729
FIXTURE_STEPS = 30


def causal_config(**overrides: object) -> RigConfig:
    values: dict[str, object] = {
        "root_seed": BURNED_SEED,
        "enabled_organs": ("BODY",),
        "steps": 1,
        "arm": "causal_seam_test",
        "body_backend": CAUSAL_BACKEND,
        "substrate_nodes": 8,
        "substrate_step_size": 0.01,
        "substrate_step_count": FIXTURE_STEPS,
        "substrate_direction": "descend",
        "substrate_allow_unstable_step": False,
    }
    values.update(overrides)
    return RigConfig(**values)  # type: ignore[arg-type]


def causal_record(**overrides: object) -> dict:
    return LivingMindRig(
        causal_config(**overrides), process_nonce=secrets.token_hex(32)
    ).run()


def writes(record: dict, key: str) -> list[dict]:
    return [
        event
        for event in record["events"]
        if event["kind"] == "state_write" and event["state_key"] == key
    ]


class GrammarTests(unittest.TestCase):
    def test_the_frozen_a4_grammar_is_what_the_seam_emits(self) -> None:
        record = causal_record()
        validate_record(record)
        events = record["events"]
        self.assertEqual(len(events), 2 + 3 * FIXTURE_STEPS)
        self.assertEqual(events[0]["state_key"], SUBSTRATE_COUPLING_KEY)
        self.assertEqual(events[0]["kind"], "state_write")
        self.assertEqual(events[0]["data_parents"], [])
        self.assertEqual(events[1]["state_key"], SUBSTRATE_STEP_KEY)
        self.assertEqual(events[1]["payload"]["value"]["step_index"], 0)
        self.assertEqual(events[1]["data_parents"], [])
        for step in range(1, FIXTURE_STEPS + 1):
            base = 2 + 3 * (step - 1)
            self.assertEqual(events[base]["kind"], "state_read")
            self.assertEqual(events[base]["state_key"], f"BODY.{SUBSTRATE_STEP_KEY}")
            self.assertEqual(events[base + 1]["kind"], "state_read")
            self.assertEqual(events[base + 1]["state_key"], f"BODY.{SUBSTRATE_COUPLING_KEY}")
            write = events[base + 2]
            self.assertEqual(write["kind"], "state_write")
            self.assertEqual(write["payload"]["value"]["step_index"], step)
            self.assertEqual(
                sorted(parent["role"] for parent in write["data_parents"]),
                ["coupling", "previous_state"],
            )

    def test_every_successor_is_parented_on_its_immediate_predecessor(self) -> None:
        record = causal_record()
        by_id = {event["event_id"]: event for event in record["events"]}
        step_writes = writes(record, SUBSTRATE_STEP_KEY)
        coupling_write = writes(record, SUBSTRATE_COUPLING_KEY)[0]
        for index in range(1, len(step_writes)):
            parents = {
                parent["role"]: parent["read_event_id"]
                for parent in step_writes[index]["data_parents"]
            }
            previous_read = by_id[parents["previous_state"]]
            coupling_read = by_id[parents["coupling"]]
            self.assertEqual(
                previous_read["payload"]["source_write_event_id"],
                step_writes[index - 1]["event_id"],
            )
            self.assertEqual(
                coupling_read["payload"]["source_write_event_id"],
                coupling_write["event_id"],
            )

    def test_the_step_rule_is_still_exactly_the_foundation_drift(self) -> None:
        record = causal_record()
        coupling_cell = writes(record, SUBSTRATE_COUPLING_KEY)[0]["payload"]["value"]
        matrix = coupling_cell["runtime_coupling"]
        step_values = [write["payload"]["value"] for write in writes(record, SUBSTRATE_STEP_KEY)]
        start = np.asarray(step_values[0]["phase"], dtype=np.float64)
        expected = start + coupling_cell["step_size"] * runtime_drift(start, matrix)
        np.testing.assert_array_equal(
            np.asarray(step_values[1]["phase"], dtype=np.float64), expected
        )

    def test_the_walker_passes_a_genuine_run_and_fails_a_transcribed_one(self) -> None:
        genuine = walk({"rig_record": causal_record()})
        self.assertTrue(genuine["passed"], genuine)
        self.assertEqual(genuine["counts"]["predecessor_reads"], FIXTURE_STEPS)
        self.assertEqual(genuine["counts"]["coupling_reads"], FIXTURE_STEPS)
        transcribed = LivingMindRig(
            RigConfig(
                root_seed=BURNED_SEED,
                enabled_organs=("BODY",),
                steps=1,
                arm="causal_seam_test",
                body_backend=SUBSTRATE_BACKEND,
                substrate_nodes=8,
                substrate_step_size=0.01,
                substrate_step_count=FIXTURE_STEPS,
                substrate_direction="descend",
            ),
            process_nonce=secrets.token_hex(32),
        ).run()
        self.assertEqual(
            sum(1 for event in transcribed["events"] if event["kind"] == "state_read"), 0
        )
        verdict = walk({"rig_record": transcribed})
        self.assertFalse(verdict["passed"])

    def test_the_walker_shares_no_code_with_the_seam(self) -> None:
        source = (HERE / "causal_trace_walker.py").read_text(encoding="utf-8")
        for forbidden in ("from rig", "import rig", "u1_causal_seam", "u1_causal_replay"):
            self.assertNotIn(forbidden, source, forbidden)

    def test_the_two_seams_agree_on_the_registered_directions(self) -> None:
        self.assertEqual(u1_causal_seam.DIRECTIONS, u1_substrate_seam.DIRECTIONS)


class ReplayTests(unittest.TestCase):
    def test_a_genuine_record_survives_two_stage_replay(self) -> None:
        verdict = two_stage_replay(causal_record())
        self.assertTrue(verdict["accepted"], verdict)
        self.assertIsNone(verdict["rejected_at_stage"])

    def test_every_resealed_forgery_is_rejected(self) -> None:
        record = causal_record()
        other = u1_causal_seam.derive_instance(
            rng_factory=KeyedRNGFactory(104729),
            organ="BODY",
            arm="causal_seam_test",
            episode=0,
            replicate=0,
            component="C0",
            nodes=8,
        )
        other_coupling = [
            [float(item) for item in row] for row in other["runtime_coupling"].tolist()
        ]
        cases = {
            "F-a": (runner.forge_altered_energy(record, 15), None),
            "F-b": (runner.forge_deleted_step(record, 15), None),
            "F-c": (runner.forge_swapped_seed(record, 104729), 1),
            "F-d": (runner.forge_swapped_coupling(record, other_coupling), 1),
            "F-e": (runner.forge_non_euler(record), 2),
            "F-f": (runner.forge_rewired_parents(record, 20), 2),
        }
        for name, (mutant, expected_stage) in cases.items():
            with self.subTest(forgery=name):
                # A forgery that fails on a stale digest proves nothing: each
                # mutant must first survive the rig's structural validation.
                validate_record(mutant)
                verdict = two_stage_replay(mutant)
                self.assertFalse(verdict["accepted"], name)
                if expected_stage is not None:
                    self.assertEqual(verdict["rejected_at_stage"], expected_stage, name)

    def test_the_non_euler_forgery_is_plausible_before_it_is_caught(self) -> None:
        forged = runner.forge_non_euler(causal_record())
        _, steps = runner.extract(forged)
        self.assertTrue(runner.energy_deltas(steps)["non_increasing_every_step"])
        self.assertTrue(walk({"rig_record": forged})["passed"])
        verdict = two_stage_replay(forged)
        self.assertFalse(verdict["accepted"])
        self.assertEqual(verdict["detail"]["step_index"], 1)

    def test_replay_refuses_a_transcribed_record(self) -> None:
        transcribed = LivingMindRig(
            RigConfig(
                root_seed=BURNED_SEED,
                enabled_organs=("BODY",),
                steps=1,
                arm="causal_seam_test",
                body_backend=SUBSTRATE_BACKEND,
                substrate_nodes=8,
                substrate_step_size=0.01,
                substrate_step_count=FIXTURE_STEPS,
                substrate_direction="descend",
            )
        ).run()
        verdict = two_stage_replay(transcribed)
        self.assertFalse(verdict["accepted"])
        self.assertEqual(verdict["rejected_at_stage"], 1)


class DeterminismAndCustodyTests(unittest.TestCase):
    def test_the_trajectory_digest_excludes_the_nonce_but_the_record_digest_does_not(
        self,
    ) -> None:
        first = causal_record()
        second = causal_record()
        self.assertNotEqual(first["process_nonce"], second["process_nonce"])
        self.assertNotEqual(first["record_sha256"], second["record_sha256"])
        self.assertEqual(
            runner.trajectory_sha256_of(first), runner.trajectory_sha256_of(second)
        )

    def test_a_second_claimant_of_the_same_run_is_refused(self) -> None:
        key = "unittest" + secrets.token_hex(4)
        with runner.OwnershipClaim(key, "a" * 64) as claim:
            self.assertTrue(claim.path.exists())
            with self.assertRaises(runner.OwnershipRefused):
                with runner.OwnershipClaim(key, "b" * 64):
                    pass
        self.assertFalse(claim.path.exists())

    def test_the_causal_seam_refuses_to_run_unidentified(self) -> None:
        with self.assertRaisesRegex(RigError, "process nonce"):
            LivingMindRig(causal_config())

    def test_a_record_without_a_nonce_is_refused_by_validation(self) -> None:
        record = causal_record()
        stripped = copy.deepcopy(record)
        stripped["process_nonce"] = None
        with self.assertRaises(RigError):
            validate_record(stripped)


class FailClosedTests(unittest.TestCase):
    def test_isolated_unit_and_single_episode_are_required(self) -> None:
        known = {organ["id"] for organ in load_architecture()[0]["organs"]}
        with self.assertRaisesRegex(RigError, "ISOLATED_UNIT_REQUIRED"):
            causal_config(enabled_organs=("BODY", "RETENTION")).normalized(known)
        with self.assertRaisesRegex(RigError, "SINGLE_EPISODE_REQUIRED"):
            causal_config(steps=2).normalized(known)

    def test_an_unstable_step_still_needs_the_explicit_flag(self) -> None:
        with self.assertRaisesRegex(RigError, "SUBSTRATE_SEAM_REFUSED"):
            causal_record(substrate_step_size=2.5)
        record = causal_record(substrate_step_size=2.5, substrate_allow_unstable_step=True)
        cell = writes(record, SUBSTRATE_COUPLING_KEY)[0]["payload"]["value"]
        self.assertGreater(cell["step_size"], cell["max_stable_step"])

    def test_the_ascent_control_violates_exact_monotonicity(self) -> None:
        descend = runner.energy_deltas(
            [write["payload"]["value"] for write in writes(causal_record(), SUBSTRATE_STEP_KEY)]
        )
        ascend = runner.energy_deltas(
            [
                write["payload"]["value"]
                for write in writes(
                    causal_record(substrate_direction="ascend"), SUBSTRATE_STEP_KEY
                )
            ]
        )
        self.assertEqual(descend["positive_delta_count"], 0)
        self.assertGreater(ascend["positive_delta_count"], 0)

    def test_forged_coupling_cells_fail_closed(self) -> None:
        record = causal_record()
        cell = copy.deepcopy(writes(record, SUBSTRATE_COUPLING_KEY)[0]["payload"]["value"])
        forgeries = [
            {**cell, "verdict": "PASS"},
            {**cell, "runtime_coupling_sha256": "0" * 64},
            {**cell, "initial_phase_sha256": "0" * 64},
        ]
        asymmetric = copy.deepcopy(cell)
        asymmetric["runtime_coupling"][0][1] += 1.0
        asymmetric["runtime_coupling_sha256"] = u1_causal_seam.float_matrix_sha256(
            asymmetric["runtime_coupling"]
        )
        forgeries.append(asymmetric)
        negative = copy.deepcopy(cell)
        negative["runtime_coupling"][0][1] = -1.0
        negative["runtime_coupling"][1][0] = -1.0
        negative["runtime_coupling_sha256"] = u1_causal_seam.float_matrix_sha256(
            negative["runtime_coupling"]
        )
        forgeries.append(negative)
        nonzero_diagonal = copy.deepcopy(cell)
        nonzero_diagonal["runtime_coupling"][0][0] = 0.5
        nonzero_diagonal["runtime_coupling_sha256"] = u1_causal_seam.float_matrix_sha256(
            nonzero_diagonal["runtime_coupling"]
        )
        forgeries.append(nonzero_diagonal)
        mutant_base = copy.deepcopy(record)
        for forgery in forgeries:
            mutant = copy.deepcopy(mutant_base)
            for event in mutant["events"]:
                if event["state_key"] == SUBSTRATE_COUPLING_KEY:
                    event["payload"]["value"] = forgery
                    break
            with self.subTest(forgery=sorted(set(forgery) - set(cell)) or "value"):
                with self.assertRaises(RigError):
                    runner.reseal_full(mutant)
                    validate_record(mutant)

    def test_input_discipline_is_inherited_unweakened(self) -> None:
        from adapters.u1_body import U1FormulaError

        self.assertTrue(issubclass(u1_causal_seam.CausalSeamError, U1FormulaError))
        for bad in (True, False, math.inf, math.nan, "0.01", None, 2**53 + 1):
            with self.subTest(bad=repr(bad)), self.assertRaises(u1_causal_seam.CausalSeamError):
                u1_causal_seam.strict_float64_scalar(bad, label="step_size")
        # A non-positive step is refused by the seam, not by the scalar reader.
        for bad in (0.0, -0.01):
            with self.subTest(bad=repr(bad)), self.assertRaises(RigError):
                causal_record(substrate_step_size=bad)
        for bad in (0, -1, True, 1.0, "2", None):
            with self.subTest(bad=repr(bad)), self.assertRaises(u1_causal_seam.CausalSeamError):
                u1_causal_seam.strict_step_count(bad)
        for bad in ("none", "DESCEND", "", 0, None):
            with self.subTest(bad=repr(bad)), self.assertRaises(u1_causal_seam.CausalSeamError):
                u1_causal_seam.strict_direction(bad)


class CommittedResultsTests(unittest.TestCase):
    """Every quoted number must be re-derivable from the committed result file."""

    def setUp(self) -> None:
        self.path = LM_CORE / "dev" / "substrate_seam_v2_results.json"
        if not self.path.exists():
            self.skipTest("the causal cohort has not been run")
        self.results = json.loads(self.path.read_text(encoding="utf-8"))

    def test_the_results_bind_the_committed_preregistration_chain(self) -> None:
        import hashlib

        bound = {item["path"]: item["sha256"] for item in self.results["prereg"]}
        self.assertEqual(len(bound), 3)
        for path, digest in bound.items():
            actual = hashlib.sha256((LM_CORE.parents[1] / path).read_bytes()).hexdigest()
            self.assertEqual(actual, digest, path)

    def test_the_scoring_seeds_are_the_frozen_disjoint_cohort(self) -> None:
        frozen = self.results["frozen_parameters"]
        self.assertEqual(frozen["scoring_seeds"], [271828, 3141593, 6180340])
        self.assertEqual(frozen["burned_seeds_never_scored"], [1729, 20260805, 104729])
        self.assertFalse(
            set(frozen["scoring_seeds"]) & set(frozen["burned_seeds_never_scored"])
        )
        for case in self.results["scoring_runs"]:
            self.assertIn(case["root_seed"], frozen["scoring_seeds"])
            self.assertEqual(case["config"]["substrate_step_size"], 0.01)
            self.assertEqual(case["config"]["substrate_step_count"], 1200)
            self.assertEqual(case["config"]["substrate_nodes"], 8)

    def test_the_verdicts_follow_from_the_recorded_numbers(self) -> None:
        scoring = self.results["scoring_runs"]
        self.assertEqual(len(scoring), 3)
        verdicts = self.results["verdicts"]
        self.assertEqual(
            verdicts["T1_energy_non_increasing_exact_float64"],
            all(case["energy_deltas"]["positive_delta_count"] == 0 for case in scoring),
        )
        self.assertEqual(
            verdicts["T2_final_gradient_norm_at_or_below_1e-8"],
            all(case["final_gradient_norm"] <= 1e-8 for case in scoring),
        )
        self.assertEqual(
            verdicts["T3_trajectory_sha256_reproduced_by_fresh_process"],
            all(
                case["T3_fresh_process"]["trajectory_sha256"] == case["trajectory_sha256"]
                for case in scoring
            ),
        )
        self.assertEqual(
            verdicts["T4_every_resealed_forgery_rejected"],
            all(case["rejected"] for case in self.results["forgeries"]),
        )
        self.assertEqual(
            verdicts["NC_dynamics_negative_controls_violate_T1"],
            all(
                case["energy_deltas"]["positive_delta_count"] > 0
                for case in self.results["negative_controls"]
            ),
        )
        for case in scoring:
            self.assertEqual(case["event_count"], 2 + 3 * 1200)

    def test_the_outcome_ceiling_is_never_exceeded(self) -> None:
        self.assertEqual(
            self.results["authority"], "development_only_no_claim_or_rung_credit"
        )
        self.assertIn(self.results["outcome"], {"development_demonstration", "not_demonstrated"})
        self.assertIn("not_reviewed", self.results["outcome_ceiling"])


if __name__ == "__main__":
    unittest.main()
