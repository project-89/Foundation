"""11.304 (development): form_hebb.py (11.302) with one more start. WRITTEN BY make_form_hebb2.py, do not edit.
START file:PATH.npz starts from a stored state (phases th, couplings Kx, Ky of a finished run); the total held
is the stored state's own sum K^2; KINIT still sets the coupling against which weak bonds are counted. Every
arm with START random or ordered is form_hebb.py's, unchanged (11.304 control S-C1).

11.302 (development): form_budget.py (11.295) with two more arms. WRITTEN BY make_form_hebb.py, do not edit.
Hebbian budget rule (arm hebb):  dK/dt = eta (cos dtheta - 2 lam(t) K),  lam(t) = sum K cos dtheta / (2 sum K^2),
so that sum K^2 does not change. It is the budget rule with the Bessel factor R0(K) taken off the write: Oja's rule
on the bond couplings (Lean: BudgetRule.hebbian_sq_budget_joint_descent). No floor and no cap: a coupling may pass
through zero. Arm hebbfloor is the same rule with the couplings clipped to [0, 100] before the common rescale, as
the budget arm clips them. After each Euler step the couplings are rescaled by one common factor to hold sum K^2.
Stored beside form_budget.py's numbers, for every arm: weak_frac (share of bonds below half the starting coupling),
neg_frac (share below zero), spread_all (standard deviation of all couplings over the starting coupling).
dead_frac keeps form2d's meaning (K < 1e-6), so it counts negative couplings as dead; the winding counter reads
raw phase differences and is not corrected for negative couplings.
The static, plain and budget arms are form_budget.py's, unchanged (11.302 control H-C1).

11.295 (development): THE PRICE OF COUPLING AS A STATE, NOT A CONSTANT. The 11.277 lattice whose couplings learn
under a fixed total budget, against the plain rule and against fixed couplings.

Plain rule (11.277):   dK/dt = eta (R0(K) cos dtheta - 2 K / r)                r chosen (6 here)
Budget rule (new):     dK/dt = eta (R0(K) cos dtheta - 2 lam(t) K)
                       lam(t) = sum_bonds R0(K) cos dtheta K / (2 sum_bonds K^2)
so that the total cost sum K^2 does not change: 1 / lam is the r the lattice reads off its own state. After each Euler
step the couplings are rescaled by one common factor to hold sum K^2 exactly (the Euler step alone lets it creep up
at second order in dt); the largest such correction is stored.
This file is form2d.py's main loop (studies/d1277_form2d) with only the rule lines, the arguments and the stored
numbers changed; R0, the winding counter, the dead-bond threshold and the sampling come from form2d. The plain arm
keeps form2d's rule line as written, so that it can be checked bit for bit against form2d (11.295 control B-C1).
Stored beside form2d's numbers: the spread of the live couplings (standard deviation over their mean), the smallest
and largest coupling seen, and for the budget arm lam and the budget.
numpy only. usage: form_hebb2.py ARM START L T ETA KINIT DT STEPS SEED OUT.json
  ARM static | plain | budget | hebb | hebbfloor;  START random | ordered | file:PATH.npz;  KINIT a number or kb (the plain rule's uniform fixed point)"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1277_form2d"))
from form2d import DEAD, R0, R_RULE, SAMP, k_uniform, windings  # noqa: E402

LEARNS_BUDGET = ("budget", "hebb", "hebbfloor")


def main():
    arm, start, L, T, eta = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    kinit, dt, steps, seed, out = sys.argv[6], float(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
    assert arm in ("static", "plain", "budget", "hebb", "hebbfloor") and (start in ("random", "ordered") or start.startswith("file:"))
    rng = np.random.default_rng(seed)
    N = L * L
    Kb = k_uniform(R_RULE)
    k0 = Kb if kinit == "kb" else float(kinit)
    Kx, Ky = np.full((L, L), k0), np.full((L, L), k0)
    budget = float((Kx * Kx).sum() + (Ky * Ky).sum())
    th = rng.uniform(0, 2 * np.pi, (L, L)) if start == "random" else 0.01 * rng.standard_normal((L, L))
    if start.startswith("file:"):
        z0 = np.load(start[5:])
        th, Kx, Ky = z0["th"].copy(), z0["Kx"].copy(), z0["Ky"].copy()
        assert th.shape == (L, L) and Kx.shape == (L, L) and Ky.shape == (L, L)
        budget = float((Kx * Kx).sum() + (Ky * Ky).sum())
    rec_every = max(200, steps // 400)
    amp = np.sqrt(2 * T * dt)
    rec, first_zero = [], None
    acc = dict(n=0, cos=0.0, cos_live=0.0, K=0.0, K_live=0.0, dead=0.0, v_live=0.0, v_dead=0.0,
               ex=0.0, ey=0.0, jx=0.0, jy=0.0, jx2=0.0, jy2=0.0, spread=0.0, lam=0.0,
               weak=0.0, neg=0.0, spread_all=0.0)
    last_q = dict(n=0, v_live=0.0, v_dead=0.0, dead=0.0, weak=0.0, neg=0.0, spread_all=0.0)
    k_min, k_max, lam, worst_fix, lam_nonpos = k0, k0, float("nan"), 0.0, 0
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
            live = np.concatenate([Kx[~deadx], Ky[~deady]])
            spread = float(live.std() / live.mean()) if n_live else 0.0
            tot = float((Kx * Kx).sum() + (Ky * Ky).sum())
            allk = np.concatenate([Kx.ravel(), Ky.ravel()])
            weak, neg = float(np.mean(allk < 0.5 * k0)), float(np.mean(allk < 0.0))
            spread_all = float(allk.std() / k0)
            if rec_now:
                rec.append(dict(step=step, v_live=v_live, v_dead=v_dead, K=K_all, K_live=K_live,
                                dead_frac=n_dead / (2 * N), cos=cos_all, cos_live=cos_live, spread=spread,
                                K_min=float(min(Kx.min(), Ky.min())), K_max=float(max(Kx.max(), Ky.max())),
                                lam=lam if lam == lam else None, budget_ratio=tot / budget,
                                weak_frac=weak, neg_frac=neg, spread_all=spread_all))
                if first_zero is None and v_live + v_dead == 0:
                    first_zero = step
            if samp_now:
                jx, jy = float((Kx * np.sin(dx)).sum()), float((Ky * np.sin(dy)).sum())
                acc["n"] += 1
                for k, v in (("cos", cos_all), ("cos_live", cos_live), ("K", K_all), ("K_live", K_live),
                             ("dead", n_dead / (2 * N)), ("v_live", v_live), ("v_dead", v_dead),
                             ("ex", float((Kx * cx).sum())), ("ey", float((Ky * cy).sum())),
                             ("jx", jx), ("jy", jy), ("jx2", jx * jx), ("jy2", jy * jy), ("spread", spread),
                             ("lam", lam if arm in LEARNS_BUDGET and step > 0 else 0.0),
                             ("weak", weak), ("neg", neg), ("spread_all", spread_all)):
                    acc[k] += v
                if step >= (3 * steps) // 4:
                    last_q["n"] += 1
                    last_q["v_live"] += v_live
                    last_q["v_dead"] += v_dead
                    last_q["dead"] += n_dead / (2 * N)
                    last_q["weak"] += weak
                    last_q["neg"] += neg
                    last_q["spread_all"] += spread_all
        fx, fy = Kx * np.sin(dx), Ky * np.sin(dy)
        th = th + dt * (fx - np.roll(fx, 1, 1) + fy - np.roll(fy, 1, 0)) + amp * rng.standard_normal((L, L))
        dx, dy = np.roll(th, -1, 1) - th, np.roll(th, -1, 0) - th
        if arm == "plain":
            Kx = np.clip(Kx + dt * eta * (R0(Kx) * np.cos(dx) - 2.0 * Kx / R_RULE), 0.0, 100.0)
            Ky = np.clip(Ky + dt * eta * (R0(Ky) * np.cos(dy) - 2.0 * Ky / R_RULE), 0.0, 100.0)
        elif arm == "budget":
            gx, gy = R0(Kx) * np.cos(dx), R0(Ky) * np.cos(dy)
            lam = float(((gx * Kx).sum() + (gy * Ky).sum()) / (2.0 * ((Kx * Kx).sum() + (Ky * Ky).sum())))
            lam_nonpos += lam <= 0.0
            Kx = np.clip(Kx + dt * eta * (gx - 2.0 * lam * Kx), 0.0, 100.0)
            Ky = np.clip(Ky + dt * eta * (gy - 2.0 * lam * Ky), 0.0, 100.0)
            fix = float(np.sqrt(budget / ((Kx * Kx).sum() + (Ky * Ky).sum())))
            worst_fix = max(worst_fix, abs(fix - 1.0))
            Kx, Ky = Kx * fix, Ky * fix
        elif arm in ("hebb", "hebbfloor"):
            gx, gy = np.cos(dx), np.cos(dy)
            lam = float(((gx * Kx).sum() + (gy * Ky).sum()) / (2.0 * ((Kx * Kx).sum() + (Ky * Ky).sum())))
            lam_nonpos += lam <= 0.0
            Kx, Ky = Kx + dt * eta * (gx - 2.0 * lam * Kx), Ky + dt * eta * (gy - 2.0 * lam * Ky)
            if arm == "hebbfloor":
                Kx, Ky = np.clip(Kx, 0.0, 100.0), np.clip(Ky, 0.0, 100.0)
            fix = float(np.sqrt(budget / ((Kx * Kx).sum() + (Ky * Ky).sum())))
            worst_fix = max(worst_fix, abs(fix - 1.0))
            Kx, Ky = Kx * fix, Ky * fix
        if arm != "static":
            k_min, k_max = min(k_min, float(min(Kx.min(), Ky.min()))), max(k_max, float(max(Kx.max(), Ky.max())))
    n = max(acc["n"], 1)
    m = {k: v / n for k, v in acc.items() if k != "n"}
    yx = (m["ex"] - (m["jx2"] - m["jx"] ** 2) / T) / N
    yy = (m["ey"] - (m["jy2"] - m["jy"] ** 2) / T) / N
    ups = 0.5 * (yx + yy)
    q = max(last_q["n"], 1)
    res = dict(arm=arm, start=start, L=L, T=T, eta=eta, kinit=k0, dt=dt, steps=steps, seed=seed, K_uniform=Kb,
               r=R_RULE if arm == "plain" else None, budget=budget, first_zero_step=first_zero, final=rec[-1],
               half=dict(samples=acc["n"], cos=m["cos"], cos_live=m["cos_live"], K=m["K"], K_live=m["K_live"],
                         dead_frac=m["dead"], v_live=m["v_live"], v_dead=m["v_dead"],
                         v_live_per_plaquette=m["v_live"] / N, upsilon=ups, upsilon_x=yx, upsilon_y=yy,
                         upsilon_over_T=ups / T, beta_live=m["K_live"] / T, two_over_pi=2 / np.pi,
                         spread=m["spread"], lam=m["lam"] if arm in LEARNS_BUDGET else None,
                         weak_frac=m["weak"], neg_frac=m["neg"], spread_all=m["spread_all"],
                         r_read=(1.0 / m["lam"]) if arm in LEARNS_BUDGET and m["lam"] > 0 else None),
               last_quarter=dict(v_live=last_q["v_live"] / q, v_dead=last_q["v_dead"] / q,
                                 dead_frac=last_q["dead"] / q, weak_frac=last_q["weak"] / q,
                                 neg_frac=last_q["neg"] / q, spread_all=last_q["spread_all"] / q),
               K_min_seen=k_min, K_max_seen=k_max, worst_rescale=worst_fix, lam_nonpositive_steps=int(lam_nonpos),
               wall_s=round(time.time() - t0, 1), records=rec)
    with open(out, "w") as fh:
        json.dump(res, fh)
    np.savez_compressed(out.replace(".json", ".npz"), th=th, Kx=Kx, Ky=Ky)
    h = res["half"]
    print(f"{arm} {start} L {L} T {T} eta {eta} K0 {k0:.4g} seed {seed}: K_live {h['K_live']:.3f} dead {h['dead_frac']:.3f} "
          f"cos {h['cos_live']:.3f} spread {h['spread']:.4f} Y/T {h['upsilon_over_T']:.3f} r_read {h['r_read']} "
          f"K seen {k_min:.3f}..{k_max:.3f} wall {res['wall_s']} s")


if __name__ == "__main__":
    main()
