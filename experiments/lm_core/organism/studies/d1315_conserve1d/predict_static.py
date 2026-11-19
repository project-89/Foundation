"""11.315: A LEARNING LAW THAT CONSERVES, IN ONE DIMENSION. The predictions, from STATICS AND QUADRATURE ONLY (no
equation of motion is integrated here). Written and run BEFORE any dynamics. usage: predict_static.py OUT.json

A chain of phases, lattice spacing 1; bond i joins sites i and i+1, D_i = theta_{i+1} - theta_i; every site is
pinned by h (1 - cos theta); one 2 pi kink. K0 = 1 is the coupling a fully aligned bond rests at; c = 1.
A bond's alignment is a(D): family "cos", a = cos D (the lattice's own); family "har", a = 1 - D^2/2 (its small-angle
form, where the continuum statements are exact). The cost of a bond is the Hebbian one with a fixed price,
-K a(D) + K^2/(2 K0): a bond rests at K = K0 max(a, 0), and the settled chain's bond energy is
U(D) = (K0/2)(1 - max(a, 0)^2). With fixed couplings (arm FIX) U(D) = K0 (1 - a(D)).
Arms: FIX; SPACE0 (couplings always at rest for the alignment in space: L = sum thetadot^2/2 - sum U - pin);
COV0 (a bond lends inertia to its two sites and learns from A = a(D) + (thetadot_i^2 + thetadot_{i+1}^2)/4:
L = sum (K0/2) max(A, 0)^2 - pin, no bare inertia); SPACEmu and DRAG use the same rest state (see chain1d.py).

From the rest state on the lattice (one for every arm whose couplings learn):
  E0  energy above the uniform chain.   S_theta  sum over sites of (d theta_i/dX)^2, X the kink's place.
  S_K sum over bonds of (d K_i/dX)^2.   M_cov  sum over sites of ((K_{i-1} + K_i)/2)(d theta_i/dX)^2.
Slow-kink inertia: FIX and SPACE0 S_theta (each of its own rest state); SPACEmu S_theta + mu S_K; COV0 M_cov; and a
first-order rule dK/dt = eta (a - K/K0) drags with coefficient S_K / eta. d/dX comes from two rest states, centred
on a site and on a bond, which give the profile on a grid of half a site (fourth-order differences).
Moving kink, continuum quadrature (bond difference read as a slope q; "lag" = L(theta_t = -v q, theta_x = q)):
  G(q; v) = lag(q) - q lag'(q) - lag(0) = h (1 - cos theta);  a kink exists while max_q G >= 2h (else v_tear);
  FIX, SPACE0: P = v int q dtheta, E = int U'(q) dtheta.  COV0: P = v K0 int q A dtheta, E = -K0 int A a'(q) dtheta."""
import json
import sys

import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import brentq

K0 = 1.0
ALIGN = {"cos": (np.cos, lambda D: -np.sin(D), lambda D: -np.cos(D)),
         "har": (lambda D: 1 - 0.5 * D * D, lambda D: -D, lambda D: -np.ones_like(D))}


def bondU(fam, learn):
    a, a1, a2 = ALIGN[fam]

    def U(D):
        if not learn:
            return K0 * (1 - a(D)), -K0 * a1(D), -K0 * a2(D)
        on = (a(D) > 0).astype(float)
        c = a(D) * on
        return 0.5 * K0 * (1 - c * c), -K0 * c * a1(D), -K0 * (a1(D) ** 2 + c * a2(D)) * on
    return U


def rest_kink(h, U, n_half, centre):
    """Damped Newton on the chain's energy, ends held at 0 and 2 pi, the kink held in place by its symmetry.
    centre 'site': 2 n_half + 1 sites; 'bond': 2 n_half sites. Returns places x (centre at 0), theta, energy."""
    x = np.arange(-n_half, n_half + 1.0) if centre == "site" else np.arange(-n_half, n_half) + 0.5
    th = 4 * np.arctan(np.exp(x * np.sqrt(h / K0)))
    th[0], th[-1] = 0.0, 2 * np.pi
    for _ in range(2000):
        _, dU, d2U = U(np.diff(th))
        g = -(dU[1:] - dU[:-1]) + h * np.sin(th[1:-1])
        ab = np.zeros((3, len(g)))
        ab[1] = d2U[1:] + d2U[:-1] + h * np.cos(th[1:-1])
        ab[0, 1:] = -d2U[1:-1]
        ab[2, :-1] = -d2U[1:-1]
        step = solve_banded((1, 1), ab, -g)
        big = float(np.max(np.abs(step)))
        th[1:-1] += step * min(1.0, 0.2 / big) if big > 0 else 0.0
        th = 0.5 * (th + (2 * np.pi - th[::-1]))
        if big < 1e-14:
            break
    E = float(np.sum(U(np.diff(th))[0]) + h * np.sum(1 - np.cos(th)))
    return x, th, E


def d4(f):
    out = np.zeros_like(f)
    out[3:-3] = (27 * (f[4:-2] - f[2:-4]) - (f[6:] - f[:-6])) / 24.0
    return out


def sums(h, fam, learn, n_half=400):
    U = bondU(fam, learn)
    xs, ts, Es = rest_kink(h, U, n_half, "site")
    xb, tb, Eb = rest_kink(h, U, n_half, "bond")
    th = np.empty(len(ts) + len(tb))
    th[0::2], th[1::2] = ts, tb                                   # the profile on a grid of half a site
    kap = np.full_like(th, K0)                                    # the coupling of a bond centred at each grid point
    if learn:
        kap[1:-1] = K0 * np.maximum(ALIGN[fam][0](th[2:] - th[:-2]), 0.0)
    dth, dk = d4(th), d4(kap)
    mcov = np.zeros_like(th)
    mcov[1:-1] = 0.5 * (kap[2:] + kap[:-2]) * dth[1:-1] ** 2
    return dict(E0=Es, peierls=abs(Es - Eb), K_min=float(kap.min()), steepest=float(np.max(th[2:] - th[:-2])),
                S_theta=float((dth ** 2)[0::2].sum()), S_K=float((dk ** 2)[0::2].sum()), M_cov=float(mcov[0::2].sum()),
                site_bond_gap=float(abs((dth ** 2)[0::2].sum() - (dth ** 2)[1::2].sum())))


QG = np.linspace(0.0, 1.4, 14001)


def Gfun(fam, arm, v):
    a, a1, _ = ALIGN[fam]
    if arm == "cov0":
        return lambda q: 0.5 * K0 * (a(q) + 0.5 * v * v * q * q) ** 2 - q * K0 * (a(q) + 0.5 * v * v * q * q) * (a1(q) + v * v * q) - 0.5 * K0
    U = bondU(fam, arm == "space0")
    return lambda q: q * U(np.asarray(q, float))[1] - U(np.asarray(q, float))[0] - 0.5 * v * v * q * q


def branch(fam, arm, v):
    """The rising branch of G from q = 0: its end q_c and its height."""
    g = Gfun(fam, arm, v)(QG)
    k = int(np.argmax(np.diff(g) <= 0)) if np.any(np.diff(g) <= 0) else len(QG) - 1
    return QG[k], float(g[k])


def v_tear(fam, arm, h):
    f = lambda v: branch(fam, arm, v)[1] - 2 * h
    return float(brentq(f, 0.0, 0.9995)) if f(0.9995) < 0 else None


def curve(fam, arm, h, vs, n=2401):
    a, a1, _ = ALIGN[fam]
    th = np.linspace(0, 2 * np.pi, n)
    w = np.full(n, th[1] - th[0])
    w[0] = w[-1] = 0.5 * (th[1] - th[0])
    rows = []
    for v in vs:
        qc, top = branch(fam, arm, v)
        if top < 2 * h:
            rows.append(dict(v=float(v), exists=False))
            continue
        g = Gfun(fam, arm, v)
        q = np.array([0.0 if t in (th[0], th[-1]) else brentq(lambda s: float(g(s)) - h * (1 - np.cos(t)), 0.0, qc) for t in th])
        if arm == "cov0":
            A = a(q) + 0.5 * v * v * q * q
            P, E, kc = v * K0 * np.sum(q * A * w), -K0 * np.sum(A * a1(q) * w), K0 * float(A.min())
        else:
            U = bondU(fam, arm == "space0")
            P, E = v * np.sum(q * w), np.sum(U(q)[1] * w)
            kc = K0 * float(max(a(q.max()), 0.0)) if arm == "space0" else K0
        rows.append(dict(v=float(v), exists=True, P=float(P), E=float(E), q_max=float(q.max()), K_centre=kc))
    return rows


def main():
    res = dict(K0=K0, c=1.0, cells={})
    vs = [1e-4] + [round(0.02 * k, 2) for k in range(1, 49)]
    for fam in ("cos", "har"):
        for tag, h in (("a", 0.04), ("b", 1.0 / 64)):
            fx, ln = sums(h, fam, False), sums(h, fam, True)
            cell = dict(h=h, fix=fx, learn=ln, tear={}, curve={})
            print(f"family {fam}, h = {h:.6f}:")
            print(f"  rest, fixed:   E0 {fx['E0']:.6f}  S_theta {fx['S_theta']:.6f}  (site/bond gaps {fx['peierls']:.0e}, {fx['site_bond_gap']:.0e})")
            print(f"  rest, learned: E0 {ln['E0']:.6f}  S_theta {ln['S_theta']:.6f}  S_K {ln['S_K']:.6f}  M_cov {ln['M_cov']:.6f}  K_min {ln['K_min']:.4f}  "
                  f"(gaps {ln['peierls']:.0e}, {ln['site_bond_gap']:.0e})")
            print(f"  M c^2 / E0:  FIX {fx['S_theta'] / fx['E0']:.5f}   SPACE0 {ln['S_theta'] / ln['E0']:.5f}   COV0 {ln['M_cov'] / ln['E0']:.5f}")
            for arm in ("fix", "space0", "cov0"):
                cell["tear"][arm] = v_tear(fam, arm, h)
                cell["curve"][arm] = curve(fam, arm, h, vs)
                c0 = cell["curve"][arm][0]
                ex = [r for r in cell["curve"][arm] if r["exists"]]
                print(f"  {arm:6s} continuum: E0 {c0['E']:.6f}  P/v at rest {c0['P'] / c0['v']:.6f}  v_tear {cell['tear'][arm]}  "
                      f"at the fastest listed speed {ex[-1]['v']:.2f}: P {ex[-1]['P']:.4f} E {ex[-1]['E']:.4f} K at the centre {ex[-1]['K_centre']:.4f}")
            res["cells"][fam + "_" + tag] = cell
    json.dump(res, open(sys.argv[1], "w"), indent=1)


if __name__ == "__main__":
    main()
