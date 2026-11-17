"""11.288 (development): the 11.277 lattice under a rule whose upkeep stiffens.
    dK/dt = eta R0(K) (cos dtheta - S0 - A K^P),   A = (1 - S0) / KB^P   (so K rests at KB when fully aligned)
Same mobility R0(K) as the plain rule (a dead bond stays dead) and a death line at alignment S0; the cost slope
s(K) = S0 + A K^P has elasticity P (1 - S0 / s), which can exceed the fixed lattice's largest (1.53).
This file is form2d.py's main loop (studies/d1277_form2d, copied by the generator in this study's history) with
only the rule lines, the arguments and the stored parameters changed; everything else is imported from form2d.
usage: form_cost.py S0 P KB ARM START L T ETA KINIT DT STEPS SEED OUT.json"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1277_form2d"))
from form2d import DEAD, R0, SAMP, windings  # noqa: E402


def main():
    S0, P, KB = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    A = (1.0 - S0) / KB ** P
    arm, start, L, T, eta = sys.argv[4], sys.argv[5], int(sys.argv[6]), float(sys.argv[7]), float(sys.argv[8])
    kinit, dt, steps, seed, out = sys.argv[9], float(sys.argv[10]), int(sys.argv[11]), int(sys.argv[12]), sys.argv[13]
    assert arm in ("static", "living") and start in ("random", "ordered")
    rng = np.random.default_rng(seed)
    N = L * L
    Kb = KB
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
            Kx = np.clip(Kx + dt * eta * R0(Kx) * (np.cos(dx) - S0 - A * Kx ** P), 0.0, 100.0)
            Ky = np.clip(Ky + dt * eta * R0(Ky) * (np.cos(dy) - S0 - A * Ky ** P), 0.0, 100.0)
    n = max(acc["n"], 1)
    m = {k: v / n for k, v in acc.items() if k != "n"}
    yx = (m["ex"] - (m["jx2"] - m["jx"] ** 2) / T) / N
    yy = (m["ey"] - (m["jy2"] - m["jy"] ** 2) / T) / N
    ups = 0.5 * (yx + yy)
    q = max(last_q["n"], 1)
    res = dict(arm=arm, start=start, L=L, T=T, eta=eta, kinit=k0, dt=dt, steps=steps, seed=seed, K_uniform=Kb,
               r=None, cost=dict(S0=S0, P=P, KB=KB, A=A), first_zero_step=first_zero, final=rec[-1],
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
