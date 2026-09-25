"""(b) Heat instrument: equilibrium zero, first-law closure O(dt), and complete ledger booking.

b1. Fixed parameters, no clamping, after burn-in: the mean heat into the bath over long runs is
    zero within 3 SE (Sekimoto midpoint rule). Control: the same trajectories scored with the
    Ito left-point rule give the spurious rate +<|grad U|^2> per unit time (checked to 5%).
b2. Per-trajectory first-law closure |dU + Q| (fixed parameters) over a fixed physical time
    scales ~O(dt): log-slopes between dt = 0.02, 0.01, 0.005 must lie in [0.7, 1.3].
b3. Driven: a learning A1_replica body (clamp injections + coupling quenches every sample)
    and A1_onebody bodies (clamp / release switching). The per-chain first-law residual
    r_b = dU_b - (W_param_b + W_clamp_b - Q_b), with dU measured directly from the state,
    scales ~O(dt); the aggregate ledger residual is small relative to the booked energy flux.
b4. Negative control: moving phases without booking breaks the closure.
"""

import os
import sys
import time
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.body import PhaseBody, init_params  # noqa: E402
from negloop.learners.contrast import ContrastLearner  # noqa: E402
from negloop.world import make_task  # noqa: E402


def random_body_params(N, seed, scale=0.5):
    rng = np.random.default_rng(seed)
    p = init_params(N, rng, coupling="complex", bias=True, init_scale=scale)
    p["h"] = scale * (rng.standard_normal(N) + 1j * rng.standard_normal(N))
    return p


class TestHeatInstrument(unittest.TestCase):
    N, B, T = 18, 2000, 1.0

    @classmethod
    def setUpClass(cls):
        cls.params = random_body_params(cls.N, 3)
        rng = np.random.default_rng(4)
        body = PhaseBody(cls.N, cls.B, cls.T, 0.01, cls.params, rng)
        body.run(3000)                              # burn-in: 30 time units
        cls.theta_eq = body.theta.copy()

    def test_b1_equilibrium_zero_heat(self):
        print("\n(b1) equilibrium: mean heat over tau = 20 at fixed params, no clamping")
        for dt in (0.02, 0.01):
            tau = 20.0
            rng = np.random.default_rng(int(1 / dt))
            body = PhaseBody(self.N, self.B, self.T, dt, self.params, rng, theta0=self.theta_eq)
            body.run(int(round(5.0 / dt)))             # re-equilibrate at this dt (EM stationary law)
            g2 = []
            out = body.run(int(round(tau / dt)), n_meas=int(round(tau / dt)),
                           on_measure=lambda z: g2.append(
                               float(np.mean(np.sum(body.model.grad_z(z) ** 2, axis=1)))),
                           ito_control=True)
            Q = out["Q"]
            mean, se = Q.mean(), Q.std(ddof=1) / np.sqrt(self.B)
            rate_ito = out["Q_ito"].mean() / tau
            pred_ito = float(np.mean(g2))
            print(f"  dt={dt}: <Q> = {mean:+.4f} +/- {se:.4f} (per chain, tau={tau}, "
                  f"B={self.B}); z = {mean / se:+.2f}")
            print(f"          Ito control rate {rate_ito:+.3f} vs +<|gradU|^2> {pred_ito:+.3f} "
                  f"(rel dev {100 * (rate_ito / pred_ito - 1):+.2f}%)")
            self.assertLess(abs(mean), 3 * se)
            self.assertLess(abs(rate_ito / pred_ito - 1), 0.05)

    def test_b2_closure_scaling_fixed_params(self):
        print("\n(b2) per-trajectory closure |dU + Q| over tau = 10 at fixed params")
        tau = 10.0
        rows = []
        for dt in (0.02, 0.01, 0.005):
            rng = np.random.default_rng(100 + int(1 / dt))
            body = PhaseBody(self.N, 500, self.T, dt, self.params, rng, theta0=self.theta_eq[:500])
            out = body.run(int(round(tau / dt)))
            c = np.abs(out["closure"])
            rows.append((dt, c.mean()))
            print(f"  dt={dt:<6}: mean |dU+Q| = {c.mean():.3e}   max {c.max():.3e}   "
                  f"(mean |Q| = {np.abs(out['Q']).mean():.3f})")
        slopes = [np.log(rows[i][1] / rows[i + 1][1]) / np.log(rows[i][0] / rows[i + 1][0])
                  for i in range(len(rows) - 1)]
        print(f"  log-slopes vs dt: {['%.2f' % s for s in slopes]}  (O(dt) -> 1)")
        for s in slopes:
            self.assertTrue(0.7 <= s <= 1.3, f"slope {s}")

    def test_b3_driven_ledger_closure(self):
        print("\n(b3) driven closure during learning (clamp jumps + coupling quenches every sample)")
        print("     per-chain residual r_b = dU_b - (W_param_b + W_clamp_b - Q_b), 40 samples;")
        print("     replica: mean over the 64 chains of one learner; onebody: mean over 24")
        print("     independent one-chain learners. Gate: fitted log-slope over dt 0.02..0.005 in")
        print("     [0.7, 1.3] and each halving of dt reduces mean|r| by a factor in [1.3, 3.0].")
        task = make_task("T1", {"n_train": 40}, seed=1)
        stream = task["train_stream"]
        dts = (0.02, 0.01, 0.005)
        for mode, n_learners in (("replica", 1), ("onebody", 24)):
            rows = []
            for dt in dts:
                nb = int(round(0.5 / dt))
                cfg = {"dt": dt, "mode": mode, "R": 32, "n_burn": nb, "n_meas": nb,
                       "n_burn_c": nb, "n_meas_c": nb, "n_burn_f": nb, "n_meas_f": nb}
                t0 = time.time()
                r_abs, rel, ths = [], [], []
                for k in range(n_learners):
                    lrn = ContrastLearner(6, cfg, seed=2 + k)
                    lrn.observe_stream(stream)
                    th = lrn.thermo()
                    r_abs.append(th["closure_chain_mean_abs"])
                    rel.append(th["closure_rel"])
                    ths.append(th)
                rows.append((dt, float(np.mean(r_abs))))
                th = ths[0]
                print(f"  {mode:8s} dt={dt:<6}: [learner 0: Q_bath={th['Q_bath']:+9.2f} "
                      f"W_param={th['W_param']:+9.2f} W_clamp={th['W_clamp']:+9.2f} "
                      f"dU={th['dU_total']:+8.2f} ledger r={th['closure_residual']:+.2e}] "
                      f"per-chain mean|r|={rows[-1][1]:.3e}  max closure_rel={max(rel):.2e}"
                      f"  [{time.time() - t0:.1f}s]")
                self.assertLess(max(rel), 0.02)
            ld = np.log([r[0] for r in rows])
            lr = np.log([r[1] for r in rows])
            slope = float(np.polyfit(ld, lr, 1)[0])
            ratios = [rows[i][1] / rows[i + 1][1] for i in range(len(rows) - 1)]
            print(f"  {mode}: fitted log-slope {slope:.2f}; halving ratios "
                  f"{['%.2f' % r for r in ratios]}")
            self.assertTrue(0.7 <= slope <= 1.3, f"{mode} slope {slope}")
            for r in ratios:
                self.assertTrue(1.3 <= r <= 3.0, f"{mode} ratio {r}")

    def test_b4_unbooked_change_is_detected(self):
        """Negative control: a state change that bypasses the booking channels must break closure."""
        lrn = ContrastLearner(6, {"R": 8}, seed=3)
        x = make_task("T1", {"n_train": 5}, seed=0)["train_stream"]
        lrn.observe_stream(x)
        r0 = lrn.thermo()["closure_residual"]
        lrn.body.theta[:, 6:] += 1.0            # tamper: move hidden phases without booking
        r1 = lrn.thermo()["closure_residual"]
        print(f"\n(b4) tamper control: residual {r0:+.4f} -> {r1:+.4f} after an unbooked jump")
        self.assertGreater(abs(r1 - r0), 10 * abs(r0) + 1e-3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
