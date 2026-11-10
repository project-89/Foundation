"""Parallel routes: two poles joined by m two-bond routes (K2,m), low temperature (pure mathematics; no organism).

Why the positive plane found by geometry_check (B) sits where it does. Route i has bonds a_i (to pole 0) and b_i (to
pole 1). The spanning-tree polynomial is tau = prod_i (a_i + b_i) * sum_i a_i b_i / (a_i + b_i).
Claims checked here:
  1. On the slice a_i = b_i = t_i (the fixed set of the pole swap) tau = 2^(m-1) prod t_i * sum t_i, and the metric
     -(1/2) Hess log tau is (1/2)(sum du_i^2 + (d log S)^2) with u_i = log t_i, S = sum t_i: half the metric of the
     graph of the log-sum-exp function in flat space, a convex hypersurface.
  2. The slice's own curvature (Gauss's formula for that graph) equals the full space's sectional curvature on the
     slice's planes, at random unequal t: the slice is totally geodesic.
  3. At equal couplings the plane of strength moved between routes has curvature 2/(m(m+1)) for m >= 3, and the
     slice is flat for m = 2 (the four-cycle).
usage: python3 routes_check.py"""
import numpy as np

from geometry_check import low_t_tensors, sectional

rng = np.random.default_rng(20261110)


def k2m(m):
    """Poles 0 and 1; route i passes through unit 2 + i. Bonds ordered (a_0, b_0, a_1, b_1, ...)."""
    edges = []
    for i in range(m):
        edges += [(0, 2 + i), (1, 2 + i)]
    return m + 2, edges


def lift(m, t, x):
    """A slice direction with log-coordinate components x, as a direction on the 2m couplings."""
    v = np.zeros(2 * m)
    v[0::2] = x * t
    v[1::2] = x * t
    return v


def graph_curvature(t, x, y):
    """Sectional curvature of the graph of phi(u) = log sum exp(u_i), metric halved, on the plane (x, y)."""
    p = t / t.sum()
    hess = np.diag(p) - np.outer(p, p)
    ge = np.eye(len(t)) + np.outer(p, p)
    w = 1.0 + p @ p
    num = (x @ hess @ x) * (y @ hess @ y) - (x @ hess @ y) ** 2
    den = (x @ ge @ x) * (y @ ge @ y) - (x @ ge @ y) ** 2
    return 2.0 * num / (w * den)


def main():
    print("K. PARALLEL ROUTES: two poles joined by m two-bond routes (low temperature)")
    print("   1. the slice a_i = b_i = t_i: metric against (1/2)(diag(1/t^2) + 1 1^T / S^2), 50 random t over e^-2..e^2")
    for m in (2, 3, 4, 5, 6):
        n, edges = k2m(m)
        worst = 0.0
        for _ in range(50):
            t = np.exp(rng.uniform(-2.0, 2.0, size=m))
            g, _ = low_t_tensors(n, edges, np.repeat(t, 2))
            E = np.zeros((2 * m, m))
            for i in range(m):
                E[2 * i, i] = E[2 * i + 1, i] = 1.0
            ref = 0.5 * (np.diag(1.0 / t ** 2) + np.ones((m, m)) / t.sum() ** 2)
            worst = max(worst, np.abs(E.T @ g @ E - ref).max() / ref.max())
        print(f"      m = {m}: largest relative difference {worst:.1e}")
    print("   2. the slice's own curvature (graph of log-sum-exp, metric halved) against the full space's, random planes")
    for m in (3, 4, 5, 6):
        n, edges = k2m(m)
        worst, lo, hi = 0.0, np.inf, -np.inf
        for _ in range(200):
            t = np.exp(rng.uniform(-2.0, 2.0, size=m))
            x, y = rng.normal(size=m), rng.normal(size=m)
            g, T = low_t_tensors(n, edges, np.repeat(t, 2))
            full = sectional(g, T, lift(m, t, x), lift(m, t, y))
            own = graph_curvature(t, x, y)
            worst = max(worst, abs(full - own))
            lo, hi = min(lo, full), max(hi, full)
        print(f"      m = {m}: largest difference {worst:.1e}; curvature on the slice's planes {lo:+.6f}..{hi:+.6f}")
    print("   3. equal couplings: strength moved between routes, against 2/(m(m+1))")
    for m in (2, 3, 4, 5, 6, 8, 12):
        n, edges = k2m(m)
        t = np.ones(m)
        g, T = low_t_tensors(n, edges, np.repeat(t, 2))
        if m == 2:
            x, y = np.array([1.0, -1.0]), np.array([1.0, 1.0])
            print(f"      m = 2: the slice has one plane (between the routes, and scale): {sectional(g, T, lift(m, t, x), lift(m, t, y)):+.6f}"
                  f" (flat: 0)")
            continue
        x = np.zeros(m)
        y = np.zeros(m)
        x[0], x[1] = 1.0, -1.0
        y[1], y[2] = 1.0, -1.0
        print(f"      m = {m}: {sectional(g, T, lift(m, t, x), lift(m, t, y)):+.6f} against {2.0 / (m * (m + 1)):+.6f}")


if __name__ == "__main__":
    main()
