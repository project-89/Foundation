"""(f) Gradient noise of the local estimator: A1_replica (R=32, 25+25 steps) vs B_precise
(R=256, 50+100 steps), at the SAME fixed parameters (taken from an A1_replica trained for 300
T1 samples) and the SAME fixed data sample x (so data variability is excluded).

For each arm, n_rep consecutive windows (persistent chains, eta = 0) give per-window estimates
g_r = vec(<s>_clamped - <s>_free) over all learned parameters (K, L, h). Reported:
  noise_rms  = RMS over parameters of the across-window std   (per-update sampling noise)
  signal_rms = RMS over parameters of the mean estimate
  bias_rms   = RMS difference between the A1 mean and the B mean, and its expected size from
               sampling alone (a window-length / chain-count bias shows up as excess)
Also the per-sample gradient std across DIFFERENT data samples (data noise) for context.
Gate: B_precise noise < A1_replica noise.
"""

import os
import sys
import time
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.learners import ARMS  # noqa: E402
from negloop.learners.contrast import ContrastLearner  # noqa: E402
from negloop.world import make_task  # noqa: E402

N_REP = 40


def window_grads(arm, params, x_rows, n_rep, seed):
    lrn = ARMS[arm](6, {"eta": 0.0}, seed=seed)
    lrn.body.set_params(params)
    c = lrn.cfg
    R = lrn.R
    for _ in range(5):                                      # equilibrate the persistent chains
        lrn.contrast_estimate(np.broadcast_to(x_rows[0], (R, 6)), c["n_burn"], c["n_meas"])
    gs = []
    for r in range(n_rep):
        x = x_rows[r % len(x_rows)]
        sc, sf = lrn.contrast_estimate(np.broadcast_to(x, (R, 6)), c["n_burn"], c["n_meas"])
        gs.append(ContrastLearner.grad_vector(sc, sf, c["coupling"], c["bias"]))
    return np.array(gs), lrn


class TestGradientNoise(unittest.TestCase):
    def test_f_noise_b_vs_a1(self):
        task = make_task("T1", {}, seed=0)
        base = ARMS["A1_replica"](6, {}, seed=0)
        for x in task["train_stream"][:300]:
            base.observe(x)
        params = base.body.params
        x0 = task["train_stream"][2000:2001]
        print("\n(f) gradient noise at fixed params (A1_replica after 300 T1 samples) and fixed x")
        res = {}
        for arm in ("A1_replica", "B_precise"):
            t0 = time.time()
            g, lrn = window_grads(arm, params, x0, N_REP, seed=5)
            noise = np.sqrt(np.mean(g.var(0, ddof=1)))
            signal = np.sqrt(np.mean(g.mean(0) ** 2))
            wall = time.time() - t0
            th = lrn.thermo()
            res[arm] = (g, noise, signal)
            print(f"  {arm:10s}: R={lrn.R:3d}, window {lrn.cfg['n_burn']}+{lrn.cfg['n_meas']} steps | "
                  f"noise_rms={noise:.4f}  signal_rms={signal:.4f}  noise/signal={noise / signal:.3f}"
                  f" | heat per window per chain-pair: "
                  f"{th['Q_bath'] / (N_REP + 5) / lrn.R:.2f}, total per window "
                  f"{th['Q_bath'] / (N_REP + 5):.1f}  [{wall:.1f}s]")
        gA, nA, _ = res["A1_replica"]
        gB, nB, _ = res["B_precise"]
        diff = gA.mean(0) - gB.mean(0)
        exp_sampling = np.sqrt(np.mean(gA.var(0, ddof=1) / N_REP + gB.var(0, ddof=1) / N_REP))
        bias = np.sqrt(np.mean(diff ** 2))
        print(f"  noise ratio A1_replica / B_precise = {nA / nB:.2f} "
              f"(chains ratio sqrt(256/32) = {np.sqrt(8):.2f}; windows also 2x/4x longer)")
        print(f"  mean-estimate difference A1 - B: rms {bias:.4f} vs {exp_sampling:.4f} expected "
              f"from sampling alone -> excess (window/chain bias) "
              f"{np.sqrt(max(bias ** 2 - exp_sampling ** 2, 0)):.4f}")
        # data noise for context: A1_replica, different samples
        gD, _ = window_grads("A1_replica", params, task["train_stream"][2000:2000 + N_REP], N_REP, 6)
        print(f"  context: per-sample gradient std across DIFFERENT data samples (A1_replica) = "
              f"{np.sqrt(np.mean(gD.var(0, ddof=1))):.4f} (data variability dominates the "
              f"per-update noise)")
        self.assertLess(nB, nA)


if __name__ == "__main__":
    unittest.main(verbosity=2)
