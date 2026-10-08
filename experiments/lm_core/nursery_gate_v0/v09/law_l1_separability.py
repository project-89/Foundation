#!/usr/bin/env python3
"""L1 (dev, theory check): the addressing floor as a property of the world's channel, from canon Bessel ratios.

World model (world1.py): cue code c in [-pi,pi)^d, presentation = code + von Mises(0, kappa) per site, k = round(d/3)
sites masked per presentation (f = 1 - k/d observed). Statistic (probe A6): cos-match |<p,q>| / (|p||q|) between a
LITERAL prototype p = mean of n masked phasor presentations and a fresh masked presentation q.

Closed-form law (ratio of expectations; R1 = I1(kappa)/I0(kappa) = canon R0, R2 = I2/I0):
  self   S(n)  = f R1^2 / sqrt(1/n + (1 - 1/n) f R1^2)          -> sqrt(f) R1 as n -> infinity
  other  X ~ Rayleigh, sigma^2 = 1/(2d): mean sqrt(pi/(4d)), p95 sqrt(ln 20 / d)   (independent of n, kappa, f)
Spread of S (needed for quantiles): CLT over sites, with per-site moments from the same Bessel ratios (n = 1 exact
form below; general n by the delta method on site-level moments estimated by a 2e5-sample site simulation).
Checks: (a) the law vs the measured A6 table (d = 16, kappa 4, mask 1/3); (b) the predicted 1/sqrt(d) scaling of
the other-cue floor and the n needed for separation, against direct simulation of the generative model at d = 16,
32, 64."""
import numpy as np
from scipy_free_bessel import iv_ratio  # local helper below (no scipy in the pinned runtime)

A6 = {1: (0.536, 0.374, 0.223, 0.425), 2: (0.606, 0.462, 0.226, 0.428), 4: (0.657, 0.536, 0.222, 0.426),
      8: (0.689, 0.580, 0.222, 0.420), 16: (0.706, 0.607, 0.225, 0.428), 32: (0.717, 0.628, 0.223, 0.426)}
Z05 = 1.6449


def law_mean(n, f, R1):
    return f * R1**2 / np.sqrt(1.0 / n + (1.0 - 1.0 / n) * f * R1**2)


def law_spread(n, d, f, kappa, rng, m=200_000):
    """Delta-method sd of S from site-level moments of (Re t, Im t, |p_j|^2, m_qj), t = conj(p_j) q_j, with masks as
    independent Bernoulli(f) per site (the fixed-k correlation is O(1/d))."""
    eps = rng.vonmises(0.0, kappa, size=(m, n + 1))
    msk = rng.random((m, n + 1)) < f
    z = np.where(msk, np.exp(1j * eps), 0.0)
    p, q = z[:, :n].mean(axis=1), z[:, n]
    t = np.conj(p) * q
    V = np.stack([t.real, t.imag, np.abs(p) ** 2, np.abs(q) ** 2])
    mu, C = V.mean(axis=1), np.cov(V)
    a, b, P, Q = mu * d
    S = np.hypot(a, b) / np.sqrt(P * Q)
    g = np.array([a / (np.hypot(a, b) * np.sqrt(P * Q)), b / (np.hypot(a, b) * np.sqrt(P * Q)), -S / (2 * P), -S / (2 * Q)])
    return S, float(np.sqrt(g @ (C * d) @ g))


def simulate(n, d, kappa, rng, reps=4000):
    k = int(round(d / 3))
    def pres(code, cnt):
        noisy = code[None, :] + rng.vonmises(0.0, kappa, size=(cnt, d))
        m = np.ones((cnt, d), bool)
        for r in range(cnt):
            m[r, rng.choice(d, k, replace=False)] = False
        return np.where(m, np.exp(1j * noisy), 0.0)
    cos = lambda p, u: np.abs(np.vdot(p, u)) / (np.linalg.norm(p) * np.linalg.norm(u) + 1e-12)
    S, X = [], []
    for _ in range(reps):
        c, o = rng.uniform(-np.pi, np.pi, d), rng.uniform(-np.pi, np.pi, d)
        z = pres(c, n + 1); p = z[:n].mean(axis=0)
        S.append(cos(p, z[n])); X.append(cos(p, pres(o, 1)[0]))
    return np.array(S), np.array(X)


if __name__ == "__main__":
    kappa = 4.0
    R1, R2 = iv_ratio(1, kappa), iv_ratio(2, kappa)
    rng = np.random.default_rng(20261008)
    print(f"kappa {kappa}: R1 = I1/I0 = {R1:.4f}, R2 = I2/I0 = {R2:.4f}")
    d = 16; f = 1 - round(d / 3) / d
    print(f"\n(a) law vs measured A6 (d={d}, f={f:.4f}); other-cue law: mean {np.sqrt(np.pi/(4*d)):.3f}, p95 {np.sqrt(np.log(20)/d):.3f}")
    print(f"{'n':>3s} | {'self mean law':>13s} {'A6':>6s} | {'self p05 law':>12s} {'A6':>6s} | {'other mean A6':>13s} {'other p95 A6':>12s}")
    for n, (sm, sp, om, op) in A6.items():
        S, sd = law_spread(n, d, f, kappa, rng)
        print(f"{n:3d} | {law_mean(n, f, R1):13.3f} {sm:6.3f} | {S - Z05 * sd:12.3f} {sp:6.3f} | {om:13.3f} {op:12.3f}")
    print("\n(b) scaling with the number of independent sites d (simulation of the generative model vs law)")
    print(f"{'d':>3s} {'n':>3s} | {'self mean sim/law':>17s} | {'self p05 sim/law':>16s} | {'other p95 sim/law':>17s} | {'separates (p05>p95)':>19s}")
    for d in (16, 32, 64):
        f = 1 - round(d / 3) / d
        for n in (1, 2, 4):
            Ssim, Xsim = simulate(n, d, kappa, rng, reps=3000)
            S, sd = law_spread(n, d, f, kappa, rng)
            lp05, op95 = S - Z05 * sd, np.sqrt(np.log(20) / d)
            print(f"{d:3d} {n:3d} | {Ssim.mean():.3f}/{law_mean(n, f, R1):.3f}       | {np.quantile(Ssim, .05):.3f}/{lp05:.3f}      |"
                  f" {np.quantile(Xsim, .95):.3f}/{op95:.3f}       | sim {np.quantile(Ssim,.05) > np.quantile(Xsim,.95)!s:5s} law {lp05 > op95!s:5s}")
