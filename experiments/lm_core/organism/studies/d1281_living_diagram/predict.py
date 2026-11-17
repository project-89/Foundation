"""11.282: the settled living lattice predicted from the fixed-lattice table alone (no living run is read here).

A settled uniform living lattice at temperature T sits where  u(K/T, K dt) = g(K),  g(K) = 2K / (r R0(K)),
u = the fixed lattice's alignment at beta = K/T and x = K dt (the table, studies/d1281_living_diagram, 11.281).
The drift of K has the sign of u - g: the larger root is the living branch, the smaller root the wall, their
meeting the fold. usage:
  predict.py TABLE_DIR controls                 the table's own controls (S-C1 .. S-C4)
  predict.py TABLE_DIR diagram R DT [R DT ...]  branch, wall, fold and KT edge for each r at time step dt (0 = limit)
  predict.py TABLE_DIR rstar DT                 the r at which the fold meets stiffness / T = 2/pi
  predict.py TABLE_DIR point R DT T             the settled state at one temperature
Every table cell is the mean over the seeds run for it (11.281 addendum). Option (environment): TABLE_INTERP=pchip|linear."""
import glob
import json
import os
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1277_form2d"))
import form2d  # noqa: E402

TWO_PI = 2 / np.pi
XS = [0.01, 0.02, 0.04, 0.08]
FIELDS = {"u": "cos", "yT": "upsilon_over_T", "v": "v_live_per_plaquette"}


def load(table_dir):
    """cells[(beta, x, seed)] = dict(u, yT, v); controls[(beta, x)] likewise."""
    cells, ctrl = {}, {}
    for p in sorted(glob.glob(os.path.join(table_dir, "*.json"))):
        n = os.path.basename(p)[:-5]
        r = json.load(open(p))
        h = r["half"]
        row = {k: h[f] for k, f in FIELDS.items()}
        b, x, s = n.split("_")[1:4]
        key = (float(b[1:]), float(x[1:]), int(s[1:]))
        (cells if n.startswith("S_") else ctrl)[key if n.startswith("S_") else key[:2]] = row
    return cells, ctrl


class Table:
    def __init__(self, cells, interp=os.environ.get("TABLE_INTERP", "pchip")):
        self.betas = sorted({b for b, _, _ in cells})
        self.f, self.sem, self.n = {}, {}, {}
        for k in FIELDS:
            for x in XS:
                vals = []
                for b in self.betas:
                    q = np.array([row[k] for (bb, xx, _), row in cells.items() if bb == b and xx == x])
                    vals.append(float(q.mean()))
                    self.n[(b, x)] = len(q)
                    self.sem[(k, b, x)] = float(q.std(ddof=1) / np.sqrt(len(q))) if len(q) > 1 else float("nan")
                lb = np.log(self.betas)
                if interp == "pchip":
                    self.f[(k, x)] = PchipInterpolator(lb, vals)
                else:
                    self.f[(k, x)] = (lambda q, lb=lb, vals=vals: np.interp(q, lb, vals))

    def get(self, k, beta, x):
        """Value at (beta, x): shape-preserving in log beta, linear in x between the table's columns; x below 0.02
        (and x = 0, the continuous-time limit) by the least-squares straight line through the four columns."""
        lb = np.log(np.clip(beta, self.betas[0], self.betas[-1]))
        if x < XS[1]:
            ys = [float(self.f[(k, q)](lb)) for q in XS]
            slope, icpt = np.polyfit(XS, ys, 1)
            return float(icpt + slope * x)
        x = min(x, XS[-1])
        j = max(i for i in range(len(XS) - 1) if XS[i] <= x)
        a, b = float(self.f[(k, XS[j])](lb)), float(self.f[(k, XS[j + 1])](lb))
        return a + (b - a) * (x - XS[j]) / (XS[j + 1] - XS[j])


def g(K, r):
    return 2.0 * K / (r * float(form2d.R0_cf(K)))


def roots(tab, r, dt, T):
    """All roots of F(K) = u(K/T, K dt) - g(K) with K/T inside the table, as (K, sign of F just above)."""
    Kb = form2d.k_uniform(r)
    lo, hi = tab.betas[0] * T * 1.0001, min(1.02 * Kb, tab.betas[-1] * T * 0.9999)
    if hi <= lo:
        return []
    ks = np.linspace(lo, hi, 1500)
    F = np.array([tab.get("u", k / T, k * dt) - g(k, r) for k in ks])
    out = []
    for i in range(len(ks) - 1):
        if F[i] == 0 or F[i] * F[i + 1] < 0:
            k0 = brentq(lambda k: tab.get("u", k / T, k * dt) - g(k, r), ks[i], ks[i + 1], xtol=1e-10)
            out.append((k0, -1 if F[i] > 0 else +1))
    return out


def branch(tab, r, dt, T):
    """(K living, K wall) at T, or (None, None) above the fold."""
    rs = roots(tab, r, dt, T)
    stable = [k for k, s in rs if s < 0]
    wall = [k for k, s in rs if s > 0]
    if not stable:
        return None, None
    ks = max(stable)
    below = [k for k in wall if k < ks]
    return ks, (max(below) if below else None)


def state(tab, r, dt, T):
    K, wall = branch(tab, r, dt, T)
    if K is None:
        return None
    b, x = K / T, K * dt
    return dict(T=T, K=K, wall=wall, beta=b, x=x, u=tab.get("u", b, x), yT=tab.get("yT", b, x), v=tab.get("v", b, x))


def fold(tab, r, dt):
    """Largest T with a living root (bisection), and the state just below it."""
    Kb = form2d.k_uniform(r)
    lo = Kb / tab.betas[-1] * 1.05
    if branch(tab, r, dt, lo)[0] is None:
        return None
    hi = lo
    while branch(tab, r, dt, hi)[0] is not None:
        lo, hi = hi, hi * 1.15
        if hi > 50:
            return None
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if branch(tab, r, dt, mid)[0] is None:
            hi = mid
        else:
            lo = mid
    return state(tab, r, dt, lo)


def kt_edge(tab, r, dt, T_fold):
    """The T below the fold at which the living branch's stiffness over T equals 2/pi, if any."""
    Kb = form2d.k_uniform(r)
    lo, hi = Kb / tab.betas[-1] * 1.05, T_fold
    f = lambda T: state(tab, r, dt, T)["yT"] - TWO_PI  # noqa: E731
    if f(hi) > 0:
        return None
    return state(tab, r, dt, brentq(f, lo, hi, xtol=1e-7))


def main():
    cells, ctrl = load(sys.argv[1])
    mode = sys.argv[2]
    if mode == "controls":
        import controls_table
        controls_table.run(cells, ctrl, Table(cells))
        return
    tab = Table(cells)
    if mode == "diagram":
        args = sys.argv[3:]
        for r, dt in zip(map(float, args[0::2]), map(float, args[1::2])):
            Kb, fd = form2d.k_uniform(r), fold(tab, r, dt)
            print(f"\nr {r:g}  dt {dt:g}  K_b {Kb:.4f}  wall at K -> 0: alignment 4/r = {4 / r:.4f}")
            if fd is None:
                print("  no living branch inside the table")
                continue
            print(f"  fold: T {fd['T']:.4f}  K {fd['K']:.4f}  K/T {fd['beta']:.4f}  alignment {fd['u']:.4f}  "
                  f"stiffness/T {fd['yT']:.4f} ({fd['yT'] / TWO_PI:.2f} x 2/pi)  windings/plaquette {fd['v']:.5f}")
            kt = kt_edge(tab, r, dt, fd["T"])
            if kt is None:
                print("  the branch ends before stiffness/T falls to 2/pi: it dies stiff")
            else:
                print(f"  KT edge on the living branch: T {kt['T']:.4f}  K {kt['K']:.4f}  K/T {kt['beta']:.4f}; "
                      f"window to the fold: {fd['T'] - kt['T']:.4f} ({100 * (fd['T'] / kt['T'] - 1):.1f}% of T)")
            print("       T        K     wall      K/T   align   stiff/T   windings")
            for frac in (0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995):
                s = state(tab, r, dt, frac * fd["T"])
                if s is None:
                    continue
                w = f"{s['wall']:8.4f}" if s["wall"] else "    none"
                print(f"  {s['T']:7.4f} {s['K']:8.4f} {w} {s['beta']:8.4f} {s['u']:7.4f} {s['yT']:9.4f} {s['v']:10.5f}")
    elif mode == "rstar":
        dt = float(sys.argv[3])
        f = lambda r: fold(tab, r, dt)["yT"] - TWO_PI  # noqa: E731
        rs = brentq(f, 6.0, 14.0, xtol=1e-5)
        fd = fold(tab, rs, dt)
        print(f"dt {dt:g}: r* = {rs:.3f}  (fold at T {fd['T']:.4f}, K {fd['K']:.4f}, K/T {fd['beta']:.4f}, alignment {fd['u']:.4f})")
    elif mode == "point":
        r, dt, T = map(float, sys.argv[3:6])
        print(state(tab, r, dt, T))


if __name__ == "__main__":
    main()
