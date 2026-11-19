"""11.317: WRITTEN BY make_fine.py FROM 11.315's chain1d.py, do not edit. Step 0.003; sites from CHAIN_N.
11.315 instrument: a kink pushed along a chain whose couplings are fixed, or learn by a law that conserves, or by
the first-order rule. One dimension, no noise. usage: chain1d.py FAMILY ARM PARAM H F TRAMP TIME OUT.json
  FAMILY cos | har   the bond's alignment a(D) = cos D, or 1 - D^2/2 (predict_static.py)
  ARM    fix      couplings K0
         space0   couplings at rest for the alignment in space, K = K0 max(a, 0); phases with inertia 1
         spacemu  couplings with inertia PARAM = mu:  mu K'' = a(D) - K/K0;  phases with inertia 1
         cov0     K = K0 max(A, 0), A = a(D) + (v_i^2 + v_{i+1}^2)/4; a site's inertia is half the sum of its two
                  bonds' couplings (the two end sites borrow K0/2 from a bond that is not there); no bare inertia
         drag     the first-order rule, PARAM = eta:  K' = eta (a(D) - K/K0), floored at 0; phases with inertia 1
The chain: N sites, open ends, every site pinned by h (1 - cos theta); the rest kink of predict_static.py (centred
on site X0, couplings settled round it) is the start, at rest. A uniform torque -F on every site, switched on as
sin^2 over TRAMP, pushes the kink toward larger x; the momentum given to it by time t is 2 pi int F dt.
Fourth-order Runge-Kutta, step DT. Stored once per time unit: the kink's place (from the sum of the phases, and
from where the phase crosses pi), the energies, the smallest coupling, the steepest bond. A run ends at TIME, or
when the kink nears the far end, or 20 units after a bond is torn (a coupling at zero, or a bond steeper than 2.2)."""
import json
import os
import sys

import numpy as np
from scipy.linalg import solve_banded

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1315_conserve1d"))
import predict_static as ps  # noqa: E402

N, X0, DT, K0, HALF = int(os.environ.get("CHAIN_N", "1800")), 300, 0.003, 1.0, 250


def main():
    fam, arm, par, h, F, tramp, T, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), sys.argv[8]
    assert fam in ps.ALIGN and arm in ("fix", "space0", "spacemu", "cov0", "drag")
    a, a1, _ = ps.ALIGN[fam]
    _, th0, E0 = ps.rest_kink(h, ps.bondU(fam, arm != "fix"), HALF, "site")
    th = np.zeros(N)
    th[X0 - HALF:X0 + HALF + 1] = th0
    th[X0 + HALF + 1:] = 2 * np.pi
    v = np.zeros(N)
    K = K0 * np.maximum(a(np.diff(th)), 0.0) if arm != "fix" else np.full(N - 1, K0)
    Kv = np.zeros(N - 1)
    nb = N - 1

    def Fnow(t):
        return F * np.sin(0.5 * np.pi * t / tramp) ** 2 if t < tramp else F

    def Pdel(t):
        return 2 * np.pi * F * (0.5 * t - tramp / (2 * np.pi) * np.sin(np.pi * t / tramp)) if t < tramp else 2 * np.pi * F * (t - 0.5 * tramp)

    def coupling(th, v, K):
        al = a(np.diff(th))
        if arm == "fix":
            return al, np.full(nb, K0), None
        if arm == "space0":
            return al, K0 * np.maximum(al, 0.0), None
        if arm == "cov0":
            A = al + 0.25 * (v[:-1] ** 2 + v[1:] ** 2)
            return al, K0 * np.maximum(A, 0.0), A
        return al, K, None

    def deriv(t, th, v, K, Kv):
        D = np.diff(th)
        al, Kc, A = coupling(th, v, K)
        g = -Kc * a1(D)
        f = -h * np.sin(th) - Fnow(t)
        f[:-1] += g
        f[1:] -= g
        dK, dKv = np.zeros(nb), np.zeros(nb)
        if arm == "cov0":
            act = (A > 0).astype(float)
            m = np.empty(N)
            m[1:-1] = 0.5 * (Kc[:-1] + Kc[1:])
            m[0], m[-1] = 0.5 * (K0 + Kc[0]), 0.5 * (Kc[-1] + K0)
            ab = np.zeros((3, N))
            ab[1] = m
            ab[1, :-1] += 0.25 * K0 * act * v[:-1] ** 2
            ab[1, 1:] += 0.25 * K0 * act * v[1:] ** 2
            off = 0.25 * K0 * act * v[:-1] * v[1:]
            ab[0, 1:], ab[2, :-1] = off, off
            tb = 0.5 * K0 * act * a1(D) * (v[1:] - v[:-1])
            rhs = f.copy()
            rhs[:-1] -= v[:-1] * tb
            rhs[1:] -= v[1:] * tb
            acc = solve_banded((1, 1), ab, rhs)
        else:
            acc = f
            if arm == "spacemu":
                dK, dKv = Kv, (al - K / K0) / par
            elif arm == "drag":
                dK = par * (al - K / K0)
                dK[(K <= 0) & (dK < 0)] = 0.0
        return v, acc, dK, dKv

    def energy(t, th, v, K, Kv):
        al, Kc, A = coupling(th, v, K)
        if arm == "fix":
            bond, kin = float(np.sum(K0 * (1 - al))), float(0.5 * np.sum(v * v))
        elif arm == "space0":
            bond, kin = float(np.sum(0.5 * K0 * (1 - np.maximum(al, 0.0) ** 2))), float(0.5 * np.sum(v * v))
        elif arm == "cov0":
            Ap, Tb = np.maximum(A, 0.0), 0.25 * (v[:-1] ** 2 + v[1:] ** 2)
            on = (A > 0).astype(float)
            bond = float(np.sum(0.5 * K0 * (1 - Ap * Ap)))                      # -L_b + K0/2
            kin = float(np.sum(2 * K0 * Ap * Tb * on) + 0.25 * K0 * (v[0] ** 2 + v[-1] ** 2))
        else:
            bond = float(np.sum(-Kc * al + Kc * Kc / (2 * K0) + 0.5 * K0))
            kin = float(0.5 * np.sum(v * v) + (0.5 * par * np.sum(Kv * Kv) if arm == "spacemu" else 0.0))
        return dict(kin=kin, bond=bond, pin=float(h * np.sum(1 - np.cos(th))), tilt=float(Fnow(t) * np.sum(th)),
                    K_min=float(Kc.min()), D_max=float(np.max(np.abs(np.diff(th)))))

    def place(th):
        delta = float(np.mean(th[20:60]))
        s = th - delta
        k = int(np.argmax(s > np.pi))
        cross = (k - 1) + (np.pi - s[k - 1]) / (s[k] - s[k - 1]) if 0 < k < N else float("nan")
        return N - 0.5 - float(np.sum(s)) / (2 * np.pi), float(cross), delta

    rec, torn_at, t = [], None, 0.0
    nsteps, every = int(round(T / DT)), int(round(1.0 / DT))
    for step in range(nsteps + 1):
        if step % every == 0:
            xs, xc, delta = place(th)
            e = energy(t, th, v, K, Kv)
            rec.append(dict(t=t, x=xs, x_cross=xc, tiltangle=delta, P=float(Pdel(t)), **e))
            if torn_at is None and (e["D_max"] > 2.2 or (arm != "fix" and e["K_min"] <= 1e-9)):
                torn_at = t
            if (torn_at is not None and t >= torn_at + 20) or xs > N - 300 or not np.isfinite(e["kin"]):
                break
        k1 = deriv(t, th, v, K, Kv)
        k2 = deriv(t + 0.5 * DT, th + 0.5 * DT * k1[0], v + 0.5 * DT * k1[1], K + 0.5 * DT * k1[2], Kv + 0.5 * DT * k1[3])
        k3 = deriv(t + 0.5 * DT, th + 0.5 * DT * k2[0], v + 0.5 * DT * k2[1], K + 0.5 * DT * k2[2], Kv + 0.5 * DT * k2[3])
        k4 = deriv(t + DT, th + DT * k3[0], v + DT * k3[1], K + DT * k3[2], Kv + DT * k3[3])
        th = th + DT / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v = v + DT / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        K = K + DT / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        Kv = Kv + DT / 6 * (k1[3] + 2 * k2[3] + 2 * k3[3] + k4[3])
        if arm == "drag":
            K = np.maximum(K, 0.0)
        t = (step + 1) * DT
    tot = [r["kin"] + r["bond"] + r["pin"] + r["tilt"] for r in rec]
    after = [e for r, e in zip(rec, tot) if r["t"] >= tramp and (torn_at is None or r["t"] < torn_at)]
    res = dict(family=fam, arm=arm, par=par, h=h, F=F, tramp=tramp, T=T, N=N, X0=X0, dt=DT, K0=K0, E0_rest=E0,
               energy_start=rec[0]["bond"] + rec[0]["pin"] - 0.0, torn_at=torn_at, t_end=rec[-1]["t"],
               energy_drift=(max(after) - min(after)) if after else None, records=rec)
    json.dump(res, open(out, "w"))
    print(f"{fam} {arm} {par:g} h {h:g} F {F:g}: ended at t {rec[-1]['t']:.0f}, place {rec[-1]['x']:.1f}, torn at {torn_at}, "
          f"energy drift after the ramp {res['energy_drift']}")


if __name__ == "__main__":
    main()
