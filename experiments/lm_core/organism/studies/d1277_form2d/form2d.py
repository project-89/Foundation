"""11.277 (development), DO VORTICES FORM ON A LATTICE THAT LEARNS, AND WHERE IS ITS EDGE?

Michael's question of 15 November after the hole test's read (11.276): that test placed a pair by hand at low noise.
This script starts from random phases (or from order) with noise and lets the same rule run, against fixed couplings.

Dynamics and rule are the hole test's (studies/d1271_hole2d/hole2d.py): L x L periodic square lattice, phases free,
    dtheta_i = dt * sum_j K_ij sin(theta_j - theta_i) + sqrt(2 T dt) xi_i
    living:  dK/dt = eta (R0(K) cos dtheta - 2 K / r),  r = 6,  K clipped at 0 (R0 returns 0 at or below 1e-12)
This is also the rule of the March script papers/publication/coherence_lattice_alpha/scripts/clr_bkt_convergence.py
("Shannon channel"): eta_K 0.005 per rule step of five phase substeps of 0.1 is eta = 0.01 per unit time here, and its
noise_sigma 0.3 added as dt * sigma * xi is T = dt sigma^2 / 2 = 0.0045 here.
Differences from hole2d.py, all numerical: the lattice sums use np.roll, R0 is read from a table of the same continued
fraction (step 1e-4, linear), and dt is an argument (0.05 there).
Measured in the second half of the run, every SAMP steps: couplings, dead bonds (K < 1e-6), bond cosines, windings on
plaquettes whose four bonds are live and on plaquettes that touch a dead bond, and the helicity modulus
    Y = (1/N) [ <sum_x K cos> - (1/T) (<J_x^2> - <J_x>^2) ],  J_x = sum_x K sin   (mean of the two directions)
to set against the universal value Y / T = 2 / pi at a Kosterlitz-Thouless edge.
numpy only. usage: form2d.py ARM START L T ETA KINIT DT STEPS SEED OUT.json
  ARM static | living;  START random | ordered;  KINIT a number or kb (the rule's uniform fixed point)"""
import json
import sys
import time

import numpy as np

R_RULE, SAMP, DEAD = 6.0, 10, 1e-6


def R0_cf(K):
    """I1(K)/I0(K) by backward continued fraction (hole2d.py's R0)."""
    K = np.asarray(K, dtype=float)
    x = np.maximum(K, 1e-12)
    f = np.zeros_like(x)
    for n in range(80, 0, -1):
        f = 1.0 / (2.0 * n / x + f)
    return np.where(K > 1e-12, f, 0.0)


_GRID = np.linspace(0.0, 8.0, 80001)
_TAB = R0_cf(_GRID)


def R0(K):
    return np.where(K > 1e-12, np.interp(K, _GRID, _TAB), 0.0)


def k_uniform(r):
    lo, hi = 1e-9, 7.9
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if (r / 2.0) * float(R0_cf(mid)) - mid > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def windings(dx, dy):
    """Winding of each plaquette (i, j): x bond (i, j), y bond (i, j+1), back along x bond (i+1, j), y bond (i, j)."""
    a = wrap(dx)
    b = wrap(np.roll(dy, -1, 1))
    c = -wrap(np.roll(dx, -1, 0))
    d = -wrap(dy)
    return np.round((a + b + c + d) / (2 * np.pi)).astype(int)


def main():
    arm, start, L, T, eta = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    kinit, dt, steps, seed, out = sys.argv[6], float(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
    assert arm in ("static", "living") and start in ("random", "ordered")
    rng = np.random.default_rng(seed)
    N = L * L
    Kb = k_uniform(R_RULE)
    k0 = Kb if kinit == "kb" else float(kinit)
    Kx, Ky = np.full((L, L), k0), np.full((L, L), k0)
    th = rng.uniform(0, 2 * np.pi, (L, L)) if start == "random" else 0.01 * rng.standard_normal((L, L))
    rec_every = max(200, steps // 400)
    amp = np.sqrt(2 * T * dt)
    rec, first_zero = [], None
    acc = dict(n=0, cos=0.0, cos_live=0.0, K=0.0, K_live=0.0, dead=0.0, v_live=0.0, v_dead=0.0,
               ex=0.0, ey=0.0, jx=0.0, jy=0.0, jx2=0.0, jy2=0.0)
    last_q = dict(n=0, v_live=0.0, v_dead=0.0, dead=0.0)
    t0 = time.time()
    dx, dy = np.roll(th, -1, 1) - th, np.roll(th, -1, 0) - th
    for step in range(steps + 1):
        rec_now = step % rec_every == 0
        samp_now = step >= steps // 2 and step % SAMP == 0
        if rec_now or samp_now:
            w = windings(dx, dy)
            deadx, deady = Kx < DEAD, Ky < DEAD
            touch = deadx | np.roll(deady, -1, 1) | np.roll(deadx, -1, 0) | deady
            nz = w != 0
            v_live, v_dead = int(np.sum(nz & ~touch)), int(np.sum(nz & touch))
            cx, cy = np.cos(dx), np.cos(dy)
            n_dead = int(deadx.sum() + deady.sum())
            n_live = 2 * N - n_dead
            cos_all = float((cx.sum() + cy.sum()) / (2 * N))
            cos_live = float((cx[~deadx].sum() + cy[~deady].sum()) / n_live) if n_live else 0.0
            K_all = float((Kx.sum() + Ky.sum()) / (2 * N))
            K_live = float((Kx[~deadx].sum() + Ky[~deady].sum()) / n_live) if n_live else 0.0
            if rec_now:
                rec.append(dict(step=step, v_live=v_live, v_dead=v_dead, K=K_all, K_live=K_live,
                                dead_frac=n_dead / (2 * N), cos=cos_all, cos_live=cos_live))
                if first_zero is None and v_live + v_dead == 0:
                    first_zero = step
            if samp_now:
                jx, jy = float((Kx * np.sin(dx)).sum()), float((Ky * np.sin(dy)).sum())
                acc["n"] += 1
                for k, v in (("cos", cos_all), ("cos_live", cos_live), ("K", K_all), ("K_live", K_live),
                             ("dead", n_dead / (2 * N)), ("v_live", v_live), ("v_dead", v_dead),
                             ("ex", float((Kx * cx).sum())), ("ey", float((Ky * cy).sum())),
                             ("jx", jx), ("jy", jy), ("jx2", jx * jx), ("jy2", jy * jy)):
                    acc[k] += v
                if step >= (3 * steps) // 4:
                    last_q["n"] += 1
                    last_q["v_live"] += v_live
                    last_q["v_dead"] += v_dead
                    last_q["dead"] += n_dead / (2 * N)
        fx, fy = Kx * np.sin(dx), Ky * np.sin(dy)
        th = th + dt * (fx - np.roll(fx, 1, 1) + fy - np.roll(fy, 1, 0)) + amp * rng.standard_normal((L, L))
        dx, dy = np.roll(th, -1, 1) - th, np.roll(th, -1, 0) - th
        if arm == "living":
            Kx = np.clip(Kx + dt * eta * (R0(Kx) * np.cos(dx) - 2.0 * Kx / R_RULE), 0.0, 100.0)
            Ky = np.clip(Ky + dt * eta * (R0(Ky) * np.cos(dy) - 2.0 * Ky / R_RULE), 0.0, 100.0)
    n = max(acc["n"], 1)
    m = {k: v / n for k, v in acc.items() if k != "n"}
    yx = (m["ex"] - (m["jx2"] - m["jx"] ** 2) / T) / N
    yy = (m["ey"] - (m["jy2"] - m["jy"] ** 2) / T) / N
    ups = 0.5 * (yx + yy)
    q = max(last_q["n"], 1)
    res = dict(arm=arm, start=start, L=L, T=T, eta=eta, kinit=k0, dt=dt, steps=steps, seed=seed, K_uniform=Kb,
               r=R_RULE, first_zero_step=first_zero, final=rec[-1],
               half=dict(samples=acc["n"], cos=m["cos"], cos_live=m["cos_live"], K=m["K"], K_live=m["K_live"],
                         dead_frac=m["dead"], v_live=m["v_live"], v_dead=m["v_dead"],
                         v_live_per_plaquette=m["v_live"] / N, upsilon=ups, upsilon_x=yx, upsilon_y=yy,
                         upsilon_over_T=ups / T, beta_live=m["K_live"] / T, two_over_pi=2 / np.pi),
               last_quarter=dict(v_live=last_q["v_live"] / q, v_dead=last_q["v_dead"] / q,
                                 dead_frac=last_q["dead"] / q),
               wall_s=round(time.time() - t0, 1), records=rec)
    with open(out, "w") as fh:
        json.dump(res, fh)
    np.savez_compressed(out.replace(".json", ".npz"), th=th, Kx=Kx, Ky=Ky)
    h = res["half"]
    print(f"{arm} {start} L {L} T {T} eta {eta} K0 {k0:.4g} seed {seed}: K_live {h['K_live']:.3f} dead {h['dead_frac']:.3f} "
          f"cos {h['cos_live']:.3f} v_live {h['v_live']:.2f} v_dead {h['v_dead']:.2f} Y/T {h['upsilon_over_T']:.3f} "
          f"first zero {first_zero} wall {res['wall_s']} s")


if __name__ == "__main__":
    main()
