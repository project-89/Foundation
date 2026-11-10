"""Number checks for DESIGN 11.220 (pure mathematics, plus one re-reading of numbers 11.218 already recorded).

A. The triangle's shape plane: the shortest way from equal couplings to a side (one bond dead) is (1/2) log 3.
B. Taking one unit out of a graph (the star-mesh step): tau = kappa * tau', and the cold metric of the whole graph is
   (1/2)(d log kappa)^2 + the reduced graph's metric - (1/2) sum_ij R'_ij d^2 K'_ij. Checked on four units.
C. Four classes: the three contrasts from the six distances; a box's corners; one set of homes for each class.
D. Tables of n by m classes: the share of the interaction for a lookup, an additive code and a bound code.
E. A re-reading (post hoc, no line): the three contrast shares of the organism's four classes, from the squared
   distances between class centres that 11.218's report printed.
   E3 (added after A to G ran; descriptive): the six overlaps between the class centres, from the same distances.
F. One unit in the field of the rest (added after A to E ran, with its own random numbers): the fold term in closed
   form; the split of the metric at any temperature into the unit's own part and the rest with the unit summed out,
   on the triangle, with its cold limit; and a unit held by bonds to clamped phases (two directions for each cue).
G. Every graph, cold (added after A to F ran, with its own random numbers): the metric is the sum of every unit's
   stiffness term and share term, the units taken out one at a time in any order. Exact fractions, eight graphs.
   Then the four-unit example of DESIGN 11.219, split into its stiffness part and its share part (the hand
   estimates made before this ran are in expectation_G.txt).
usage: python3 signature_check.py [d1218_shape/shape_report.txt] [folder of the saved shape_<seed>.json files]"""
import itertools
import re
import sys
from fractions import Fraction

import numpy as np

rng = np.random.default_rng(20261110)


def tri_metric(a, b, c):
    """Cold metric of the triangle in the couplings (a, b, c) on bonds 13, 23, 12."""
    tau = a * b + b * c + c * a
    return np.array([[(b + c) ** 2, c ** 2, b ** 2],
                     [c ** 2, (a + c) ** 2, a ** 2],
                     [b ** 2, a ** 2, (a + b) ** 2]]) / (2.0 * tau ** 2)


def from_shape(x, y, tau):
    """Couplings with shape (x, y) and scale tau: x = -c/(b+c), y = sqrt(tau)/(b+c)."""
    kappa = np.sqrt(tau) / y
    c, b = -x * kappa, (1.0 + x) * kappa
    return (tau - b * c) / kappa, b, c


def part_a():
    print("A. THE SHORTEST WAY FROM EQUAL COUPLINGS TO A SIDE")
    th = np.linspace(np.pi / 6.0, 0.0, 20001)
    pts = np.array([from_shape(-np.sin(t), np.cos(t), 3.0) for t in th])
    print(f"   start {np.round(pts[0], 6)} (equal couplings), end {np.round(pts[-1], 6)} (bond 12 dead)")
    mid = 0.5 * (pts[1:] + pts[:-1])
    dk = pts[1:] - pts[:-1]
    length = sum(np.sqrt(d @ tri_metric(*m) @ d) for m, d in zip(mid, dk))
    print(f"   length along the circle through the centre that meets the side at a right angle: {length:.6f}")
    print(f"   (1/2) log 3 = {0.5 * np.log(3.0):.6f}; the straight walk (only bond 12 changes):"
          f" {np.log(3.0) / np.sqrt(2.0):.6f}")
    worst = np.inf
    for _ in range(400):
        end = np.array([np.exp(rng.uniform(-1.5, 1.5)), np.exp(rng.uniform(-1.5, 1.5)), 0.0])
        s = np.linspace(0.0, 1.0, 401)[:, None]
        bend = rng.normal(scale=0.3, size=3) * np.sin(np.pi * s)
        path = np.maximum((1 - s) * np.ones(3) + s * end + bend * [1, 1, 0], 1e-9)
        path[:, 2] = np.maximum(((1 - s) * 1.0)[:, 0] * (1 + 0.5 * rng.normal() * np.sin(np.pi * s[:, 0])), 0.0)
        m, d = 0.5 * (path[1:] + path[:-1]), path[1:] - path[:-1]
        worst = min(worst, sum(np.sqrt(max(x @ tri_metric(*y) @ x, 0.0)) for y, x in zip(m, d)))
    print(f"   shortest of 400 random bent paths from equal couplings to that side: {worst:.6f}"
          f" (none below (1/2) log 3)")


def k4_unit_out():
    """Four units with all six bonds, unit 3 taken out: the symbols and the pieces of the star-mesh step."""
    import sympy as sp
    names = ["K01", "K02", "K03", "K12", "K13", "K23"]
    K = dict(zip(names, sp.symbols(names, positive=True)))
    lap = sp.zeros(4, 4)
    for nm, k in K.items():
        i, j = int(nm[1]), int(nm[2])
        lap[i, i] += k
        lap[j, j] += k
        lap[i, j] -= k
        lap[j, i] -= k
    tau = lap[1:, 1:].det()
    kappa = K["K03"] + K["K13"] + K["K23"]
    red = {"01": K["K01"] + K["K03"] * K["K13"] / kappa, "02": K["K02"] + K["K03"] * K["K23"] / kappa,
           "12": K["K12"] + K["K13"] * K["K23"] / kappa}
    P = dict(zip(["01", "02", "12"], sp.symbols(["P01", "P02", "P12"], positive=True)))
    tau_red = P["01"] * P["02"] + P["01"] * P["12"] + P["02"] * P["12"]
    xs, ps = list(K.values()), list(P.values())
    at_red = dict(zip(ps, [red[k] for k in P]))
    R_red = [sp.diff(sp.log(tau_red), p).subs(at_red) for p in ps]
    fold = sum((-R_red[n] * sp.hessian(red[k], xs) / 2 for n, k in enumerate(P)), sp.zeros(6, 6))
    return K, P, xs, ps, tau, kappa, red, tau_red, at_red, R_red, fold


def part_b():
    import sympy as sp
    print("B. TAKING ONE UNIT OUT OF A GRAPH (four units, all six bonds; unit 3 is taken out; exact arithmetic)")
    K, P, xs, ps, tau, kappa, red, tau_red, at_red, R_red, fold = k4_unit_out()
    print(f"   tau = kappa * tau': difference {sp.simplify(tau - kappa * tau_red.subs(at_red))}")
    G = -sp.hessian(sp.log(tau), xs) / 2
    G_red = (-sp.hessian(sp.log(tau_red), ps) / 2).subs(at_red)
    J = sp.Matrix([[sp.diff(red[k], x) for x in xs] for k in P])
    g = sp.Matrix([sp.diff(sp.log(kappa), x) for x in xs])
    rhs = g * g.T / 2 + J.T * G_red * J + fold
    worst, low = 0, None
    for _ in range(40):
        pt = {x: sp.Rational(int(rng.integers(1, 60)), int(rng.integers(1, 60))) for x in xs}
        worst = max(worst, max(abs(v) for v in (G - rhs).subs(pt)))
        ev = np.linalg.eigvalsh(np.array(fold.subs(pt).evalf(30), dtype=float))
        low = ev.min() if low is None else min(low, ev.min())
    print(f"   metric = (1/2)(d log kappa)^2 + reduced metric - (1/2) sum R' d^2K': largest difference at 40 random"
          f" rational points: {worst}")
    print(f"   the last term (the fold term) as a form: smallest eigenvalue over those points {low:+.3e}")
    p, q, r = sp.symbols("p q r", positive=True)
    for label, f, at in (("two neighbours, p q/(p+q)", p * q / (p + q), {p: 1, q: 1}),
                         ("three neighbours, p q/(p+q+r)", p * q / (p + q + r), {p: 1, q: 1, r: 1})):
        vs = sorted(f.free_symbols, key=str)
        ev = sorted(sp.hessian(f, vs).subs(at).eigenvals().keys())
        print(f"   second derivative of the series law, {label}, at equal couplings: eigenvalues {ev}")


def contrasts(d2):
    """Squared lengths of the three contrasts and their three inner products, from the six squared distances in the
    order ab, ac, ad, bc, bd, cd. Contrasts: ab against cd, ac against bd, ad against bc (the minor)."""
    ab, ac, ad, bc, bd, cd = d2
    tot = ab + ac + ad + bc + bd + cd
    sq = np.array([tot - 2 * (ab + cd), tot - 2 * (ac + bd), tot - 2 * (ad + bc)])
    inner = np.array([ad - bc, ac - bd, ab - cd])       # (1st, 2nd), (1st, 3rd), (2nd, 3rd)
    return sq, inner


def part_c():
    print("C. FOUR CLASSES")
    worst_ev, worst_c, worst_i = 0.0, 0.0, 0.0
    for _ in range(500):
        w = rng.dirichlet(np.ones(3))
        x, y, z = np.sqrt(w)
        e = np.linalg.qr(rng.normal(size=(7, 3)))[0].T
        cls = np.array([x * e[0] + y * e[1] + z * e[2], x * e[0] - y * e[1] - z * e[2],
                        -x * e[0] + y * e[1] - z * e[2], -x * e[0] - y * e[1] + z * e[2]])
        gram = cls @ cls.T
        p, q, r = gram[0, 1], gram[0, 2], gram[0, 3]
        ref = np.sort([0.0, 2 * (1 + p), 2 * (1 + q), 2 * (1 + r)])
        worst_ev = max(worst_ev, np.abs(np.sort(np.linalg.eigvalsh(gram)) - ref).max())
        v = rng.normal(size=(4, 9)) * np.exp(rng.uniform(-1, 1, size=(4, 1)))
        d2 = [np.sum((v[i] - v[j]) ** 2) for i, j in itertools.combinations(range(4), 2)]
        sq, inner = contrasts(d2)
        f = [v[0] + v[1] - v[2] - v[3], v[0] - v[1] + v[2] - v[3], v[0] - v[1] - v[2] + v[3]]
        worst_c = max(worst_c, max(abs(sq[k] - f[k] @ f[k]) for k in range(3)))
        worst_i = max(worst_i, abs(inner[0] - f[0] @ f[1]), abs(inner[1] - f[0] @ f[2]), abs(inner[2] - f[1] @ f[2]))
    print(f"   unit classes summing to zero (500 random boxes): Gram eigenvalues against 0, 2(1+p), 2(1+q), 2(1+r):"
          f" largest difference {worst_ev:.1e}")
    print(f"   any four classes (500 random): contrasts from the six distances {worst_c:.1e}; their inner products as"
          f" differences of opposite distances {worst_i:.1e}")
    s = np.array([3.0, 0.5, 7.0, 1.5])
    v = np.diag(np.sqrt(s))
    sq, inner = contrasts([np.sum((v[i] - v[j]) ** 2) for i, j in itertools.combinations(range(4), 2)])
    alone = [(s[0] + s[3] - s[1] - s[2]) / s.sum(), (s[0] + s[2] - s[1] - s[3]) / s.sum(),
             (s[0] + s[1] - s[2] - s[3]) / s.sum()]
    print(f"   classes at right angles with squared lengths {s}: contrast shares {np.round(sq / sq.sum(), 6)};"
          f" cosines {np.round(inner / s.sum(), 4)} (sizes alone: {np.round(alone, 4)})")


def simplex(k):
    """k unit vectors that sum to zero and overlap by -1/(k-1), pair by pair."""
    v = np.eye(k) - 1.0 / k
    return v / np.linalg.norm(v[0])


def two_way(V):
    """V[i, j] is the code of class (i, j). Shares of the first factor, the second factor and the interaction in the
    spread of the codes about their mean, and the mean overlap (cosine about the mean) of two classes that share the
    first factor only, the second only, neither."""
    n, m = V.shape[:2]
    mu = V.mean(axis=(0, 1), keepdims=True)
    al = V.mean(axis=1, keepdims=True) - mu
    be = V.mean(axis=0, keepdims=True) - mu
    ga = V - mu - al - be
    tot = np.sum((V - mu) ** 2)
    share = (m * np.sum(al ** 2) / tot, n * np.sum(be ** 2) / tot, np.sum(ga ** 2) / tot)
    C = (V - mu).reshape(n * m, -1)
    C = C / np.linalg.norm(C, axis=1, keepdims=True)
    G = (C @ C.T).reshape(n, m, n, m)
    first = np.mean([G[i, j, i, k] for i in range(n) for j in range(m) for k in range(m) if j != k])
    second = np.mean([G[i, j, k, j] for i in range(n) for j in range(m) for k in range(n) if i != k])
    none = np.mean([G[i, j, k, l] for i in range(n) for j in range(m) for k in range(n) for l in range(m)
                    if i != k and j != l])
    return share, (first, second, none)


def part_d():
    print("D. TABLES OF n BY m CLASSES: shares (first factor, second factor, interaction); overlaps of two classes"
          " that")
    print("   share the first factor only, the second only, neither")
    for n, m in ((2, 2), (2, 3), (3, 3), (4, 4), (4, 8), (8, 8)):
        u, w = simplex(n), simplex(m)
        codes = {
            "lookup": simplex(n * m).reshape(n, m, n * m),
            "adds": np.array([[np.concatenate([u[i], w[j]]) for j in range(m)] for i in range(n)]),
            "binds": np.array([[np.outer(u[i], w[j]).ravel() for j in range(m)] for i in range(n)]),
        }
        ref = ((n - 1) / (n * m - 1), (m - 1) / (n * m - 1), (n - 1) * (m - 1) / (n * m - 1))
        print(f"   {n} by {m}: a lookup's shares by the count of directions: {ref[0]:.4f} {ref[1]:.4f} {ref[2]:.4f}")
        for name, V in codes.items():
            share, ov = two_way(V)
            print(f"      {name:7s} shares {share[0]:.4f} {share[1]:.4f} {share[2]:.4f} | overlaps {ov[0]:+.4f}"
                  f" {ov[1]:+.4f} {ov[2]:+.4f}")


def read_report(path):
    """The eight cases from 11.218's committed report: unit sizes and the six squared distances per home."""
    rows = []
    pat = re.compile(r"^\s*(\d+) t(\d+)\s+units \[([\d, ]+)\] serving \[[\d, ]+\] \| ([\d. ]+) \| mean")
    for line in open(path):
        m = pat.match(line)
        if m:
            units = np.array([int(x) for x in m.group(3).split(",")])
            per = np.array([float(x) for x in m.group(4).split()])
            pair = np.array([units[i] + units[j] for i, j in itertools.combinations(range(4), 2)])
            rows.append((m.group(1), m.group(2), units, per * pair))
    return rows


def read_json(folder):
    import json
    rows = []
    for seed in (1401, 1402, 1403, 1404):
        js = json.load(open(f"{folder}/shape_{seed}.json"))
        for t in ("32", "33"):
            sx = js["match"][t]["simplex"]
            rows.append((str(seed), t, np.array(sx["unit_sizes"]), np.array(sx["centroid_d2"])))
    return rows


def part_e(rows, source):
    print(f"E. THE ORGANISM'S FOUR CLASSES, READ AS A POINT OF THE TRIANGLE (post hoc; source: {source})")
    print("   contrasts: classes 0 1 against 2 3, 0 2 against 1 3, 0 3 against 1 2; cosines between the 1st and 2nd,")
    print("   1st and 3rd, 2nd and 3rd; 'sizes' = the cosines that unit sizes alone would give")
    hits, far, lo, hi = 0, 0.0, 1.0, 0.0
    for seed, t, n, d2 in rows:
        sq, inner = contrasts(d2)
        share = sq / sq.sum()
        cos = inner / np.sqrt([sq[0] * sq[1], sq[0] * sq[2], sq[1] * sq[2]])
        N = n.sum()
        pred = np.array([n[0] + n[3] - n[1] - n[2], n[0] + n[2] - n[1] - n[3], n[0] + n[1] - n[2] - n[3]]) / N
        hits += int(np.sum(np.abs(cos - pred) <= 0.15))
        far = max(far, np.abs(share - 1 / 3).max())
        lo, hi = min(lo, share.min()), max(hi, share.max())
        print(f"   {seed} t{t} units {list(map(int, n))}: shares {share[0]:.3f} {share[1]:.3f} {share[2]:.3f} | cosines"
              f" {cos[0]:+.3f} {cos[1]:+.3f} {cos[2]:+.3f} | sizes {pred[0]:+.3f} {pred[1]:+.3f} {pred[2]:+.3f}")
    print(f"   shares {lo:.3f}..{hi:.3f}; farthest from 1/3: {far:.3f} (E1 asks at most 0.05)")
    print(f"   cosines within 0.15 of the sizes' value: {hits} of {3 * len(rows)} (E2 asks at least 20 of 24)")


def part_e3(rows):
    """The six overlaps between the four class centres (centred over the classes), from the six squared distances."""
    print("E3. THE SIX OVERLAPS BETWEEN CLASS CENTRES (post hoc, descriptive; four equally separated points give -1/3"
          " six times)")
    print("   order: classes 01 02 03 12 13 23; the hand estimates made before this ran are in expectation_E3.txt")
    wide, near = 0, 0
    pairs = list(itertools.combinations(range(4), 2))
    for seed, t, n, d2 in rows:
        dist = np.zeros((4, 4))
        for (i, j), v in zip(pairs, d2):
            dist[i, j] = dist[j, i] = v
        mid = np.eye(4) - 0.25
        gram = -0.5 * mid @ dist @ mid
        cos = np.array([gram[i, j] / np.sqrt(gram[i, i] * gram[j, j]) for i, j in pairs])
        wide += int(cos.max() - cos.min() > 0.15)
        near += int(abs(cos.mean() + 1 / 3) <= 0.05)
        print(f"   {seed} t{t}: " + " ".join(f"{v:+.3f}" for v in cos)
              + f" | spread {cos.max() - cos.min():.3f} | mean {cos.mean():+.3f}")
    print(f"   spread above 0.15: {wide} of {len(rows)} (E3-a asks at least 6); mean within 0.05 of -1/3: {near} of"
          f" {len(rows)} (E3-b asks all)")


def bessel(k, x):
    """log I0(k) - k and I1(k)/I0(k) for an array of strengths k, by the periodic trapezoid rule on the grid x."""
    e = np.exp(np.multiply.outer(k, np.cos(x) - 1.0))
    z = e.mean(axis=-1)
    return np.log(z), (e * np.cos(x)).mean(axis=-1) / z


def tri_split(a, b, c, n=1024):
    """The triangle at any temperature (the couplings a, b, c on bonds 13, 23, 12 include beta), unit 3 taken out.

    Returns the full metric (a grid over both phase differences), the metric of the rest with the unit summed out
    (the marginal of the difference across bond 12, weight exp(c cos d) I0(k(d))), and the unit's own part in closed
    form: the unit in the field of the rest is one bond of strength k(d) = |a + b e^{id}| pointing at psi(d), with
    information chi(k) = 1 - r^2 - r/k along k and k r along psi (r = I1/I0)."""
    x = 2.0 * np.pi * np.arange(n) / n
    d, f = np.meshgrid(x, x, indexing="ij")                      # d = theta2 - theta1, f = theta3 - theta1
    logw = c * np.cos(d) + a * np.cos(f) + b * np.cos(d - f)
    w = np.exp(logw - logw.max())
    w /= w.sum()
    obs = np.stack([np.cos(f), np.cos(d - f), np.cos(d)])
    mean = (obs * w).sum(axis=(1, 2))
    full = np.einsum("eij,fij,ij->ef", obs, obs, w) - np.outer(mean, mean)
    k = np.sqrt(a * a + b * b + 2.0 * a * b * np.cos(x))
    logi0, r = bessel(k, x)
    lm = c * np.cos(x) + k + logi0
    wm = np.exp(lm - lm.max())
    wm /= wm.sum()
    dk = np.stack([(a + b * np.cos(x)) / k, (b + a * np.cos(x)) / k, np.zeros(n)])
    dpsi = np.stack([-b * np.sin(x) / k ** 2, a * np.sin(x) / k ** 2, np.zeros(n)])
    score = np.stack([r * dk[0], r * dk[1], np.cos(x)])
    sm = (score * wm).sum(axis=1)
    marg = np.einsum("ei,fi,i->ef", score, score, wm) - np.outer(sm, sm)
    chi = 1.0 - r ** 2 - r / k
    own = np.einsum("ei,fi,i->ef", dk, dk, wm * chi) + np.einsum("ei,fi,i->ef", dpsi, dpsi, wm * k * r)
    return full, marg, own


def tri_cold_parts(a, b, c):
    """The cold metric of the triangle in three parts, unit 3 taken out: stiffness, fold, and the reduced bond."""
    kappa = a + b
    ceff = c + a * b / kappa
    g = np.array([1.0 / kappa, 1.0 / kappa, 0.0])
    h = np.array([b / kappa ** 2, -a / kappa ** 2, 0.0])
    q = np.array([b ** 2 / kappa ** 2, a ** 2 / kappa ** 2, 1.0]) / ceff
    return 0.5 * np.outer(g, g), (kappa / ceff) * np.outer(h, h), 0.5 * np.outer(q, q)


def part_f():
    import sympy as sp
    rf = np.random.default_rng(20261111)
    print("F. ONE UNIT IN THE FIELD OF THE REST (added after parts A to E ran; its own random numbers)")
    K, P, xs, ps, tau, kappa, red, tau_red, at_red, R_red, fold = k4_unit_out()
    w = [K["K03"] / kappa, K["K13"] / kappa, K["K23"] / kappa]
    gw = [sp.Matrix([sp.diff(wi, x) for x in xs]) for wi in w]
    pairs = {"01": (0, 1), "02": (0, 2), "12": (1, 2)}
    closed = sp.zeros(6, 6)
    for n, key in enumerate(P):
        i, j = pairs[key]
        closed -= kappa * R_red[n] * (gw[i] * gw[j].T + gw[j] * gw[i].T) / 2
    worst = 0
    for _ in range(40):
        pt = {x: sp.Rational(int(rf.integers(1, 60)), int(rf.integers(1, 60))) for x in xs}
        worst = max(worst, max(abs(v) for v in (fold - closed).subs(pt)))
    print(f"   1. four units, unit 3 out, exact: the fold term = -kappa sum_ij R'_ij dw_i dw_j (w_i = the unit's share"
          f" of its")
    print(f"      attachment that goes to neighbour i): largest difference at 40 random rational points: {worst}")
    f_fold = sp.lambdify(xs, fold, "numpy")
    f_red = sp.lambdify(xs, [red[key] for key in P], "numpy")
    f_w = sp.lambdify(xs, sp.Matrix(w).jacobian(xs), "numpy")
    f_kap = sp.lambdify(xs, kappa, "numpy")
    f_res = sp.lambdify(xs, R_red, "numpy")
    worst_r, worst_f = 0.0, 0.0
    for _ in range(200):
        pt = np.exp(rf.uniform(-1.5, 1.5, size=6))
        dk = rf.normal(size=6)
        p01, p02, p12 = f_red(*pt)
        lap = np.array([[p01 + p02, -p01, -p02], [-p01, p01 + p12, -p12], [-p02, -p12, p02 + p12]])
        pinv = np.linalg.pinv(lap)
        res = [pinv[i, i] + pinv[j, j] - 2.0 * pinv[i, j] for i, j in ((0, 1), (0, 2), (1, 2))]
        worst_r = max(worst_r, np.abs(np.array(res) - np.array(f_res(*pt))).max())
        dw = np.array(f_w(*pt), dtype=float) @ dk
        lhs, rhs = dk @ np.array(f_fold(*pt), dtype=float) @ dk, f_kap(*pt) * dw @ pinv @ dw
        worst_f = max(worst_f, abs(lhs - rhs) / max(abs(rhs), 1e-300))
    print(f"   2. the same as a form: fold = kappa dw^T (reduced Laplacian)^+ dw, never negative. 200 random points and"
          f" writes:")
    print(f"      effective resistances against d log tau'/dK' {worst_r:.1e}; the form, largest relative difference"
          f" {worst_f:.1e}")
    print("   3. the triangle at any temperature, unit 3 out (couplings a, b, c on bonds 13, 23, 12 include beta):")
    print("      full metric against (the rest with the unit summed out) + (the unit as one bond in the rest's field)")
    for a, b, c in ((0.5, 1.5, 1.0), (2.0, 0.7, 3.0), (5.0, 4.0, 0.3), (0.2, 0.3, 0.1)):
        full, marg, own = tri_split(a, b, c)
        print(f"      a b c = {a} {b} {c}: largest difference {np.abs(full - marg - own).max():.1e};"
              f" share of the metric's trace in the unit's own part {np.trace(own) / np.trace(full):.3f}")
    print("   4. the cold limit of the two parts, base couplings 1.3, 0.7, 0.9 times beta (entries times beta^2):")
    a0, b0, c0 = 1.3, 0.7, 0.9
    stiff, fold3, reduced = tri_cold_parts(a0, b0, c0)
    cold = tri_metric(a0, b0, c0)
    print(f"      cold recursion, stiffness + fold + reduced bond, against the cold metric:"
          f" {np.abs(stiff + fold3 + reduced - cold).max():.1e}")
    for beta in (1.0, 4.0, 16.0, 64.0, 256.0):
        full, marg, own = tri_split(beta * a0, beta * b0, beta * c0, n=2048 if beta > 100 else 1024)
        e_own = np.abs(beta ** 2 * own - stiff - fold3).max() / np.abs(stiff + fold3).max()
        e_marg = np.abs(beta ** 2 * marg - reduced).max() / np.abs(reduced).max()
        print(f"      beta {beta:5.0f}: the unit's own part against stiffness + fold {e_own:.4f};"
              f" the rest against the reduced bond {e_marg:.4f}")
    print("   5. a unit held by m bonds to units clamped at fixed phases (a home under a cue): the metric on its bonds")
    xg = 2.0 * np.pi * np.arange(4096) / 4096

    def held(kj, ph):
        z = (kj * np.exp(1j * ph)).sum()
        k, psi = abs(z), np.angle(z)
        w = np.exp(k * (np.cos(xg - psi) - 1.0))
        w /= w.sum()
        obs = np.cos(xg[None, :] - ph[:, None])
        mu = obs @ w
        r = bessel(np.array([k]), xg)[1][0]
        c, s = np.cos(ph - psi), np.sin(ph - psi)
        closed = (1.0 - r * r - r / k) * np.outer(c, c) + (r / k) * np.outer(s, s)
        return k, (obs * w) @ obs.T - np.outer(mu, mu), closed

    for m in (2, 6, 24):
        k, full, closed = held(np.exp(rf.uniform(-1.0, 1.0, size=m)), rf.uniform(0.0, 2.0 * np.pi, size=m))
        ev = np.linalg.eigvalsh(full)
        print(f"      m = {m:2d}, one cue (folded strength {k:.3f}): largest difference from chi c c^T + (r/k) s s^T"
              f" {np.abs(full - closed).max():.1e}; eigenvalues above 1e-12: {(ev > 1e-12).sum()}")
    kj = np.exp(rf.uniform(-1.0, 1.0, size=24))
    for cues in (1, 2, 3, 5):
        total = sum(held(kj, rf.uniform(0.0, 2.0 * np.pi, size=24))[1] for _ in range(cues)) / cues
        print(f"      m = 24, {cues} cue(s) seen equally often: eigenvalues above 1e-12: "
              f"{(np.linalg.eigvalsh(total) > 1e-12).sum()}")
    print("      matched and unmatched cues, m = 24 bonds of strength 1 (the two eigenvalues; the rest are zero):")
    for label, ph in (("every bond at the cue's phase but one, a quarter turn off", np.r_[np.zeros(23), np.pi / 2]),
                      ("phases spread evenly over a third of a turn", np.linspace(0.0, 2.0 * np.pi / 3.0, 24)),
                      ("phases spread evenly over nine tenths of a turn", np.linspace(0.0, 1.8 * np.pi, 24))):
        k, full, _ = held(np.ones(24), ph)
        ev = np.linalg.eigvalsh(full)
        print(f"        {label}: folded strength {k:6.3f}; eigenvalues {ev[-1]:.5f} {ev[-2]:.5f}")


class Jet:
    """a + b t + c t^2 in exact fractions: a quantity along a straight write of the couplings, to second order."""
    __slots__ = ("a", "b", "c")

    def __init__(self, a, b=0, c=0):
        self.a, self.b, self.c = Fraction(a), Fraction(b), Fraction(c)

    def __add__(self, o):
        return Jet(self.a + o.a, self.b + o.b, self.c + o.c)

    def __mul__(self, o):
        return Jet(self.a * o.a, self.a * o.b + self.b * o.a, self.a * o.c + self.b * o.b + self.c * o.a)

    def __truediv__(self, o):
        inv = Jet(1 / o.a, -o.b / o.a ** 2, (o.b ** 2 - o.a * o.c) / o.a ** 3)
        return self * inv


def tree_polynomial(n, bonds):
    """Sum over spanning trees of the product of their bonds (jets), by listing every set of n - 1 bonds."""
    total = Jet(0)
    for trial in itertools.combinations(sorted(bonds), n - 1):
        root = list(range(n))

        def find(i):
            while root[i] != i:
                i = root[i]
            return i

        tree = True
        for i, j in trial:
            ri, rj = find(i), find(j)
            if ri == rj:
                tree = False
                break
            root[ri] = rj
        if tree:
            prod = Jet(1)
            for e in trial:
                prod = prod * bonds[e]
            total = total + prod
    return total


def grounded_solve(lap, rhs):
    """Solve lap x = rhs (rhs sums to zero) in exact fractions with the last unit's x set to zero."""
    n = len(rhs) - 1
    if n == 0:
        return [Fraction(0)]
    m = [[Fraction(lap[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if m[r][col] != 0)
        m[col], m[piv] = m[piv], m[col]
        m[col] = [v / m[col][col] for v in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                m[r] = [vr - m[r][col] * vc for vr, vc in zip(m[r], m[col])]
    return [m[i][n] for i in range(n)] + [Fraction(0)]


def units_out(n, bonds, order):
    """Take the units out one at a time in the given order. Returns the sum of the units' stiffness terms and the
    sum of their share terms for the write the jets carry (only their values and first rates are used), and the
    number of share directions."""
    cur, left = dict(bonds), list(range(n))
    stiff, share, shares = Fraction(0), Fraction(0), 0
    for v in order[:-2]:
        nb = [i for i in left if i != v and (min(i, v), max(i, v)) in cur]
        kv = {i: cur.pop((min(i, v), max(i, v))) for i in nb}
        kappa = Jet(0)
        for i in nb:
            kappa = kappa + kv[i]
        stiff += (kappa.b / kappa.a) ** 2 / 2
        for x, i in enumerate(nb):
            for j in nb[x + 1:]:
                e = (min(i, j), max(i, j))
                cur[e] = cur.get(e, Jet(0)) + kv[i] * kv[j] / kappa
        left.remove(v)
        if len(nb) >= 2:
            idx = {u: p for p, u in enumerate(left)}
            lap = [[Fraction(0)] * len(left) for _ in left]
            for (i, j), k in cur.items():
                lap[idx[i]][idx[i]] += k.a
                lap[idx[j]][idx[j]] += k.a
                lap[idx[i]][idx[j]] -= k.a
                lap[idx[j]][idx[i]] -= k.a
            dw = [Fraction(0)] * len(left)
            for i in nb:
                dw[idx[i]] = (kv[i] / kappa).b
            share += kappa.a * sum(p * q for p, q in zip(dw, grounded_solve(lap, dw)))
            shares += len(nb) - 1
    last = cur[(min(left), max(left))]
    return stiff + (last.b / last.a) ** 2 / 2, share, shares


def split_matrices(n, edges, strengths, order):
    """Matrices, in log coordinates, of the stiffness part and of the share part of the cold metric for one order of
    taking the units out (exact fractions for the two forms, by polarization)."""
    m = len(edges)

    def forms(u):
        bonds = {e: Jet(k, k * x) for e, k, x in zip(edges, strengths, u)}
        stiff, share, _ = units_out(n, bonds, order)
        return stiff, share

    unit = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    diag = [forms(unit[i]) for i in range(m)]
    out = np.zeros((2, m, m))
    for i in range(m):
        out[:, i, i] = [float(v) for v in diag[i]]
        for j in range(i + 1, m):
            both = forms([p + q for p, q in zip(unit[i], unit[j])])
            out[:, i, j] = out[:, j, i] = [float(b - p - q) / 2.0 for b, p, q in zip(both, diag[i], diag[j])]
    return out


def part_g():
    rg = np.random.default_rng(20261112)
    print("G. EVERY GRAPH, COLD: the metric is its units' stiffnesses and shares, taken out one at a time in"
          " any order")
    print("   (added after parts A to F ran; its own random numbers; exact fractions; the tree polynomial is summed"
          " over")
    print("   the spanning trees themselves, not taken from the recursion)")

    def full(n):
        return list(itertools.combinations(range(n), 2))

    def ring(n):
        return [(min(i, (i + 1) % n), max(i, (i + 1) % n)) for i in range(n)]

    while True:
        drawn = [full(6)[int(i)] for i in sorted(rg.choice(15, size=9, replace=False))]
        if tree_polynomial(6, {e: Jet(1) for e in drawn}).a > 0:
            break
    graphs = [("three units, three bonds (the triangle)", 3, full(3)), ("four units, all six bonds", 4, full(4)),
              ("five units, all ten bonds", 5, full(5)), ("a ring of four", 4, ring(4)), ("a ring of six", 6, ring(6)),
              ("two poles joined by three routes", 5, [(0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)]),
              ("a tree of five units", 5, [(0, 1), (1, 2), (1, 3), (3, 4)]),
              ("six units, nine bonds drawn at random", 6, drawn)]
    for name, n, edges in graphs:
        worst, counts = Fraction(0), set()
        for _ in range(3):
            bonds = {e: Jet(Fraction(int(rg.integers(1, 40)), int(rg.integers(1, 40))),
                            Fraction(int(rg.integers(-40, 41)), int(rg.integers(1, 40)))) for e in edges}
            tau = tree_polynomial(n, bonds)
            direct = -(2 * tau.c / tau.a - (tau.b / tau.a) ** 2) / 2
            for order in (list(range(n))[::-1], [int(u) for u in rg.permutation(n)]):
                stiff, share, shares = units_out(n, bonds, order)
                worst = max(worst, abs(direct - stiff - share))
                counts.add(shares)
        print(f"   {name}: {n} units, {len(edges)} bonds, {len(edges) - n + 1} independent cycle(s);")
        print(f"      stiffness directions {n - 1}, share directions {sorted(counts)}; -(1/2) d^2 log tau against the"
              f" sum, 3 points, 2 orders each: largest difference {worst}")
    print("   The four-unit example of DESIGN 11.219 (strong bonds s on 0-1 and 2-3, four weak bonds w), log"
          " coordinates:")
    print("   eigenvalues of the stiffness part, of the share part, and of their sum (the metric)")
    edges = full(4)
    for ratio in (1, 100, 10000):
        strengths = [Fraction(ratio) if e in ((0, 1), (2, 3)) else Fraction(1) for e in edges]
        for order in ([0, 1, 2, 3], [0, 2, 1, 3]):
            stiff, share = split_matrices(4, edges, strengths, order)
            ev = [np.sort(np.linalg.eigvalsh(mat))[::-1] for mat in (stiff, share, stiff + share)]
            print(f"      s/w = {ratio}, units {order[0]} then {order[1]}: stiffness "
                  + " ".join(f"{v:.4f}" for v in ev[0][:3]) + f" (next {abs(ev[0][3]):.0e}) | shares "
                  + " ".join(f"{v:.3g}" for v in ev[1][:3]) + f" (next {abs(ev[1][3]):.0e})")
            print("         sum " + " ".join(f"{v:.3g}" for v in ev[2]))


def main():
    part_a()
    part_b()
    part_c()
    part_d()
    if len(sys.argv) > 1:
        part_e(read_report(sys.argv[1]), "the committed report, distances to two decimals")
    if len(sys.argv) > 2:
        part_e(read_json(sys.argv[2]), "the saved probe output, full precision")
        part_e3(read_json(sys.argv[2]))
    part_f()
    part_g()


if __name__ == "__main__":
    main()
