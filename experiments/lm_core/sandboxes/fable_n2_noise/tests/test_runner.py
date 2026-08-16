from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(HERE))

from core import FORWARD, Model, learn, make_codes, training_pairs  # noqa: E402
from run import load_config, main, run_experiment, validate_config  # noqa: E402


class NoiseLaneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.config, _ = load_config(HERE / "config_v1.json")

    def test_frozen_seed_sets_are_disjoint(self) -> None:
        self.assertTrue(set(self.config["train_seeds"]).isdisjoint(self.config["holdout_seeds"]))

    def test_validation_rejects_seed_leakage_and_unordered_grid(self) -> None:
        leaked = copy.deepcopy(self.config)
        leaked["holdout_seeds"][0] = leaked["train_seeds"][0]
        with self.assertRaisesRegex(ValueError, "disjoint"):
            validate_config(leaked)
        unordered = copy.deepcopy(self.config)
        unordered["noise_grid"]["cue_sigma"] = [0.0, 0.4, 0.2]
        with self.assertRaisesRegex(ValueError, "unique, sorted"):
            validate_config(unordered)

    def test_learning_is_symmetric_and_deterministic(self) -> None:
        model = Model(10, 6.0, 0.05, 6.0, 80, (1.0, 0.3, 1.5))
        codes = make_codes(10, 7)
        pairs = [(state, FORWARD[state]) for _ in range(3) for state in (0, 1, -1)]
        first = learn(model, codes, pairs, 0.05)
        second = learn(model, codes, pairs, 0.05)
        self.assertTrue(np.array_equal(first, first.T))
        self.assertTrue(np.array_equal(first, second))

    def test_scrambled_schedule_is_seeded_nonself_and_not_relabelled(self) -> None:
        first = training_pairs("scrambled", 6, np.random.default_rng(99))
        second = training_pairs("scrambled", 6, np.random.default_rng(99))
        self.assertEqual(first, second)
        self.assertTrue(all(current != target for current, target in first))
        self.assertTrue(any(target != FORWARD[current] for current, target in first))

    def test_small_qualification_run_writes_deterministic_schema(self) -> None:
        smoke = copy.deepcopy(self.config)
        smoke["train_seeds"] = [7]
        smoke["holdout_seeds"] = [107]
        smoke["noise_grid"] = {"cue_sigma": [0.0, 0.35], "dynamics_sigma": [0.0, 0.06]}
        smoke["model"]["relax_steps"] = 120
        smoke["model"]["laps"] = 4
        validate_config(smoke)
        first = run_experiment(smoke)
        second = run_experiment(smoke)
        self.assertEqual(first, second)
        self.assertEqual(set(first["arms"]), {"forward", "reverse", "scrambled"})
        self.assertTrue(all(row["symmetric_after_training"] for row in first["arms"].values()))
        self.assertEqual(len(first["arms"]["forward"]["conditions"]), 4)

        with tempfile.TemporaryDirectory() as temporary:
            temporary_path = Path(temporary)
            config_path = temporary_path / "smoke.json"
            config_path.write_text(json.dumps(smoke))
            out_dir = temporary_path / "output"
            self.assertEqual(main(["--config", str(config_path), "--out-dir", str(out_dir)]), 0)
            result = json.loads((out_dir / "results.json").read_text())
            summary = json.loads((out_dir / "summary.json").read_text())
            self.assertEqual(result["schema"], "foundation-fable-n2-noise-results-v1")
            self.assertEqual(summary["claim_ceiling"], "rung_0_toy")
            with self.assertRaises(FileExistsError):
                main(["--config", str(config_path), "--out-dir", str(out_dir)])


if __name__ == "__main__":
    unittest.main()
