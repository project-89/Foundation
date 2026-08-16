from __future__ import annotations

import copy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[5]))

from experiments.lm_core.sandboxes.fable_k_succ import core, run


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "lane_a_config_v4.json"


class FrozenConfigTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.config, cls.raw = core.load_frozen_config(CONFIG_PATH)

    def test_exact_frozen_identity(self) -> None:
        self.assertEqual(len(self.raw), 18_253)
        self.assertEqual(core.sha256_bytes(self.raw), core.CONFIG_SHA256)

    def test_seed_formulas_are_field_delimited_and_stable(self) -> None:
        namespace = self.config["seed_schedule"]["namespace"]
        self.assertEqual(core.seed_pair(namespace, 0, "initial_offset", 0),
                         5693020109964251077)
        self.assertEqual(core.seed_direction(namespace, 9, "REV", "replay_noise"),
                         6597459873916574177)
        self.assertEqual(core.seed_arm(namespace, 4, "A_CTL_SHUFFLE",
                                       "shuffle_permutation", 3, 17),
                         1162359114741110764)
        excluded = set(self.config["pilot_exclusions"]["excluded_literal_seeds"])
        self.assertNotIn(core.seed_pair(namespace, 0, "initial_offset", 0), excluded)

    def test_closed_chirality_classifier_rejects_old_contaminant(self) -> None:
        self.assertEqual(core.classify(core.template(self.config, "plus"), self.config), "plus")
        self.assertEqual(core.classify(core.template(self.config, "minus"), self.config), "minus")
        contaminated = np.repeat(np.asarray([0.0, 2 * np.pi / 3, 0.0]), 4)
        # repeat above interleaves groups; build the three group blocks explicitly
        contaminated = np.concatenate((np.zeros(4), np.full(4, 2 * np.pi / 3), np.zeros(4)))
        self.assertIsNone(core.classify(contaminated, self.config))

    def test_analytic_truth_tables_pass_and_hostile_sign_fails(self) -> None:
        self.assertTrue(core.analytic_anchor(self.config)["passed"])
        self.assertTrue(core.analytic_fold_matrix(self.config)["passed"])
        mutation = copy.deepcopy(self.config)
        mutation["analytic_fold_matrix"]["rows"][0]["expected_common_mode_sign"] *= -1
        self.assertFalse(core.analytic_fold_matrix(mutation)["passed"])

    def test_all_six_rust_semantic_fixtures(self) -> None:
        rows = [core.rust_fixture(row, self.config["rust_common"])
                for row in self.config["rust_fixtures"]]
        self.assertEqual([row["id"] for row in rows],
                         [row["id"] for row in self.config["rust_fixtures"]])
        self.assertTrue(all(row["passed"] for row in rows))
        mutation = copy.deepcopy(self.config["rust_fixtures"][0])
        mutation["fired_edges"] = ["2->0"]
        self.assertFalse(core.rust_fixture(mutation, self.config["rust_common"])["passed"])

    def test_static_qualification_never_constructs_rng(self) -> None:
        with mock.patch.object(core.np.random, "Generator", side_effect=AssertionError("cohort RNG")):
            report = core.qualify(self.config)
        self.assertTrue(report["passed"])

    def test_no_motion_control_has_no_decay_or_write(self) -> None:
        state = core.template(self.config, "plus")
        path = np.repeat(state[None, :], 601, axis=0)
        result = core.write_buffer([path] * 10, 1, self.config)
        np.testing.assert_array_equal(result, np.zeros((12, 12)))

    def test_execute_refuses_environment_mismatch_before_output_or_rng(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "must-not-exist"
            mismatch = {"passed": False, "expected": {}, "observed": {},
                        "mismatches": {"python": {"expected": "x", "observed": "y"}}}
            with mock.patch.object(core, "environment_record", return_value=mismatch), \
                 mock.patch.object(core, "execute_cohort",
                                   side_effect=AssertionError("cohort was spent")):
                code = run.main(["--config", str(CONFIG_PATH), "--out-dir", str(out), "--execute"])
            self.assertEqual(code, 3)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
