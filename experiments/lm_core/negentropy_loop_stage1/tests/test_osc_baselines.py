"""Oscillator-family and intervention nulls: C_gaussian_twin, H_native_clr, G_heat_matched,
I_frozen, I_shuffled, and negloop.interventions (spectrum_null, timeconstant_null).

1  every arm constructs with its DEFAULT cfg, observes 50 T1 train samples, and predict returns
   valid probabilities (T1 and T3 masks) that ignore masked cue values; thermo is a ledger.
2  G_heat_matched (default match='heat') dissipates within 10% of A1_replica's Q_bath over 300
   T1 samples (same seed, same stream). The literal norm-matched variant (match='norm') is run
   and its ratio PRINTED; it is not heat-matched (see osc_nulls.py doc) and is not gated here.
3  spectrum_null preserves eigenvalues to 1e-10 (complex Hermitian and real), exact zero
   diagonal, Hermitian, eigenvectors actually changed; params wrapper keeps h; predict works.
4  timeconstant_null: analytic Hessian vs finite differences; ground state is a minimum;
   relaxation rate matched (exactly without bias; by bisection with bias).
5  Gaussian twin physics: budget within 20% of A1; midpoint heat closure exact to rounding;
   projected-normal density vs log-domain quadrature; contrast update = exact log-likelihood
   gradient (finite differences, tiny config); RB predict vs exact posterior predictive.
6  H_native_clr: one update equals the CLR formula bond by bond (K, L upper triangle, h);
   R0 = I1/I0; h stays exactly 0; no bond changes sign.
7  I_frozen: parameters bitwise unchanged, W_param = 0, drawn scales match the cfg.
8  I_shuffled: shuffle buffer preserves marginals and destroys joint structure (~1/S).
Test data is never used: cues come from the val split only for contract checks and
estimator-agreement checks (no selection).
"""

import json
import os
import sys
import time
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import iv

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.api import check_predict_output  # noqa: E402
from negloop.body import EnergyModel, init_params, params_M  # noqa: E402
from negloop.interventions import (energy_hessian, relaxation_rate, spectrum_null,  # noqa: E402
                                   spectrum_null_params, timeconstant_null,
                                   timeconstant_null_params)
from negloop.learners.contrast import A1Replica  # noqa: E402
from negloop.learners.gaussian_twin import (CGaussianTwin, a1_param_count,  # noqa: E402
                                            gauss_param_count, precision,
                                            projected_normal_logpdf)
from negloop.learners.osc_nulls import (GHeatMatched, HNativeCLR, IFrozen, IShuffled,  # noqa: E402
                                        ShuffleBuffer, bessel_R0)
from negloop.metrics import info_summary  # noqa: E402
from negloop.world import make_task  # noqa: E402

FAST_PREDICT = {"n_chains": 4, "n_burn": 40, "n_samp": 40, "thin": 5}
LEDGER_KEYS = {"Q_bath", "W_param", "W_clamp", "dU_total", "steps", "closure_residual", "dS_med"}


def _json_ok(d):
    json.dumps(d, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))


class TestOscBaselines(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.task = make_task("T1", {}, seed=0)

    # ------------------------------------------------------------------ 1
    def test_1_arms_construct_observe_predict(self):
        t = self.task
        cue, mask, _ = t["val"]
        cue, n = cue[:20], 20
        arms = [
            (CGaussianTwin, {}),
            (HNativeCLR, {}),
            (GHeatMatched, {}),
            (GHeatMatched, {"match": "norm"}),
            (IFrozen, {}),
            (IShuffled, {"shuffle_buffer": 8}),
        ]
        print("\n(1) default-cfg arms, 50 T1 train samples, predict on 20 val cues")
        for cls, extra in arms:
            with self.subTest(arm=cls.name, extra=extra):
                cfg = dict(extra, predict_proto=FAST_PREDICT)
                lrn = cls(6, cfg, seed=3)
                xs = t["train_stream"][:50].copy()
                t0 = time.time()
                for x in xs:
                    lrn.observe(x)
                t_obs = time.time() - t0
                np.testing.assert_array_equal(xs, t["train_stream"][:50])
                p = lrn.predict(cue, mask, 16, np.random.default_rng(0))
                check_predict_output(p, n, 2, 16)
                cue2 = cue.copy()
                cue2[:, ~mask] = np.random.default_rng(5).uniform(-3, 3, (n, 2))
                p2 = lrn.predict(cue2, mask, 16, np.random.default_rng(0))
                np.testing.assert_array_equal(p, p2)
                m3 = np.ones(6, bool)
                m3[[2, 5]] = False
                check_predict_output(lrn.predict(cue, m3, 16, np.random.default_rng(0)), n, 2, 16)
                th = lrn.thermo()
                self.assertTrue(LEDGER_KEYS <= set(th))
                _json_ok(th)
                self.assertLess(th["closure_rel"], 1e-2)
                self.assertGreater(lrn.n_params(), 0)
                hp = cls.hp_space()
                self.assertTrue(len(hp) > 0 and all(isinstance(h, dict) for h in hp))
                print(f"  {cls.name:16s} {str(extra):22s} n_params={lrn.n_params():4d} "
                      f"|hp|={len(hp):3d} Q_bath={th['Q_bath']:9.1f} chains={th['n_chains']:3d} "
                      f"closure_rel={th['closure_rel']:.1e}  observe {t_obs:.2f}s")

    # ------------------------------------------------------------------ 2
    def test_2_g_heat_matched_to_a1(self):
        t = self.task
        n = 300
        xs = t["train_stream"][:n]
        a1 = A1Replica(6, {}, seed=0)
        for x in xs:
            a1.observe(x)
        g = GHeatMatched(6, {}, seed=0)
        for x in xs:
            g.observe(x)
        gn = GHeatMatched(6, {"match": "norm"}, seed=0)
        for x in xs:
            gn.observe(x)
        ta, tg, tn = a1.thermo(), g.thermo(), gn.thermo()
        r = tg["Q_bath"] / ta["Q_bath"]
        rn = tn["Q_bath"] / ta["Q_bath"]
        print(f"\n(2) T1 seed 0, {n} samples, learner seed 0, both 64 chains")
        for lab, th in (("A1_replica", ta), ("G heat (default)", tg), ("G norm (literal)", tn)):
            print(f"  {lab:17s} Q_bath={th['Q_bath']:9.1f} W_param={th['W_param']:9.1f} "
                  f"W_clamp={th['W_clamp']:9.1f} dU={th['dU_total']:8.1f} "
                  f"closure_rel={th['closure_rel']:.1e}")
        print(f"  Q_G/Q_A1: heat-matched {r:.4f} (gate |r-1| <= 0.10); literal norm-matched "
              f"{rn:.4f} (not gated; reported)")
        print(f"  G shadow reference Q = {tg['Q_ref']:.1f} (independent A1 run: {ta['Q_bath']:.1f}); "
              f"G log-scale total {tg['log_scale_total']:+.3f}")
        self.assertEqual(tg["Q_ref"], ta["Q_bath"])        # shadow == independent A1 (same seed)
        self.assertLessEqual(abs(r - 1.0), 0.10)
        # the random update must not carry A1's parameters: G's couplings differ from A1's
        self.assertGreater(np.linalg.norm(g.body.params["K"] - a1.body.params["K"]), 0.5)

    # ------------------------------------------------------------------ 3
    def test_3_spectrum_null(self):
        rng = np.random.default_rng(0)
        lrn = A1Replica(6, {}, seed=0)
        for x in self.task["train_stream"][:100]:
            lrn.observe(x)
        p = lrn.body.params
        M = params_M(p)
        lam = np.linalg.eigvalsh(M)
        Mn, info = spectrum_null(M, rng, return_info=True)
        err = np.max(np.abs(np.linalg.eigvalsh(Mn) - lam))
        print(f"\n(3) spectrum_null on A1_replica after 100 samples (N=18, complex): "
              f"max|d eig| = {err:.2e}, rotations {info['n_rotations']}, residual diag before "
              f"zeroing {info['residual_diag_max']:.1e}, ||M'-M||_F/||M||_F = "
              f"{np.linalg.norm(Mn - M) / np.linalg.norm(M):.3f}")
        self.assertLess(err, 1e-10)
        self.assertTrue(np.all(np.diag(Mn) == 0))
        self.assertLess(np.max(np.abs(Mn - np.conj(Mn.T))), 1e-14)
        self.assertGreater(np.linalg.norm(Mn - M) / np.linalg.norm(M), 0.5)
        Kn = spectrum_null(p["K"], rng)
        errK = np.max(np.abs(np.linalg.eigvalsh(Kn) - np.linalg.eigvalsh(p["K"])))
        self.assertFalse(np.iscomplexobj(Kn))
        self.assertLess(errK, 1e-10)
        self.assertTrue(np.all(np.diag(Kn) == 0))
        self.assertLess(np.max(np.abs(Kn - Kn.T)), 1e-14)
        pn, pinfo = spectrum_null_params(p, np.random.default_rng(1))
        self.assertLess(pinfo["spectrum_max_abs_err_params"], 1e-10)
        np.testing.assert_array_equal(pn["h"], p["h"])
        self.assertLess(np.max(np.abs(pn["L"] + pn["L"].T)), 1e-15)
        print(f"  real K: max|d eig| = {errK:.2e}; params wrapper: "
              f"{pinfo['spectrum_max_abs_err_params']:.2e}")
        # the runner's use: predict with the nulled params (same protocol)
        cue, mask, _ = self.task["val"]
        lrn.cfg["predict_proto"] = FAST_PREDICT
        check_predict_output(lrn.predict_with_params(pn, cue[:10], mask, 16,
                                                     np.random.default_rng(0)), 10, 2, 16)
        # reproducible given the rng
        np.testing.assert_array_equal(spectrum_null(M, np.random.default_rng(7)),
                                      spectrum_null(M, np.random.default_rng(7)))

    # ------------------------------------------------------------------ 4
    def test_4_timeconstant_null(self):
        rng = np.random.default_rng(1)
        p = init_params(18, rng, "complex", True, False, 0.3)
        p["h"] = (rng.standard_normal(18) + 1j * rng.standard_normal(18)) / np.sqrt(2)
        th = rng.uniform(-np.pi, np.pi, 18)
        H = energy_hessian(th, p)
        m = EnergyModel(p)
        eps = 1e-6
        Hfd = np.zeros((18, 18))
        for k in range(18):
            e = np.zeros(18)
            e[k] = eps
            Hfd[:, k] = (m.grad((th + e)[None])[0] - m.grad((th - e)[None])[0]) / (2 * eps)
        herr = np.max(np.abs(H - Hfd))
        self.assertLess(herr, 1e-6)
        rr = relaxation_rate(p)
        self.assertGreater(rr["min_eig"], -1e-8)
        M = params_M(p)
        Mn0, i0 = timeconstant_null(M, np.random.default_rng(2), return_info=True)
        Mn1, i1 = timeconstant_null(M, np.random.default_rng(2), h=p["h"], return_info=True)
        print(f"\n(4) Hessian vs FD max err {herr:.1e}; ground-state rate {rr['rate']:.4f} "
              f"(min Hessian eig {rr['min_eig']:.3e})")
        print(f"  no bias : target {i0['target_rate']:.6f} achieved {i0['achieved_rate']:.6f} "
              f"rel {i0['rel_mismatch']:.1e} scale {i0['scale']:.4f}")
        print(f"  with h  : target {i1['target_rate']:.6f} achieved {i1['achieved_rate']:.6f} "
              f"rel {i1['rel_mismatch']:.1e} scale {i1['scale']:.4f} {i1['note']}")
        self.assertLess(i0["rel_mismatch"], 1e-9)
        self.assertLess(i1["rel_mismatch"], 1e-6)
        for Mn in (Mn0, Mn1):
            self.assertTrue(np.all(np.diag(Mn) == 0))
            self.assertLess(np.max(np.abs(Mn - np.conj(Mn.T))), 1e-14)
        pn, info = timeconstant_null_params(p, np.random.default_rng(3))
        self.assertLess(info["rel_mismatch"], 1e-6)
        np.testing.assert_array_equal(pn["h"], p["h"])
        self.assertAlmostEqual(relaxation_rate(pn)["rate"], info["target_rate"], places=6)

    # ------------------------------------------------------------------ 5
    def test_5_gaussian_twin_physics(self):
        print("\n(5) Gaussian twin")
        # (a) budget
        for n_hid, coupling in ((6, "complex"), (12, "complex"), (24, "complex"), (12, "real")):
            c = CGaussianTwin(6, {"n_hid": n_hid, "coupling": coupling}, seed=0)
            a1 = a1_param_count(6, n_hid, coupling)
            rel = c.n_params() / a1 - 1
            print(f"  budget n_hid={n_hid:2d} {coupling:7s}: A1 {a1:4d}, twin H={c.H:2d} "
                  f"D={c.D:2d} -> {c.n_params():4d} ({rel:+.1%})")
            self.assertLessEqual(abs(rel), 0.20)
            self.assertEqual(c.n_params(), gauss_param_count(6, c.H))
        # (b) exact midpoint closure (quadratic energy)
        C = CGaussianTwin(6, {}, seed=0)
        for x in self.task["train_stream"][:300]:
            C.observe(x)
        th = C.thermo()
        print(f"  300 samples: Q_bath={th['Q_bath']:.1f} W_param={th['W_param']:.1f} "
              f"W_clamp={th['W_clamp']:.1f} residual={th['closure_residual']:.2e} "
              f"closure_rel={th['closure_rel']:.1e} max per-chain |r|={th['closure_chain_max_abs']:.1e}; "
              f"PD projections {th['n_pd_projections']}/300 (min alpha {th['min_shrink_alpha']:.3f}), "
              f"lambda(P) in [{th['lambda_min_P_seen']:.3f}, {th['lambda_max_P_seen']:.3f}]")
        self.assertLess(th["closure_rel"], 1e-12)
        ev = np.linalg.eigvalsh(precision(C.params))
        self.assertGreaterEqual(ev[0], C.cfg["pd_floor"] - 1e-12)
        # (c) projected normal vs log-domain quadrature, and normalisation
        rng = np.random.default_rng(0)
        worst, worst_norm = 0.0, 0.0
        for scale in (0.0, 0.5, 2.0, 6.0):
            mu = rng.normal(size=2) * scale
            Bm = rng.normal(size=(2, 2))
            A = Bm @ Bm.T + 0.3 * np.eye(2)
            grid = np.linspace(-np.pi, np.pi, 5, endpoint=False) + 0.3
            lp = projected_normal_logpdf(grid, mu[None], A)[0]
            for tt, l in zip(grid, lp):
                e = np.array([np.cos(tt), np.sin(tt)])
                a = e @ A @ e
                rstar = max(0.0, (e @ A @ mu) / a)
                qmax = -0.5 * (rstar * e - mu) @ A @ (rstar * e - mu)
                rmax = rstar + 40.0 / np.sqrt(a)
                val = quad(lambda r: r * np.exp(-0.5 * (r * e - mu) @ A @ (r * e - mu) - qmax),
                           0.0, rmax, limit=400, epsabs=0.0, epsrel=1e-12, points=[rstar])[0]
                lnum = np.log(val) + qmax + 0.5 * np.log(np.linalg.det(A)) - np.log(2 * np.pi)
                worst = max(worst, abs(l - lnum))
            tot = quad(lambda s: np.exp(projected_normal_logpdf(np.array([s]), mu[None], A)[0, 0]),
                       -np.pi, np.pi, epsabs=1e-13, limit=400)[0]
            worst_norm = max(worst_norm, abs(tot - 1))
        print(f"  projected normal: max |log p - quadrature| = {worst:.1e}; "
              f"max |integral - 1| = {worst_norm:.1e}")
        self.assertLess(worst, 1e-8)
        self.assertLess(worst_norm, 1e-9)
        # (d) contrast update == exact gradient of the mean log-likelihood (tiny config)
        tiny = CGaussianTwin(2, {"n_hid_real": 1, "R": 2, "clip": 0, "pd_floor": 1e-6,
                                 "d_max": 1e6, "stiff_max": 1e6, "init_scale": 0.3}, seed=4)
        prm = tiny.params
        prm["b"] = np.random.default_rng(1).normal(size=tiny.D) * 0.3
        tiny.body.set_params(prm)
        data = np.random.default_rng(2).uniform(-np.pi, np.pi, size=(7, 2))
        V = tiny.embed(data)                                          # (7, 4)
        nv = V.shape[1]

        def mean_loglik(pp):
            P = precision(pp)
            Sig = np.linalg.inv(P)
            mu = Sig @ pp["b"]
            Sv, mv = Sig[:nv, :nv], mu[:nv]
            L = np.linalg.cholesky(Sv)
            z = np.linalg.solve(L, (V - mv).T)
            return float(np.mean(-0.5 * np.sum(z * z, 0) - np.sum(np.log(np.diag(L)))
                                 - 0.5 * nv * np.log(2 * np.pi)))

        P = precision(prm)
        Sig = np.linalg.inv(P)
        mu = Sig @ prm["b"]
        free = {"S": Sig + np.outer(mu, mu), "m": mu}
        hu = np.arange(nv, tiny.D)
        Phh = P[np.ix_(hu, hu)]
        Shh = np.linalg.inv(Phh)
        S_c, m_c = np.zeros((tiny.D, tiny.D)), np.zeros(tiny.D)
        for v in V:
            mh = Shh @ (prm["b"][hu] - P[np.ix_(hu, np.arange(nv))] @ v)
            s = np.concatenate([v, mh])
            S = np.outer(s, s)
            S[np.ix_(hu, hu)] += Shh
            S_c += S / len(V)
            m_c += s / len(V)
        clamped = {"S": S_c, "m": m_c}
        eta = 1e-7
        tiny.cfg.update({"eta": eta, "lam": 0.0})
        before = {k: v.copy() for k, v in tiny.params.items()}
        tiny._update(clamped, free)
        after = tiny.params
        fd_err = 0.0
        h = 1e-6
        for key, idx in (("W", (0, 1)), ("W", (1, 4)), ("W", (3, 4)), ("b", (2,)), ("b", (4,)),
                         ("d", (0,)), ("d", (3,))):
            # one bond parameter w = W_ab = W_ba (E contains -w s_a s_b once): move both entries
            vals = []
            for sgn in (+1, -1):
                q = {k: v.copy() for k, v in before.items()}
                q[key][idx] += sgn * h
                if key == "W":
                    q[key][idx[::-1]] += sgn * h
                vals.append(mean_loglik(q))
            fd = (vals[0] - vals[1]) / (2 * h)
            rule = (after[key][idx] - before[key][idx]) / eta
            fd_err = max(fd_err, abs(rule - fd) / max(1.0, abs(fd)))
        print(f"  contrast update vs FD gradient of mean log-lik (7 bonds/biases/precisions): "
              f"max rel err {fd_err:.1e}")
        self.assertLess(fd_err, 1e-4)
        # (e) RB-sampled predict (protocol) vs the exact posterior predictive
        cue, mask, tg = self.task["val"]
        cue, tg = cue[:100], tg[:100]
        C.cfg["predict_mode"] = "langevin"
        p_rb = C.predict(cue, mask, 16, np.random.default_rng(99))
        C.cfg["predict_mode"] = "exact"
        p_ex = C.predict(cue, mask, 16, np.random.default_rng(99))
        C.cfg["predict_mode"] = "langevin"
        C.cfg["init_predict"] = "naive"
        p_nv = C.predict(cue, mask, 16, np.random.default_rng(99))
        C.cfg["init_predict"] = "conditional"
        prior = self.task["prior"]
        b_rb, b_ex, b_nv = (info_summary(q, tg, prior)["bits"] for q in (p_rb, p_ex, p_nv))
        print(f"  predict, 100 val cues after 300 samples: RB {b_rb:.4f}, exact {b_ex:.4f}, "
              f"RB naive-init {b_nv:.4f} bits; mean|p_RB - p_exact| = "
              f"{np.mean(np.abs(p_rb - p_ex)):.1e}")
        self.assertLess(np.mean(np.abs(p_rb - p_ex)), 3e-3)
        self.assertLess(abs(b_rb - b_ex), 0.01)

    # ------------------------------------------------------------------ 6
    def test_6_native_clr_rule(self):
        x = np.array([0.1, 0.5, 1.2, 1.1, 2.0, 1.4])
        self.assertTrue(np.allclose(bessel_R0(x), iv(1, x) / iv(0, x), rtol=1e-13, atol=0))
        self.assertTrue(np.allclose(bessel_R0(-x), -bessel_R0(x), rtol=0, atol=0))
        H = HNativeCLR(6, {}, seed=5)
        p0 = {k: (None if v is None else v.copy()) for k, v in H.body.params.items()}
        H.observe(self.task["train_stream"][0])
        C = H.last_grad
        eta, lam = H.cfg["eta"], H.cfg["lam"]
        p1 = H.body.params
        worst = 0.0
        for i in range(H.N):
            for j in range(i + 1, H.N):
                k_exp = p0["K"][i, j] + eta * (bessel_R0(p0["K"][i, j]) * C[i, j].real
                                               - 2 * lam * p0["K"][i, j])
                l_exp = p0["L"][i, j] + eta * (bessel_R0(p0["L"][i, j]) * C[i, j].imag
                                               - 2 * lam * p0["L"][i, j])
                worst = max(worst, abs(p1["K"][i, j] - k_exp), abs(p1["K"][j, i] - k_exp),
                            abs(p1["L"][i, j] - l_exp), abs(p1["L"][j, i] + l_exp))
        self.assertLess(worst, 1e-15)
        for x in self.task["train_stream"][1:50]:
            H.observe(x)
        p = H.body.params
        iu = np.triu_indices(H.N, 1)
        self.assertTrue(np.all(p["h"] == 0))
        flips = int(np.sum(np.sign(p["K"][iu]) != np.sign(p0["K"][iu]))
                    + np.sum(np.sign(p["L"][iu]) != np.sign(p0["L"][iu])))
        th = H.thermo()
        print(f"\n(6) H_native_clr: one-step rule error {worst:.1e}; after 50 samples h == 0, "
              f"sign flips {flips}, K_fro {np.linalg.norm(p0['K']):.3f} -> "
              f"{np.linalg.norm(p['K']):.3f}; ledger chains {th['n_chains']}, "
              f"Q_bath {th['Q_bath']:.1f}, closure_rel {th['closure_rel']:.1e}")
        self.assertEqual(flips, 0)
        self.assertEqual(th["n_chains"], H.cfg["R"])

    # ------------------------------------------------------------------ 7
    def test_7_frozen(self):
        I = IFrozen(6, {}, seed=2)
        p0 = {k: (None if v is None else v.copy()) for k, v in I.body.params.items()}
        for x in self.task["train_stream"][:50]:
            I.observe(x)
        for k in ("K", "L", "h"):
            np.testing.assert_array_equal(I.body.params[k], p0[k])
        th = I.thermo()
        self.assertEqual(th["W_param"], 0.0)
        self.assertEqual(th["n_param_updates"], 0)
        iu = np.triu_indices(I.N, 1)
        rms_kl = float(np.sqrt(np.mean(np.concatenate([p0["K"][iu], p0["L"][iu]]) ** 2)))
        rms_h = float(np.sqrt(np.mean(np.abs(p0["h"]) ** 2)))
        print(f"\n(7) I_frozen: drawn rms K/L {rms_kl:.3f} (cfg {I.cfg['frozen_scale']}), "
              f"rms|h| {rms_h:.3f} (cfg {I.cfg['frozen_h_scale']}); 50 samples: W_param 0, "
              f"Q_bath {th['Q_bath']:.1f} = W_clamp {th['W_clamp']:.1f} - dU {th['dU_total']:.1f} "
              f"(+ residual {th['closure_residual']:.1f}; dU includes relaxation from the random start)")
        self.assertLess(abs(rms_kl / I.cfg["frozen_scale"] - 1), 0.15)
        self.assertLess(abs(rms_h / I.cfg["frozen_h_scale"] - 1), 0.35)
        self.assertEqual(len(IFrozen.hp_space()), 24)

    # ------------------------------------------------------------------ 8
    def test_8_shuffle_buffer(self):
        S, n, nv = 64, 3000, 6
        sb = ShuffleBuffer(S, nv, np.random.default_rng(0))
        stream = np.repeat(np.arange(n, dtype=float)[:, None], nv, axis=1)   # value = sample index
        out = [y for y in (sb.push(x) for x in stream) if y is not None]
        out = np.array(out)
        self.assertEqual(len(out), n - S)
        for i in range(nv):                          # each value emitted at most once per coord
            self.assertEqual(len(np.unique(out[:, i])), len(out))
            left = np.setdiff1d(stream[:, i], out[:, i])
            self.assertEqual(len(left), S)           # exactly the S values still buffered
        same = np.mean([np.mean(out[:, i] == out[:, j]) for i in range(nv) for j in range(i + 1, nv)])
        print(f"\n(8) shuffle buffer S={S}: emitted {len(out)}/{n}; fraction of coordinate pairs "
              f"from the same original sample {same:.4f} (1/S = {1 / S:.4f})")
        self.assertLess(same, 3.0 / S)
        # joint structure on T1: circular correlation of coords 4,5 destroyed, marginals kept
        sb2 = ShuffleBuffer(S, nv, np.random.default_rng(1))
        ts = self.task["train_stream"]
        sh = np.array([y for y in (sb2.push(x) for x in ts) if y is not None])

        def circ_corr(a, b):
            sa, sb_ = np.sin(a - np.angle(np.mean(np.exp(1j * a)))), np.sin(b - np.angle(np.mean(np.exp(1j * b))))
            return float(np.sum(sa * sb_) / np.sqrt(np.sum(sa ** 2) * np.sum(sb_ ** 2)))

        c_orig = max(abs(circ_corr(ts[:, i], ts[:, j])) for i in range(nv) for j in range(i + 1, nv))
        c_sh = max(abs(circ_corr(sh[:, i], sh[:, j])) for i in range(nv) for j in range(i + 1, nv))
        print(f"  T1 train stream: max |circular corr| over coord pairs {c_orig:.3f} -> "
              f"{c_sh:.3f} after shuffling")
        self.assertLess(c_sh, 0.1)
        lrn = IShuffled(6, {"shuffle_buffer": 8}, seed=0)
        for x in ts[:20]:
            lrn.observe(x)
        th = lrn.thermo()
        self.assertEqual((th["n_samples_pushed"], th["n_samples_learned"]), (20, 12))


if __name__ == "__main__":
    unittest.main(verbosity=2)
