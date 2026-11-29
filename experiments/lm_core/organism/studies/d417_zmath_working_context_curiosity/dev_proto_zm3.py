"""
Dev-Only Prototype for ZM3: Forward-Only Local Centered +-beta Boltzmann EP
+ Action-Conditioned 2-Hop Successor Representation Selective Revaluation
over Real Wikidata Entity -> Country -> Language Z_math Chains!
Strictly dev seeds [41701, 41702, 41703]. Pure NumPy/Numba, zero bare asserts.
"""
from __future__ import annotations

import math
import os
import time
from collections import Counter, defaultdict
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import numba
import numpy as np

from dev_proto_d417 import DEV_SEEDS, _require, load_real_wikidata_zmath, l2_norm_rows

N_IN = 8
N_HID = 8
N_OUT = 2
N_OSC = N_IN + N_HID + N_OUT  # 18 oscillators
ALPHA_ANCHOR = 0.85
W_MAX = 1.25
PROD_BETA = 0.004
T_ACT = 0.40

_PAIRS = (
    [(i, j) for i in range(0, N_IN) for j in range(N_IN, N_IN + N_HID)]
    + [(i, j) for i in range(N_IN, N_IN + N_HID) for j in range(N_IN + N_HID, N_OSC)]
    + [(i, j) for i in range(0, N_IN) for j in range(N_IN + N_HID, N_OSC)]
)
PAIR_I = np.array([p[0] for p in _PAIRS], dtype=np.int64)
PAIR_J = np.array([p[1] for p in _PAIRS], dtype=np.int64)
P_BODY = len(_PAIRS)  # 64 + 16 + 16 = 96 reciprocal bonds


@numba.njit(cache=False)
def _lipschitz_dt(W: np.ndarray, beta_abs: float) -> float:
    max_row = 0.0
    for i in range(N_IN, N_OSC):
        s = 0.0
        for j in range(N_OSC):
            s += abs(W[i, j])
        if s > max_row:
            max_row = s
    L = 2.0 * max_row + ALPHA_ANCHOR + 2.0 * beta_abs + 1e-9
    return 0.9 / L


@numba.njit(cache=False)
def settle_free_nb(W: np.ndarray, phi_in: np.ndarray, tol: float, max_steps: int) -> tuple[np.ndarray, float, int]:
    th = np.zeros(N_OSC, dtype=np.float64)
    for i in range(N_IN):
        th[i] = phi_in[i]
    dt = _lipschitz_dt(W, 0.0)
    c = np.empty(N_OSC, dtype=np.float64)
    s = np.empty(N_OSC, dtype=np.float64)
    g = np.empty(N_OSC, dtype=np.float64)
    max_g = 1e9
    steps = max_steps
    for st in range(max_steps):
        for i in range(N_OSC):
            c[i] = math.cos(th[i])
            s[i] = math.sin(th[i])
        max_g = 0.0
        for i in range(N_IN, N_OSC):
            wc = 0.0
            ws = 0.0
            for j in range(N_OSC):
                wij = W[i, j]
                wc += wij * c[j]
                ws += wij * s[j]
            gi = s[i] * wc - c[i] * ws + ALPHA_ANCHOR * s[i]
            g[i] = gi
            ag = abs(gi)
            if ag > max_g:
                max_g = ag
        if max_g <= tol:
            steps = st
            break
        for i in range(N_IN, N_OSC):
            th[i] -= dt * g[i]
    return th, max_g, steps


@numba.njit(cache=False)
def settle_nudged_nb(
    W: np.ndarray,
    th_init: np.ndarray,
    phi_in: np.ndarray,
    beta: float,
    dc_out: np.ndarray,
    ds_out: np.ndarray,
    tol: float,
    max_steps: int,
) -> tuple[np.ndarray, float, int]:
    th = th_init.copy()
    for i in range(N_IN):
        th[i] = phi_in[i]
    dt = _lipschitz_dt(W, abs(beta))
    c = np.empty(N_OSC, dtype=np.float64)
    s = np.empty(N_OSC, dtype=np.float64)
    g = np.empty(N_OSC, dtype=np.float64)
    out_start = N_IN + N_HID
    max_g = 1e9
    steps = max_steps
    for st in range(max_steps):
        for i in range(N_OSC):
            c[i] = math.cos(th[i])
            s[i] = math.sin(th[i])
        max_g = 0.0
        for i in range(N_IN, N_OSC):
            wc = 0.0
            ws = 0.0
            for j in range(N_OSC):
                wij = W[i, j]
                wc += wij * c[j]
                ws += wij * s[j]
            gi = s[i] * wc - c[i] * ws + ALPHA_ANCHOR * s[i]
            if i >= out_start:
                o = i - out_start
                gi += beta * (s[i] * dc_out[o] - c[i] * ds_out[o])
            g[i] = gi
            ag = abs(gi)
            if ag > max_g:
                max_g = ag
        if max_g <= tol:
            steps = st
            break
        for i in range(N_IN, N_OSC):
            th[i] -= dt * g[i]
    return th, max_g, steps


@numba.njit(cache=False)
def ep_grad_boltzmann_nb(
    W: np.ndarray,
    phi_in: np.ndarray,
    target_a: int,
    beta: float,
    t_act: float,
    tol: float,
    max_steps: int,
) -> tuple[np.ndarray, np.ndarray, float, float, int]:
    """
    Exact local centered +-beta Equilibrium Propagation gradient of Boltzmann NLL:
      L(theta*) = -log softmax_a(cos(theta_out*) / t_act)[target_a].
    Returns (grad_pairs, probs, max_g_worst, loss, cap_hits).
    Note: dL/dW_ij = -1/(2*beta) * (cos(th_i^+ - th_j^+) - cos(th_i^- - th_j^-)).
    """
    th0, mg0, st0 = settle_free_nb(W, phi_in, tol, max_steps)
    out_start = N_IN + N_HID
    logits = np.empty(N_OUT, dtype=np.float64)
    m_l = -1e18
    for o in range(N_OUT):
        v = math.cos(th0[out_start + o]) / t_act
        logits[o] = v
        if v > m_l:
            m_l = v
    z_sum = 0.0
    probs = np.empty(N_OUT, dtype=np.float64)
    for o in range(N_OUT):
        probs[o] = math.exp(logits[o] - m_l)
        z_sum += probs[o]
    for o in range(N_OUT):
        probs[o] /= z_sum
    loss = -math.log(max(probs[target_a], 1e-15))

    # C_tilde(theta) = sum_o (-dc_out[o]*cos(th_o) - ds_out[o]*sin(th_o))
    # dL/d(cos(th_o)) = (probs[o] - 1_{o==target_a}) / t_act
    # Since dC_tilde/dth_o = sin(th_o)*dc_out[o] - cos(th_o)*ds_out[o], and
    # dL/dth_o = -sin(th_o) * (probs[o] - 1_{o==target_a}) / t_act,
    # set dc_out[o] = -(probs[o] - 1_{o==target_a}) / t_act, ds_out[o] = 0.
    dc_out = np.empty(N_OUT, dtype=np.float64)
    ds_out = np.zeros(N_OUT, dtype=np.float64)
    for o in range(N_OUT):
        ind = 1.0 if o == target_a else 0.0
        dc_out[o] = -(probs[o] - ind) / t_act

    th_p, mgp, stp = settle_nudged_nb(W, th0, phi_in, +beta, dc_out, ds_out, tol, max_steps)
    th_m, mgm, stm = settle_nudged_nb(W, th0, phi_in, -beta, dc_out, ds_out, tol, max_steps)

    # Energy E(th; W) = -sum_{(i,j)} W_ij cos(th_i - th_j) - alpha sum cos(th_i)
    # By EP theorem: dL/dW_ij = (1/(2*beta)) * (dE/dW_ij(th^+) - dE/dW_ij(th^-))
    #                         = (-1/(2*beta)) * (cos(th_i^+ - th_j^+) - cos(th_i^- - th_j^-))
    grad = np.empty(P_BODY, dtype=np.float64)
    inv_2b = -1.0 / (2.0 * beta)
    for k in range(P_BODY):
        i = PAIR_I[k]
        j = PAIR_J[k]
        grad[k] = inv_2b * (math.cos(th_p[i] - th_p[j]) - math.cos(th_m[i] - th_m[j]))
    caps = (1 if st0 >= max_steps else 0) + (1 if stp >= max_steps else 0) + (1 if stm >= max_steps else 0)
    return grad, probs, max(mg0, max(mgp, mgm)), loss, caps


def verify_ep_gradcheck(W: np.ndarray, phi_in: np.ndarray, target_a: int = 1) -> dict:
    # Exact central finite difference of L(W) along all P_BODY reciprocal bonds
    eps_fd = 1e-6
    g_fd = np.zeros(P_BODY, dtype=np.float64)
    for k in range(P_BODY):
        i, j = int(PAIR_I[k]), int(PAIR_J[k])
        Wp = W.copy()
        Wp[i, j] += eps_fd
        Wp[j, i] += eps_fd
        _, _, _, lp, _ = ep_grad_boltzmann_nb(Wp, phi_in, target_a, 0.002, T_ACT, 1e-12, 30000)
        Wm = W.copy()
        Wm[i, j] -= eps_fd
        Wm[j, i] -= eps_fd
        _, _, _, lm, _ = ep_grad_boltzmann_nb(Wm, phi_in, target_a, 0.002, T_ACT, 1e-12, 30000)
        g_fd[k] = (lp - lm) / (2.0 * eps_fd)

    errs = {}
    for beta in (0.004, 0.002, 0.001):
        g_ep, _, mg, _, caps = ep_grad_boltzmann_nb(W, phi_in, target_a, beta, T_ACT, 1e-12, 30000)
        cos_sim = float(np.dot(g_ep, g_fd) / (np.linalg.norm(g_ep) * np.linalg.norm(g_fd) + 1e-18))
        rel_err = float(np.linalg.norm(g_ep - g_fd) / (np.linalg.norm(g_fd) + 1e-18))
        errs[beta] = {"cos": cos_sim, "rel_err": rel_err, "max_g": mg, "caps": caps}
    return errs


@numba.njit(cache=False)
def train_ep_epoch_nb(
    W: np.ndarray,
    phis: np.ndarray,
    targets: np.ndarray,
    weights: np.ndarray,
    order: np.ndarray,
    lr: float,
    w_decay: float,
    beta: float,
    t_act: float,
    tol: float,
    max_steps: int,
) -> int:
    caps_tot = 0
    for idx_o in range(len(order)):
        m = order[idx_o]
        w_s = weights[m]
        if w_s <= 0.0:
            continue
        grad, _, _, _, caps = ep_grad_boltzmann_nb(W, phis[m], int(targets[m]), beta, t_act, tol, max_steps)
        caps_tot += caps
        step_lr = lr * w_s
        for k in range(P_BODY):
            i = PAIR_I[k]
            j = PAIR_J[k]
            nw = W[i, j] * (1.0 - w_decay) - step_lr * grad[k]
            if nw > W_MAX:
                nw = W_MAX
            elif nw < -W_MAX:
                nw = -W_MAX
            W[i, j] = nw
            W[j, i] = nw
    return caps_tot


@numba.njit(cache=False)
def eval_ep_body_nb(W: np.ndarray, phis: np.ndarray, tol: float, max_steps: int) -> tuple[np.ndarray, int]:
    n = phis.shape[0]
    preds = np.empty(n, dtype=np.int64)
    caps = 0
    out_start = N_IN + N_HID
    for m in range(n):
        th, _, st = settle_free_nb(W, phis[m], tol, max_steps)
        if st >= max_steps:
            caps += 1
        c0 = math.cos(th[out_start])
        c1 = math.cos(th[out_start + 1])
        preds[m] = 1 if c1 > c0 else 0
    return preds, caps


def dev_test_zm3(data: dict):
    records = data["records"]
    # Select real entities with BOTH country in top 10 AND language in top 4!
    # Top 4 languages: Q150 (French), Q1860 (English), Q1412 (Finnish), Q7737 (Russian)
    # Wait: check top 6 languages vs top 4 languages
    top_langs = ["Q150", "Q1860", "Q1412", "Q7737"]
    top_l_set = set(top_langs)
    l2i = {l: k for k, l in enumerate(top_langs)}

    # Countries appearing >= 10 times among these top-4-language entities
    c_cnt = Counter(r["country"] for r in records if r["country"] is not None and r["lang"] in top_l_set)
    top_cs = [c for c, cnt in c_cnt.most_common(10) if cnt >= 10]
    top_c_set = set(top_cs)
    c2i = {c: k for k, c in enumerate(top_cs)}
    K_C = len(top_cs)
    K_L = len(top_langs)
    print(f"\n=== DEV ZM3: 2-Hop Real Wikidata Entity -> Country({K_C}) -> Language({K_L}) EP+SR Revaluation ===")
    print("  Countries:", [(c, data["vlab"].get(c, c), c_cnt[c]) for c in top_cs])
    print("  Languages:", [(l, data["vlab"].get(l, l)) for l in top_langs])

    # Run EP finite-difference gradcheck first!
    rng_gc = np.random.default_rng(41701)
    W_gc = np.zeros((N_OSC, N_OSC), dtype=np.float64)
    for k in range(P_BODY):
        v = float(rng_gc.normal(0.0, 0.25))
        W_gc[PAIR_I[k], PAIR_J[k]] = v
        W_gc[PAIR_J[k], PAIR_I[k]] = v
    phi_gc = rng_gc.uniform(-1.5, 1.5, size=N_IN)
    gc_res = verify_ep_gradcheck(W_gc, phi_gc, target_a=1)
    print("  EP Gradcheck (betas 0.004, 0.002, 0.001):", {b: (round(v["cos"], 7), f"{v['rel_err']:.2e}") for b, v in gc_res.items()})
    r_ratio = gc_res[0.004]["rel_err"] / max(gc_res[0.002]["rel_err"], 1e-18)
    print(f"  O(beta^2) ratio 0.004/0.002 = {r_ratio:.3f} (exact theory = 4.000)")

    # Phase 1 reward: [+1, -1, +1, -1] (French +1, English -1, Finnish +1, Russian -1)
    # Phase 2 SELECTIVE flip: [+1, +1, -1, -1] (English flips -1->+1, Finnish flips +1->-1; French & Russian UNCHANGED!)
    R_pre = np.array([+1.0, -1.0, +1.0, -1.0], dtype=np.float64)
    R_post = np.array([+1.0, +1.0, -1.0, -1.0], dtype=np.float64)

    for mname, Z_full in [("Z_L3", data["Z_L3"]), ("Z_HAAR", data["Z_HAAR"])]:
        metrics = defaultdict(list)
        for seed in DEV_SEEDS:
            rng = np.random.default_rng(seed + 3000)
            # Stratified split by lang (respecting v4_train strictly in train!)
            tr_base = [i for i, r in enumerate(records) if r["v4_split"] == "train" and r["country"] in top_c_set and r["lang"] in top_l_set]
            oos_by_l = defaultdict(list)
            for i, r in enumerate(records):
                if r["v4_split"] != "train" and r["country"] in top_c_set and r["lang"] in top_l_set:
                    oos_by_l[r["lang"]].append(i)
            tr_oos, te_oos = [], []
            for l in sorted(oos_by_l.keys()):
                arr = np.array(oos_by_l[l], dtype=np.int64)
                rng.shuffle(arr)
                n_te = max(1, int(round(len(arr) * 0.50)))
                te_oos.extend(arr[:n_te].tolist())
                tr_oos.extend(arr[n_te:].tolist())
            tr_idx = sorted(tr_base + tr_oos)
            te_idx = sorted(te_oos)
            _require(set(tr_idx).isdisjoint(set(te_idx)), "ZM3 overlap!")

            # Fit train-only PCA(32) and ridge projection to N_IN=8 input oscillator phases!
            orig_tr = np.array([records[i]["orig_idx"] for i in tr_idx], dtype=np.int64)
            orig_te = np.array([records[i]["orig_idx"] for i in te_idx], dtype=np.int64)
            mu_z = Z_full[orig_tr].mean(axis=0, keepdims=True)
            _, _, Vt = np.linalg.svd(Z_full[orig_tr] - mu_z, full_matrices=False)
            P32 = Vt[:32]
            X_tr = l2_norm_rows((Z_full[orig_tr] - mu_z) @ P32.T)
            X_te = l2_norm_rows((Z_full[orig_te] - mu_z) @ P32.T)

            y_c_tr = np.array([c2i[records[i]["country"]] for i in tr_idx], dtype=np.int64)
            y_l_tr = np.array([l2i[records[i]["lang"]] for i in tr_idx], dtype=np.int64)
            y_c_te = np.array([c2i[records[i]["country"]] for i in te_idx], dtype=np.int64)
            y_l_te = np.array([l2i[records[i]["lang"]] for i in te_idx], dtype=np.int64)

            # Analytical subspace projection from Z_math(32) -> Country basis -> N_IN=8 input phases
            # Strictly fit on train (entity, country) pairs!
            Yc_oh = np.zeros((len(tr_idx), K_C), dtype=np.float64)
            Yc_oh[np.arange(len(tr_idx)), y_c_tr] = 1.0
            M1_tr = np.linalg.solve(X_tr.T @ X_tr + 0.1 * np.eye(32), X_tr.T @ Yc_oh)  # (32, K_C)
            # Project country-subspace coordinates to N_IN=8 input oscillator phases via top-8 SVD of train M1 output
            H_tr = X_tr @ M1_tr  # (n_tr, K_C)
            H_te = X_te @ M1_tr
            mu_h = H_tr.mean(axis=0, keepdims=True)
            _, _, Vt_h = np.linalg.svd(H_tr - mu_h, full_matrices=False)
            P_in = Vt_h[:N_IN]
            Zin_tr = (H_tr - mu_h) @ P_in.T
            Zin_te = (H_te - mu_h) @ P_in.T
            sc_in = Zin_tr.std(axis=0, keepdims=True) + 1e-6
            phi_tr = np.clip(1.1 * (Zin_tr / sc_in), -2.2, 2.2)
            phi_te = np.clip(1.1 * (Zin_te / sc_in), -2.2, 2.2)

            # Phase 1: Forward local SR estimation from train transitions (e -> c -> l -> R_pre[l])!
            # Hop-1 M1_hat (online forward TD / linear feature -> country occupancy) and Hop-2 M2_hat (country -> lang occupancy)
            # Zero reverse traversal!
            # Estimate M2_hat (K_C x K_L) online via forward transitions (c_t -> l_t)
            M2_hat = np.full((K_C, K_L), 1.0 / K_L, dtype=np.float64)
            w_R = np.zeros(K_L, dtype=np.float64)
            # Also track MF entity-level value weight w_MF (32,) updated strictly on Phase-1 transitions
            w_MF = np.zeros(32, dtype=np.float64)
            # Online forward pass over train transitions (4 passes, identical order for SR & MF!)
            for ep_p1 in range(6):
                perm = rng.permutation(len(tr_idx))
                for idx_m in perm:
                    c_m = int(y_c_tr[idx_m])
                    l_m = int(y_l_tr[idx_m])
                    r_m = float(R_pre[l_m])
                    oh_l = np.zeros(K_L, dtype=np.float64)
                    oh_l[l_m] = 1.0
                    M2_hat[c_m] += 0.15 * (oh_l - M2_hat[c_m])
                    w_R[l_m] += 0.25 * (r_m - w_R[l_m])
                    # MF linear value prediction from entity Z feature
                    v_mf = float(np.dot(w_MF, X_tr[idx_m]))
                    w_MF += 0.08 * (r_m - v_mf) * X_tr[idx_m]

            # Build shared initial coupled-oscillator body W0
            W0 = np.zeros((N_OSC, N_OSC), dtype=np.float64)
            for k in range(P_BODY):
                v = float(rng.normal(0.0, 0.18))
                W0[PAIR_I[k], PAIR_J[k]] = v
                W0[PAIR_J[k], PAIR_I[k]] = v

            # Phase 1 EP training of physical body W on Phase-1 entity targets (y_pre = 1 if R_pre[l] > 0 else 0)
            y_act_pre_tr = (R_pre[y_l_tr] > 0.0).astype(np.int64)
            y_act_pre_te = (R_pre[y_l_te] > 0.0).astype(np.int64)
            y_act_post_te = (R_post[y_l_te] > 0.0).astype(np.int64)
            flipped_mask_te = (R_pre[y_l_te] != R_post[y_l_te])
            unchanged_mask_te = ~flipped_mask_te

            # Balanced class weights on train
            n_pos = max(1, int(np.sum(y_act_pre_tr == 1)))
            n_neg = max(1, int(np.sum(y_act_pre_tr == 0)))
            w_pre = np.where(y_act_pre_tr == 1, 0.5 * len(tr_idx) / n_pos, 0.5 * len(tr_idx) / n_neg)

            W_pre = W0.copy()
            for ep in range(10):
                ord_p = rng.permutation(len(tr_idx)).astype(np.int64)
                train_ep_epoch_nb(W_pre, phi_tr, y_act_pre_tr, w_pre, ord_p, 0.06, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)

            preds_pre, _ = eval_ep_body_nb(W_pre, phi_te, 1e-6, 3000)
            metrics["pre_acc"].append(float(np.mean(preds_pre == y_act_pre_te)))

            # Phase 2: SELECTIVE LANGUAGE REWARD REVALUATION (ONLY terminal language updates, ZERO entity transitions!)
            w_R_post = w_R.copy()
            for _ in range(8):
                for l_id in range(K_L):
                    w_R_post[l_id] += 0.45 * (R_post[l_id] - w_R_post[l_id])

            # 1) EP_SR: compute internally predicted revalued entity values V_SR(e) = (X_tr @ M1_tr) @ M2_hat @ w_R_post
            # Note: ZERO access to true post-flip entity labels or true countries during Phase 2!
            sr_occ_tr = np.clip(H_tr, 0.0, 1.0)
            sr_occ_tr = sr_occ_tr / np.maximum(sr_occ_tr.sum(axis=1, keepdims=True), 1e-6)
            v_sr_post_tr = (sr_occ_tr @ M2_hat) @ w_R_post
            tgt_sr_tr = (v_sr_post_tr > 0.0).astype(np.int64)
            w_sr_tr = np.minimum(1.5, np.abs(v_sr_post_tr))

            # 2) EP_PermutedSR (norm-matched structural null: row-permute M2_hat!)
            perm_rows = rng.permutation(K_C)
            while np.all(perm_rows == np.arange(K_C)):
                perm_rows = rng.permutation(K_C)
            M2_perm = M2_hat[perm_rows]
            v_perm_post_tr = (sr_occ_tr @ M2_perm) @ w_R_post
            tgt_perm_tr = (v_perm_post_tr > 0.0).astype(np.int64)
            w_perm_tr = np.minimum(1.5, np.abs(v_perm_post_tr))

            # 3) EP_ModelFree: matched-budget offline EP consolidation using its unchanged MF entity values w_MF @ X_tr
            v_mf_post_tr = X_tr @ w_MF
            tgt_mf_tr = (v_mf_post_tr > 0.0).astype(np.int64)
            w_mf_tr = np.minimum(1.5, np.abs(v_mf_post_tr))

            # Matched offline EP rewiring budget (10 epochs of local centered +-beta EP on train cue phases ONLY!)
            W_sr = W_pre.copy()
            W_perm = W_pre.copy()
            W_mf = W_pre.copy()
            for ep in range(10):
                ord_r = rng.permutation(len(tr_idx)).astype(np.int64)
                train_ep_epoch_nb(W_sr, phi_tr, tgt_sr_tr, w_sr_tr, ord_r, 0.08, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)
                train_ep_epoch_nb(W_perm, phi_tr, tgt_perm_tr, w_perm_tr, ord_r, 0.08, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)
                train_ep_epoch_nb(W_mf, phi_tr, tgt_mf_tr, w_mf_tr, ord_r, 0.08, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)

            # Held-out evaluation: SR CRITIC OFF! Only frozen physical couplings W_reval!
            for tag, W_ev in [("sr", W_sr), ("mf", W_mf), ("perm", W_perm)]:
                pr, _ = eval_ep_body_nb(W_ev, phi_te, 1e-6, 3000)
                metrics[f"{tag}_all"].append(float(np.mean(pr == y_act_post_te)))
                metrics[f"{tag}_flip"].append(float(np.mean(pr[flipped_mask_te] == y_act_post_te[flipped_mask_te])))
                metrics[f"{tag}_unch"].append(float(np.mean(pr[unchanged_mask_te] == y_act_post_te[unchanged_mask_te])))

        print(f"  [{mname}] Pre-flip={np.mean(metrics['pre_acc']):.4f}")
        print(f"  [{mname}] Post-Selective-Flip ALL : SR={np.mean(metrics['sr_all']):.4f} | MF={np.mean(metrics['mf_all']):.4f} | PermSR={np.mean(metrics['perm_all']):.4f}")
        print(f"  [{mname}] Post-Selective-Flip FLIP: SR={np.mean(metrics['sr_flip']):.4f} | MF={np.mean(metrics['mf_flip']):.4f} | PermSR={np.mean(metrics['perm_flip']):.4f}")
        print(f"  [{mname}] Post-Selective-Flip UNCH: SR={np.mean(metrics['sr_unch']):.4f} | MF={np.mean(metrics['mf_unch']):.4f} | PermSR={np.mean(metrics['perm_unch']):.4f}")


if __name__ == "__main__":
    t0 = time.perf_counter()
    data = load_real_wikidata_zmath()
    dev_test_zm3(data)
    print(f"Done in {time.perf_counter()-t0:.2f}s")
