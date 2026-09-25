"""(g) Digital and readout baselines: D_backprop, E_reservoir_pos / E_reservoir_signed, F_kv.

g1  MLP finite-difference gradient check (hidden [], [5], [5, 4]; fractional head weights;
    plus the D learner's own net on a D-style masked batch). Gate: max relative error < 1e-6.
g2  Each arm constructs (T1 and T3 masks), observes 50 samples, and predict returns valid
    probabilities; the input is not mutated; masked cue values are ignored (bit-identical
    predictions); thermo is None for D and F and a closing ledger with W_param = 0 for E;
    task-mode heads refuse an unseen target coord; random-mode arms serve any mask.
g3  F_kv with the full T1 stream (seed 0, 3000 samples, default cfg) against the Bayes
    ceiling. Gate on VAL: gap <= 0.10 bits/coord. The TEST gap and the val gaps for world
    seeds 1 and 2 are printed, not gated. F's defaults were set on val only.
g4  Algorithm R keeps a uniform sample (inclusion frequency of every stream index);
    FKV storage accounting; uint8 quantisation costs nothing measurable on T1 val.
g5  Learning smoke on T1 val: D_backprop (3000 samples) and both reservoirs (1000 samples)
    beat their own untrained state, paired over items, by > 3 SE, and score > 0 bits.
"""

import json
import os
import sys
import time
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.api import Learner, check_predict_output  # noqa: E402
from negloop.learners import ARMS  # noqa: E402
from negloop.learners.kv import reservoir_slot  # noqa: E402
from negloop.learners.mlp import MLP  # noqa: E402
from negloop.metrics import info_summary, paired_info_diff  # noqa: E402
from negloop.world import make_task  # noqa: E402

NEW_ARMS = ("D_backprop", "E_reservoir_pos", "E_reservoir_signed", "F_kv")
LEDGER_KEYS = {"Q_bath", "W_param", "W_clamp", "dU_total", "steps", "closure_residual", "dS_med"}


def fd_check(net, X, Y, M, eps=1e-6):
    """Max abs and max relative (per parameter array) error of analytic vs central-FD grads."""
    loss, grads = net.loss_grad(X, Y, M)
    assert abs(loss - net.loss(X, Y, M)) < 1e-12
    worst_abs, worst_rel = 0.0, 0.0
    for p, g in zip(net.params, grads):
        fd = np.zeros_like(p)
        for idx in np.ndindex(p.shape):
            old = p[idx]
            p[idx] = old + eps
            lp = net.loss(X, Y, M)
            p[idx] = old - eps
            lm = net.loss(X, Y, M)
            p[idx] = old
            fd[idx] = (lp - lm) / (2 * eps)
        err = np.max(np.abs(fd - g))
        worst_abs = max(worst_abs, err)
        worst_rel = max(worst_rel, err / max(np.max(np.abs(fd)), 1e-12))
    return worst_abs, worst_rel


class TestMLPGradient(unittest.TestCase):
    def test_g1_finite_difference(self):
        print("\n(g1) MLP gradient check, central differences eps=1e-6")
        for hidden in ([], [5], [5, 4]):
            rng = np.random.default_rng(3)
            net = MLP(9, hidden, 3, 7, rng)
            for p in net.params:                         # general position (non-zero biases)
                p += 0.3 * rng.standard_normal(p.shape)
            X = rng.standard_normal((6, 9))
            Y = rng.integers(0, 7, size=(6, 3))
            M = (rng.random((6, 3)) < 0.6).astype(float)
            M[0] = [0.5, 1.0, 0.0]                       # fractional head weights too
            a, r = fd_check(net, X, Y, M)
            print(f"  hidden={hidden}: n_params={net.n_params()} max|err|={a:.2e} max rel={r:.2e}")
            self.assertLess(r, 1e-6)
        # the D learner's own net on a D-style batch (encode_cue + masks from its MaskSampler)
        task = make_task("T1", {"n_train": 20, "n_val": 5, "n_test": 5}, seed=0)
        d = ARMS["D_backprop"](6, {"hidden": [4, 3], "mask_mode": "random", "n_masks_per_sample": 5},
                               seed=0)
        for x in task["train_stream"][:10]:
            d.observe(x)
        X, Y, M = d._batch(task["train_stream"][11], 5)
        a, r = fd_check(d.net, X, Y, M)
        print(f"  D_backprop net hidden=[4, 3], 5 random masks: max|err|={a:.2e} max rel={r:.2e}")
        self.assertLess(r, 1e-6)


class TestArmsContract(unittest.TestCase):
    def test_g2_construct_observe_predict(self):
        print("\n(g2) construct, observe 50, predict")
        for tname in ("T1", "T3"):
            task = make_task(tname, {"n_val": 40, "n_test": 10}, seed=0)
            cue, mask, tg = task["val"]
            tgt = task["target_idx"].tolist()
            for name in NEW_ARMS:
                with self.subTest(arm=name, task=tname):
                    cls = ARMS[name]
                    self.assertTrue(issubclass(cls, Learner))
                    lrn = cls(6, {"target_idx": tgt}, seed=1)
                    xs = task["train_stream"].copy()
                    t0 = time.time()
                    for x in xs[:50]:
                        lrn.observe(x)
                    t_obs = time.time() - t0
                    np.testing.assert_array_equal(xs, task["train_stream"])
                    t0 = time.time()
                    p = lrn.predict(cue, mask, 16, np.random.default_rng(0))
                    t_pred = time.time() - t0
                    check_predict_output(p, len(cue), len(tgt), 16)
                    cue2 = cue.copy()
                    cue2[:, ~mask] = np.random.default_rng(5).uniform(-3, 3, (len(cue), len(tgt)))
                    p2 = lrn.predict(cue2, mask, 16, np.random.default_rng(0))
                    np.testing.assert_array_equal(p, p2)
                    th = lrn.thermo()
                    if name.startswith("E_"):
                        self.assertTrue(LEDGER_KEYS <= set(th))
                        json.dumps(th)
                        self.assertEqual(th["W_param"], 0.0)
                        self.assertEqual(th["n_clamp_events"], 50)
                        self.assertLess(th["closure_rel"], 1e-2)
                        led = (f"Q={th['Q_bath']:.0f} W_clamp={th['W_clamp']:.0f} W_param=0 "
                               f"closure_rel={th['closure_rel']:.1e}")
                    else:
                        self.assertIsNone(th)
                        led = "thermo None"
                    self.assertGreater(lrn.n_params(), 0)
                    self.assertGreater(lrn.memory_bytes(), 0)
                    hp = cls.hp_space()
                    self.assertGreater(len(hp), 0)
                    self.assertEqual(len({json.dumps(h, sort_keys=True) for h in hp}), len(hp))
                    s = info_summary(p, tg, task["prior"])
                    print(f"  {tname} {name:18s} n_params={lrn.n_params():5d} memory_bytes="
                          f"{lrn.memory_bytes():6d} |hp|={len(hp):3d} observe {1e3 * t_obs / 50:.1f} ms/sample, "
                          f"predict {len(cue)} items {t_pred:.2f}s, val bits after 50: "
                          f"{s['bits']:+.3f} | {led}")
            # task-mode heads cannot serve an unseen target coord; random mode serves any mask
            other = np.ones(6, bool)
            other[[0, 1]] = False
            for name in ("D_backprop", "E_reservoir_pos", "E_reservoir_signed"):
                lrn = ARMS[name](6, {"target_idx": tgt}, seed=1)
                with self.assertRaises(ValueError):
                    lrn.predict(cue, other, 16, np.random.default_rng(0))
                lrn = ARMS[name](6, {"mask_mode": "random", "R": 4}, seed=1)
                for x in task["train_stream"][:5]:
                    lrn.observe(x)
                check_predict_output(lrn.predict(cue, other, 16, np.random.default_rng(0)),
                                     len(cue), 2, 16)
            lrn = ARMS["F_kv"](6, {"target_idx": tgt}, seed=1)
            for x in task["train_stream"][:50]:
                lrn.observe(x)
            check_predict_output(lrn.predict(cue, other, 16, np.random.default_rng(0)), len(cue), 2, 16)
        d = ARMS["D_backprop"](6, {"target_idx": [4, 5]}, seed=0)
        a1 = ARMS["A1_replica"](6, {}, seed=0)
        print(f"  parameter counts at defaults: D_backprop {d.n_params()} vs A1_replica "
              f"{a1.n_params()} (ratio {d.n_params() / a1.n_params():.2f}); D hp widths: "
              + ", ".join(f"{h['hidden']}->{ARMS['D_backprop'](6, {'target_idx': [4, 5], 'hidden': h['hidden']}, 0).n_params()}"
                          for h in ARMS["D_backprop"].hp_space()[::12]))


class TestKVNearBayes(unittest.TestCase):
    def test_g3_fkv_full_stream_T1(self):
        print("\n(g3) F_kv, full T1 stream (3000 samples), default cfg with target_idx from the task")
        gaps = {}
        for seed in (0, 1, 2):
            task = make_task("T1", {}, seed=seed)
            lrn = ARMS["F_kv"](6, {"target_idx": task["target_idx"].tolist()}, seed=0)
            t0 = time.time()
            for x in task["train_stream"]:
                lrn.observe(x)
            wall = time.time() - t0
            splits = ("val", "test") if seed == 0 else ("val",)
            for split in splits:
                cue, mask, tg = task[split]
                s = info_summary(lrn.predict(cue, mask, 16, np.random.default_rng(0)), tg, task["prior"])
                b = info_summary(task["world"].bayes_predict(cue, mask, 16), tg, task["prior"])
                d = paired_info_diff(task["world"].bayes_predict(cue, mask, 16),
                                     lrn.predict(cue, mask, 16, np.random.default_rng(0)), tg, task["prior"])
                gaps[(seed, split)] = d["diff"]
                print(f"  world seed {seed} {split:4s}: F_kv {s['bits']:.4f} +/- {s['se']:.4f} | Bayes "
                      f"{b['bits']:.4f} +/- {b['se']:.4f} | gap (Bayes - F, paired) "
                      f"{d['diff']:+.4f} +/- {d['se']:.4f}  per coord F {[round(v, 3) for v in s['per_coord']]}"
                      f" Bayes {[round(v, 3) for v in b['per_coord']]}")
            print(f"     choice {lrn.current_choice()}, n_stored {lrn.n_stored}, memory_bytes "
                  f"{lrn.memory_bytes()}, observe {1e3 * wall / 3000:.2f} ms/sample")
        self.assertLessEqual(gaps[(0, "val")], 0.10)


class TestKVStorage(unittest.TestCase):
    def test_g4_reservoir_sampling_and_storage(self):
        print("\n(g4) KV storage")
        rng = np.random.default_rng(0)
        n_trials, n_stream, cap = 4000, 50, 10
        counts = np.zeros(n_stream)
        for _ in range(n_trials):
            mem = np.full(cap, -1)
            for n in range(1, n_stream + 1):
                slot = reservoir_slot(n, cap, rng)
                if slot is not None:
                    mem[slot] = n - 1
            counts[mem] += 1
        freq = counts / n_trials
        se = np.sqrt(0.2 * 0.8 / n_trials)
        z = (freq - cap / n_stream) / se
        print(f"  Algorithm R, stream {n_stream}, capacity {cap}, {n_trials} trials: inclusion "
              f"freq min {freq.min():.4f} max {freq.max():.4f} (expected 0.2000, SE {se:.4f}), "
              f"max |z| {np.max(np.abs(z)):.2f}")
        self.assertLess(np.max(np.abs(z)), 4.0)
        task = make_task("T1", {}, seed=0)
        kv = ARMS["F_kv"](6, {"capacity": 10, "target_idx": [4, 5]}, seed=0)
        for x in task["train_stream"][:50]:
            kv.observe(x)
        self.assertEqual(kv.n_stored, 10)
        self.assertEqual(kv.memory_bytes(), 10 * 6 * 1 + 8 * kv.score.size)
        self.assertLess(np.max(np.abs(np.angle(np.exp(1j * (kv.stored()[:, None, :]
                                                            - task["train_stream"][:50][None]))))
                               .min(1)), np.pi / 256 + 1e-12)
        fifo = ARMS["F_kv"](6, {"capacity": 10, "eviction": "fifo", "store_dtype": "float64",
                                "target_idx": [4, 5]}, seed=0)
        for x in task["train_stream"][:23]:
            fifo.observe(x)
        np.testing.assert_allclose(np.sort(fifo.stored(), axis=0),
                                   np.sort(task["train_stream"][13:23], axis=0), atol=1e-12)
        # quantisation: uint8 vs float64 storage on T1 val with the same fixed kernel
        cue, mask, tg = task["val"]
        res = {}
        for dt in ("uint8", "float64"):
            kv = ARMS["F_kv"](6, {"store_dtype": dt, "bandwidth": "fixed", "kappa_obs": 1.0,
                                  "k": 256, "kappa_tgt": None, "alpha": 0.25}, seed=0)
            for x in task["train_stream"]:
                kv.observe(x)
            res[dt] = kv.predict(cue, mask, 16, None)
        d = paired_info_diff(res["uint8"], res["float64"], tg, task["prior"])
        print(f"  uint8 vs float64 storage (fixed kernel, T1 val): {d['diff']:+.4f} +/- {d['se']:.4f} bits")
        self.assertLess(abs(d["diff"]), 0.01)


class TestLearningSmoke(unittest.TestCase):
    def test_g5_learning_smoke(self):
        print("\n(g5) learning smoke, T1 seed 0 VAL, paired vs the arm's own untrained state")
        task = make_task("T1", {}, seed=0)
        cue, mask, tg = task["val"]
        for name, n_obs in (("D_backprop", 3000), ("E_reservoir_pos", 1000),
                            ("E_reservoir_signed", 1000)):
            lrn = ARMS[name](6, {"target_idx": task["target_idx"].tolist()}, seed=0)
            p0 = lrn.predict(cue, mask, 16, np.random.default_rng(7))
            t0 = time.time()
            for x in task["train_stream"][:n_obs]:
                lrn.observe(x)
            wall = time.time() - t0
            p1 = lrn.predict(cue, mask, 16, np.random.default_rng(7))
            s0 = info_summary(p0, tg, task["prior"])
            s1 = info_summary(p1, tg, task["prior"])
            d = paired_info_diff(p1, p0, tg, task["prior"])
            th = lrn.thermo()
            led = "" if th is None else (f" | ledger Q={th['Q_bath']:.0f} W_clamp={th['W_clamp']:.0f} "
                                         f"dU={th['dU_total']:.0f} closure_rel={th['closure_rel']:.1e} "
                                         f"({th['n_chains']} chains)")
            print(f"  {name:18s} {n_obs} samples [{wall:.1f}s]: untrained {s0['bits']:+.4f}, trained "
                  f"{s1['bits']:+.4f} +/- {s1['se']:.4f}, paired gain {d['diff']:+.4f} +/- {d['se']:.4f}{led}")
            self.assertGreater(d["diff"], 3 * d["se"])
            self.assertGreater(s1["bits"], 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
