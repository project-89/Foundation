"""Dev-101 check of: (1) quasigroup_24 2-gen planning graph, (2) single-replica R=1 vs R=8 annealing physics & matched-R random-plan energy baseline, (3) mid-plan state scramble."""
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
from d409_tasks import make_e_minus_table, make_e_plus_table, make_2t_table, make_s4_table, make_quasigroup24_table, make_task_split
from proto_dev_d412 import SharedFrameSystem
from proto_plan_d412 import _nb_resonance_plan_batch


def check_q24_gens(Tq):
    N = Tq.shape[0]
    best = None
    for a in range(1, N):
        for b in range(a + 1, N):
            # Check reachable from EVERY start x in 0..23
            tot_234 = 0
            ok_all = True
            for x in range(N):
                dist = {x: 0}
                q = collections.deque([x])
                while q:
                    u = q.popleft()
                    for g in (a, b):
                        v = int(Tq[u, g])
                        if v not in dist:
                            dist[v] = dist[u] + 1
                            q.append(v)
                if len(dist) != N:
                    ok_all = False
                    break
                tot_234 += sum(1 for dd in dist.values() if dd in (2, 3, 4))
            if ok_all:
                if best is None or abs(tot_234 - 456) < abs(best[0] - 456):
                    best = (tot_234, a, b)
    print("Q24 best 2-gen pair (n_queries_234, a, b):", best)
    return best


def eval_matched_random_plan_baseline(sys_obj, table, gens, depths=(2, 3, 4), n_rep=8, lam_goal=1.5, rng_seed=999):
    """
    Matched-budget random-plan control: for each query (x, y), draw `n_rep` i.i.d. uniform random
    length-d generator words, compute their exact physical chain energy E_plan at T->0 (zero-noise
    ground state of x along that word, i.e., x_t = M(g_{m_t})...U(x), energy = -d*n_ch - lam_goal*<x_d, U(y)>),
    and select the lowest-energy word among the `n_rep` random draws!
    """
    rng = np.random.default_rng(rng_seed)
    N = table.shape[0]
    K = len(gens)
    gens_arr = np.array(gens, dtype=np.int64)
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
    M_gens = R_all[gens_arr]  # (K, n_ch, d_ch, d_ch)
    accs = {}
    for d in depths:
        rel_targs = sorted(x for x, dd in dist.items() if dd == d)
        qs = [(x, int(table[x, r])) for x in range(N) for r in rel_targs]
        xs = np.array([p[0] for p in qs], dtype=np.int64)
        ys = np.array([p[1] for p in qs], dtype=np.int64)
        Q = len(qs)
        words = rng.integers(0, K, size=(Q, n_rep, d), dtype=np.int64)
        # Forward-propagate x_0 along each random word and score alignment <x_d, U(y)>
        x_cur = np.broadcast_to(sys_obj.U[xs][:, None, :, :], (Q, n_rep, sys_obj.n_ch, sys_obj.d_ch)).copy()
        for t in range(d):
            Mt = M_gens[words[:, :, t]]  # (Q, n_rep, n_ch, d_ch, d_ch)
            x_cur = np.einsum("qrcij,qrcj->qrci", Mt, x_cur)
        U_g = sys_obj.U[ys][:, None, :, :]
        align = np.sum(x_cur * U_g, axis=(-2, -1))  # (Q, n_rep)
        best_r = np.argmax(align, axis=1)
        chosen = words[np.arange(Q), best_r]  # (Q, d)
        cur = xs.copy()
        for t in range(d):
            cur = table[cur, gens_arr[chosen[:, t]]]
        accs[d] = float(np.mean(cur == ys))
    return accs, float(np.mean(list(accs.values())))


if __name__ == "__main__":
    Tq, _ = make_quasigroup24_table()
    check_q24_gens(Tq)

    Tem, _ = make_e_minus_table()
    sp = make_task_split(Tem, "E_minus", 101)
    tr = sp["train_pairs"]; y_tr = Tem[tr[:, 0], tr[:, 1]]
    m = SharedFrameSystem("Sp2_ch2", 32, seed=101, tied=True, tau=2.5)
    for _ in range(600):
        m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=3.5, lr_r=8.0)

    gens = (1, 2, 4, 8)
    # Test matched-budget random-plan energy scoring at R=1, 4, 8
    for r in (1, 4, 8):
        accs, mac = eval_matched_random_plan_baseline(m, Tem, gens, n_rep=r)
        print(f"Matched-R Random-Plan Energy-Scoring R={r}: by_d={{2:{accs[2]:.3f},3:{accs[3]:.3f},4:{accs[4]:.3f}}} macro={mac:.3f}")

    # Test annealing schedules for R=1 and R=4 and R=8 on E_minus / Sp2_ch2
    R_all = m.materialize_R()
    M_gens = np.ascontiguousarray(R_all[np.array(gens, dtype=np.int64)], dtype=np.float64)
    dist = {0: 0}
    q = collections.deque([0])
    while q:
        u = q.popleft()
        for g in gens:
            v = int(Tem[u, g])
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)

    for label, n_rep, lam, n_steps, T_hi, T_lo, gam, kap, dtx, dtz, nsc in [
        ("base_R1",      1, 1.5, 250, 2.0, 0.05, 1.5, 2.0, 0.10, 0.12, 0.35),
        ("gentle_R1",    1, 2.0, 400, 1.5, 0.03, 1.0, 1.5, 0.08, 0.10, 0.15),
        ("nonoise_R1",   1, 2.0, 400, 1.5, 0.03, 1.0, 1.5, 0.08, 0.10, 0.00),
        ("softwell_R1",  1, 2.0, 400, 2.5, 0.03, 0.8, 0.5, 0.08, 0.10, 0.10),
        ("base_R4",      4, 1.5, 250, 2.0, 0.05, 1.5, 2.0, 0.10, 0.12, 0.35),
        ("gentle_R4",    4, 2.0, 300, 1.5, 0.03, 1.0, 1.5, 0.08, 0.10, 0.25),
        ("base_R8",      8, 1.5, 250, 2.0, 0.05, 1.5, 2.0, 0.10, 0.12, 0.35),
    ]:
        t0 = time.time()
        accs = {}
        for d in (2, 3, 4):
            rel_targs = sorted(x for x, dd in dist.items() if dd == d)
            qs = [(x, int(Tem[x, r])) for x in range(32) for r in rel_targs]
            xs = np.array([p[0] for p in qs], dtype=np.int64)
            ys = np.array([p[1] for p in qs], dtype=np.int64)
            acts, sh, _, viol, pol = _nb_resonance_plan_batch(
                np.ascontiguousarray(m.U[xs]), np.ascontiguousarray(m.U[ys]), M_gens, d, n_rep, lam,
                n_steps, 40, T_hi, T_lo, gam, kap, dtx, dtz, nsc, 10100 + d,
            )
            cur = xs.copy()
            ga = np.array(gens, dtype=np.int64)
            for t in range(d): cur = Tem[cur, ga[acts[:, t]]]
            accs[d] = float(np.mean(cur == ys))
        print(f"ANNEAL {label:12s}: by_d={{2:{accs[2]:.3f},3:{accs[3]:.3f},4:{accs[4]:.3f}}} macro={np.mean(list(accs.values())):.3f} ({time.time()-t0:.2f}s)")
