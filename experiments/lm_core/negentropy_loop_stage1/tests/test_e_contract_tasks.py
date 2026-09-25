"""(e) API contract for every registered arm + task structure (T1, T2, T3).

Every arm: predict shape (m, n_target, n_bins), rows sum to 1, masked cue values are ignored,
observe does not mutate its input, thermo is a ledger dict (energy arms) or None, n_params /
memory_bytes positive, hp_space is a non-empty list of distinct dicts.
Tasks: required keys, shapes, fixed masks, T2 segments / eval points, T3 held-out combos
disjoint from train combos, and the T3 design check that a perfect whole-pattern memory of the
TRAIN combos (Bayes under the train world) scores well below per-block (factorised) Bayes on
the held-out test.
"""

import json
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.api import Learner, check_predict_output  # noqa: E402
from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import info_summary  # noqa: E402
from negloop.world import make_task  # noqa: E402

FAST = {"R": 4, "n_burn": 3, "n_meas": 3, "n_burn_c": 3, "n_meas_c": 3, "n_burn_f": 3,
        "n_meas_f": 3, "n_hid": 4,
        "predict_proto": {"n_chains": 2, "n_burn": 10, "n_samp": 10, "thin": 5}}
LEDGER_KEYS = {"Q_bath", "W_param", "W_clamp", "dU_total", "steps", "closure_residual", "dS_med"}


class TestContract(unittest.TestCase):
    def test_arms_contract(self):
        task = make_task("T1", {"n_train": 10, "n_val": 7, "n_test": 7}, seed=0)
        cue, mask, tg = task["val"]
        for name, cls in ARMS.items():
            with self.subTest(arm=name):
                self.assertTrue(issubclass(cls, Learner))
                self.assertEqual(cls.name, name)
                lrn = cls(6, dict(FAST), seed=1)
                xs = task["train_stream"].copy()
                for x in xs[:5]:
                    lrn.observe(x)
                np.testing.assert_array_equal(xs, task["train_stream"])
                p = lrn.predict(cue, mask, 16, np.random.default_rng(0))
                check_predict_output(p, len(cue), 2, 16)
                cue2 = cue.copy()
                cue2[:, ~mask] = np.random.default_rng(5).uniform(-3, 3, (len(cue), 2))
                p2 = lrn.predict(cue2, mask, 16, np.random.default_rng(0))
                np.testing.assert_allclose(p, p2, atol=0, rtol=0)
                # another mask shape (T3-style targets 2 and 5)
                m3 = np.ones(6, bool); m3[[2, 5]] = False
                check_predict_output(lrn.predict(cue, m3, 16, np.random.default_rng(0)), len(cue), 2, 16)
                th = lrn.thermo()
                if th is not None:
                    self.assertTrue(LEDGER_KEYS <= set(th), f"missing {LEDGER_KEYS - set(th)}")
                    json.dumps(th)
                self.assertGreater(lrn.n_params(), 0)
                self.assertGreater(lrn.memory_bytes(), 0)
                hp = cls.hp_space()
                self.assertIsInstance(hp, list)
                self.assertGreater(len(hp), 0)
                self.assertTrue(all(isinstance(h, dict) for h in hp))
                self.assertEqual(len({json.dumps(h, sort_keys=True) for h in hp}), len(hp))
                print(f"\n(e) {name}: n_params={lrn.n_params()} memory_bytes={lrn.memory_bytes()} "
                      f"|hp_space|={len(hp)} thermo={'ledger' if th else None}")

    def test_tasks(self):
        print("\n(e) task structure")
        for name in ("T1", "T2", "T3"):
            t = make_task(name, {}, seed=0)
            for k in ("train_stream", "val", "test", "prior", "world", "test_world", "target_idx",
                      "cue_mask", "n_vis", "n_bins"):
                self.assertIn(k, t, f"{name} missing {k}")
            self.assertEqual(t["train_stream"].shape, (3000, 6))
            self.assertTrue(np.all(t["train_stream"] >= -np.pi) and np.all(t["train_stream"] < np.pi))
            for split, n in (("val", 300), ("test", 600)):
                cue, mask, tg = t[split]
                self.assertEqual(cue.shape, (n, 6))
                self.assertEqual(tg.shape, (n, 2))
                np.testing.assert_array_equal(mask, t["cue_mask"])
                self.assertTrue(np.all(cue[:, ~mask] == 0.0))
            self.assertEqual(t["prior"].shape, (2, 16))
            print(f"  {name}: targets {[int(v) for v in t['target_idx']]}, cue coords "
                  f"{[int(v) for v in np.flatnonzero(t['cue_mask'])]}")
        t2 = make_task("T2", {}, seed=0)
        self.assertEqual([s["name"] for s in t2["segments"]], ["A", "B", "Aprime"])
        self.assertEqual(t2["segments"][-1]["end"], 3000)
        self.assertEqual([e["label"] for e in t2["eval_points"]],
                         ["A_after_A", "A_after_B", "B_after_B", "Aprime_after_Aprime"])
        pa, pap = t2["worlds"]["A"].protos[0], t2["worlds"]["Aprime"].protos[0]
        same = np.all(np.isclose(pa, pap), axis=1)
        self.assertEqual(int((~same).sum()), 2)
        for w in ("A", "B", "Aprime"):
            cue, mask, tg = t2["test_sets"][w]
            s = info_summary(t2["worlds"][w].bayes_predict(cue, mask, 16), tg, t2["priors"][w])
            print(f"  T2 Bayes ceiling, world {w}: {s['bits']:.4f} +/- {s['se']:.4f} bits")
        t3 = make_task("T3", {}, seed=0)
        tr = {tuple(c) for c in t3["train_combos"]}
        he = {tuple(c) for c in t3["heldout_combos"]}
        self.assertFalse(tr & he)
        self.assertEqual(len(tr) + len(he), 16)
        cue, mask, tg = t3["test"]
        obs = np.flatnonzero(mask)
        self.assertTrue(set(obs) & set(t3["blocks"][0]) and set(obs) & set(t3["blocks"][1]))
        prior = t3["prior"]
        s_held = info_summary(t3["worlds"]["heldout"].bayes_predict(cue, mask, 16), tg, prior)
        s_fact = info_summary(t3["worlds"]["factorized"].bayes_predict(cue, mask, 16), tg, prior)
        s_look = info_summary(t3["worlds"]["train"].bayes_predict(cue, mask, 16), tg, prior)
        print(f"  T3 test (held-out combos {sorted((int(a), int(b)) for a, b in he)}):")
        print(f"     Bayes, held-out world (knows the test combos): {s_held['bits']:.4f} +/- {s_held['se']:.4f}")
        print(f"     Bayes, factorised per-block (compositional)  : {s_fact['bits']:.4f} +/- {s_fact['se']:.4f}")
        print(f"     perfect whole-pattern memory of train combos : {s_look['bits']:.4f} +/- {s_look['se']:.4f}")
        self.assertGreater(s_fact["bits"] - s_look["bits"], 0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
