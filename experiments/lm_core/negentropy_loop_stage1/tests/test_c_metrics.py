"""(c) Metric validity + exactness of the Bayes ceiling + the exact-KL instrument.

c1. to_bin edge cases.
c2. predictive_info_bits: exactly 0 for a predictor that outputs the scoring prior; ~0 for a
    prior estimated from an independent sample; = Bayes ceiling when fed bayes_predict (and the
    ceiling beats deliberately mis-specified Bayes predictors, paired over items); NEGATIVE for a
    confidently wrong predictor. Reports the T1 default Bayes ceiling in bits (val and test).
c3. bayes_predict is exact: (i) von Mises bin integrals vs adaptive quadrature; (ii) the
    VM(kappa) * VM(kappa_cue) Fourier density vs a Monte-Carlo histogram; (iii) calibration
    identities that hold iff the posterior is the true posterior:
        E[w_true] = E[sum_c w_c^2]   (prototype posterior)
        E[p(true bin)] = E[sum_b p_b^2]   (target predictive), on 20000 fresh items.
c4. exact_kl_bits: KL = 0 for a model that equals the world; the analytic value for the
    uniform model; invariance to a decoupled hidden unit.
"""

import os
import sys
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import i0, i1

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.body import EnergyModel  # noqa: E402
from negloop.metrics import (empirical_prior, exact_kl_bits, info_summary,  # noqa: E402
                             paired_info_diff, predictive_info_bits, to_bin)
from negloop.world import (PrototypeWorld, fourier_bin_probs, fourier_logdensity,  # noqa: E402
                           make_task, vm_A)


class TestMetrics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.task = make_task("T1", {}, seed=0)

    def test_c1_to_bin(self):
        nb = 16
        self.assertEqual(int(to_bin(-np.pi, nb)), 0)
        self.assertEqual(int(to_bin(np.pi - 1e-9, nb)), nb - 1)
        self.assertEqual(int(to_bin(np.pi, nb)), 0)                  # wraps to -pi
        self.assertEqual(int(to_bin(0.0, nb)), nb // 2)
        self.assertEqual(int(to_bin(-np.pi + 2 * np.pi / nb, nb)), 1)
        self.assertEqual(int(to_bin(3 * np.pi, nb)), 0)
        x = np.random.default_rng(0).uniform(-10, 10, 1000)
        b = to_bin(x, nb)
        self.assertTrue(np.all((b >= 0) & (b < nb)))

    def test_c2_info_metric(self):
        t = self.task
        prior = t["prior"]
        print("\n(c2) predictive_info_bits validity on T1 defaults (seed 0)")
        for split in ("val", "test"):
            cue, mask, tg = t[split]
            m = len(cue)
            # prior predictor -> exactly 0
            p_prior = np.broadcast_to(prior, (m,) + prior.shape)
            v0 = predictive_info_bits(p_prior, tg, prior)
            # prior from an independent sample of the same world
            other = t["world"].sample(3000, np.random.default_rng(123))
            prior2 = empirical_prior(other, t["target_idx"], 16)
            s_ind = info_summary(np.broadcast_to(prior2, (m,) + prior.shape), tg, prior)
            # Bayes ceiling
            pb = t["world"].bayes_predict(cue, mask, 16)
            s_b = info_summary(pb, tg, prior)
            # confidently wrong: 0.99 on the bin opposite the truth
            wrong = np.full((m, 2, 16), 0.01 / 15)
            bt = to_bin(tg, 16)
            opp = (bt + 8) % 16
            np.put_along_axis(wrong, opp[:, :, None], 0.99, axis=2)
            v_wrong = predictive_info_bits(wrong, tg, prior)
            # uniform
            v_unif = predictive_info_bits(np.full((m, 2, 16), 1 / 16), tg, prior)
            print(f"  [{split}] prior predictor: {v0:+.2e} bits | independent-sample prior: "
                  f"{s_ind['bits']:+.4f} +/- {s_ind['se']:.4f} | uniform: {v_unif:+.4f} | "
                  f"confidently wrong: {v_wrong:+.3f}")
            print(f"  [{split}] BAYES CEILING (T1 defaults): {s_b['bits']:.4f} +/- {s_b['se']:.4f} "
                  f"bits per target coord (per coord {['%.3f' % v for v in s_b['per_coord']]})")
            self.assertLess(abs(v0), 1e-12)
            self.assertLess(abs(s_ind["bits"]), 0.02)
            self.assertLess(v_wrong, -1.0)
            self.assertGreater(s_b["bits"], 0.2)
            # mis-specified Bayes predictors must score lower (paired over the same items)
            w = t["world"]
            for label, kx, kc in (("kappa 2", 2.0, 8.0), ("kappa 8", 8.0, 8.0),
                                  ("cue noise ignored", 4.0, None)):
                wm = PrototypeWorld(6, w.blocks, w.protos, w.combos, kappa=kx, kappa_cue=kc)
                d = paired_info_diff(pb, wm.bayes_predict(cue, mask, 16), tg, prior)
                print(f"  [{split}] Bayes minus mis-specified ({label}): {d['diff']:+.4f} +/- {d['se']:.4f}")
                if split == "test":
                    self.assertGreater(d["diff"], -2 * d["se"])

    def test_c3_bayes_exact(self):
        print("\n(c3) exactness of bayes_predict")
        # (i) VM bin integrals vs quad
        kappa, mu = 4.0, 0.7
        P = fourier_bin_probs(np.array([mu]), vm_A(kappa), 16)[0]
        edges = -np.pi + 2 * np.pi * np.arange(17) / 16
        f = lambda x: np.exp(kappa * np.cos(x - mu)) / (2 * np.pi * i0(kappa))
        Pq = np.array([quad(f, edges[k], edges[k + 1], epsabs=1e-14)[0] for k in range(16)])
        err = np.max(np.abs(P - Pq))
        print(f"  (i) VM(kappa=4) bin integrals: max |Fourier - quad| = {err:.2e}")
        self.assertLess(err, 1e-10)
        # (ii) cue-noise convolution density vs Monte Carlo
        rng = np.random.default_rng(1)
        n = 400000
        y = rng.vonmises(0, 4.0, n) + rng.vonmises(0, 8.0, n)
        y = (y + np.pi) % (2 * np.pi) - np.pi
        cnt = np.bincount(to_bin(y, 64), minlength=64)
        Pc = fourier_bin_probs(np.array([0.0]), vm_A(4.0) * vm_A(8.0), 64)[0]
        z = (cnt - n * Pc) / np.sqrt(n * Pc * (1 - Pc))
        chi2 = float(np.sum(z ** 2))
        print(f"  (ii) VM(4)*VM(8) density vs MC (64 bins, n={n}): chi2 = {chi2:.1f} (dof ~63), "
              f"max|z| = {np.max(np.abs(z)):.2f}")
        self.assertLess(chi2, 63 + 5 * np.sqrt(2 * 63))
        dens = np.exp(fourier_logdensity(np.linspace(-np.pi, np.pi, 2001), vm_A(4.0) * vm_A(8.0)))
        self.assertAlmostEqual(float(np.trapezoid(dens, np.linspace(-np.pi, np.pi, 2001))), 1.0, 6)
        # (iii) calibration identities on fresh items
        t = self.task
        w = t["world"]
        mask = t["cue_mask"]
        rng = np.random.default_rng(2)
        x, lab = w.sample(20000, rng, return_labels=True)
        cue = w.make_cues(x, mask, rng)
        post = w.posterior(cue, mask)
        a = post[np.arange(len(lab)), lab]
        b = np.sum(post ** 2, 1)
        d = a - b
        zc = d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))
        print(f"  (iii) prototype posterior: E[w_true] = {a.mean():.4f}, E[sum w^2] = {b.mean():.4f}, "
              f"z = {zc:+.2f}")
        self.assertLess(abs(zc), 3.0)
        pb = w.bayes_predict(cue, mask, 16)
        bt = to_bin(x[:, ~mask], 16)
        a2 = np.take_along_axis(pb, bt[:, :, None], 2)[:, :, 0].mean(1)
        b2 = np.sum(pb ** 2, 2).mean(1)
        d2 = a2 - b2
        z2 = d2.mean() / (d2.std(ddof=1) / np.sqrt(len(d2)))
        print(f"  (iii) target predictive: E[p(true bin)] = {a2.mean():.4f}, E[sum p^2] = {b2.mean():.4f}, "
              f"z = {z2:+.2f}")
        self.assertLess(abs(z2), 3.0)

    def test_c4_exact_kl(self):
        print("\n(c4) exact_kl_bits sanity instrument")
        rng = np.random.default_rng(3)
        mu = rng.uniform(-np.pi, np.pi, (1, 3))
        kappa = 2.5
        w = PrototypeWorld(3, [np.arange(3)], [mu], [[0]], kappa=kappa, kappa_cue=None)
        # model equal to the world: bias-only with h = kappa e^{i mu}, T = 1
        p = {"K": np.zeros((3, 3)), "L": None, "J": None, "h": kappa * np.exp(1j * mu[0])}
        kl0 = exact_kl_bits(EnergyModel(p).energy, w, T=1.0, grid=32)
        # uniform model: KL = sum_i [kappa A1 - log I0(kappa)] / ln 2
        klu = exact_kl_bits(lambda X: np.zeros(len(X)), w, T=1.0, grid=32)
        klu_an = 3 * (kappa * i1(kappa) / i0(kappa) - np.log(i0(kappa))) / np.log(2)
        # decoupled hidden unit (n_hid = 1, zero couplings to it) leaves the marginal unchanged
        p4 = {"K": np.zeros((4, 4)), "L": None, "J": None,
              "h": np.concatenate([kappa * np.exp(1j * mu[0]) * 0.7, [0.9 + 0.2j]])}
        p3 = {"K": np.zeros((3, 3)), "L": None, "J": None, "h": p4["h"][:3]}
        kl_h = exact_kl_bits(EnergyModel(p4).energy, w, T=1.0, grid=24, n_hid=1)
        kl_v = exact_kl_bits(EnergyModel(p3).energy, w, T=1.0, grid=24)
        print(f"  model == world: KL = {kl0:.2e} bits | uniform model: {klu:.6f} bits "
              f"(analytic {klu_an:.6f}) | decoupled hidden: {kl_h:.8f} vs visible-only {kl_v:.8f}")
        self.assertLess(abs(kl0), 1e-8)
        self.assertAlmostEqual(klu, klu_an, places=6)
        self.assertAlmostEqual(kl_h, kl_v, places=8)
        self.assertGreater(kl_v, 1e-3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
