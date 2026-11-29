"""Dev-101 prototype testing tuned Mechanism 1 (600 sweeps) + Mechanism 2 (Continuous Bidirectional Energy-Resonance Planner)."""
from __future__ import annotations
import os, sys, time, collections
from pathlib import Path

OUT_ROOT = Path(__file__).resolve().parent
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

D409_ROOT = OUT_ROOT.parent / "d409_multihop_algebraic_composition"
sys.path.insert(0, str(OUT_ROOT))
sys.path.insert(0, str(D409_ROOT))

import numpy as np
from numba import njit
from d409_tasks import (
    make_2t_table, make_s4_table, make_e_minus_table, make_e_plus_table,
    make_quasigroup24_table, make_task_split, make_multihop_word_suite,
)
from proto_dev_d412 import SharedFrameSystem


@njit(cache=False)
def _nb_resonance_plan_batch(
    U_start,       # (Q, n_ch, d_ch)
    U_goal,        # (Q, n_ch, d_ch)
    M_gens,        # (K, n_ch, d_ch, d_ch)
    d,             # horizon depth (2, 3, or 4)
    n_rep,         # number of parallel physical replicas
    lam_goal,      # goal coupling strength (0.0 for goal-off null)
    n_steps,       # annealing steps
    n_polish,      # zero-T deterministic energy-descent steps at end
    T_hi, T_lo,
    gamma_max,
    kappa_well,
    dt_x, dt_z,
    noise_scale,
    rng_seed,
):
    """
    Single coupled continuous-time physical energy-resonance planner!
    Energy:
      E(x_{1..d}, alpha_{1..d}) =
          -sum_{t=1..d} <x_t, (sum_m alpha_{t,m} M(g_m)) x_{t-1}>
          -lam_goal * <x_d, U_goal>
          +sum_{t=1..d} sum_c (kappa_well/4) * (||x_{t,c}||^2 - 1)^2
          +sum_{t=1..d} [ T * sum_m alpha_{t,m} log(alpha_{t,m}) - (gamma/2) * sum_m alpha_{t,m}^2 ]
    with x_0 = U_start clamped.
    Returns best replica's latched action indices (Q, d), latch sharpness (Q,), best energy (Q,),
    and deterministic polish energy-drop violation count!
    """
    np.random.seed(rng_seed)
    Q = U_start.shape[0]
    n_ch = U_start.shape[1]
    d_ch = U_start.shape[2]
    K = M_gens.shape[0]

    best_actions = np.zeros((Q, d), dtype=np.int64)
    best_sharp = np.zeros(Q, dtype=np.float64)
    best_energy = np.full(Q, 1e30, dtype=np.float64)
    mono_violations = 0
    total_polish_steps = 0

    # Working arrays per (query, replica)
    x = np.zeros((d + 1, n_ch, d_ch), dtype=np.float64)
    z = np.zeros((d, K), dtype=np.float64)
    alpha = np.zeros((d, K), dtype=np.float64)
    Mbar = np.zeros((d, n_ch, d_ch, d_ch), dtype=np.float64)
    fx = np.zeros((d + 1, n_ch, d_ch), dtype=np.float64)
    h_bond = np.zeros((d, K), dtype=np.float64)

    for q in range(Q):
        for r in range(n_rep):
            # Clamp x[0] = U_start[q]
            for c in range(n_ch):
                for i in range(d_ch):
                    x[0, c, i] = U_start[q, c, i]
            # Initialize intermediate states near 0 + small symmetry-breaking perturbation (or linear interpolation)
            for t in range(1, d + 1):
                for c in range(n_ch):
                    for i in range(d_ch):
                        x[t, c, i] = 0.05 * np.random.standard_normal()
            # Initialize action logits near uniform + small thermal perturbation
            for t in range(d):
                for m in range(K):
                    z[t, m] = 0.1 * np.random.standard_normal()

            total_steps = n_steps + n_polish
            prev_E = 1e30
            for step in range(total_steps):
                if step < n_steps:
                    frac = step / float(max(n_steps - 1, 1))
                    T = T_hi * ((T_lo / T_hi) ** frac)
                    gam = gamma_max * frac
                    sig = noise_scale * np.sqrt(T)
                    is_polish = False
                else:
                    T = T_lo
                    gam = gamma_max
                    sig = 0.0
                    is_polish = True

                # Compute softmax alpha[t] = softmax(z[t] / T)
                for t in range(d):
                    mz = -1e300
                    for m in range(K):
                        v = z[t, m] / T
                        if v > mz: mz = v
                    se = 0.0
                    for m in range(K):
                        e = np.exp(z[t, m] / T - mz)
                        alpha[t, m] = e
                        se += e
                    inv_se = 1.0 / se
                    for m in range(K):
                        alpha[t, m] *= inv_se

                # Build mixed operators Mbar[t] = sum_m alpha[t, m] M_gens[m]
                for t in range(d):
                    for c in range(n_ch):
                        for i in range(d_ch):
                            for j in range(d_ch):
                                acc = 0.0
                                for m in range(K):
                                    acc += alpha[t, m] * M_gens[m, c, i, j]
                                Mbar[t, c, i, j] = acc

                # Compute forces on x[1..d] (forward wave + backward wave - well gradient)
                for t in range(1, d + 1):
                    for c in range(n_ch):
                        n2 = 0.0
                        for i in range(d_ch):
                            n2 += x[t, c, i] * x[t, c, i]
                        well_coef = kappa_well * (n2 - 1.0)
                        for i in range(d_ch):
                            # Forward wave: Mbar[t-1] @ x[t-1]
                            fwd = 0.0
                            for j in range(d_ch):
                                fwd += Mbar[t - 1, c, i, j] * x[t - 1, c, j]
                            # Backward wave: Mbar[t]^T @ x[t+1] (or lam_goal * U_goal at t == d)
                            if t < d:
                                bwd = 0.0
                                for j in range(d_ch):
                                    bwd += Mbar[t, c, j, i] * x[t + 1, c, j]
                            else:
                                bwd = lam_goal * U_goal[q, c, i]
                            fx[t, c, i] = fwd + bwd - well_coef * x[t, c, i]

                # Compute local bond resonance fields h_bond[t, m] = <x[t+1], M_gens[m] @ x[t]>
                for t in range(d):
                    for m in range(K):
                        dot = 0.0
                        for c in range(n_ch):
                            for i in range(d_ch):
                                mx = 0.0
                                for j in range(d_ch):
                                    mx += M_gens[m, c, i, j] * x[t, c, j]
                                dot += x[t + 1, c, i] * mx
                        h_bond[t, m] = dot

                # Update x[1..d]
                for t in range(1, d + 1):
                    for c in range(n_ch):
                        for i in range(d_ch):
                            noise_x = sig * np.sqrt(dt_x) * np.random.standard_normal() if sig > 0.0 else 0.0
                            x[t, c, i] += dt_x * fx[t, c, i] + noise_x

                # Update action logits z[t, m] (exact mirror/free-energy dynamics)
                for t in range(d):
                    # Mean-center z[t] for numerical stability (invariant under softmax!)
                    mean_z = 0.0
                    for m in range(K):
                        fz = h_bond[t, m] + gam * alpha[t, m] - z[t, m]
                        noise_z = sig * np.sqrt(dt_z) * np.random.standard_normal() if sig > 0.0 else 0.0
                        z[t, m] += dt_z * fz + noise_z
                        mean_z += z[t, m]
                    mean_z /= float(K)
                    for m in range(K):
                        z[t, m] -= mean_z

                # During zero-T polish, check exact physical energy monotonicity!
                if is_polish:
                    # Recompute alpha at updated z to evaluate exact E
                    E_cur = 0.0
                    for t in range(d):
                        mz = -1e300
                        for m in range(K):
                            v = z[t, m] / T
                            if v > mz: mz = v
                        se = 0.0
                        for m in range(K):
                            e = np.exp(z[t, m] / T - mz)
                            alpha[t, m] = e
                            se += e
                        inv_se = 1.0 / se
                        for m in range(K):
                            a_tm = alpha[t, m] * inv_se
                            alpha[t, m] = a_tm
                            if a_tm > 1e-30:
                                E_cur += T * a_tm * np.log(a_tm)
                            E_cur -= 0.5 * gam * a_tm * a_tm
                            # bond energy
                            dot = 0.0
                            for c in range(n_ch):
                                for i in range(d_ch):
                                    mx = 0.0
                                    for j in range(d_ch):
                                        mx += M_gens[m, c, i, j] * x[t, c, j]
                                    dot += x[t + 1, c, i] * mx
                            E_cur -= a_tm * dot
                    for t in range(1, d + 1):
                        for c in range(n_ch):
                            n2 = 0.0
                            for i in range(d_ch):
                                n2 += x[t, c, i] * x[t, c, i]
                            E_cur += 0.25 * kappa_well * (n2 - 1.0) * (n2 - 1.0)
                    for c in range(n_ch):
                        for i in range(d_ch):
                            E_cur -= lam_goal * x[d, c, i] * U_goal[q, c, i]
                    if step > n_steps:
                        total_polish_steps += 1
                        if E_cur > prev_E + 1e-9:
                            mono_violations += 1
                    prev_E = E_cur

            # Final latched physical energy (exact free energy at T_lo)
            if prev_E < best_energy[q]:
                best_energy[q] = prev_E
                min_sh = 1.0
                for t in range(d):
                    bm = 0
                    bv = alpha[t, 0]
                    for m in range(1, K):
                        if alpha[t, m] > bv:
                            bv = alpha[t, m]
                            bm = m
                    best_actions[q, t] = bm
                    if bv < min_sh:
                        min_sh = bv
                best_sharp[q] = min_sh

    return best_actions, best_sharp, best_energy, mono_violations, total_polish_steps


def eval_planner(sys_obj, table, gens, depths=(2, 3, 4), n_rep=8, lam_goal=1.5, n_steps=250, n_polish=40):
    N = table.shape[0]
    # BFS distances from 0
    dist = {0: 0}
    q = collections.deque([0])
    while q:
        u = q.popleft()
        for g in gens:
            v = int(table[u, g])
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    R_all = sys_obj.materialize_R()
    M_gens = np.ascontiguousarray(R_all[np.array(gens, dtype=np.int64)], dtype=np.float64)
    accs = {}
    sharps = []
    tot_viol = 0
    tot_pol = 0
    for d in depths:
        rel_targs = sorted(x for x, dd in dist.items() if dd == d)
        qs = [(x, int(table[x, r])) for x in range(N) for r in rel_targs]
        xs = np.array([p[0] for p in qs], dtype=np.int64)
        ys = np.array([p[1] for p in qs], dtype=np.int64)
        U_s = np.ascontiguousarray(sys_obj.U[xs], dtype=np.float64)
        U_g = np.ascontiguousarray(sys_obj.U[ys], dtype=np.float64)
        acts, sh, _, viol, pol = _nb_resonance_plan_batch(
            U_s, U_g, M_gens, d, n_rep, lam_goal, n_steps, n_polish,
            T_hi=2.0, T_lo=0.05, gamma_max=1.5, kappa_well=2.0,
            dt_x=0.10, dt_z=0.12, noise_scale=0.35, rng_seed=10100 + d,
        )
        tot_viol += int(viol); tot_pol += int(pol)
        # Execute latched action plan in ground-truth group!
        cur = xs.copy()
        gens_arr = np.array(gens, dtype=np.int64)
        for t in range(d):
            cur = table[cur, gens_arr[acts[:, t]]]
        accs[d] = float(np.mean(cur == ys))
        sharps.append(float(np.mean(sh)))
    return accs, float(np.mean(list(accs.values()))), float(np.mean(sharps)), tot_viol, tot_pol


if __name__ == "__main__":
    Tem, _ = make_e_minus_table()
    Tep, _ = make_e_plus_table()
    T2t, _ = make_2t_table()
    Ts4, _ = make_s4_table()
    Tq24, _ = make_quasigroup24_table()

    # Tune lr_u, lr_r, tau at 600 sweeps on dev-101 & test Mechanism 2!
    for gname, tab, arm, tied, lr_u, lr_r, tau, gens in [
        ("E_minus", Tem, "Sp2_ch2", True,  3.5, 8.0, 2.5, (1, 2, 4, 8)),
        ("E_minus", Tem, "Sp2_ch2", False, 3.5, 8.0, 2.5, (1, 2, 4, 8)),
        ("E_plus",  Tep, "Sp2_ch2", True,  3.5, 8.0, 2.5, (1, 2, 4, 8)),
        ("E_minus", Tem, "SO4_ch4", True,  3.5, 10.0, 2.0, (1, 2, 4, 8)),
        ("E_plus",  Tep, "SO4_ch4", True,  3.5, 10.0, 2.0, (1, 2, 4, 8)),
        ("2T",      T2t, "SO4_ch4", True,  3.5, 10.0, 2.0, (16, 17)),
        ("S_4",     Ts4, "SO4_ch4", True,  3.5, 10.0, 2.0, (3, 9)),
    ]:
        t0 = time.time()
        sp = make_task_split(tab, gname, 101)
        ws = make_multihop_word_suite(tab, gname, 101)
        tr = sp["train_pairs"]; ho = sp["heldout_pairs"]
        y_tr = tab[tr[:, 0], tr[:, 1]]; y_ho = tab[ho[:, 0], ho[:, 1]]
        m = SharedFrameSystem(arm, tab.shape[0], seed=101, tied=tied, tau=tau)
        for sw in range(600):
            acc_tr, _ = m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
        p_ho, _ = m.predict_1hop(ho[:, 0], ho[:, 1])
        ho_acc = float(np.mean(p_ho == y_ho))
        R_all = m.materialize_R()
        id_err = float(np.mean(np.linalg.norm(R_all[0] - np.eye(m.d_ch), axis=(-2, -1)) / np.sqrt(m.d_ch)))
        raw_accs = [m.eval_raw_multihop(ws[L]["words"], ws[L]["targets"], False)[0] for L in (3, 4, 6, 8)]
        t_adapt = time.time() - t0
        print(
            f"{gname:8s} | {arm:8s} | tied={str(tied):5s} | 1hop ho={ho_acc:.3f} ||M(e)-I||={id_err:.3f} | "
            f"RAW L3..8={[round(x,3) for x in raw_accs]} (mean={np.mean(raw_accs):.3f}) ({t_adapt:.1f}s)",
            flush=True,
        )
        if tied:
            for n_rep, lam in [(1, 1.5), (8, 1.5), (8, 0.0)]:
                tp = time.time()
                accs, mac, sh, viol, pol = eval_planner(m, tab, gens, n_rep=n_rep, lam_goal=lam)
                print(
                    f"    PLAN rep={n_rep:2d} lam={lam:.1f}: by_d={{2:{accs[2]:.3f},3:{accs[3]:.3f},4:{accs[4]:.3f}}} "
                    f"macro={mac:.3f} sharp={sh:.3f} E_viol={viol}/{pol} ({time.time()-tp:.2f}s)",
                    flush=True,
                )
