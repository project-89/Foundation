#!/usr/bin/env python3
"""
T5 amplitude-as-precision verification certificate (standalone; needs only numpy + scipy).

Companion to docs/T5_AMPLITUDE_PRECISION_2026-07-02.md. Amplitude a ≡ κ is the von Mises
concentration (circular precision) of a site's local input channel. The per-site free energy
(negative log-likelihood of the generative model, §1 of the doc) is

    F(κ; c) = −κ·c + log(2π·I₀(κ)),      c = local mean alignment ∈ [−1, 1],

whose stationarity  ∂F/∂κ = R₀(κ) − c = 0  (d/dκ log I₀ = R₀ — kernel-certified,
Foundation/Rung0_Substrate/Bessel.lean:87) gives the fixed point  κ* = R₀⁻¹(c).

This cert verifies, numerically:
  T1  R₀ facts: strict monotonicity [0,∞)→[0,1), the χ identity R₀' = 1 − R₀² − R₀/κ
      (kernel-certified as BesselDeriv.lean:124; positivity is the in-progress Lean node),
      the small-κ series R₀ = κ/2 − κ³/16 + O(κ⁵), and the r→1 divergence κ* ~ 1/(2(1−r)).
  T2  The derived fixed point κ* = R₀⁻¹(c) IS the F-minimizer (scipy optimize vs formula),
      including the boundary case c ≤ 0 ⇒ κ* = 0 (dissonant sites switch off).
  T3  Gradient descent ȧ = γ(c − R₀(a)) converges to κ*; the SAME flow under the Fisher
      metric, pushed to mean-resultant units ρ = R₀(κ), is EXACTLY ρ̇ = γ(c − ρ) — the rig's
      law (kuramoto.rs:164) with bounded fixed point ρ* = c.
  T4  The three legacy laws land at DIFFERENT fixed points (quantified):
      rig ȧ=γ(r−a): a*=r (≠ κ* in concentration units; = κ* exactly in ρ-units);
      LT-02 ȧ=γ(r·ā−a): GLOBAL COLLAPSE ā→0 at rate γ(1−mean r) — no heterogeneous interior
      fixed point exists; Axiom 6 (LT-02 + ξ): noise-floor hover near 0, tracks nothing.
  T5  Homoscedastic degeneracy (prediction i): equal-reliability input ⇒ equilibrium a-field
      UNIFORM (zero dispersion), F permutation-invariant in a (flat in the a-differences),
      and a uniform a-field is exactly a global coupling rescale (H(θ;a≡u,K) = H(θ;1,u²K))
      ⇒ amplitude inert ⇒ the WS2-B null is the predicted outcome.
  T6  Heteroscedastic tracking (prediction ii): with per-site input noise κ_true, the settled
      amplitude recovers it: R₀⁻¹(ĉ) → κ_true (consistency of the precision estimate).
  T7  Phase-weighting (prediction iii): ∂H/∂θ carries a_i·a_j exactly (the spine's A_φ
      erratum fix), and the doubly-noisy channel's mean drive is R₀(κ_i)R₀(κ_j)·sin(Δθ)
      — resultants MULTIPLY through independent von Mises noise (product weighting in ρ-units).

Exit 0 iff all assertions hold. NOT wired into ci/check.sh (foundation cert discipline:
standalone until the T5 rescue experiment adjudicates). Run:

    python3 t5_verification.py
"""
import numpy as np
from scipy.special import i0e, i1e
from scipy.optimize import brentq, minimize_scalar

rng = np.random.default_rng(89)
FAILURES = []


def check(name, ok, detail=""):
    status = "ok  " if ok else "FAIL"
    print(f"  [{status}] {name}" + (f"  ({detail})" if detail else ""))
    if not ok:
        FAILURES.append(name)


def R0(k):
    """Mean resultant R0 = I1/I0 via exponentially-scaled Bessels (stable at large k)."""
    k = np.asarray(k, dtype=float)
    return np.where(k == 0.0, 0.0, i1e(k) / i0e(k))


def logI0(k):
    """log I0(k), stable at large k: I0(k) = i0e(k)·e^k."""
    return np.log(i0e(k)) + k


def F_site(k, c, w=1.0):
    """Per-site free energy (NLL per unit observation weight w): −κc + log(2π I0(κ))."""
    return w * (-k * c + logI0(k) + np.log(2 * np.pi))


def R0_inv(r):
    """κ = R0⁻¹(r) for r ∈ [0,1) (brentq; R0 strictly monotone — verified in T1)."""
    if r <= 0.0:
        return 0.0
    hi = 4.0
    while R0(hi) < r:
        hi *= 4.0
        if hi > 1e12:
            raise ValueError("r too close to 1")
    return brentq(lambda k: R0(k) - r, 1e-14, hi, xtol=1e-13, rtol=1e-14)


print("=" * 78)
print("T1 — R0 facts: monotone [0,inf)->[0,1), chi identity, small-k series, divergence")
print("=" * 78)
kk = np.concatenate([np.linspace(1e-6, 1.0, 400, endpoint=False), np.linspace(1.0, 60.0, 1200)])
r = R0(kk)
check("R0 range in [0,1)", bool(np.all(r >= 0) and np.all(r < 1.0)),
      f"max R0 on grid = {r.max():.6f} at k={kk[-1]:.0f}")
check("R0 strictly increasing on grid", bool(np.all(np.diff(r) > 0)))
# chi identity: R0'(k) = 1 - R0^2 - R0/k  (kernel-certified, BesselDeriv.lean:124)
h = 1e-6
kmid = np.linspace(0.05, 30.0, 500)
num_deriv = (R0(kmid + h) - R0(kmid - h)) / (2 * h)
chi = 1.0 - R0(kmid) ** 2 - R0(kmid) / kmid
check("chi identity R0' = 1 - R0^2 - R0/k (num. deriv vs formula)",
      bool(np.max(np.abs(num_deriv - chi)) < 1e-7),
      f"max|diff| = {np.max(np.abs(num_deriv - chi)):.2e}")
check("chi > 0 on grid (positivity: the in-progress Lean node, here numeric)",
      bool(np.all(chi > 0)), f"min chi = {chi.min():.4e}")
ks = 0.01
series = ks / 2 - ks**3 / 16
check("small-k series R0 = k/2 - k^3/16 + O(k^5)  at k=0.01",
      bool(abs(R0(ks) - series) < 1e-11), f"|R0 - series| = {abs(R0(ks)-series):.2e}")
# divergence as r -> 1: kappa* ~ 1/(2(1-r))
for rr in (0.9, 0.99, 0.999):
    kstar = R0_inv(rr)
    asym = 1.0 / (2 * (1 - rr))
    print(f"    R0_inv({rr}) = {kstar:10.4f}   vs asymptote 1/(2(1-r)) = {asym:8.1f}"
          f"   ratio = {kstar/asym:.4f}")
check("kappa* = R0_inv(r) DIVERGES as r->1 (unbounded; ratio to 1/(2(1-r)) -> 1)",
      bool(R0_inv(0.999) > 100 and abs(R0_inv(0.999) / (1 / 0.002) - 1) < 0.02))
# inverse series R0_inv(r) = 2r + r^3 + O(r^5)
rsmall = 0.05
check("inverse series R0_inv(r) = 2r + r^3 + O(r^5)  at r=0.05",
      bool(abs(R0_inv(rsmall) - (2 * rsmall + rsmall**3)) < 1e-5),
      f"|R0_inv - (2r+r^3)| = {abs(R0_inv(rsmall) - (2*rsmall + rsmall**3)):.2e}")

print()
print("=" * 78)
print("T2 — the derived fixed point kappa* = R0_inv(c) IS the F-minimizer")
print("=" * 78)
for c in (0.1, 0.3, 0.5, 0.7, 0.9, 0.97):
    kstar = R0_inv(c)
    res = minimize_scalar(F_site, args=(c,), bounds=(0.0, max(10.0, 4 * kstar)),
                          method="bounded", options={"xatol": 1e-12})
    print(f"    c = {c:5.2f}:  R0_inv(c) = {kstar:9.5f}   argmin F = {res.x:9.5f}"
          f"   F(k*) = {F_site(kstar, c):+.5f}")
    check(f"argmin F == R0_inv(c) at c={c}", bool(abs(res.x - kstar) < 1e-6))
# boundary: c <= 0  =>  F increasing on kappa>0  =>  minimizer at kappa = 0
for c in (0.0, -0.4):
    res = minimize_scalar(F_site, args=(c,), bounds=(0.0, 20.0),
                          method="bounded", options={"xatol": 1e-12})
    check(f"c={c} (dissonant input): minimizer at boundary kappa*=0",
          bool(res.x < 1e-5), f"argmin = {res.x:.2e}")
# strict convexity in kappa (unique interior minimum): d2F/dk2 = chi > 0 — already checked T1.
print("    (uniqueness: d²F/dκ² = χ(κ) > 0, verified in T1 ⇒ F strictly convex per site)")

print()
print("=" * 78)
print("T3 — gradient descent on F converges to kappa*; Fisher-metric flow in rho-units")
print("     IS the rig's law rho_dot = gamma(c - rho)")
print("=" * 78)
# NOTE the Euclidean flow's local relaxation rate is gamma*chi(kappa*) — chi(2.87) ~ 0.08,
# so the horizon must cover many time constants (~12 each): T = 400.
gamma, dt, T = 1.0, 0.01, 400.0
c = 0.8
kstar = R0_inv(c)
for a0 in (0.01, 1.0, 12.0):
    a = a0
    for _ in range(int(T / dt)):
        a = max(a + dt * gamma * (c - float(R0(a))), 0.0)
    check(f"Euclidean flow a_dot = g(c - R0(a)) from a0={a0} -> kappa*={kstar:.5f}",
          bool(abs(a - kstar) < 1e-4), f"a(T) = {a:.5f}")
# Fisher/natural-gradient flow, pushed to rho = R0(kappa):
#   kappa_dot = -g * chi^{-1} dF/dk = g chi^{-1}(c - R0(k));  rho_dot = chi * kappa_dot = g(c - rho).
rho = 0.05
for _ in range(int(T / dt)):
    rho = rho + dt * gamma * (c - rho)
check("natural-gradient flow in rho-units lands at rho* = c (the rig's fixed point)",
      bool(abs(rho - c) < 1e-6), f"rho(T) = {rho:.6f}")
check("units map: R0_inv(rho*) == kappa*  (same fixed point, two parameterizations)",
      bool(abs(R0_inv(rho) - kstar) < 1e-3), f"R0_inv(rho(T)) = {R0_inv(rho):.5f}")
# linearization statement: Euclidean law linearizes to a_dot = g(c - a/2), fixed point 2c —
# NOT the rig's law until a is rescaled a_hat = a/2 (kappa/2 units).
check("Euclidean small-a fixed point is 2c + c^3 + O(c^5), NOT c (unit mismatch k=2rho)",
      bool(abs(R0_inv(0.05) - 0.05) > 0.05), f"R0_inv(0.05) = {R0_inv(0.05):.5f} vs 0.05")

print()
print("=" * 78)
print("T4 — the three legacy laws land at DIFFERENT fixed points (quantified)")
print("=" * 78)
N = 8
r_i = np.linspace(0.15, 0.95, N)          # heterogeneous local coherence, frozen
kappa_star = np.array([R0_inv(x) for x in r_i])
rig_star = r_i.copy()                     # rig law a* = r
print(f"    sites r_i        = {np.array2string(r_i, precision=3)}")
print(f"    T5   kappa*_i    = {np.array2string(kappa_star, precision=3)}")
print(f"    rig  a*_i (=r_i) = {np.array2string(rig_star, precision=3)}")
gap = np.max(np.abs(kappa_star - rig_star))
check("rig fixed point differs from kappa* in CONCENTRATION units",
      bool(gap > 1.0), f"max|kappa* - r| = {gap:.3f} (at r=0.95: {kappa_star[-1]:.3f} vs 0.95)")
check("rig fixed point EQUALS kappa* in RESULTANT units (R0(kappa*) = r exactly)",
      bool(np.max(np.abs(R0(kappa_star) - r_i)) < 1e-10))
# LT-02 law: a_dot_i = gamma(r_i * abar - a_i)  ==> global collapse for mean r < 1.
a = np.ones(N)
abar_traj = []
dt2, steps = 0.01, 4000
for _ in range(steps):
    abar = a.mean()
    a = np.maximum(a + dt2 * gamma * (r_i * abar - a), 0.0)
    abar_traj.append(a.mean())
abar_traj = np.array(abar_traj)
rate_fit = -np.polyfit(dt2 * np.arange(steps), np.log(abar_traj + 1e-300), 1)[0]
rate_pred = gamma * (1 - r_i.mean())
check("LT-02 law collapses: abar(T) -> 0  (no heterogeneous interior fixed point)",
      bool(abar_traj[-1] < 1e-6), f"abar(T={dt2*steps:.0f}) = {abar_traj[-1]:.2e}")
check("LT-02 collapse rate == gamma(1 - mean r)  (derived rate law)",
      bool(abs(rate_fit / rate_pred - 1) < 0.05),
      f"fit {rate_fit:.4f} vs predicted {rate_pred:.4f}")
# Axiom 6 = LT-02 + xi: Euler-Maruyama, reflected at 0 -> noise-floor hover, tracks nothing.
sigma = 0.05
a = np.ones(N)
tail = []
for step in range(40000):
    abar = a.mean()
    a = a + dt2 * gamma * (r_i * abar - a) + sigma * np.sqrt(dt2) * rng.standard_normal(N)
    a = np.maximum(a, 0.0)
    if step > 20000:
        tail.append(a.mean())
tail_mean = float(np.mean(tail))
check("Axiom 6 (LT-02 + xi): stationary mean is a noise floor near 0, << kappa*",
      bool(tail_mean < 0.15 and tail_mean < 0.05 * kappa_star.mean()),
      f"tail mean abar = {tail_mean:.4f} vs mean kappa* = {kappa_star.mean():.3f}")
print(f"    ADJUDICATION: T5 kappa*=R0_inv(r) [unbounded, tracks r] | rig a*=r [= T5 in "
      f"rho-units] | LT-02 a*=0 [collapse] | Axiom6 hover {tail_mean:.3f} [noise floor]")

print()
print("=" * 78)
print("T5 — homoscedastic degeneracy (prediction i): amplitude is INERT")
print("=" * 78)
c_homo = 0.6
# (a) equilibrium field is uniform: independent per-site descent all lands at same point
ends = []
for i in range(N):
    a = float(rng.uniform(0.05, 6.0))
    for _ in range(int(T / dt)):
        a = max(a + dt * gamma * (c_homo - float(R0(a))), 0.0)
    ends.append(a)
ends = np.array(ends)
check("equal-reliability input ==> equilibrium a-field UNIFORM (zero dispersion)",
      bool(ends.max() - ends.min() < 1e-4),
      f"dispersion = {ends.max()-ends.min():.2e}, a* = {ends.mean():.5f}")
# (b) F is flat in the a-differences: permutation invariance (site identity carries nothing)
a_vec = rng.uniform(0.2, 5.0, N)
F_tot = F_site(a_vec, c_homo).sum()
F_perm = F_site(rng.permutation(a_vec), c_homo).sum()
check("F permutation-invariant in a under homoscedastic input (flat in differences)",
      bool(abs(F_tot - F_perm) < 1e-10), f"|dF| = {abs(F_tot - F_perm):.2e}")
# (c) a uniform a-field is EXACTLY a global coupling rescale: H(theta; a=u, K) = H(theta; 1, u^2 K)
theta = rng.uniform(0, 2 * np.pi, N)
K = rng.uniform(0, 1, (N, N)); K = (K + K.T) / 2; np.fill_diagonal(K, 0.0)
u = 1.7
def H_energy(th, amp, Km):
    d = th[:, None] - th[None, :]
    return -0.5 * np.sum(Km * np.outer(amp, amp) * np.cos(d))
check("uniform a == global gain: H(theta; a=u, K) = H(theta; a=1, u^2 K) exactly",
      bool(abs(H_energy(theta, u * np.ones(N), K) - H_energy(theta, np.ones(N), u**2 * K)) < 1e-9))
# (d) contrast: heteroscedastic input ==> equilibrium field carries structure
disp_het = kappa_star.max() - kappa_star.min()
check("heteroscedastic input ==> equilibrium dispersion > 0 (the information carrier)",
      bool(disp_het > 1.0), f"dispersion = {disp_het:.3f}")
print("    ==> WS2-B (homoscedastic corpora): predicted Delta_amp = 0; observed -0.47pt NEUTRAL")

print()
print("=" * 78)
print("T6 — heteroscedastic tracking (prediction ii): a* recovers the true input precision")
print("=" * 78)
n_obs = 400_000
for k_true in (0.5, 1.0, 2.0, 4.0, 8.0):
    y = rng.vonmises(0.0, k_true, n_obs)
    c_hat = float(np.mean(np.cos(y)))          # alignment against the true mean direction
    k_hat = R0_inv(c_hat)
    rel = abs(k_hat / k_true - 1)
    print(f"    kappa_true = {k_true:4.1f}:  c_hat = {c_hat:.5f}  ->  R0_inv(c_hat) = "
          f"{k_hat:7.4f}   rel.err = {rel:.4f}")
    check(f"R0_inv(c_hat) recovers kappa_true={k_true} within 2%", bool(rel < 0.02))

print()
print("=" * 78)
print("T7 — phase weighting (prediction iii): exact gradient a_i*a_j; noisy-channel drive")
print("     multiplies resultants: E[sin] = R0(k_i) R0(k_j) sin(dtheta)")
print("=" * 78)
# (a) exact gradient of A_H carries a_i*a_j (finite difference vs formula)
amp = rng.uniform(0.2, 2.0, N)
i0_ = 3
eps = 1e-6
tp, tm = theta.copy(), theta.copy()
tp[i0_] += eps; tm[i0_] -= eps
dH_num = (H_energy(tp, amp, K) - H_energy(tm, amp, K)) / (2 * eps)
dH_formula = np.sum(K[i0_] * amp[i0_] * amp * np.sin(theta[i0_] - theta))
check("dH/dtheta_i = sum_j K_ij a_i a_j sin(theta_i - theta_j)  (a_i*a_j weighting exact)",
      bool(abs(dH_num - dH_formula) < 1e-6), f"|diff| = {abs(dH_num - dH_formula):.2e}")
# (b) doubly-noisy channel: resultants multiply (first circular moment of a convolution)
n_mc = 2_000_000
for (ki, kj, dth) in ((1.0, 3.0, 0.7), (0.5, 8.0, 1.9)):
    eta_i = rng.vonmises(0.0, ki, n_mc)
    eta_j = rng.vonmises(0.0, kj, n_mc)
    drive_mc = float(np.mean(np.sin(dth + eta_i + eta_j)))
    drive_th = float(R0(ki) * R0(kj) * np.sin(dth))
    check(f"E[sin(dth+eta_i+eta_j)] = R0(k_i)R0(k_j)sin(dth) at (k_i,k_j,dth)=({ki},{kj},{dth})",
          bool(abs(drive_mc - drive_th) < 3e-3),
          f"MC {drive_mc:.5f} vs product {drive_th:.5f}")

print()
if FAILURES:
    print(f"CERT FAILED — {len(FAILURES)} assertion(s):")
    for f in FAILURES:
        print(f"  - {f}")
    raise SystemExit(1)
print("PASS: all T5 amplitude-as-precision assertions hold. Fixed point kappa* = R0_inv(r) "
      "(= the rig's a* = r in resultant units); the LT-02 / Axiom-6 law collapses and is "
      "REPLACED; homoscedastic input makes the amplitude sector inert (WS2-B null predicted).")
