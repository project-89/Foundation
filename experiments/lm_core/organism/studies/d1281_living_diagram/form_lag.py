"""11.285 (development): BONDS THAT LEARN THEIR PHASE LAG. Does a lattice that learns the lag across each bond keep
the windings of a random start, and do they survive heat?

11.277's lattice (studies/d1277_form2d/form2d.py: same sums, noise, winding counter, R0 and rule) with one more
learned number per bond, a lag A (antisymmetric: stored for the +x and +y bonds):
    dtheta_i = dt * sum_j K_ij sin(theta_j - theta_i - A_ij) + sqrt(2 T dt) xi_i
    dA_ij/dt = eta_A K_ij sin(theta_j - theta_i - A_ij)            the lag moves toward the phase difference it sees
    dK/dt    = eta (R0(K) cos(theta_j - theta_i - A_ij) - 2K / r)  the plain rule on the lagged alignment (arm living)
All three descend one function, sum of -K cos(dtheta - A) + U(K). There is no cost on the lag and no decay of it.
At rest every bond has dtheta - A = 2 pi n, so the lag field's circulation round a plaquette is 2 pi times an
integer: a "remembered winding". Changing it needs a bond to pass dtheta - A = pi, a barrier of 2K.
Protocol: random phases at T0 for T_FORM units; then T_HOT for T_HEAT units; then T0 again for T_COOL units.
Counted at the end of each stage: remembered windings (plaquettes whose lag circulation rounds to a nonzero
integer), their net sum, windings of the bare phase field, the mean of cos(dtheta - A), K and dead bonds.
numpy only. usage: form_lag.py ARM ETA_A L T0 T_HOT DT T_FORM T_HEAT T_COOL SEED OUT.json   ARM fixedK | living"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1277_form2d"))
import form2d  # noqa: E402

R_RULE, ETA_K = 6.0, 0.1


def flux(Ax, Ay):
    """Circulation of the lag round each plaquette, in units of 2 pi (same orientation as form2d.windings)."""
    return (Ax + np.roll(Ay, -1, 1) - np.roll(Ax, -1, 0) - Ay) / (2 * np.pi)


def census(th, Ax, Ay, Kx, Ky):
    dx, dy = np.roll(th, -1, 1) - th, np.roll(th, -1, 0) - th
    q = flux(Ax, Ay)
    n = np.round(q).astype(int)
    w = form2d.windings(dx, dy)
    res = form2d.windings(dx - Ax, dy - Ay)
    dead = int((Kx < form2d.DEAD).sum() + (Ky < form2d.DEAD).sum())
    return dict(remembered=int(np.sum(n != 0)), remembered_plus=int(np.sum(n > 0)), remembered_minus=int(np.sum(n < 0)),
                net=int(n.sum()), largest=int(np.abs(n).max()), off_integer=float(np.abs(q - n).max()),
                phase_windings=int(np.sum(w != 0)), residual_windings=int(np.sum(res != 0)),
                cos_lagged=float((np.cos(dx - Ax).mean() + np.cos(dy - Ay).mean()) / 2),
                K_mean=float((Kx.mean() + Ky.mean()) / 2), dead_frac=dead / (2 * th.size))


def main():
    arm, eta_a, L, T0, T_hot, dt = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
    t_form, t_heat, t_cool, seed, out = float(sys.argv[7]), float(sys.argv[8]), float(sys.argv[9]), int(sys.argv[10]), sys.argv[11]
    assert arm in ("fixedK", "living")
    rng = np.random.default_rng(seed)
    Kb = form2d.k_uniform(R_RULE)
    Kx, Ky = np.full((L, L), Kb), np.full((L, L), Kb)
    Ax, Ay = np.zeros((L, L)), np.zeros((L, L))
    th = rng.uniform(0, 2 * np.pi, (L, L))
    start = census(th, Ax, Ay, Kx, Ky)
    stages, t0 = {}, time.time()
    series = []
    for name, T, dur in (("formed", T0, t_form), ("heated", T_hot, t_heat), ("cooled", T0, t_cool)):
        amp = np.sqrt(2 * T * dt)
        nsteps = int(round(dur / dt))
        for step in range(nsteps):
            dx, dy = np.roll(th, -1, 1) - th - Ax, np.roll(th, -1, 0) - th - Ay
            sx, sy = np.sin(dx), np.sin(dy)
            fx, fy = Kx * sx, Ky * sy
            th = th + dt * (fx - np.roll(fx, 1, 1) + fy - np.roll(fy, 1, 0)) + amp * rng.standard_normal((L, L))
            if eta_a > 0:
                Ax = Ax + dt * eta_a * fx
                Ay = Ay + dt * eta_a * fy
            if arm == "living":
                Kx = np.clip(Kx + dt * ETA_K * (form2d.R0(Kx) * np.cos(dx) - 2.0 * Kx / R_RULE), 0.0, 100.0)
                Ky = np.clip(Ky + dt * ETA_K * (form2d.R0(Ky) * np.cos(dy) - 2.0 * Ky / R_RULE), 0.0, 100.0)
            if step % max(1, nsteps // 30) == 0:
                c = census(th, Ax, Ay, Kx, Ky)
                series.append(dict(stage=name, t=round(step * dt, 2), remembered=c["remembered"],
                                   phase_windings=c["phase_windings"], cos_lagged=c["cos_lagged"]))
        if dur > 0:
            stages[name] = census(th, Ax, Ay, Kx, Ky)
    res = dict(arm=arm, eta_a=eta_a, L=L, T0=T0, T_hot=T_hot, dt=dt, t_form=t_form, t_heat=t_heat, t_cool=t_cool, seed=seed,
               r=R_RULE, eta_K=ETA_K if arm == "living" else 0.0, K_b=Kb, start=start, stages=stages, series=series,
               wall_s=round(time.time() - t0, 1))
    json.dump(res, open(out, "w"))
    np.savez_compressed(out.replace(".json", ".npz"), th=th, Ax=Ax, Ay=Ay, Kx=Kx, Ky=Ky)
    print(f"{arm} eta_A {eta_a:g} seed {seed}: start windings {start['phase_windings']} | " + " | ".join(
        f"{k}: remembered {v['remembered']} (net {v['net']}) phase {v['phase_windings']} cos {v['cos_lagged']:.3f} dead {v['dead_frac']:.3f}"
        for k, v in stages.items()) + f" | wall {res['wall_s']} s")


if __name__ == "__main__":
    main()
