"""The coupling space as a Riemannian manifold: numerical checks (pure mathematics; no organism data).

Same setting as metric_check.py: phases on a graph, E = -sum_e K_e cos(d_e), theta_e = beta K_e, and the metric on
coupling space is the Gibbs covariance G_ef = Cov(cos d_e, cos d_f) = Hess_theta log Z. At low temperature
G -> (1/2) R o R with R = B^T L^+ B, which is the Fisher metric (1/2) tr((P^-1 dP)^2) of the Gaussian phase
fluctuations with precision P = the grounded Laplacian, linear in theta.
Claims checked here:
  A. THE TRIANGLE. With a, b, c the couplings of bonds 13, 23, 12 and tau = ab + bc + ca, the low-temperature metric
     is exactly (1/4)(d log tau)^2 + (dx^2 + dy^2)/y^2 for x = -c/(b+c), y = sqrt(tau)/(b+c): a scale line times the
     hyperbolic plane. Positive couplings fill the ideal triangle -1 < x < 0, (x+1/2)^2 + y^2 > 1/4, whose sides are
     the three trees (one coupling zero) and whose corners are the three single bonds. Its area is pi.
  B. CURVATURE at low temperature, from the closed form of a Hessian metric (calibrated on the normal family, -1/2,
     and checked against the general coordinate formula): a tree is flat; the triangle has 0 on planes through the
     scale direction and -1 on the shape plane; a complete graph is the symmetric space of positive matrices
     (curvature in [-1, 0]; its scalar curvature is checked). The sign is NOT fixed on other graphs: a search finds
     positive curvature on two poles joined by three routes (K2,3: +1/6, on the plane that moves strength between
     the routes), on K3,3, the prism and the cube, and none on single cycles, the square with a diagonal or K4.
  C. CURVATURE AT A SCALE: the triangle at finite temperature, by exact integration of the third cumulants: +1/8 on
     every plane when hot, flat on the shape plane at theta = 0.574, -1 when cold. In the hot limit the third
     cumulant is 1/4 on bond triples that close a triangle and 0 elsewhere (checked on the four-cycle and K4).
  D. THE QUOTIENT IN THE METRIC: two strong pairs joined by four weak bonds. The weak block of the metric has one
     direction (the sum) and three that vanish as the pairs lock.
  E. THE QUOTIENT WITH FLUX: a third unit bonded to a locked pair sees one bond of strength |a + b exp(iF)|.
  F. A SHAPE SIGNATURE: four classes as a quotient (tetrahedron, 3 dimensions) against a 2 x 2 product (square, 2).
  G. BLOCKS AND DUAL COORDINATES at any temperature: the metric is a product over the pieces that share one unit;
     it is the response of the coherences to the couplings; its divergence is the relative entropy.
  H. SPANNING TREES: at low temperature, in log coordinates, G = (1/2)(diag(P) - Cov of tree membership).
  I. ONE BOND AS A LINE: its arc length from zero coupling is finite and grows as log(theta)/sqrt(2).
  J. THE CANON'S ONE-BOND FAMILY: the curvature table of coherence_landscape_manifold.md (section 5) is recomputed.
     It is the curvature of the information-density metric; the Fisher metric of the same family is negative.
usage: python3 geometry_check.py"""
import math

import numpy as np
from scipy import integrate
from scipy.special import i0e, i1e

from metric_check import exact_stats, incidence, projector

rng = np.random.default_rng(20261110)
TRI = [(0, 2), (1, 2), (0, 1)]                 # bonds 13, 23, 12: couplings a, b, c


def tri_metric(a, b, c):
    t = a * b + b * c + c * a
    return np.array([[(b + c) ** 2, c * c, b * b], [c * c, (a + c) ** 2, a * a], [b * b, a * a, (a + b) ** 2]]) / (
        2.0 * t * t)


def tri_coords(a, b, c):
    t = a * b + b * c + c * a
    return t, -c / (b + c), math.sqrt(t) / (b + c)


def tri_jacobian(a, b, c):
    """Rows: gradients of tau, x and y in (a, b, c)."""
    t = a * b + b * c + c * a
    s = math.sqrt(t)
    gt = np.array([b + c, a + c, a + b])
    gx = np.array([0.0, c / (b + c) ** 2, -b / (b + c) ** 2])
    gy = gt / (2.0 * s * (b + c)) - s * np.array([0.0, 1.0, 1.0]) / (b + c) ** 2
    return gt, gx, gy


def shape_area_density(b, c):
    """sqrt(det) of the shape metric (scale direction projected out) on the plane a + b + c = 1, in (b, c)."""
    a = 1.0 - b - c
    G = tri_metric(a, b, c)
    th = np.array([a, b, c])
    g = G - np.outer(G @ th, G @ th) / (th @ G @ th)
    J = np.array([[-1.0, -1.0], [1.0, 0.0], [0.0, 1.0]])
    return math.sqrt(max(np.linalg.det(J.T @ g @ J), 0.0))


def check_triangle():
    print("A. THE TRIANGLE: the low-temperature metric is a scale line times the hyperbolic plane")
    wg = wp = wj = wr = 0.0
    inside = True
    for _ in range(300):
        a, b, c = np.exp(rng.uniform(-4.0, 4.0, 3))
        G = tri_metric(a, b, c)
        _, R = projector(3, TRI, np.array([a, b, c]))
        wg = max(wg, np.abs(0.5 * R * R - G).max() / G.max())
        t, x, y = tri_coords(a, b, c)
        gt, gx, gy = tri_jacobian(a, b, c)
        P = 0.25 * np.outer(gt, gt) / t ** 2 + (np.outer(gx, gx) + np.outer(gy, gy)) / y ** 2
        wp = max(wp, np.abs(P - G).max() / G.max())
        for k in range(3):
            h = 1e-6 * (a, b, c)[k]
            up = [a, b, c]
            dn = [a, b, c]
            up[k] += h
            dn[k] -= h
            num = (np.array(tri_coords(*up)) - np.array(tri_coords(*dn))) / (2 * h)
            ref = np.array([gt[k], gx[k], gy[k]])
            wj = max(wj, np.abs(num - ref).max() / (np.abs(ref).max() + 1e-300))
        wr = max(wr, abs(x * x + x + y * y - a / (b + c)) / (a / (b + c)))
        inside = inside and (-1.0 < x < 0.0) and ((x + 0.5) ** 2 + y * y > 0.25)
    print(f"   300 random couplings over e^-4..e^4: (1/2) R o R against the closed form: {wg:.1e}")
    print(f"   closed form against (1/4)(d log tau)^2 + (dx^2 + dy^2)/y^2: {wp:.1e}; gradients against differences: {wj:.1e}")
    print(f"   x^2 + x + y^2 = a/(b+c): {wr:.1e}; every image inside the ideal triangle: {inside}")
    t, x, y = tri_coords(1.0, 1.0, 1.0)
    print(f"   equal couplings sit at x = {x:.4f}, y = {y:.6f} (the centre: -1/2, sqrt(3)/2 = {math.sqrt(3) / 2:.6f})")

    def third(s, t_):                                   # corner a -> 1: (b, c) = r (t, 1 - t), r = s^2
        r = s * s
        return shape_area_density(r * t_, r * (1.0 - t_)) * 2.0 * s ** 3

    val, err = integrate.dblquad(third, 0.0, 1.0, 0.0, lambda t_: math.sqrt(1.0 / (1.0 + max(t_, 1.0 - t_))),
                                 epsabs=1e-9, epsrel=1e-9)
    print(f"   area of the positive couplings' shapes: 3 x {val:.8f} = {3 * val:.8f} (pi = {math.pi:.8f}; quadrature error {3 * err:.1e})")


def sectional(g, T, u, v):
    """Sectional curvature of a Hessian metric g = Hess psi with third derivatives T (affine coordinates):
    K(u, v) = (1/4) [ |T(u, v, .)|^2 - <T(u, u, .), T(v, v, .)> ] / (g(u,u) g(v,v) - g(u,v)^2), norms in g^-1."""
    gi = np.linalg.inv(g)
    tuv = np.einsum("efg,e,f->g", T, u, v)
    tuu = np.einsum("efg,e,f->g", T, u, u)
    tvv = np.einsum("efg,e,f->g", T, v, v)
    den = (u @ g @ u) * (v @ g @ v) - (u @ g @ v) ** 2
    return 0.25 * (tuv @ gi @ tuv - tuu @ gi @ tvv) / den


def low_t_tensors(n, edges, theta):
    """psi = -(1/2) log det(grounded Laplacian): g = (1/2) R o R, T_efg = -R_ef R_fg R_ge."""
    B = incidence(n, edges)
    R = B.T @ np.linalg.pinv(B @ np.diag(theta) @ B.T) @ B
    return 0.5 * R * R, -np.einsum("ef,fg,ge->efg", R, R, R)


def normal_family(t1, t2):
    """Natural parameters of the normal law: psi = -t1^2/(4 t2) - (1/2) log(-2 t2); its curvature is -1/2."""
    g = np.array([[-1 / (2 * t2), t1 / (2 * t2 ** 2)], [t1 / (2 * t2 ** 2), -t1 ** 2 / (2 * t2 ** 3) + 1 / (2 * t2 ** 2)]])
    T = np.zeros((2, 2, 2))
    T[0, 0, 1] = T[0, 1, 0] = T[1, 0, 0] = 1 / (2 * t2 ** 2)
    T[0, 1, 1] = T[1, 0, 1] = T[1, 1, 0] = -t1 / t2 ** 3
    T[1, 1, 1] = 3 * t1 ** 2 / (2 * t2 ** 4) - 1 / t2 ** 3
    return g, T


def scalar_curvature(g, T):
    """Sum of the sectional curvatures over ordered pairs of an orthonormal frame: (1/4)(|T|^2 - |trace T|^2)."""
    gi = np.linalg.inv(g)
    full = np.einsum("ijk,lmn,il,jm,kn->", T, T, gi, gi, gi)
    tr = np.einsum("ijk,ij->k", T, gi)
    return 0.25 * (full - tr @ gi @ tr)


def curvature_range(n, edges, draws=2000):
    ks = []
    for _ in range(draws):
        theta = np.exp(rng.uniform(-2.0, 2.0, len(edges)))
        g, T = low_t_tensors(n, edges, theta)
        u, v = rng.normal(size=(2, len(edges)))
        ks.append(sectional(g, T, u, v))
    ks = np.array(ks)
    return ks.min(), np.median(ks), ks.max(), float((ks > 1e-9).mean())


def periodic_stats(n, edges, theta, pts, phases=None, third=False):
    """Exact Gibbs moments on a full periodic grid (the last phase is fixed at 0): log Z, the mean and covariance of
    the bond cosines and, when asked, their third cumulants. Bond phases A_e enter as cos(phi_i - phi_j - A_e)."""
    ax = np.arange(pts) * (2 * math.pi / pts) - math.pi
    grids = np.meshgrid(*([ax] * (n - 1)), indexing="ij")
    phi = list(grids) + [np.zeros_like(grids[0])]
    A = np.zeros(len(edges)) if phases is None else np.asarray(phases, float)
    c = [np.cos(phi[i] - phi[j] - A[e]) for e, (i, j) in enumerate(edges)]
    expo = sum(theta[e] * (c[e] - 1.0) for e in range(len(edges)))
    shift = float(expo.max())
    p = np.exp(expo - shift)
    Z = p.sum()
    p /= Z
    m = np.array([(p * x).sum() for x in c])
    d = [x - m[e] for e, x in enumerate(c)]
    ne = len(edges)
    G = np.array([[(p * d[e] * d[f]).sum() for f in range(ne)] for e in range(ne)])
    logZ = math.log(Z) + shift + float(np.sum(theta)) + (n - 1) * math.log(2 * math.pi / pts) + math.log(2 * math.pi)
    if not third:
        return logZ, m, G
    T = np.array([[[(p * d[e] * d[f] * d[g]).sum() for g in range(ne)] for f in range(ne)] for e in range(ne)])
    return logZ, m, G, T


def shape_plane(g, theta):
    """Two vectors spanning the g-orthogonal complement of the scale direction theta (three bonds)."""
    out = []
    for v in (np.array([1.0, -1.0, 0.0]), np.array([1.0, 1.0, -2.0])):
        out.append(v - theta * (theta @ g @ v) / (theta @ g @ theta))
    return out


def check_curvature():
    print("B. CURVATURE AT LOW TEMPERATURE (closed form for a Hessian metric)")
    ks = [sectional(*normal_family(t1, t2), np.array([1.0, 0.0]), np.array([0.0, 1.0]))
          for t1, t2 in [(0.0, -0.5), (1.3, -0.2), (-2.0, -3.0)]]
    print("   calibration on the normal family (curvature -1/2 everywhere): " + ", ".join(f"{k:.6f}" for k in ks))
    ws = wh = 0.0
    for _ in range(300):
        theta = np.exp(rng.uniform(-3.0, 3.0, 3))
        g, T = low_t_tensors(3, TRI, theta)
        ws = max(ws, abs(sectional(g, T, theta, rng.normal(size=3))))
        u, v = shape_plane(g, theta)
        wh = max(wh, abs(sectional(g, T, u, v) + 1.0))
    print(f"   triangle, 300 random couplings: planes through the scale direction |K| <= {ws:.1e}; shape plane |K + 1| <= {wh:.1e}")
    graphs = [("path of 3 bonds (tree)", 4, [(0, 1), (1, 2), (2, 3)]),
              ("star of 4 bonds (tree)", 5, [(0, 4), (1, 4), (2, 4), (3, 4)]),
              ("triangle", 3, TRI),
              ("triangle with a tail", 4, [(0, 1), (1, 2), (2, 0), (2, 3)]),
              ("two triangles sharing a unit", 5, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)]),
              ("four-cycle", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
              ("five-cycle", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
              ("square with a diagonal", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
              ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
              ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
              ("2 units bonded to 3 (K2,3)", 5, [(i, j) for i in (0, 1) for j in (2, 3, 4)]),
              ("3 units bonded to 3 (K3,3)", 6, [(i, j) for i in (0, 1, 2) for j in (3, 4, 5)]),
              ("cube", 8, [(i, i ^ b) for i in range(8) for b in (1, 2, 4) if i < i ^ b])]
    print("   sectional curvature of 2,000 random planes at random couplings (e^-2..e^2), and the scalar curvature")
    print("   (the sum over an orthonormal frame's ordered pairs) at equal couplings:")
    print("     graph                          bonds   min       median    max       share above 0   scalar at equal couplings")
    for name, n, edges in graphs:
        lo, med, hi, pos = curvature_range(n, edges)
        sc = scalar_curvature(*low_t_tensors(n, edges, np.ones(len(edges))))
        print(f"     {name:30s} {len(edges):3d}   {lo:9.5f} {med:9.5f} {hi:9.5f}   {pos:.3f}           {sc:10.5f}")


def tri_scale_point(t, pts=1024):
    """Triangle with equal couplings theta = t: dimension, shape-plane and scale-plane curvature, loop cumulant."""
    theta = np.array([t, t, t])
    _, m, G, T = periodic_stats(3, TRI, theta, pts, third=True)
    u, v = shape_plane(G, theta)
    return 2.0 * theta @ G @ theta, sectional(G, T, u, v), sectional(G, T, theta, u), T[0, 1, 2], m[0]


def check_scale():
    print("C. CURVATURE AT A SCALE: the triangle with equal couplings, exact integration (theta = beta K)")
    print("   expected at theta -> 0: metric I/2, loop cumulant 1/4, curvature +1/8 on every plane; at theta -> inf: -1 and 0")
    print("     theta     coherence  dimension  K(shape plane)  K(scale plane)  loop cumulant")
    for t in [0.001, 0.1, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0, 300.0]:
        D, ksh, ksc, t3, r = tri_scale_point(t)
        print(f"     {t:8.3f}  {r:8.5f}   {D:8.5f}   {ksh:12.6f}   {ksc:12.6f}   {t3:12.3e}")
    from scipy.optimize import brentq
    root = brentq(lambda t: tri_scale_point(t, 512)[1], 0.05, 30.0, xtol=1e-9)
    D, ksh, ksc, t3, r = tri_scale_point(root)
    print(f"   the shape plane is flat at theta = {root:.6f} (coherence {r:.5f}, dimension {D:.5f}); positive below, negative above")
    print("   unequal couplings (a, b, c) at one scale: curvature of the plane orthogonal to scale")
    for th in [(0.3, 0.3, 3.0), (3.0, 3.0, 0.3), (1.0, 2.0, 4.0), (10.0, 10.0, 0.1), (30.0, 3.0, 3.0)]:
        theta = np.array(th)
        _, m, G, T = periodic_stats(3, TRI, theta, 1024, third=True)
        u, v = shape_plane(G, theta)
        print(f"     {th}: K = {sectional(G, T, u, v):9.5f}; dimension {2.0 * theta @ G @ theta:.4f}")


def check_quotient():
    print("D. THE QUOTIENT IN THE METRIC: K4 with two strong bonds (0-1, 2-3) and four weak bonds")
    edges = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 2), (1, 3)]
    print("   low temperature, log coordinates: eigenvalues of (1/2) P o P (expected 1/2, 1/2, 1/8, 0, 0, 0)")
    for ratio in [1.0, 10.0, 100.0, 1000.0, 10000.0]:
        P, _ = projector(4, edges, np.array([ratio, ratio, 1.0, 1.0, 1.0, 1.0]))
        ev = np.sort(np.linalg.eigvalsh(0.5 * P * P))[::-1]
        weak = 0.5 * (P * P)[2:, 2:]
        print(f"     strong/weak {ratio:7.0f}: " + " ".join(f"{x:.2e}" for x in ev)
              + f"; weak block against one bond of strength 4w: {np.abs(weak - 1.0 / 32.0).max():.1e}")
    print("   at a scale between the two (exact integration, 112 points an axis): the weak block against the")
    print("   one-bond metric chi(4 theta_w) of the folded pair of units")
    for ts in [5.0, 20.0, 80.0]:
        for tw in [0.25, 1.0]:
            _, m, G = periodic_stats(4, edges, np.array([ts, ts, tw, tw, tw, tw]), 112)
            k = 4.0 * tw
            r = i1e(k) / i0e(k)
            chi = 1.0 - r * r - r / k
            ev = np.sort(np.linalg.eigvalsh(G[2:, 2:]))[::-1]
            print(f"     theta_s {ts:5.1f} theta_w {tw:4.2f}: entries {G[2:, 2:].min():.5f}..{G[2:, 2:].max():.5f} "
                  f"against {chi:.5f}; eigenvalues {ev[0]:.5f} {ev[1]:.1e} {ev[2]:.1e} {ev[3]:.1e}; "
                  f"strong-weak block <= {np.abs(G[:2, 2:]).max():.1e}")


def check_flux_quotient():
    print("E. THE QUOTIENT WITH FLUX: a unit bonded (a, b) to a pair locked at phase F sees one bond |a + b exp(iF)|")
    edges = [(0, 1), (0, 2), (1, 2)]                 # the strong bond carries the phase F
    print("     a    b    F/pi   folded bond   weak energy: predicted, error at theta_s 30 / 300 / 3000        log Z gain: predicted, error at 3000")
    for ta, tb in [(1.5, 1.0), (1.0, 1.0), (4.0, 3.0)]:
        for fr in [0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 1.0]:
            F = fr * math.pi
            k = abs(ta + tb * np.exp(1j * F))
            pred = k * i1e(k) / i0e(k) if k > 1e-12 else 0.0
            gain = math.log(i0e(k)) + k
            errs = []
            for ts in [30.0, 300.0, 3000.0]:
                lz, m, _ = periodic_stats(3, edges, np.array([ts, ta, tb]), 1024, phases=[F, 0.0, 0.0])
                errs.append(ta * m[1] + tb * m[2] - pred)
            lz0, _, _ = periodic_stats(3, edges, np.array([3000.0, 0.0, 0.0]), 1024, phases=[F, 0.0, 0.0])
            print(f"     {ta:.1f}  {tb:.1f}  {fr:5.3f}   {k:8.5f}      {pred:8.5f}  {errs[0]:+.1e} / {errs[1]:+.1e} / {errs[2]:+.1e}"
                  f"        {gain:8.5f}  {lz - lz0 - gain:+.1e}")


def spectrum_of(X):
    Xc = X - X.mean(0)
    ev = np.linalg.eigvalsh(Xc @ Xc.T)
    ev = ev[ev > 1e-10 * ev.max()]
    Xn = Xc / np.linalg.norm(Xc, axis=1, keepdims=True)
    cs = np.round((Xn @ Xn.T)[np.triu_indices(len(X), 1)], 4)
    vals, counts = np.unique(cs, return_counts=True)
    return len(ev), ev.sum() ** 2 / (ev ** 2).sum(), ", ".join(f"{v:+.3f} x{c}" for v, c in zip(vals, counts))


def onehot(idx, n):
    out = np.zeros((len(idx), n))
    out[np.arange(len(idx)), idx] = 1.0
    return out


def check_signature():
    print("F. A SHAPE SIGNATURE (definitions only, no organism): what a lookup and a product look like as shapes")
    four = np.arange(4)
    eight = np.arange(8)
    cases = [("4 classes, lookup (one code each)", onehot(four, 4)),
             ("4 classes as a 2 x 2 product", np.hstack([onehot(four // 2, 2), onehot(four % 2, 2)])),
             ("8 classes, lookup", onehot(eight, 8)),
             ("8 classes as a 2 x 2 x 2 product", np.hstack([onehot(eight // 4, 2), onehot(eight // 2 % 2, 2), onehot(eight % 2, 2)])),
             ("8 classes as a 4 x 2 product", np.hstack([onehot(eight // 2, 4), onehot(eight % 2, 2)]))]
    print("     case                                 dimensions  participation  correlations between classes")
    for name, X in cases:
        d, pr, cs = spectrum_of(X)
        print(f"     {name:36s} {d:6d}      {pr:8.3f}       {cs}")


def check_blocks_and_duality():
    print("G. BLOCKS AND DUAL COORDINATES at any temperature (exact integration)")
    tail = [(0, 1), (1, 2), (2, 0), (2, 3)]
    th = np.array([0.7, 1.3, 2.1, 0.9])
    _, m, G = periodic_stats(4, tail, th, 64)
    k = th[3]
    r = i1e(k) / i0e(k)
    print(f"   triangle with a tail: covariance of the tail with the triangle's bonds <= {np.abs(G[3, :3]).max():.1e}; "
          f"tail entry {G[3, 3]:.8f} against the one-bond value {1 - r * r - r / k:.8f}")
    bow = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)]
    thb = np.array([0.7, 1.3, 1.1, 0.9, 1.5, 0.4])
    _, _, Gb = periodic_stats(5, bow, thb, 36)
    _, _, G1 = periodic_stats(3, TRI, np.array([1.3, 1.1, 0.7]), 256)      # bonds 13, 23, 12 of the first triangle
    print(f"   two triangles sharing a unit: covariance between the triangles <= {np.abs(Gb[:3, 3:]).max():.1e}; "
          f"first block against the lone triangle: {np.abs(np.sort(np.linalg.eigvalsh(Gb[:3, :3])) - np.sort(np.linalg.eigvalsh(G1))).max():.1e}")
    theta = np.array([0.8, 1.7, 0.4])
    _, m0, G0 = periodic_stats(3, TRI, theta, 256)
    J = np.zeros((3, 3))
    for f in range(3):
        h = 1e-5
        up = theta.copy()
        dn = theta.copy()
        up[f] += h
        dn[f] -= h
        J[:, f] = (periodic_stats(3, TRI, up, 256)[1] - periodic_stats(3, TRI, dn, 256)[1]) / (2 * h)
    print(f"   the metric is the response of the coherences to the couplings, d r_e / d theta_f = G_ef: {np.abs(J - G0).max():.1e}")
    other = np.array([1.5, 0.3, 2.2])
    ax = np.arange(256) * (2 * math.pi / 256) - math.pi
    p0, p1 = np.meshgrid(ax, ax, indexing="ij")
    cs = [np.cos(p0), np.cos(p1), np.cos(p0 - p1)]                           # bonds 13, 23, 12 with phase 3 at 0
    la = sum(theta[e] * cs[e] for e in range(3))
    lb = sum(other[e] * cs[e] for e in range(3))
    pa = np.exp(la - la.max())
    pa /= pa.sum()
    za = periodic_stats(3, TRI, theta, 256)[0]
    zb = periodic_stats(3, TRI, other, 256)[0]
    kl = float((pa * ((la - za) - (lb - zb))).sum())
    breg = zb - za - (other - theta) @ m0
    print(f"   the divergence between two coupling states is the relative entropy of their Gibbs states: {kl:.10f} against {breg:.10f}")


def max_curvature(n, edges, restarts=24, box=2.5, equal=False):
    """Search for a positive sectional curvature at low temperature: the largest value found over planes and over
    couplings in e^-box..e^box (or over planes only, at equal couplings)."""
    from scipy.optimize import minimize
    ne = len(edges)

    def unpack(x):
        if equal:
            return np.ones(ne), x[:ne], x[ne:]
        return np.exp(np.clip(x[:ne], -box, box)), x[ne:2 * ne], x[2 * ne:]

    def neg(x):
        th, u, v = unpack(x)
        g, T = low_t_tensors(n, edges, th)
        uu, vv, uv = u @ g @ u, v @ g @ v, u @ g @ v
        if uu * vv - uv * uv < 1e-10 * uu * vv:
            return 0.0
        return -sectional(g, T, u, v)

    best = None
    for _ in range(restarts):
        x0 = rng.normal(size=2 * ne) if equal else np.concatenate([rng.uniform(-2.0, 2.0, ne), rng.normal(size=2 * ne)])
        res = minimize(neg, x0, method="BFGS", options={"maxiter": 400})
        if best is None or res.fun < best.fun:
            best = res
    return (-best.fun,) + unpack(best.x)

def sectional_fd(n, edges, theta, u, v, h=1e-4):
    """The same sectional curvature from the general coordinate formula (Christoffel symbols and their derivatives
    by central differences of the metric): an independent check of the closed form."""
    ne = len(edges)

    def gamma(th):
        g = low_t_tensors(n, edges, th)[0]
        dg = np.zeros((ne, ne, ne))                                        # dg[k, i, j] = d_k g_ij
        for k in range(ne):
            e = np.zeros(ne)
            e[k] = h * th[k]
            dg[k] = (low_t_tensors(n, edges, th + e)[0] - low_t_tensors(n, edges, th - e)[0]) / (2 * h * th[k])
        low = 0.5 * (np.einsum("ijk->kij", dg) + np.einsum("jik->kij", dg) - dg)
        return np.einsum("lk,kij->lij", np.linalg.inv(g), low)

    G0 = gamma(theta)
    dG = np.zeros((ne, ne, ne, ne))                                        # dG[i, l, j, k] = d_i Gamma^l_jk
    for i in range(ne):
        e = np.zeros(ne)
        e[i] = h * theta[i]
        dG[i] = (gamma(theta + e) - gamma(theta - e)) / (2 * h * theta[i])
    R = dG - np.einsum("jlik->iljk", dG) + np.einsum("lim,mjk->iljk", G0, G0) - np.einsum("ljm,mik->iljk", G0, G0)
    g = low_t_tensors(n, edges, theta)[0]
    return (u @ g @ np.einsum("iljk,i,j,k->l", R, u, v, v)) / ((u @ g @ u) * (v @ g @ v) - (u @ g @ v) ** 2)


def check_curvature_sign():
    print("   a search for positive curvature (24 starts a graph): the largest value found over planes, at equal")
    print("   couplings and over couplings in e^-2.5..e^2.5, with the general coordinate formula at the same point")
    cube = [(i, i ^ b) for i in range(8) for b in (1, 2, 4) if i < i ^ b]
    graphs = [("four-cycle (2 units bonded to 2)", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
              ("five-cycle", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
              ("square with a diagonal", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
              ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
              ("2 units bonded to 3 (K2,3)", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
              ("2 units bonded to 4 (K2,4)", 6, [(i, j) for i in (0, 1) for j in (2, 3, 4, 5)]),
              ("3 units bonded to 3 (K3,3)", 6, [(i, j) for i in (0, 1, 2) for j in (3, 4, 5)]),
              ("prism (two triangles, three rungs)", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
              ("cube", 8, cube)]
    print("     graph                                at equal couplings (independent)    over couplings (independent)    there: couplings")
    for name, n, edges in graphs:
        ke, the, ue, ve = max_curvature(n, edges, equal=True)
        k, th, u, v = max_curvature(n, edges)
        print(f"     {name:36s} {ke:+.6f} ({sectional_fd(n, edges, the, ue, ve):+.6f})             "
              f"{k:+.6f} ({sectional_fd(n, edges, th, u, v):+.6f})       {np.array2string(th, precision=2, separator=' ', max_line_width=200)}")
    mid = np.array([1.0, 2.0, 0.5, 1.5, 0.7, 1.2])
    uu, vv = rng.normal(size=6), rng.normal(size=6)
    k23 = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]
    print(f"   the two formulas at a generic point of K2,3: {sectional(*low_t_tensors(5, k23, mid), uu, vv):+.8f} and {sectional_fd(5, k23, mid, uu, vv):+.8f}")

def check_named_planes():
    """Which motions are curved which way, on two poles joined by three two-bond routes (K2,3), at equal couplings."""
    edges = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]
    g, T = low_t_tensors(5, edges, np.ones(6))

    def pat(d):
        v = np.zeros(6)
        for bond, val in d.items():
            v[edges.index(bond)] = val
        return v

    hold = [pat({(0, m): 1, (1, m): -1}) for m in (2, 3, 4)]       # which pole holds route m's strength
    strength = [pat({(0, m): 1, (1, m): 1}) for m in (2, 3, 4)]    # the strength of route m
    planes = [("strength moved between the routes (2 to 3, 3 to 4)", strength[0] - strength[1], strength[1] - strength[2]),
              ("which pole holds route 2, which pole holds route 3", hold[0], hold[1]),
              ("which pole holds route 2, the strength of route 2", hold[0], strength[0]),
              ("which pole holds route 2, the strength of route 3", hold[0], strength[1]),
              ("one bond and its partner on the same route", pat({(0, 2): 1}), pat({(1, 2): 1})),
              ("one bond and a bond of another route", pat({(0, 2): 1}), pat({(1, 3): 1}))]
    print("   two poles joined by three routes (K2,3), equal couplings: the curvature of named planes")
    for name, u, v in planes:
        print(f"     {name:54s} {sectional(g, T, u, v):+.6f}")
    w, V = np.linalg.eigh(g)
    E = V / np.sqrt(w)
    Tt = np.einsum("efg,ea,fb,gc->abc", T, E, E, E)
    R = 0.25 * (np.einsum("ilm,jkm->ijkl", Tt, Tt) - np.einsum("ikm,jlm->ijkl", Tt, Tt))
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    ev = np.linalg.eigvalsh(np.array([[R[i, j, k, l] for (k, l) in pairs] for (i, j) in pairs]))
    print("     the curvature operator on planes (15 values):", np.array2string(np.round(ev, 4) + 0.0, separator=" ", max_line_width=200))
    print("   complete graphs against the symmetric space of positive matrices (scalar curvature -(n/2)(n(n+1)/2 - 1), n = N - 1):")
    for N in (3, 4, 5):
        edges = [(i, j) for i in range(N) for j in range(i + 1, N)]
        n = N - 1
        print(f"     N = {N}: measured {scalar_curvature(*low_t_tensors(N, edges, np.ones(len(edges)))):.6f}, the symmetric space {-(n / 2) * (n * (n + 1) / 2 - 1):.6f}")


def check_hot_graphs():
    """At theta -> 0 the metric is I/2 and the third cumulant is 1/4 on the bond triples that close a triangle and 0
    on every other triple; so a triangle-free graph is flat at the origin to this order."""
    print("   the hot limit on other graphs (theta = 0.001 on every bond, exact integration):")
    for name, n, edges in [("four-cycle", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
                           ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)])]:
        ne = len(edges)
        _, _, g, T = periodic_stats(n, edges, np.full(ne, 1e-3), 64, third=True)
        tri = np.zeros((ne, ne, ne), dtype=bool)
        for a in range(ne):
            for b in range(ne):
                for c in range(ne):
                    nodes = set(edges[a]) | set(edges[b]) | set(edges[c])
                    tri[a, b, c] = len({a, b, c}) == 3 and len(nodes) == 3
        ks = []
        for _ in range(2000):
            u, v = rng.normal(size=ne), rng.normal(size=ne)
            ks.append(sectional(g, T, u, v))
        on = f"{T[tri].min():.6f}..{T[tri].max():.6f}" if tri.any() else "none"
        print(f"     {name:10s} metric against I/2: {np.abs(g - 0.5 * np.eye(ne)).max():.1e}; third cumulant on triangles {on}, "
              f"elsewhere at most {np.abs(T[~tri]).max():.1e}; curvature of 2,000 random planes {min(ks):+.6f}..{max(ks):+.6f}")


def check_canon_one_bond_family():
    """The canon's own curvature table (papers/current/lattice_theory/coherence_landscape_manifold.md, section 5;
    experiments/lattice_theory/scripts/coherence_landscape_explorer.py: gaussian_curvature with fisher_KK = 1 - A2(2K)).
    Recomputed with the paper's formula for two metrics on (K, mu), in the script's convention (law exp(2K cos))."""
    import mpmath as mp
    mp.mp.dps = 30
    A = lambda k: mp.besseli(1, k) / mp.besseli(0, k)

    def brioschi(E, G, k):
        inner = lambda t: mp.diff(G, t) / mp.sqrt(E(t) * G(t))
        return -mp.diff(inner, k) / (2 * mp.sqrt(E(k) * G(k)))

    density = lambda K: A(2 * K) / K                                   # 1 - A2(2K): the paper's information density
    variance = lambda K: 4 * (1 - A(2 * K) ** 2 - A(2 * K) / (2 * K))  # the Fisher information of K (variance of 2 cos)
    location = lambda K: K * A(2 * K)                                  # the script's entry for mu, used for both
    print("J. THE CANON'S ONE-BOND FAMILY (K, mu): the Gaussian curvature its paper tabulates")
    print("     K        paper    density metric diag(1 - A2(2K), K R0)    Fisher metric diag(Var, K R0)")
    for K, paper in ((0.05, 0.997), (2 / mp.pi, 0.649), (8 / mp.pi ** 2, 0.512), (16 / mp.pi ** 2, 0.137)):
        K = mp.mpf(K)
        print(f"     {float(K):.4f}   {paper:.3f}    {float(brioschi(density, location, K)):+.6f}"
              f"                                {float(brioschi(variance, location, K)):+.6f}")
    print("     the Fisher metric at K = 5, 20, 80 (the normal family's value is -0.5):",
          "  ".join(f"{float(brioschi(variance, location, mp.mpf(K))):+.6f}" for K in (5, 20, 80)))


def check_tree_covariance():
    import itertools
    print("H. THE METRIC AND RANDOM SPANNING TREES (low temperature, log coordinates): G = (1/2)(diag(P) - Cov_tree)")
    for name, n, edges in [("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
                           ("square with a diagonal", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
                           ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)])]:
        theta = np.exp(rng.uniform(-1.0, 1.0, len(edges)))
        P, _ = projector(n, edges, theta)
        B = incidence(n, edges)[:-1]
        w, mem = [], []
        for sub in itertools.combinations(range(len(edges)), n - 1):
            if abs(np.linalg.det(B[:, list(sub)])) > 0.5:
                w.append(np.prod(theta[list(sub)]))
                row = np.zeros(len(edges))
                row[list(sub)] = 1.0
                mem.append(row)
        w = np.array(w) / np.sum(w)
        M = np.array(mem)
        mean = w @ M
        cov = (M * w[:, None]).T @ M - np.outer(mean, mean)
        print(f"   {name}: {len(w)} trees; P(bond in the tree) against diag(P): {np.abs(mean - np.diag(P)).max():.1e}; "
              f"tree covariance against diag(P) - P o P: {np.abs(np.diag(np.diag(P)) - P * P - cov).max():.1e}")


def check_one_bond_length():
    print("I. ONE BOND AS A LINE: arc length from theta = 0 in the metric chi(theta) = 1 - r^2 - r/theta")

    def root_chi(x):
        r = i1e(x) / i0e(x)
        return math.sqrt(max(1.0 - r * r - r / x, 0.0))

    row = []
    for t in [0.5, 1.0, 2.0, 5.0, 10.0, 100.0, 1000.0, 10000.0]:
        pieces = np.concatenate([[1e-9], np.geomspace(1e-3, t, 40)])
        s = sum(integrate.quad(root_chi, lo, hi, epsabs=1e-10, epsrel=1e-10)[0] for lo, hi in zip(pieces[:-1], pieces[1:]))
        s += 1e-9 * math.sqrt(0.5)
        row.append(f"{t:g}: {s:.5f} ({s - math.log(t) / math.sqrt(2.0):+.5f})")
    print("   theta: length (length minus log(theta)/sqrt(2)):  " + ";  ".join(row))


def check_dark_patterns():
    print("   which directions go dark (low temperature, strong/weak 100, 1000): the form (1/2) P o P on four patterns")
    edges = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 2), (1, 3)]
    pats = [("sum of the four", [1, 1, 1, 1]), ("unit 0's bonds against unit 1's", [1, 1, -1, -1]),
            ("unit 2's bonds against unit 3's", [1, -1, 1, -1]), ("crossed", [1, -1, -1, 1])]
    for name, p in pats:
        vals = []
        for ratio in [100.0, 1000.0]:
            P, _ = projector(4, edges, np.array([ratio, ratio, 1.0, 1.0, 1.0, 1.0]))
            q = np.array(p, float) / 2.0
            W = 0.5 * (P * P)[2:, 2:]
            vals.append(f"{q @ W @ q:.3e} (residual {np.linalg.norm(W @ q - (q @ W @ q) * q):.0e})")
        print(f"     {name:34s} " + "   ".join(vals))


if __name__ == "__main__":
    check_triangle()
    check_curvature()
    check_curvature_sign()
    check_named_planes()
    check_scale()
    check_hot_graphs()
    check_quotient()
    check_dark_patterns()
    check_flux_quotient()
    check_signature()
    check_blocks_and_duality()
    check_tree_covariance()
    check_one_bond_length()
    check_canon_one_bond_family()
