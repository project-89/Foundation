"""Tests for the SUBSTRATE (BODY) finite-step dynamics seam.

Development lane.  These tests demonstrate harness and formula behaviour; they
grant no claim, capability credit, rung credit, or evidence-ledger entry.
"""

from __future__ import annotations

import copy
import json
import math
import sys
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

from adapters.u1_body import (  # noqa: E402
    U1FormulaError,
    runtime_drift,
    runtime_to_energy_coupling,
)
from adapters.u1_substrate_seam import (  # noqa: E402
    SEAM_ID,
    SubstrateSeamError,
    gradient_lipschitz_bound,
    integrate,
    max_stable_step,
    seam_identity,
    strict_float64_scalar,
)
from rig import (  # noqa: E402
    ADAPTER_GENERATION,
    LivingMindRig,
    OwnedState,
    REGISTRY_PATH,
    RigConfig,
    RigError,
    SUBSTRATE_BACKEND,
    SUBSTRATE_PLAN_KEY,
    SUBSTRATE_STEP_KEY,
    canonical_bytes,
    load_architecture,
    load_json,
    sha256_bytes,
    validate_mechanism_registry,
    validate_record,
)


DEV = HERE / "dev"
RESULTS_PATH = DEV / "substrate_seam_results.json"
MONOTONICITY_RELATIVE_TOLERANCE = 1e-12
FINAL_GRADIENT_NORM_MAX = 1e-8

TWO_SITE_COUPLING = [[0.0, 2.0], [2.0, 0.0]]
TWO_SITE_PHASE = [math.pi / 2.0, 0.0]


def seam_config(**overrides: object) -> RigConfig:
    values: dict[str, object] = {
        "root_seed": 1729,
        "enabled_organs": ("BODY",),
        "steps": 1,
        "arm": "substrate_seam_test",
        "body_backend": SUBSTRATE_BACKEND,
        "substrate_nodes": 6,
        "substrate_step_size": 0.01,
        "substrate_step_count": 8,
        "substrate_direction": "descend",
        "substrate_allow_unstable_step": False,
    }
    values.update(overrides)
    return RigConfig(**values)  # type: ignore[arg-type]


def substrate_events(record: dict, key: str) -> list[dict]:
    return [
        event["payload"]["value"]
        for event in record["events"]
        if event["kind"] == "state_write" and event["state_key"] == key
    ]


def reseal(record: dict) -> None:
    trace_core = {
        "run_id": record["run_id"],
        "architecture": record["architecture"],
        "config": record["config"],
        "implementation": record["implementation"],
        "state": record["state"],
        "read_grants": record["read_grants"],
        "events": record["events"],
    }
    record["trace_sha256"] = sha256_bytes(canonical_bytes(trace_core))
    envelope = {key: value for key, value in record.items() if key != "record_sha256"}
    record["record_sha256"] = sha256_bytes(canonical_bytes(envelope))


class StepRuleTests(unittest.TestCase):
    def test_step_rule_is_exactly_the_foundation_drift(self) -> None:
        step = 0.01
        run = integrate(
            phase=TWO_SITE_PHASE,
            runtime_coupling=TWO_SITE_COUPLING,
            step_size=step,
            step_count=1,
            direction="descend",
        )
        drift = runtime_drift(TWO_SITE_PHASE, TWO_SITE_COUPLING)
        expected = np.asarray(TWO_SITE_PHASE, dtype=np.float64) + step * drift
        np.testing.assert_array_equal(np.asarray(run["steps"][1]["phase"]), expected)
        self.assertEqual(run["seam_id"], SEAM_ID)
        self.assertEqual(seam_identity()["seam_id"], SEAM_ID)

    def test_ascend_is_the_exact_mirror_of_descend(self) -> None:
        common = {
            "phase": TWO_SITE_PHASE,
            "runtime_coupling": TWO_SITE_COUPLING,
            "step_size": 0.01,
            "step_count": 1,
        }
        down = integrate(direction="descend", **common)
        up = integrate(direction="ascend", **common)
        base = np.asarray(TWO_SITE_PHASE, dtype=np.float64)
        np.testing.assert_array_equal(
            np.asarray(down["steps"][1]["phase"]) - base,
            base - np.asarray(up["steps"][1]["phase"]),
        )

    def test_first_step_energy_and_gradient_match_direct_evaluation(self) -> None:
        run = integrate(
            phase=TWO_SITE_PHASE,
            runtime_coupling=TWO_SITE_COUPLING,
            step_size=0.01,
            step_count=1,
        )
        energy_coupling = runtime_to_energy_coupling(TWO_SITE_COUPLING, 2)
        from adapters.u1_body import kuramoto_energy, kuramoto_gradient

        self.assertEqual(
            run["steps"][0]["energy"], kuramoto_energy(TWO_SITE_PHASE, energy_coupling)
        )
        gradient = kuramoto_gradient(TWO_SITE_PHASE, energy_coupling)
        self.assertEqual(
            run["steps"][0]["gradient_norm"],
            float(np.sqrt(np.sum(gradient * gradient, dtype=np.float64))),
        )

    def test_lipschitz_bound_is_the_foundation_constant(self) -> None:
        bound = gradient_lipschitz_bound(TWO_SITE_COUPLING, 2)
        self.assertEqual(bound, math.sqrt(2.0) * 4.0)
        self.assertEqual(max_stable_step(bound), 1.0 / bound)
        # The diagonal never enters: ||e_i - e_i|| = 0 in Foundation's constant.
        with_diagonal = [[7.0, 2.0], [2.0, 7.0]]
        self.assertEqual(gradient_lipschitz_bound(with_diagonal, 2), bound)


class FailClosedTests(unittest.TestCase):
    def base(self, **overrides: object) -> dict[str, object]:
        values: dict[str, object] = {
            "phase": TWO_SITE_PHASE,
            "runtime_coupling": TWO_SITE_COUPLING,
            "step_size": 0.01,
            "step_count": 2,
        }
        values.update(overrides)
        return values

    def test_step_above_the_stability_bound_is_refused_without_the_flag(self) -> None:
        bound = max_stable_step(gradient_lipschitz_bound(TWO_SITE_COUPLING, 2))
        with self.assertRaisesRegex(SubstrateSeamError, "stability bound"):
            integrate(**self.base(step_size=bound * 2.0))
        run = integrate(**self.base(step_size=bound * 2.0, allow_unstable_step=True))
        self.assertEqual(run["step_size"], bound * 2.0)
        self.assertTrue(run["allow_unstable_step"])

    def test_step_size_discipline(self) -> None:
        for bad in (
            True,
            False,
            0.0,
            -0.01,
            math.inf,
            math.nan,
            "0.01",
            None,
            np.longdouble(0.01) if np.longdouble(0).dtype.itemsize > 8 else 2**53 + 1,
            2**53 + 1,
            np.array([0.01]),
        ):
            with self.subTest(bad=repr(bad)), self.assertRaises(SubstrateSeamError):
                integrate(**self.base(step_size=bad))

    def test_step_count_discipline(self) -> None:
        for bad in (0, -1, True, 1.0, "2", None, np.float64(2.0)):
            with self.subTest(bad=repr(bad)), self.assertRaises(SubstrateSeamError):
                integrate(**self.base(step_count=bad))

    def test_direction_and_flag_discipline(self) -> None:
        for bad in ("none", "DESCEND", "", 0, None):
            with self.subTest(bad=repr(bad)), self.assertRaises(SubstrateSeamError):
                integrate(**self.base(direction=bad))
        for bad in (0, 1, "true", None, np.bool_(True)):
            with self.subTest(bad=repr(bad)), self.assertRaises(SubstrateSeamError):
                integrate(**self.base(allow_unstable_step=bad))

    def test_state_discipline_is_inherited_unweakened(self) -> None:
        # These refusals come from u1_body itself; the seam must not weaken or
        # intercept them, so the raised class stays the adapter's own error.
        self.assertTrue(issubclass(SubstrateSeamError, U1FormulaError))
        cases = (
            {"phase": [math.nan, 0.0]},
            {"phase": [math.inf, 0.0]},
            {"phase": [True, 0.0]},
            {"phase": []},
            {"phase": [[0.0, 1.0], [1.0, 0.0]]},
            {"runtime_coupling": [[0.0, 1.0], [2.0, 0.0]]},
            {"runtime_coupling": [[0.0, -1.0], [-1.0, 0.0]]},
            {"runtime_coupling": [[0.0, math.nan], [math.nan, 0.0]]},
            {"phase": [0.0, 2**53 + 1]},
        )
        for case in cases:
            with self.subTest(case=str(case)), self.assertRaises(U1FormulaError):
                integrate(**self.base(**case))

    def test_zero_coupling_has_no_defined_step_bound(self) -> None:
        with self.assertRaisesRegex(SubstrateSeamError, "bound is zero"):
            integrate(**self.base(runtime_coupling=[[0.0, 0.0], [0.0, 0.0]]))

    def test_strict_scalar_rejects_unrepresentable_integers_and_wide_floats(self) -> None:
        self.assertEqual(strict_float64_scalar(3, label="x"), 3.0)
        with self.assertRaises(SubstrateSeamError):
            strict_float64_scalar(2**53 + 1, label="x")
        with self.assertRaises(SubstrateSeamError):
            strict_float64_scalar(True, label="x")
        if np.longdouble(0).dtype.itemsize > 8:
            with self.assertRaises(SubstrateSeamError):
                strict_float64_scalar(np.longdouble(1.0), label="x")


class RigWiringTests(unittest.TestCase):
    def test_seam_runs_and_the_record_replays(self) -> None:
        record = LivingMindRig(seam_config()).run()
        validate_record(record)
        self.assertEqual(record["implementation"]["adapter_generation"], ADAPTER_GENERATION)
        plans = substrate_events(record, SUBSTRATE_PLAN_KEY)
        steps = substrate_events(record, SUBSTRATE_STEP_KEY)
        self.assertEqual(len(plans), 1)
        self.assertEqual(len(steps), 9)
        self.assertEqual([step["step_index"] for step in steps], list(range(9)))
        self.assertEqual(plans[0]["node_count"], 6)
        self.assertEqual(plans[0]["step_size"], 0.01)
        self.assertLess(plans[0]["step_size"], plans[0]["max_stable_step"])
        self.assertEqual(record["state"]["BODY"][SUBSTRATE_STEP_KEY]["version"], 9)
        for organ, state in record["state"].items():
            if organ != "BODY":
                self.assertEqual(state, {}, organ)

    def test_seam_energy_is_non_increasing_and_the_ascent_control_is_not(self) -> None:
        descend = substrate_events(
            LivingMindRig(seam_config(substrate_step_count=200)).run(), SUBSTRATE_STEP_KEY
        )
        ascend = substrate_events(
            LivingMindRig(
                seam_config(substrate_step_count=200, substrate_direction="ascend")
            ).run(),
            SUBSTRATE_STEP_KEY,
        )

        def violations(steps: list[dict]) -> int:
            count = 0
            for before, after in zip(steps, steps[1:]):
                tolerance = MONOTONICITY_RELATIVE_TOLERANCE * max(
                    1.0, abs(before["energy"]), abs(after["energy"])
                )
                if after["energy"] - before["energy"] > tolerance:
                    count += 1
            return count

        self.assertEqual(violations(descend), 0)
        self.assertGreater(violations(ascend), 0)
        self.assertLess(descend[-1]["gradient_norm"], descend[0]["gradient_norm"])

    def test_seam_is_bit_reproducible(self) -> None:
        config = seam_config()
        self.assertEqual(LivingMindRig(config).run(), LivingMindRig(config).run())

    def test_seam_requires_isolated_unit_mode(self) -> None:
        with self.assertRaisesRegex(RigError, "ISOLATED_UNIT_REQUIRED"):
            seam_config(enabled_organs=("BODY", "RETENTION")).normalized(
                {organ["id"] for organ in load_architecture()[0]["organs"]}
            )

    def test_substrate_parameters_and_backend_must_agree(self) -> None:
        known = {organ["id"] for organ in load_architecture()[0]["organs"]}
        detached = (
            {"substrate_nodes": 6},
            {"substrate_step_size": 0.01},
            {"substrate_step_count": 8},
            {"substrate_direction": "descend"},
            {"substrate_allow_unstable_step": True},
        )
        for values in detached:
            with self.subTest(values=values), self.assertRaisesRegex(RigError, "requires body_backend"):
                RigConfig(
                    root_seed=1, enabled_organs=("BODY",), **values  # type: ignore[arg-type]
                ).normalized(known)
        unset = (
            {"substrate_nodes": 0},
            {"substrate_step_size": 0.0},
            {"substrate_step_count": 0},
            {"substrate_direction": "none"},
            {"substrate_nodes": 1},
            {"substrate_step_size": -1.0},
            {"substrate_step_size": 1},
            {"substrate_nodes": True},
        )
        for values in unset:
            with self.subTest(values=values), self.assertRaises(RigError):
                seam_config(**values).normalized(known)

    def test_unstable_step_requires_the_explicit_flag_through_the_rig(self) -> None:
        with self.assertRaisesRegex(RigError, "SUBSTRATE_SEAM_REFUSED"):
            LivingMindRig(seam_config(substrate_step_size=2.5)).run()
        record = LivingMindRig(
            seam_config(substrate_step_size=2.5, substrate_allow_unstable_step=True)
        ).run()
        plan = substrate_events(record, SUBSTRATE_PLAN_KEY)[0]
        self.assertTrue(plan["allow_unstable_step"])
        self.assertGreater(plan["step_size"], plan["max_stable_step"])

    def test_substrate_state_is_owned_by_body_on_c0_only(self) -> None:
        store = OwnedState(
            ("WORLD", "BODY"),
            run_id="a" * 64,
            allowed_clocks={"C0", "C1"},
            organ_clocks={"WORLD": {"C0"}, "BODY": {"C0", "C1"}},
        )
        value = {
            "episode": 0,
            "clock": "C0",
            "step_index": 0,
            "energy": -1.0,
            "gradient_norm": 0.5,
            "phase": [0.0, 1.0],
        }
        with self.assertRaisesRegex(RigError, "only BODY may own"):
            store.port("WORLD").write(
                key=SUBSTRATE_STEP_KEY, value=value, clock="C0", stream_id="b" * 64
            )
        with self.assertRaisesRegex(RigError, "not registered on C1"):
            store.port("BODY").write(
                key=SUBSTRATE_STEP_KEY,
                value={**value, "clock": "C1"},
                clock="C1",
                stream_id="b" * 64,
            )
        store.port("BODY").write(
            key=SUBSTRATE_STEP_KEY, value=value, clock="C0", stream_id="b" * 64
        )
        self.assertEqual(store._audit_snapshot()["WORLD"], {})

    def test_forged_substrate_values_fail_closed(self) -> None:
        store = OwnedState(
            ("BODY",),
            run_id="a" * 64,
            allowed_clocks={"C0"},
            organ_clocks={"BODY": {"C0"}},
        )
        good = {
            "episode": 0,
            "clock": "C0",
            "step_index": 0,
            "energy": -1.0,
            "gradient_norm": 0.5,
            "phase": [0.0, 1.0],
        }
        forgeries = (
            {**good, "verdict": "PASS"},
            {**good, "energy": math.nan},
            {**good, "energy": 1},
            {**good, "gradient_norm": -1.0},
            {**good, "step_index": -1},
            {**good, "phase": []},
            {**good, "phase": [0.0, "x"]},
            {key: value for key, value in good.items() if key != "energy"},
        )
        for forgery in forgeries:
            with self.subTest(forgery=str(forgery)[:60]), self.assertRaises(RigError):
                store.port("BODY").write(
                    key=SUBSTRATE_STEP_KEY, value=forgery, clock="C0", stream_id="b" * 64
                )
        self.assertEqual(store._audit_snapshot()["BODY"], {})

    def test_resealed_substrate_trace_tampering_is_rejected(self) -> None:
        record = LivingMindRig(seam_config(substrate_step_count=4)).run()
        energy_mutant = copy.deepcopy(record)
        for event in energy_mutant["events"]:
            if event["state_key"] == SUBSTRATE_STEP_KEY and event["payload"]["value"]["step_index"] == 2:
                event["payload"]["value"]["energy"] -= 1.0
                break
        reseal(energy_mutant)
        with self.assertRaises(RigError):
            validate_record(energy_mutant)

        plan_mutant = copy.deepcopy(record)
        for event in plan_mutant["events"]:
            if event["state_key"] == SUBSTRATE_PLAN_KEY:
                event["payload"]["value"]["max_stable_step"] = 1e-9
                core = {key: value for key, value in event.items() if key != "event_id"}
                event["event_id"] = sha256_bytes(canonical_bytes(core))
                break
        reseal(plan_mutant)
        with self.assertRaises(RigError):
            validate_record(plan_mutant)


class RegistryTransitionTests(unittest.TestCase):
    def test_body_holds_the_seam_status_and_stays_unreviewed(self) -> None:
        architecture, identity = load_architecture()
        registry = load_json(REGISTRY_PATH)
        validate_mechanism_registry(architecture, identity, registry)
        body = next(
            record for record in registry["mechanisms"] if record["organ_id"] == "BODY"
        )
        self.assertEqual(body["implementation_status"], "u1_reciprocal_drift_seam")
        # 2026-08-05: the review returned FATAL for the demonstration claim (prereg not
        # committed first; stepping transcribed, not causally traced; fully resealed forged
        # trajectories validate), and this assertion guarded the diagnostic tier against
        # silent re-promotion.
        #
        # 2026-08-06: the replacement experiment the guard demanded was built and run. Its
        # preregistration chain -- SUBSTRATE_SEAM_PREREG_V2.md @ 00ff9fa, the v2.1 amendment
        # @ 00d2870 and the A4 clarification @ 0930d6b -- strictly precedes every number in
        # Git ancestry, the stepping is causally traced (1200 predecessor reads + 1200
        # coupling reads + 1200 parented writes per run, verified by an independent walker),
        # and all six fully resealed forgeries are rejected by two-stage replay. The guard
        # therefore now tracks the LAWFUL transition: it asserts the demonstration tier and,
        # below, that the tier above it is still refused. Moving this line again requires the
        # same thing it required last time -- a preregistered, causally traced experiment.
        self.assertEqual(body["development_status"], "development_demonstration")
        self.assertNotEqual(
            body["development_status"], "post_hoc_development_diagnostic_unpreregistered"
        )
        self.assertTrue(
            body["known_defects"],
            "a development demonstration must still disclose what it does not show",
        )
        self.assertEqual(body["independent_validation"], "not_reviewed")
        self.assertEqual(body["integration_status"], "not_integrated")
        self.assertIs(body["counts_toward_gate"], False)
        self.assertEqual(body["formal_nodes"], [])
        self.assertEqual(body["empirical_artifacts"], [])
        self.assertGreater(len(body["known_defects"]), 1)

    def test_only_body_may_declare_the_seam_and_promotion_still_fails(self) -> None:
        architecture, identity = load_architecture()
        registry = load_json(REGISTRY_PATH)
        stolen = copy.deepcopy(registry)
        for record in stolen["mechanisms"]:
            if record["organ_id"] == "WORLD":
                record["implementation_status"] = "u1_reciprocal_drift_seam"
                record["development_status"] = "development_demonstration"
        with self.assertRaisesRegex(RigError, "only BODY"):
            validate_mechanism_registry(architecture, identity, stolen)

        for key, value in (
            ("independent_validation", "passed"),
            ("integration_status", "integrated"),
            ("counts_toward_gate", True),
            ("counts_toward_gate", 0),
            ("formal_nodes", ["Foundation.Rung0.kuramoto_converges_to_PLMs"]),
            ("empirical_artifacts", ["experiments/lm_core/dev/substrate_seam_results.json"]),
            ("development_status", "validated"),
            ("implementation_status", "production"),
        ):
            mutated = copy.deepcopy(registry)
            for record in mutated["mechanisms"]:
                if record["organ_id"] == "BODY":
                    record[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(RigError):
                validate_mechanism_registry(architecture, identity, mutated)

    def test_noop_organs_cannot_claim_a_development_demonstration(self) -> None:
        architecture, identity = load_architecture()
        registry = copy.deepcopy(load_json(REGISTRY_PATH))
        for record in registry["mechanisms"]:
            if record["organ_id"] == "WORLD":
                record["development_status"] = "development_demonstration"
        with self.assertRaisesRegex(RigError, "no-op scaffold"):
            validate_mechanism_registry(architecture, identity, registry)


class CommittedResultsTests(unittest.TestCase):
    """Every quoted number must be re-derivable from the committed result file."""

    def setUp(self) -> None:
        if not RESULTS_PATH.exists():
            self.skipTest("development results have not been generated")
        self.results = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))

    def test_results_are_internally_consistent_with_their_own_verdicts(self) -> None:
        acceptance = self.results["acceptance_runs"]
        controls = {case["id"]: case for case in self.results["negative_controls"]}
        self.assertEqual(len(acceptance), 3)
        self.assertEqual(sorted(controls), ["NC-A", "NC-B"])

        def violations(steps: list[dict]) -> int:
            count = 0
            for before, after in zip(steps, steps[1:]):
                tolerance = MONOTONICITY_RELATIVE_TOLERANCE * max(
                    1.0, abs(before["energy"]), abs(after["energy"])
                )
                if after["energy"] - before["energy"] > tolerance:
                    count += 1
            return count

        verdicts = self.results["verdicts"]
        self.assertEqual(
            verdicts["T1_energy_non_increasing_every_step"],
            all(violations(case["steps"]) == 0 for case in acceptance),
        )
        self.assertEqual(
            verdicts["T2_final_gradient_norm_below_threshold"],
            all(
                case["steps"][-1]["gradient_norm"] <= FINAL_GRADIENT_NORM_MAX
                for case in acceptance
            ),
        )
        self.assertEqual(
            verdicts["T4_negative_control_NC_A_violates_monotonicity"],
            violations(controls["NC-A"]["steps"]) > 0,
        )
        for case in acceptance:
            self.assertEqual(
                case["record_sha256"], case["same_process_repeat_record_sha256"]
            )
            self.assertEqual(
                case["record_sha256"], case["fresh_process_repeat_record_sha256"]
            )
            self.assertEqual(len(case["steps"]), case["config"]["substrate_step_count"] + 1)
        self.assertEqual(
            self.results["authority"], "development_only_no_claim_or_rung_credit"
        )

    def test_results_bind_the_committed_prereg(self) -> None:
        import hashlib

        prereg = DEV / "SUBSTRATE_SEAM_PREREG.md"
        self.assertEqual(
            self.results["prereg_sha256"],
            hashlib.sha256(prereg.read_bytes()).hexdigest(),
        )


if __name__ == "__main__":
    unittest.main()
