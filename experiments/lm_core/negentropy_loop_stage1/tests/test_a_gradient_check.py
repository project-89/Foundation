"""(a) Gradient check: Langevin-sampled coherence contrast (A1_replica machinery) vs the exact
grid-quadrature KL gradient, on 2 visible + 1 hidden oscillators at fixed couplings.

Exact side (as in design/contrast_check.py): 64^3 grid, p ∝ exp(-beta E),
    clamped = sum_v q(v) sum_h p(h|v) s(v,h),   free = sum_{v,h} p(v,h) s(v,h),
    dKL/dtheta_k = -beta (clamped - free)   (also checked here by central finite differences).
Sampled side: ContrastLearner in replica mode (the SAME inject/run/accumulate code path as
observe()): R clamped replicas each clamped to its own fresh data sample v ~ q per window,
hidden thermalises; R persistent free chains. Per-replica / per-chain averages over windows are
i.i.d. across replicas, which gives the standard errors.

Gate: |sampled - exact| <= 3 SE for EVERY parameter.
Config 1 (the literal rule): real couplings K only, K and q exactly as in contrast_check.py.
Config 2: complex couplings (K and quarter-period bonds L) plus bias fields h.
"""

import os
import sys
import time
import unittest

import numpy as np
from scipy.special import i0

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.learners.contrast import ContrastLearner  # noqa: E402

BETA = 1.3
G = 64
PAIRS = [(0, 1), (0, 2), (1, 2)]          # v1v2, v1h, v2h (coords: v1=0, v2=1, h=2)
COMPS = [((0.3, 1.5), 2.0), ((2.8, -1.0), 3.0)]   # world components (means, kappa)


def world_weights():
    # contrast_check.py mixes unnormalised vm products, so component weights ∝ (2 pi I0(k))^2
    w = np.array([i0(k) ** 2 for _, k in COMPS])
    return w / w.sum()


def sample_world(n, rng):
    w = world_weights()
    c = rng.choice(len(COMPS), size=n, p=w)
    out = np.zeros((n, 2))
    for ci, ((m1, m2), k) in enumerate(COMPS):
        idx = c == ci
        out[idx, 0] = rng.vonmises(m1, k, size=idx.sum())
        out[idx, 1] = rng.vonmises(m2, k, size=idx.sum())
    return out


def exact_stats(K, L=None, h=None):
    """Exact clamped and free expectations of every sufficient statistic on a 64^3 grid."""
    th = np.linspace(0, 2 * np.pi, G, endpoint=False)
    V1, V2, H = np.meshgrid(th, th, th, indexing="ij")
    X = [V1, V2, H]
    E = np.zeros_like(V1)
    for (i, j) in PAIRS:
        E -= K[i, j] * np.cos(X[i] - X[j])
        if L is not None:
            E -= L[i, j] * np.sin(X[i] - X[j])
    if h is not None:
        for i in range(3):
            E -= h[i].real * np.cos(X[i]) + h[i].imag * np.sin(X[i])
    w = np.exp(-BETA * (E - E.min()))
    p = w / w.sum()
    cond = p / p.sum(2, keepdims=True)

    def vm(x, m, k):
        return np.exp(k * np.cos(x - m))

    q = sum(vm(V1[:, :, 0], m1, k) * vm(V2[:, :, 0], m2, k) for (m1, m2), k in COMPS)
    q /= q.sum()
    stats = {}
    for (i, j) in PAIRS:
        stats[("cos", i, j)] = np.cos(X[i] - X[j])
        if L is not None:
            stats[("sin", i, j)] = np.sin(X[i] - X[j])
    if h is not None:
        for i in range(3):
            stats[("hc", i)] = np.cos(X[i])
            stats[("hs", i)] = np.sin(X[i])
    out = {}
    for key, s in stats.items():
        free = float((p * s).sum())
        clamped = float((q[:, :, None] * cond * s).sum())
        out[key] = (clamped, free)

    def KL(Kx, Lx, hx):
        E2 = np.zeros_like(V1)
        for (i, j) in PAIRS:
            E2 -= Kx[i, j] * np.cos(X[i] - X[j])
            if Lx is not None:
                E2 -= Lx[i, j] * np.sin(X[i] - X[j])
        if hx is not None:
            for i in range(3):
                E2 -= hx[i].real * np.cos(X[i]) + hx[i].imag * np.sin(X[i])
        w2 = np.exp(-BETA * (E2 - E2.min()))
        pv = (w2 / w2.sum()).sum(2)
        return float((q * np.log(q / pv)).sum())

    # finite-difference cross-check of the contrast identity on the K bonds
    fd = {}
    eps = 1e-5
    for (i, j) in PAIRS:
        Kp, Km = K.copy(), K.copy()
        Kp[i, j] += eps; Kp[j, i] += eps
        Km[i, j] -= eps; Km[j, i] -= eps
        fd[("cos", i, j)] = (KL(Kp, L, h) - KL(Km, L, h)) / (2 * eps)
    return out, fd


def sampled_stats(K, L, h, R, n_windows, n_burn, n_meas, dt, seed):
    cfg = {"n_hid": 1, "coupling": "complex" if L is not None else "real",
           "bias": h is not None, "T": 1.0 / BETA, "dt": dt, "R": R, "eta": 0.0}
    lrn = ContrastLearner(2, cfg, seed)
    lrn.body.set_params({"K": K, "L": L, "J": None, "h": h})
    rng = np.random.default_rng(seed + 1000)
    Cc = np.zeros((R, 3, 3), dtype=complex); mc = np.zeros((R, 3), dtype=complex)
    Cf = np.zeros((R, 3, 3), dtype=complex); mf = np.zeros((R, 3), dtype=complex)
    lrn.contrast_estimate(sample_world(R, rng), 4 * n_burn, 1)   # initial equilibration
    for _ in range(n_windows):
        sc, sf = lrn.contrast_estimate(sample_world(R, rng), n_burn, n_meas, per_row=True)
        Cc += sc["C_rows"]; mc += sc["m_rows"]; Cf += sf["C_rows"]; mf += sf["m_rows"]
    Cc /= n_windows; mc /= n_windows; Cf /= n_windows; mf /= n_windows
    per = {}
    for (i, j) in PAIRS:
        per[("cos", i, j)] = (Cc[:, i, j].real, Cf[:, i, j].real)
        if L is not None:
            per[("sin", i, j)] = (Cc[:, i, j].imag, Cf[:, i, j].imag)
    if h is not None:
        for i in range(3):
            per[("hc", i)] = (mc[:, i].real, mf[:, i].real)
            per[("hs", i)] = (mc[:, i].imag, mf[:, i].imag)
    return per


def compare(exact, per, label):
    rows = []
    for key, (c_ex, f_ex) in exact.items():
        cs, fs = per[key]
        est = cs.mean() - fs.mean()
        se = np.sqrt(cs.var(ddof=1) / len(cs) + fs.var(ddof=1) / len(fs))
        ex = c_ex - f_ex
        z = (est - ex) / se
        rows.append((key, ex, est, se, z))
        print(f"  [{label}] {str(key):16s} exact(clamped-free)={ex:+.5f}  "
              f"sampled={est:+.5f} +/- {se:.5f}  z={z:+.2f}")
    return rows


class TestGradientCheck(unittest.TestCase):
    R, N_WIN, T_BURN, T_MEAS, DT = 4000, 10, 4.0, 4.0, 0.005

    def _run(self, K, L, h, label, seed):
        t0 = time.time()
        exact, fd = exact_stats(K, L, h)
        for (i, j) in PAIRS:
            c, f = exact[("cos", i, j)]
            print(f"  [{label}] identity check v{i}{j}: FD dKL/dK={fd[('cos', i, j)]:+.8f}  "
                  f"-beta(clamped-free)={-BETA * (c - f):+.8f}")
            self.assertAlmostEqual(fd[("cos", i, j)], -BETA * (c - f), places=6)
        nb, nm = int(self.T_BURN / self.DT), int(self.T_MEAS / self.DT)
        per = sampled_stats(K, L, h, self.R, self.N_WIN, nb, nm, self.DT, seed)
        rows = compare(exact, per, label)
        zs = np.array([r[4] for r in rows])
        print(f"  [{label}] max|z| = {np.max(np.abs(zs)):.2f} over {len(zs)} parameters; "
              f"R={self.R} replicas x {self.N_WIN} windows, dt={self.DT}, "
              f"burn {self.T_BURN} + meas {self.T_MEAS} time units/window  ({time.time() - t0:.0f}s)")
        return zs

    def test_real_couplings_contrast_check_config(self):
        print("\n(a1) real couplings K only (the literal rule), K and world of contrast_check.py")
        rng = np.random.default_rng(0)
        kv = {k: rng.normal(0, 0.8) for k in ("v1v2", "v1h", "v2h")}
        K = np.zeros((3, 3))
        for (i, j), k in zip(PAIRS, ("v1v2", "v1h", "v2h")):
            K[i, j] = K[j, i] = kv[k]
        zs = self._run(K, None, None, "real", seed=11)
        self.assertTrue(np.all(np.abs(zs) <= 3.0), f"z-scores {zs}")

    def test_complex_couplings_with_bias(self):
        print("\n(a2) complex couplings (K + quarter-period bonds L) + bias fields h")
        rng = np.random.default_rng(5)
        K = np.zeros((3, 3)); L = np.zeros((3, 3))
        for (i, j) in PAIRS:
            K[i, j] = K[j, i] = rng.normal(0, 0.8)
            L[i, j] = rng.normal(0, 0.8); L[j, i] = -L[i, j]
        h = rng.normal(0, 0.5, 3) + 1j * rng.normal(0, 0.5, 3)
        zs = self._run(K, L, h, "complex", seed=12)
        self.assertTrue(np.all(np.abs(zs) <= 3.0), f"z-scores {zs}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
