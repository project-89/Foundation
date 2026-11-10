"""Numerical checks of the coupling-space metric of a phase network (pure mathematics; no organism data).

Units are phases on a graph. Energy E = -sum_e K_e cos(d_e), d_e the phase difference across bond e. Gibbs state at
inverse temperature beta; theta_e = beta K_e. The metric on coupling space is the covariance of the bond statistics:
    G_ef = Cov(cos d_e, cos d_f)            (theta coordinates)
    Gt_ef = theta_e theta_f G_ef            (log theta coordinates)
Claims checked here:
  1. LOW TEMPERATURE: Gt -> (1/2) Pi o Pi (entrywise square), Pi = Theta^(1/2) B^T L^+ B Theta^(1/2) the weighted
     cut-space projector (L = B Theta B^T). Checked by exact integration on a triangle and on K4, unequal couplings.
  2. TREE, ANY TEMPERATURE: the bond statistics are independent; G is diagonal with G_ee = 1 - r^2 - r/theta (r = I1/I0).
  3. COMPLETE GRAPH, EQUAL COUPLINGS: (1/2) Pi o Pi has eigenvalues 1/N (x1), 1/(2N) (x(N-1)), 1/N^2 (x N(N-3)/2).
  4. EQUIPARTITION: 1^T [(1/2) Pi o Pi] 1 = (N-1)/2 on any connected graph; row sums of Pi o Pi are Pi_ee; tr Pi = N-1.
  5. TREE POLYNOMIAL: (1/2) R o R = -(1/2) Hess_theta log det(reduced Laplacian) (finite differences).
  6. log Z -> sum theta - (1/2) log det L_red + ((N-1)/2) log(2 pi) + log(2 pi) at low temperature.
  7. DIMENSION AT A SCALE: D(beta) = 2 Var(beta E) on two strong pairs joined weakly (4 units, 3 relative phases):
     plateaus at 0, 2 and 3 as beta crosses 1/K_strong and 1/K_weak. One bond: D = 2 kappa^2 (1 - r^2 - r/kappa).
  8. PHASE DIRECTIONS: with bond phases A_e (E = -sum K_e cos(d_e - A_e)) the metric at A = 0 is, at low temperature,
     Theta^(1/2) Pi Theta^(1/2): rank N-1; the |E|-N+1 flux directions are null to first order.
usage: python3 metric_check.py"""
import itertools
import math

import numpy as np
from scipy.special import i0e, i1e

rng = np.random.default_rng(20261110)


def incidence(n, edges):
    B = np.zeros((n, len(edges)))
    for e, (i, j) in enumerate(edges):
        B[i, e], B[j, e] = 1.0, -1.0
    return B


def projector(n, edges, theta):
    B = incidence(n, edges)
    L = B @ np.diag(theta) @ B.T
    R = B.T @ np.linalg.pinv(L) @ B
    s = np.sqrt(theta)
    return s[:, None] * R * s[None, :], R


def grid_axes(n, edges, theta, pts, full=False):
    """Relative phases phi_1..phi_{n-1} (phi_0 = 0): a box of 9 sd of the harmonic state, or the whole circle."""
    B = incidence(n, edges)
    Lr = (B @ np.diag(theta) @ B.T)[1:, 1:]
    sd = np.sqrt(np.diag(np.linalg.inv(Lr)))
    axes, wts = [], []
    for s in sd:
        W = 9.0 * s
        if full or W >= math.pi:
            x = -math.pi + 2 * math.pi * np.arange(pts) / pts
            w = np.full(pts, 2 * math.pi / pts)
        else:
            x = np.linspace(-W, W, pts)
            w = np.full(pts, x[1] - x[0])
            w[0] = w[-1] = 0.5 * (x[1] - x[0])
        axes.append(x)
        wts.append(w)
    return axes, wts


def exact_stats(n, edges, theta, pts=97, phases=None, full=False):
    """Exact (grid) Gibbs moments of the bond statistics. Returns log Z (global phase included), means and the
    covariance of cos(d_e - A_e), and the covariance of sin(d_e - A_e)."""
    A = np.zeros(len(edges)) if phases is None else np.asarray(phases, float)
    axes, wts = grid_axes(n, edges, theta, pts, full)
    mesh = np.meshgrid(*axes, indexing="ij")
    wmesh = np.meshgrid(*wts, indexing="ij")
    w = np.ones_like(mesh[0])
    for m in wmesh:
        w = w * m
    phi = [np.zeros_like(mesh[0])] + list(mesh)
    d = [phi[i] - phi[j] - A[e] for e, (i, j) in enumerate(edges)]
    c = [np.cos(x) for x in d]
    s = [np.sin(x) for x in d]
    expo = sum(theta[e] * (c[e] - 1.0) for e in range(len(edges)))
    shift = float(expo.max())                                              # the maximum (0 without bond phases)
    p = np.exp(expo - shift) * w
    Z = p.sum()
    p = p / Z
    mc = np.array([(p * x).sum() for x in c])
    ms = np.array([(p * x).sum() for x in s])
    G = np.array([[(p * c[e] * c[f]).sum() - mc[e] * mc[f] for f in range(len(edges))] for e in range(len(edges))])
    S = np.array([[(p * s[e] * s[f]).sum() - ms[e] * ms[f] for f in range(len(edges))] for e in range(len(edges))])
    logZ = math.log(Z) + shift + float(np.sum(theta)) + math.log(2 * math.pi)
    return logZ, mc, G, S


def r0(k):
    return i1e(k) / i0e(k)


def chi(k):
    r = r0(k)
    return 1.0 - r * r - r / k


def check_low_temperature():
    print("1. LOW TEMPERATURE: theta_e theta_f Cov(cos d_e, cos d_f) against (1/2) Pi_ef^2 (exact integration)")
    cases = {"triangle": (3, [(0, 1), (1, 2), (0, 2)], np.array([1.0, 0.6, 1.7])),
             "K4": (4, list(itertools.combinations(range(4), 2)), np.array([1.0, 0.6, 1.7, 0.8, 1.3, 0.5])),
             "square + diagonal": (4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)], np.array([1.0, 0.7, 1.4, 0.9, 0.5]))}
    for name, (n, edges, k) in cases.items():
        for beta in (10.0, 30.0, 100.0, 300.0):
            theta = beta * k
            Pi, _ = projector(n, edges, theta)
            _, _, G, _ = exact_stats(n, edges, theta)
            Gt = theta[:, None] * theta[None, :] * G
            ref = 0.5 * Pi * Pi
            err = np.abs(Gt - ref).max()
            print(f"   {name:18s} beta {beta:5.0f}: max |Gt - Pi o Pi / 2| {err:.5f}  (largest entry of the reference "
                  f"{ref.max():.4f}); beta x error {beta * err:.3f}")


def check_tree():
    print("2. A TREE AT ANY TEMPERATURE: the metric is diagonal, G_ee = 1 - r^2 - r/theta")
    n, edges = 4, [(0, 1), (1, 2), (1, 3)]
    for theta in (np.array([0.3, 0.7, 1.5]), np.array([2.0, 5.0, 0.9]), np.array([20.0, 60.0, 35.0])):
        _, mc, G, _ = exact_stats(n, edges, theta, pts=129)
        off = np.abs(G - np.diag(np.diag(G))).max()
        print(f"   star, theta {theta}: largest off-diagonal {off:.2e}; diagonal {np.diag(G).round(6)} against "
              f"chi(theta) {chi(theta).round(6)}; means {mc.round(6)} against r {r0(theta).round(6)}")
    Pi, _ = projector(n, edges, np.array([2.0, 5.0, 0.9]))
    print(f"   its cut projector is the identity: max |Pi - I| {np.abs(Pi - np.eye(3)).max():.2e}")


def check_complete():
    print("3. COMPLETE GRAPH, EQUAL COUPLINGS: eigenvalues of (1/2) Pi o Pi")
    for n in (3, 4, 5, 6, 8, 12):
        edges = list(itertools.combinations(range(n), 2))
        Pi, _ = projector(n, edges, np.full(len(edges), 3.7))
        ev = np.sort(np.linalg.eigvalsh(0.5 * Pi * Pi))[::-1]
        vals, counts = np.unique(ev.round(10), return_counts=True)
        got = ", ".join(f"{v:.6f} x{c}" for v, c in zip(vals[::-1], counts[::-1]))
        print(f"   N {n:2d}: {got}   | predicted 1/N {1 / n:.6f} x1, 1/(2N) {1 / (2 * n):.6f} x{n - 1}, "
              f"1/N^2 {1 / n ** 2:.6f} x{n * (n - 3) // 2}; trace {ev.sum():.6f} against (N-1)/N {(n - 1) / n:.6f}")


def check_equipartition():
    print("4. EQUIPARTITION on random connected graphs with random couplings")
    for trial in range(5):
        n = int(rng.integers(5, 12))
        while True:
            edges = [e for e in itertools.combinations(range(n), 2) if rng.random() < 0.45]
            B = incidence(n, edges)
            if len(edges) >= n - 1 and np.linalg.matrix_rank(B) == n - 1:
                break
        theta = rng.uniform(0.2, 5.0, len(edges))
        Pi, _ = projector(n, edges, theta)
        H = Pi * Pi
        print(f"   N {n:2d}, bonds {len(edges):2d}: tr Pi {np.trace(Pi):.6f} (N-1 = {n - 1}); 1^T (Pi o Pi) 1 / 2 "
              f"{0.5 * H.sum():.6f} ((N-1)/2 = {(n - 1) / 2}); max |row sum - Pi_ee| "
              f"{np.abs(H.sum(axis=1) - np.diag(Pi)).max():.2e}; Pi^2 = Pi to {np.abs(Pi @ Pi - Pi).max():.1e}; "
              f"rank of Pi o Pi {np.linalg.matrix_rank(H, tol=1e-9)} of {len(edges)}")


def check_tree_polynomial():
    print("5. TREE POLYNOMIAL: (1/2) R o R against -(1/2) Hess log det L_red (finite differences)")
    n, edges = 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 2), (1, 3)]
    theta = rng.uniform(0.5, 3.0, len(edges))
    B = incidence(n, edges)

    def f(t):
        return np.linalg.slogdet((B @ np.diag(t) @ B.T)[1:, 1:])[1]

    _, R = projector(n, edges, theta)
    h, m = 1e-4, len(edges)
    grad = np.array([(f(theta + h * np.eye(m)[e]) - f(theta - h * np.eye(m)[e])) / (2 * h) for e in range(m)])
    Hs = np.zeros((m, m))
    for e in range(m):
        for g in range(m):
            ee, gg = h * np.eye(m)[e], h * np.eye(m)[g]
            Hs[e, g] = (f(theta + ee + gg) - f(theta + ee - gg) - f(theta - ee + gg) + f(theta - ee - gg)) / (4 * h * h)
    print(f"   d log det / d theta_e = R_ee: max difference {np.abs(grad - np.diag(R)).max():.2e}")
    print(f"   Hessian = -R o R: max difference {np.abs(Hs + R * R).max():.2e}")


def check_logz():
    print("6. log Z against sum theta - (1/2) log det L_red + ((N-1)/2) log 2 pi + log 2 pi")
    n, edges, k = 4, list(itertools.combinations(range(4), 2)), np.array([1.0, 0.6, 1.7, 0.8, 1.3, 0.5])
    B = incidence(n, edges)
    for beta in (10.0, 30.0, 100.0, 300.0):
        theta = beta * k
        logZ, _, _, _ = exact_stats(n, edges, theta)
        lr = np.linalg.slogdet((B @ np.diag(theta) @ B.T)[1:, 1:])[1]
        approx = theta.sum() - 0.5 * lr + 0.5 * (n - 1) * math.log(2 * math.pi) + math.log(2 * math.pi)
        print(f"   K4 beta {beta:5.0f}: exact {logZ:.5f}, harmonic {approx:.5f}, difference {logZ - approx:+.5f}")


def dimension_two_pairs(ks, kw, betas, pts_s=81, pts_w=192):
    """Units 0-1 and 2-3 joined strongly (ks); 0-2 and 1-3 joined weakly (kw). Coordinates: a = phi1 - phi0,
    b = phi3 - phi2, psi = phi2 - phi0. Returns D(beta) = 2 Var(beta E)."""
    out = []
    for beta in betas:
        ts, tw = beta * ks, beta * kw
        Ws = min(math.pi, 9.0 / math.sqrt(max(ts, 1e-9)))
        if Ws >= math.pi:
            a = -math.pi + 2 * math.pi * np.arange(pts_s) / pts_s
            wa = np.full(pts_s, 2 * math.pi / pts_s)
        else:
            a = np.linspace(-Ws, Ws, pts_s)
            wa = np.full(pts_s, a[1] - a[0])
            wa[0] = wa[-1] = 0.5 * (a[1] - a[0])
        Ww = 9.0 / math.sqrt(max(2.0 * tw, 1e-9))                       # two weak bonds in parallel hold psi
        if Ww >= math.pi:
            psi = -math.pi + 2 * math.pi * np.arange(pts_w) / pts_w
            wp = np.full(pts_w, 2 * math.pi / pts_w)
        else:
            psi = np.linspace(-Ww, Ww, pts_w)
            wp = np.full(pts_w, psi[1] - psi[0])
            wp[0] = wp[-1] = 0.5 * (psi[1] - psi[0])
        Aa, Bb, P = np.meshgrid(a, a, psi, indexing="ij")
        w = wa[:, None, None] * wa[None, :, None] * wp[None, None, :]
        # phi = (0, a, psi, psi + b): bonds 0-1: a; 2-3: b; 0-2: psi; 1-3: psi + b - a
        minusbE = ts * (np.cos(Aa) + np.cos(Bb)) + tw * (np.cos(P) + np.cos(P + Bb - Aa))
        p = np.exp(minusbE - minusbE.max()) * w
        p = p / p.sum()
        m1 = (p * minusbE).sum()
        out.append(2.0 * ((p * minusbE ** 2).sum() - m1 * m1))
    return np.array(out)


def check_dimension():
    print("7. DIMENSION AT A SCALE: D(beta) = 2 Var(beta E) = the effective number of locked relative phases")
    ks = np.array([0.1, 0.3, 1.0, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0, 1000.0])
    one = 2.0 * ks ** 2 * chi(ks)
    print("   one bond, kappa: " + ", ".join(f"{k:g}: {d:.3f}" for k, d in zip(ks, one)))
    fine = np.linspace(0.5, 12.0, 2301)
    d = 2.0 * fine ** 2 * chi(fine)
    print(f"   one bond: the count overshoots 1 (the rotor's heat-capacity hump): maximum {d.max():.4f} at kappa "
          f"{fine[d.argmax()]:.2f}; it reaches 1/2 at kappa {fine[np.argmin(np.abs(d - 0.5))]:.2f}")
    betas = np.array([0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0])
    for ks_, kw_ in ((100.0, 0.01), (100.0, 0.1), (10.0, 1.0)):
        D = dimension_two_pairs(ks_, kw_, betas)
        print(f"   two pairs, K_strong {ks_:g}, K_weak {kw_:g} (three relative phases):")
        print("      beta: " + ", ".join(f"{b:g}: {x:.3f}" for b, x in zip(betas, D)))


def check_phase_directions():
    print("8. PHASE DIRECTIONS at A = 0: theta_e theta_f Cov(sin d_e, sin d_f) against Theta^(1/2) Pi Theta^(1/2)")
    n, edges, k = 4, list(itertools.combinations(range(4), 2)), np.array([1.0, 0.6, 1.7, 0.8, 1.3, 0.5])
    B = incidence(n, edges)
    for beta in (10.0, 30.0, 100.0, 300.0):
        theta = beta * k
        Pi, _ = projector(n, edges, theta)
        _, _, _, S = exact_stats(n, edges, theta)
        GA = theta[:, None] * theta[None, :] * S
        s = np.sqrt(theta)
        ref = s[:, None] * Pi * s[None, :]
        ev = np.sort(np.linalg.eigvalsh(GA))[::-1]
        print(f"   K4 beta {beta:5.0f}: max |G_A - ref| / max ref {np.abs(GA - ref).max() / ref.max():.4f}; eigenvalues "
              f"of G_A / beta: " + ", ".join(f"{x / beta:.4f}" for x in ev) + "  (three pattern, three flux)")
    # the exact statement behind it: Cov(dE/dphi_i, dE/dphi_j) = <d2E/dphi_i dphi_j> / beta (integration by parts)
    theta = 30.0 * k
    _, mc, _, S = exact_stats(n, edges, theta)
    lhs = B @ (theta[:, None] * theta[None, :] * S) @ B.T
    rhs = B @ np.diag(theta * mc) @ B.T
    print(f"   exact identity at beta 30: Cov(force_i, force_j) = <Hessian_ij>: max difference {np.abs(lhs - rhs).max():.2e}")
    print("   triangle, equal couplings theta, flux F: the information about F once the pattern shift is projected out")
    print("   (Schur complement over the two pattern directions), against the harmonic value (tan(F/3)/3)^2")
    n3, e3 = 3, [(0, 1), (1, 2), (0, 2)]
    B3 = incidence(n3, e3)
    U = np.column_stack([B3.T[:, 1], B3.T[:, 2], np.array([1.0, 0.0, 0.0])])   # two pattern directions, unit flux
    for theta0 in (10.0, 100.0, 1000.0):
        row = []
        for F in (0.0, 0.3, 0.6, 1.2):
            th = np.full(3, theta0)
            pts = 256 if theta0 <= 100.0 else 1024
            _, _, _, S = exact_stats(n3, e3, th, pts=pts, phases=np.array([F, 0.0, 0.0]), full=True)
            M = U.T @ (theta0 * theta0 * S) @ U
            schur = M[2, 2] - M[2, :2] @ np.linalg.solve(M[:2, :2], M[:2, 2])
            row.append(f"F {F:.1f}: {schur:.5f} ({(math.tan(F / 3) / 3) ** 2:.5f})")
        print(f"      theta {theta0:6.0f}: " + ", ".join(row))


if __name__ == "__main__":
    check_low_temperature()
    check_tree()
    check_complete()
    check_equipartition()
    check_tree_polynomial()
    check_logz()
    check_dimension()
    check_phase_directions()
