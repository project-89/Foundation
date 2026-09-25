"""(d) Learning smoke: A1_replica (default cfg) on T1 with 1000 samples raises predictive
information on VAL above the frozen-initial-K model (same predict protocol, same rng).
Test data is never touched. Also requires the learned info to be > 0 bits, i.e. information
beyond the train marginal (the frozen model scores below 0 because random small couplings bend
its conditionals away from the marginal). Prints the thermodynamic ledger.
"""

import os
import sys
import time
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.api import check_predict_output  # noqa: E402
from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import info_summary, paired_info_diff  # noqa: E402
from negloop.world import make_task  # noqa: E402

N_OBS = 1000


class TestLearningSmoke(unittest.TestCase):
    def test_d_a1_replica_learns_on_T1(self):
        task = make_task("T1", {}, seed=0)
        cue, mask, tg = task["val"]
        prior = task["prior"]
        lrn = ARMS["A1_replica"](task["n_vis"], {}, seed=0)
        t0 = time.time()
        p_frozen = lrn.predict_with_params(lrn.params0, cue, mask, 16, np.random.default_rng(99))
        for x in task["train_stream"][:N_OBS]:
            lrn.observe(x)
        t_learn = time.time() - t0
        p_learn = lrn.predict(cue, mask, 16, np.random.default_rng(99))
        check_predict_output(p_learn, len(cue), 2, 16)
        s0 = info_summary(p_frozen, tg, prior)
        s1 = info_summary(p_learn, tg, prior)
        d = paired_info_diff(p_learn, p_frozen, tg, prior)
        ceil = info_summary(task["world"].bayes_predict(cue, mask, 16), tg, prior)
        th = lrn.thermo()
        print(f"\n(d) A1_replica, T1 seed 0, {N_OBS} samples, default cfg "
              f"(R={lrn.cfg['R']}, n_hid={lrn.cfg['n_hid']}, eta={lrn.cfg['eta']}, "
              f"lam={lrn.cfg['lam']}, coupling={lrn.cfg['coupling']}, dt={lrn.cfg['dt']}, "
              f"window {lrn.cfg['n_burn']}+{lrn.cfg['n_meas']} steps)  [{t_learn:.1f}s]")
        print(f"  VAL info, frozen initial K : {s0['bits']:+.4f} +/- {s0['se']:.4f} bits/coord")
        print(f"  VAL info, after learning   : {s1['bits']:+.4f} +/- {s1['se']:.4f} bits/coord")
        print(f"  paired gain                : {d['diff']:+.4f} +/- {d['se']:.4f}")
        print(f"  VAL Bayes ceiling          : {ceil['bits']:+.4f} +/- {ceil['se']:.4f}")
        print(f"  ledger: Q_bath={th['Q_bath']:.1f} (clamped {th['Q_by_tag'].get('clamped', 0):.1f}, "
              f"free {th['Q_by_tag'].get('free', 0):.1f}), W_param={th['W_param']:.1f}, "
              f"W_clamp={th['W_clamp']:.1f}, dU={th['dU_total']:.1f}, "
              f"closure={th['closure_residual']:+.2f} (rel {th['closure_rel']:.1e}), "
              f"dS_med={th['dS_med']:.1f} k_B over {th['n_chains']} chains")
        dI_nats = 2 * d["diff"] * np.log(2)      # 2 target coords, bits -> nats (vs frozen)
        print(f"  info gained vs frozen per test item ~ {dI_nats:.3f} nats against "
              f"dS_med = {th['dS_med']:.0f} k_B for the whole stream (not an efficiency claim: "
              f"dS_sys is not measured and the heat includes data-injection work)")
        self.assertGreater(s1["bits"], s0["bits"])
        self.assertGreater(d["diff"], 3 * d["se"])
        self.assertGreater(s1["bits"], 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
