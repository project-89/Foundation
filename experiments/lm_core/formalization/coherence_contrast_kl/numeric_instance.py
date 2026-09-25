"""Referee numeric instance for CoherenceContrastKL.lean.

Evaluates the Lean definitions LITERALLY (same formulas, Lean's Real.log conventions:
log 0 = 0, log x = log|x|) on random finite instances and compares each claimed derivative
against (i) a central finite difference and (ii) a complex-step derivative (machine precision,
valid because every function below is real-analytic in K).

Run: python3 numeric_instance.py
"""
import itertools
import numpy as np

rng = np.random.default_rng(20260922)


def lean_log(x):
    """Lean's Real.log: log|x| for x != 0, and 0 at 0. Works for complex (complex-step) too."""
    x = np.asarray(x)
    if np.iscomplexobj(x):
        return np.log(x)  # only used on positive-real-part arguments
    out = np.zeros_like(x, dtype=float)
    nz = x != 0
    out[nz] = np.log(np.abs(x[nz]))
    return out


# ---- literal transcriptions of the Lean defs; w has shape (|V|, |H|) ----
def clampedZ(b, w):            # Σ_h exp(β w(v,h))           -> shape (|V|,)
    return np.exp(b * w).sum(axis=1)


def jointZ(b, w):              # Σ_x exp(β w x)
    return np.exp(b * w).sum()


def logMarginal(b, w):         # log clampedZ − log jointZ   -> shape (|V|,)
    return np.log(clampedZ(b, w)) - np.log(jointZ(b, w))


def clampedMean(b, w, A):      # Σ_h A(v,h) e^{βw(v,h)} / clampedZ(v)
    return (A * np.exp(b * w)).sum(axis=1) / clampedZ(b, w)


def gibbsMeanOf(b, w, A):      # Σ_x A x e^{βw x} / Σ_x e^{βw x}
    return (A * np.exp(b * w)).sum() / np.exp(b * w).sum()


def crossEntropy(b, w, q):
    return -(q * logMarginal(b, w)).sum()


def klToMarginal(b, w, q):
    return (q * (lean_log(q) - logMarginal(b, w))).sum()


def clampedCoherence(b, w, q, A):
    return (q * clampedMean(b, w, A)).sum()


def freeCoherence(b, w, A):
    return gibbsMeanOf(b, w, A)


def coherenceContrast(b, w, q, A):
    return clampedCoherence(b, w, q, A) - freeCoherence(b, w, A)


def modelMarginal(b, w):
    return clampedZ(b, w) / jointZ(b, w)


def relativeEntropy(p, ref):   # Σ p log(p/ref)
    return (p * np.log(p / ref)).sum()


def visibleFreeEnergy(b, w):   # −(1/β) log clampedZ
    return -(1.0 / b) * np.log(clampedZ(b, w))


def gibbsPartition(b, energy):
    return np.exp(-b * energy).sum()


def nonequilibriumFreeEnergy(b, energy, p):   # <E>_p − β⁻¹ S[p], S = −Σ p log p
    return (p * energy).sum() - (1.0 / b) * (-(p * np.log(p)).sum())


def equilibriumFreeEnergy(b, energy):
    return -(1.0 / b) * np.log(gibbsPartition(b, energy))


def excessFreeEnergy(b, w, p):
    F = visibleFreeEnergy(b, w)
    return nonequilibriumFreeEnergy(b, F, p) - equilibriumFreeEnergy(b, F)


# ---- derivative helpers ----
def central_fd(f, x0, h):
    return (f(x0 + h) - f(x0 - h)) / (2 * h)


def complex_step(f, x0, h=1e-30):
    return np.imag(f(x0 + 1j * h)) / h


def report(name, claimed, f, x0):
    fd4 = central_fd(f, x0, 1e-4)
    fd5 = central_fd(f, x0, 1e-5)
    cs = complex_step(f, x0)
    rel = abs(cs - claimed) / max(1e-300, abs(claimed))
    print(f"  {name:<44s} claimed={claimed:+.12f}  cFD(1e-4)={fd4:+.12f}  cFD(1e-5)={fd5:+.12f}"
          f"  cstep={cs:+.15f}  |cstep-claimed|={abs(cs-claimed):.2e} rel={rel:.2e}")
    return abs(cs - claimed), abs(fd5 - claimed)


worst = {"cstep": 0.0, "fd5": 0.0}


def track(errs):
    worst["cstep"] = max(worst["cstep"], errs[0])
    worst["fd5"] = max(worst["fd5"], errs[1])


# =====================================================================================
print("=== T1: |V|=5, |H|=3, u(K) = K*c + r (affine), random positive q, several beta ===")
nV, nH = 5, 3
c = rng.normal(size=(nV, nH))
r = rng.normal(size=(nV, nH))
q = rng.dirichlet(np.ones(nV))
K0 = rng.normal()
print(f"  q = {np.round(q, 6)}  sum(q) = {q.sum():.15f}  K0 = {K0:+.6f}")
for b in [1.7, 0.35, 0.0, -0.8]:
    u = lambda K: K * c + r
    uprime = c
    C = coherenceContrast(b, u(K0), q, uprime)
    claimed = -b * C
    print(f" beta={b}")
    track(report("crossEntropy_hasDerivAt", claimed, lambda K: crossEntropy(b, u(K), q), K0))
    track(report("klToMarginal_hasDerivAt", claimed, lambda K: klToMarginal(b, u(K), q), K0))
    track(report("relativeEntropy_modelMarginal_hasDerivAt", claimed,
                 lambda K: relativeEntropy(q, modelMarginal(b, u(K))), K0))
    if b != 0.0:
        track(report("excessFreeEnergy_hasDerivAt (claim = -C)", -C,
                     lambda K: excessFreeEnergy(b, u(K), q), K0))
        # identity used in the proof: excess F = (1/β)·KL
        kl = relativeEntropy(q, modelMarginal(b, u(K0)))
        print(f"    identity F[q]-F_eq - KL/beta = {excessFreeEnergy(b, u(K0), q) - kl / b:+.2e}")

# sign comparison against the Boltzmann-machine rule
b = 1.7
C = coherenceContrast(b, (K0 * c + r), q, c)
cs = complex_step(lambda K: klToMarginal(b, K * c + r, q), K0)
print(f"  SIGN: dKL/dK(cstep)={cs:+.12f}; -beta*C={-b*C:+.12f}; +beta*C={+b*C:+.12f}"
      f"  -> matches {'-beta(clamped-free) [BM rule]' if abs(cs + b*C) < abs(cs - b*C) else '+beta (WRONG SIGN)'}")

# logMarginal faithfulness: log p_K(v) with p from the joint Gibbs law marginalized over H
b = 1.7
w = K0 * c + r
P = np.exp(b * w) / np.exp(b * w).sum()
print(f"  logMarginal vs log(sum_h joint Gibbs): max abs diff = "
      f"{np.abs(logMarginal(b, w) - np.log(P.sum(axis=1))).max():.2e}; "
      f"sum of modelMarginal = {modelMarginal(b, w).sum():.15f}")
# clampedMean faithfulness: conditional Gibbs mean given v
cond = P / P.sum(axis=1, keepdims=True)
print(f"  clampedMean vs E[A | v] from joint Gibbs: max abs diff = "
      f"{np.abs(clampedMean(b, w, c) - (cond * c).sum(axis=1)).max():.2e}")

# =====================================================================================
print("\n=== T2: nonlinear u(K) (general hu), |V|=5, |H|=3 ===")
a = rng.normal(size=(nV, nH))
c1, c2, c3 = rng.normal(size=(3, nV, nH))
def u_nl(K):
    return np.sin(a * K) * c1 + K * K * c2 + np.exp(0.3 * K) * c3 + r
def up_nl(K):
    return a * np.cos(a * K) * c1 + 2 * K * c2 + 0.3 * np.exp(0.3 * K) * c3
for b in [1.3, -0.6]:
    claimed = -b * ((q * clampedMean(b, u_nl(K0), up_nl(K0))).sum() - gibbsMeanOf(b, u_nl(K0), up_nl(K0)))
    print(f" beta={b}")
    track(report("crossEntropy_hasDerivAt (nonlinear u)", claimed, lambda K: crossEntropy(b, u_nl(K), q), K0))
    track(report("klToMarginal_hasDerivAt (nonlinear u)", claimed, lambda K: klToMarginal(b, u_nl(K), q), K0))

# =====================================================================================
print("\n=== T3: signed / zero q with sum = 1 (theorem only assumes sum q = 1) ===")
qs = np.array([0.9, -0.4, 0.0, 0.25, 0.25])
print(f"  q = {qs}, sum = {qs.sum()}")
b = 1.1
claimed = -b * coherenceContrast(b, K0 * c + r, qs, c)
track(report("klToMarginal_hasDerivAt (signed q)", claimed, lambda K: klToMarginal(b, K * c + r, qs), K0))
track(report("crossEntropy_hasDerivAt (signed q)", claimed, lambda K: crossEntropy(b, K * c + r, qs), K0))

print("\n=== T3b: is hq load-bearing? q with sum = 1.5 (hypothesis violated) ===")
qb = q * 1.5
claimed_wrong = -b * coherenceContrast(b, K0 * c + r, qb, c)
claimed_fixed = -b * ((qb * clampedMean(b, K0 * c + r, c)).sum() - qb.sum() * gibbsMeanOf(b, K0 * c + r, c))
cs = complex_step(lambda K: crossEntropy(b, K * c + r, qb), K0)
print(f"  cstep={cs:+.12f}  formula-as-stated={claimed_wrong:+.12f} (diff {abs(cs-claimed_wrong):.2e})"
      f"  formula with (sum q)*free={claimed_fixed:+.12f} (diff {abs(cs-claimed_fixed):.2e})")

# =====================================================================================
print("\n=== T4: Kuramoto grid instance (gridPhase, angles 2*pi*k/G) ===")
G, nVo, nHo = 6, 2, 2
ang = 2 * np.pi * np.arange(G) / G
Vst = np.array(list(itertools.product(range(G), repeat=nVo)))   # (G^nV, nV)
Hst = np.array(list(itertools.product(range(G), repeat=nHo)))   # (G^nH, nH)
# phase[v,h,osc]: oscillators indexed Sum.inl i (visible) then Sum.inr j (hidden)
phase = np.concatenate([
    np.broadcast_to(ang[Vst][:, None, :], (len(Vst), len(Hst), nVo)),
    np.broadcast_to(ang[Hst][None, :, :], (len(Vst), len(Hst), nHo))], axis=2)
# edges: (src, dst) over oscillator indices 0..3 (0,1 visible; 2,3 hidden)
edges = [(0, 1), (0, 2), (1, 3), (2, 3), (0, 3), (1, 2), (2, 2), (0, 2)]  # incl. self-loop + duplicate
nE = len(edges)
bond = np.stack([np.cos(phase[:, :, s] - phase[:, :, d]) for s, d in edges])  # (nE, |V|, |H|)
rest = 0.3 * rng.normal(size=(len(Vst), len(Hst)))
kappa = rng.normal(0, 0.7, size=nE)
qg = rng.dirichlet(np.ones(len(Vst)))
b = 1.3


def negE(kap):
    return np.tensordot(kap, bond, axes=1) + rest


print(f"  |V|={len(Vst)} |H|={len(Hst)} edges={edges} beta={b}")
for e0 in range(nE):
    Ce = coherenceContrast(b, negE(kappa), qg, bond[e0])
    def f(K, e0=e0):
        kap = kappa.astype(complex) if np.iscomplexobj(K) else kappa.copy()
        kap[e0] = K
        return klToMarginal(b, negE(kap), qg)
    track(report(f"kuramotoGrid_bond e0={e0} {edges[e0]}", -b * Ce, f, kappa[e0]))

print("  --- all-edge A1 rule (kuramoto_contrastRule_descent / regularizedKL_directional) ---")
eta, lam = 0.37, 0.21
Cvec = np.array([coherenceContrast(b, negE(kappa), qg, bond[e]) for e in range(nE)])
step = eta * (Cvec - lam * kappa)


def regKL(kap):
    return klToMarginal(b, negE(kap), qg) + b * lam / 2 * (kap * kap).sum()


claimed = -(b * eta) * ((Cvec - lam * kappa) ** 2).sum()
track(report("kuramoto_contrastRule_descent (t=0)", claimed, lambda t: regKL(kappa + t * step), 0.0))
d = rng.normal(size=nE)
claimed_d = (d * (-b * (Cvec - lam * kappa))).sum()
track(report("regularizedKL_directional (random d)", claimed_d, lambda t: regKL(kappa + t * d), 0.0))
print(f"  claimed descent slope = {claimed:+.6e} (<= 0: {claimed <= 0})")
# Observational only (NOT a Lean claim): finite steps along the rule
for t in [1.0, 5.0, 50.0]:
    print(f"    finite step t={t}: regKL(kappa + t*step) - regKL(kappa) = {regKL(kappa + t*step) - regKL(kappa):+.6e}")

# =====================================================================================
print("\n=== T5: convention check - symmetric K_ij summed over ORDERED pairs double-counts ===")
# one physical bond (0,1) entered twice as (0,1) and (1,0), both tied to the same K
bond01 = np.cos(phase[:, :, 0] - phase[:, :, 1])
bond10 = np.cos(phase[:, :, 1] - phase[:, :, 0])
C01 = coherenceContrast(b, K0 * (bond01 + bond10) + rest, qg, bond01)
cs = complex_step(lambda K: klToMarginal(b, K * (bond01 + bond10) + rest, qg), K0)
print(f"  tied ordered-pair K: dKL/dK={cs:+.12f}; single-edge -beta*C={-b*C01:+.12f}; ratio={cs/(-b*C01):.12f}")

# =====================================================================================
print("\n=== T6: contrast_check.py's instance, re-evaluated through the LEAN defs ===")
# kuramotoGrid_bond_contrast_hasDerivAt with G=64, nV=2, nH=1, E = {v1v2, v1h, v2h},
# src/dst = (v1,v2),(v1,h),(v2,h), rest = 0, beta = 1.3, q = contrast_check's grid masses.
G6 = 64
th = 2 * np.pi * np.arange(G6) / G6            # gridAngle; equals np.linspace(0,2pi,G,endpoint=False)
assert np.allclose(th, np.linspace(0, 2 * np.pi, G6, endpoint=False), atol=0, rtol=0) or \
    np.abs(th - np.linspace(0, 2 * np.pi, G6, endpoint=False)).max() < 1e-15
V1, V2 = np.meshgrid(th, th, indexing="ij")
V1 = V1.reshape(-1)[:, None]; V2 = V2.reshape(-1)[:, None]; Hh = th[None, :]
bonds6 = {"v1v2": np.broadcast_to(np.cos(V1 - V2), (G6 * G6, G6)),
          "v1h": np.cos(V1 - Hh), "v2h": np.cos(V2 - Hh)}
rng0 = np.random.default_rng(0)
K6 = {k: rng0.normal(0, 0.8) for k in ["v1v2", "v1h", "v2h"]}   # same draw order as contrast_check
def vm(x, m, k): return np.exp(k * np.cos(x - m))
q6 = (vm(V1[:, 0], 0.3, 2) * vm(V2[:, 0], 1.5, 2) + vm(V1[:, 0], 2.8, 3) * vm(V2[:, 0], -1.0, 3))
q6 = q6 / q6.sum()
b6 = 1.3
def negE6(Kd): return sum(Kd[k] * bonds6[k] for k in bonds6)
for k in bonds6:
    claimed = -b6 * coherenceContrast(b6, negE6(K6), q6, bonds6[k])
    def f(K, k=k):
        Kd = dict(K6); Kd[k] = K
        return klToMarginal(b6, negE6(Kd), q6)
    cs = complex_step(f, K6[k])
    fd = central_fd(f, K6[k], 1e-5)
    print(f"  {k:5s} Lean-claimed={claimed:+.12f}  cstep={cs:+.12f}  cFD(1e-5, contrast_check's step)={fd:+.12f}"
          f"  |cstep-claimed|={abs(cs-claimed):.2e}")
    track((abs(cs - claimed), abs(fd - claimed)))

# =====================================================================================
print("\n=== SUMMARY ===")
print(f"  worst |complex-step - claimed| over all Lean-claimed derivatives: {worst['cstep']:.3e}")
print(f"  worst |central FD(h=1e-5) - claimed| over all Lean-claimed derivatives: {worst['fd5']:.3e}")
ok = worst["cstep"] < 1e-9 and worst["fd5"] < 1e-6
print(f"  GATE (cstep < 1e-9 and cFD < 1e-6): {'PASS' if ok else 'FAIL'}")
