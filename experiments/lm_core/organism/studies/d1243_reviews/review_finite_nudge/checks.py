"""Closed-form numeric checks for the FiniteNudge review. Exact Gibbs sums over small finite state sets; no dynamics."""
import numpy as np
from math import log

rng = np.random.default_rng(7)


def gibbs(beta, u):
    w = np.exp(beta * (u - u.max()))
    return w / w.sum()


def Phi(beta, a, R, K, lam):
    u = K @ a + lam * R
    m = u.max()
    return m + np.log(np.exp(beta * (u - m)).sum()) / beta


def mean(beta, a, R, K, lam, X):
    return gibbs(beta, K @ a + lam * R) @ X


def bracket(beta, a, R, K, n):
    return (Phi(beta, a, R, K, n) - Phi(beta, a, R, K, -n)) / (2 * n)


def write(beta, a, R, K, n, r):
    return np.array([(mean(beta, a, R, K, n, a[b]) - mean(beta, a, R, K, -n, a[b])) / (2 * n) - K[b] / r
                     for b in range(len(K))])


def C(beta, a, R, K, n, r):
    return bracket(beta, a, R, K, n) - (K ** 2).sum() / (2 * r)


def entropy(p):
    p = p[p > 0]
    return -(p * np.log(p)).sum()


out = []
nB, nS = 3, 7
a = rng.normal(size=(nB, nS)); R = rng.normal(size=nS); K = rng.normal(size=nB); beta, r = 1.3, 2.0

# 1. write = gradient of C_n, by central finite differences, at small and large nudge
out.append("1. write vs finite-difference gradient of C_n")
for n in [1e-3, 0.3, 1.0, 5.0, 50.0]:
    h = 1e-5
    g = np.array([(C(beta, a, R, K + h * np.eye(nB)[b], n, r) - C(beta, a, R, K - h * np.eye(nB)[b], n, r)) / (2 * h)
                  for b in range(nB)])
    w = write(beta, a, R, K, n, r)
    out.append(f"   n={n:<7} max|grad - write| = {np.abs(g - w).max():.2e}   write={np.round(w, 5)}")

# 2. bracket = average of <R>_l over l in [-n, n]
out.append("2. bracket vs (1/2n) int_{-n}^{n} <R>_l dl (Simpson, 4001 pts)")
for n in [0.3, 2.0, 10.0]:
    ls = np.linspace(-n, n, 4001)
    vals = np.array([mean(beta, a, R, K, l, R) for l in ls])
    hstep = ls[1] - ls[0]
    integ = hstep / 3 * (vals[0] + vals[-1] + 4 * vals[1:-1:2].sum() + 2 * vals[2:-1:2].sum())
    out.append(f"   n={n:<5} bracket={bracket(beta, a, R, K, n):.10f}  average={integ / (2 * n):.10f}")

# 3. small-n expansion: bracket - <R>_0 ~ beta^2 kappa3(R) n^2 / 6 (odd part of the CGF)
p0 = gibbs(beta, K @ a)
m1 = p0 @ R; c = R - m1; k3 = p0 @ c ** 3
out.append("3. bracket - <R>_0 vs beta^2 kappa3 n^2/6")
for n in [0.2, 0.1, 0.05]:
    out.append(f"   n={n:<5} diff={bracket(beta, a, R, K, n) - m1:.6e}  pred={beta**2 * k3 * n**2 / 6:.6e}")

# 4. large n: bracket -> (max R + min R)/2, reward part of the write -> 0 like 1/n
out.append(f"4. large n: (maxR+minR)/2 = {(R.max() + R.min()) / 2:.6f}")
for n in [1, 10, 100, 1000]:
    w0 = write(beta, a, R, K, n, np.inf)
    out.append(f"   n={n:<5} bracket={bracket(beta, a, R, K, n):.6f}  |reward part of write|={np.abs(w0).max():.3e}")

# 5. ledger: d<u>/dt = <u'> + beta Cov(u,u');  dS/dt = -beta^2 Cov(u,u')
out.append("5. ledger, along u(t) = u0 + t u1 at t=0 (finite differences)")
u0 = rng.normal(size=nS); u1 = rng.normal(size=nS); h = 1e-6
p = gibbs(beta, u0)
held = lambda t: gibbs(beta, u0 + t * u1) @ (u0 + t * u1)
S = lambda t: entropy(gibbs(beta, u0 + t * u1))
cov = p @ (u0 * u1) - (p @ u0) * (p @ u1)
out.append(f"   d<u>/dt fd={(held(h) - held(-h)) / (2 * h):.8f}  formula={p @ u1 + beta * cov:.8f}")
out.append(f"   dS/dt   fd={(S(h) - S(-h)) / (2 * h):.8f}  formula={-beta**2 * cov:.8f}")
out.append(f"   Phi = <u> + S/beta: {log(np.exp(beta*u0).sum())/beta:.10f} vs {p @ u0 + entropy(p)/beta:.10f}")

# 6. 'growing every bond in proportion never raises entropy' FAILS when the world pulls (lam != 0)
out.append("6. proportional growth at lam != 0 (counterexample to the unqualified atlas wording)")
a1 = np.array([[1.0, 0.0, -1.0]]); R1 = np.array([-2.0, 0.0, 2.0]); K1 = np.array([1.0]); lam = 1.0
def S_scale(t):
    return entropy(gibbs(1.0, (K1 * np.exp(t)) @ a1 + lam * R1))
out.append(f"   dS/dt under K' = K (c=1), lam=1: {(S_scale(h) - S_scale(-h)) / (2 * h):+.6f}  (positive = entropy rises)")
def S_scale0(t):
    return entropy(gibbs(1.0, (K1 * np.exp(t)) @ a1))
out.append(f"   same at lam=0:                    {(S_scale0(h) - S_scale0(-h)) / (2 * h):+.6f}")

# 7. entropy along the learning write itself: sign not fixed (search random instances)
signs = []
for _ in range(400):
    a2 = rng.normal(size=(2, 5)); R2 = rng.normal(size=5); K2 = rng.normal(size=2)
    w = write(1.0, a2, R2, K2, 0.5, 3.0)
    Sf = lambda t: entropy(gibbs(1.0, (K2 + t * w) @ a2))
    signs.append(np.sign((Sf(h) - Sf(-h)) / (2 * h)))
signs = np.array(signs)
out.append(f"7. dS/dt along the write (lam=0 state), 400 random instances: rises {int((signs>0).sum())}, falls {int((signs<0).sum())}")

# 8. the gradient-flow step: discrete Euler steps of the write climb C_n only if small
out.append("8. one Euler step K + eta*write: C_n change, for growing eta (n=0.6)")
for eta in [0.1, 1.0, 5.0, 20.0]:
    w = write(beta, a, R, K, 0.6, r)
    out.append(f"   eta={eta:<5} dC = {C(beta, a, R, K + eta * w, 0.6, r) - C(beta, a, R, K, 0.6, r):+.6f}")

print("\n".join(out))
