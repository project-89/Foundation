"""
Dev-Only Calibration & Control Verification for d417 (`ZM1`, `ZM2`, `ZM3`).
Strictly restricted to dev seeds [41701, 41702, 41703].
Verifies:
  - ZM1: Exact Bridge v2 10-probe pool + no-language-probe diagnostic + Blind on Top-2.
  - ZM2: mu_s=-0.55, 9tu silent gap (MidDelay_WCZero -> ~chance), + Slow_Passive_NoShield control.
  - ZM3: Balanced selective flip (French +1->-1, English -1->+1; Finnish -1 & Russian +1 unchanged),
         macro-balanced 4-language accuracy (exact 0.5000 chance for any constant predictor!),
         EP_SR vs EP_ModelFree vs EP_PermutedSR vs EP_SR_Haar.
"""
from __future__ import annotations

import math
import os
import time
from collections import Counter, defaultdict

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import numpy as np

from dev_proto_d417 import (
    DEV_SEEDS,
    _require,
    fit_pca_and_ols,
    l2_norm_rows,
    load_real_wikidata_zmath,
    make_stratified_split,
)
from dev_proto_zm3 import (
    N_IN,
    N_OSC,
    PAIR_I,
    PAIR_J,
    P_BODY,
    PROD_BETA,
    T_ACT,
    eval_ep_body_nb,
    train_ep_epoch_nb,
)


def cal_zm1(data: dict):
    records = data["records"]
    c_cnt = Counter(r["country"] for r in records if r["country"] is not None)
    top8 = [c for c, _ in c_cnt.most_common(8)]
    top8_set = set(top8)
    # Exact Bridge v2 E3 10-probe pool + language-excluded subset
    POOLS = {
        "bridge_v2_10probes": ["P31", "P106", "P1412", "P131", "P19", "P735", "P69", "P166", "P21", "P103"],
        "no_lang_8probes": ["P31", "P106", "P131", "P19", "P735", "P69", "P166", "P21"],
    }
    print("=== CAL ZM1 ===")
    for pname, props in POOLS.items():
        for mname, Z_full in [("Z_L3", data["Z_L3"]), ("Z_HAAR", data["Z_HAAR"])]:
            res = defaultdict(list)
            for seed in DEV_SEEDS:
                tr_idx, te_idx = make_stratified_split(records, seed, "country", top8_set, test_frac=0.50)
                _, _, W_ols, proj = fit_pca_and_ols(Z_full, records, tr_idx, top8, "country", dim=32, ridge=0.1)
                X_tr = proj(tr_idx)
                X_te = proj(te_idx)

                val_sum = defaultdict(lambda: np.zeros(32, dtype=np.float64))
                val_cnt = Counter()
                for pos, idx in enumerate(tr_idx):
                    cl = records[idx]["claims"]
                    for p in props:
                        for v in cl.get(p, []):
                            if isinstance(v, str):
                                val_sum[(p, v)] += X_tr[pos]
                                val_cnt[(p, v)] += 1

                def obs_probe(idx: int, p: str, loo_pos: int | None = None) -> np.ndarray | None:
                    cl = records[idx]["claims"]
                    vecs = []
                    for v in cl.get(p, []):
                        if isinstance(v, str) and val_cnt[(p, v)] > 0:
                            if loo_pos is not None:
                                if val_cnt[(p, v)] <= 1:
                                    continue
                                m = (val_sum[(p, v)] - X_tr[loo_pos]) / (val_cnt[(p, v)] - 1)
                            else:
                                m = val_sum[(p, v)] / val_cnt[(p, v)]
                            nrm = np.linalg.norm(m)
                            if nrm > 1e-12:
                                vecs.append(m / nrm)
                    if not vecs:
                        return None
                    mv = np.mean(vecs, axis=0)
                    nrm = np.linalg.norm(mv)
                    return (mv / nrm) if nrm > 1e-12 else None

                cp_obs = defaultdict(list)
                for pos, idx in enumerate(tr_idx):
                    c = records[idx]["country"]
                    for p in props:
                        o_loo = obs_probe(idx, p, loo_pos=pos)
                        if o_loo is not None:
                            cp_obs[(c, p)].append(o_loo)

                mu_raw, mu_unit, var_cp, n_cp = {}, {}, {}, {}
                for k, vs in cp_obs.items():
                    if len(vs) >= 3:
                        A = np.stack(vs, axis=0)
                        m_raw = A.mean(axis=0)
                        v_tr = float(np.sum((A - m_raw) ** 2) / max(len(vs) - 1, 1))
                        mu_raw[k] = m_raw
                        mu_unit[k] = m_raw / max(np.linalg.norm(m_raw), 1e-12)
                        var_cp[k] = v_tr
                        n_cp[k] = len(vs)

                rng = np.random.default_rng(seed + 1000)
                logits_te = X_te @ W_ols
                top2 = np.argsort(-logits_te, axis=1)[:, :2]
                b_all, s_all, bd_all, r_all = [], [], [], []
                b_t2, s_t2, bd_t2, r_t2 = [], [], [], []
                for tpos, idx in enumerate(te_idx):
                    c_true = records[idx]["country"]
                    h1 = top8[int(top2[tpos, 0])]
                    h2 = top8[int(top2[tpos, 1])]
                    b_ok = float(h1 == c_true)
                    b_all.append(b_ok)
                    avail = []
                    for p in props:
                        if (h1, p) in mu_raw and (h2, p) in mu_raw:
                            o = obs_probe(idx, p, loo_pos=None)
                            if o is not None:
                                du = float(np.linalg.norm(mu_unit[(h1, p)] - mu_unit[(h2, p)]))
                                d2 = float(np.sum((mu_raw[(h1, p)] - mu_raw[(h2, p)]) ** 2))
                                v1, v2 = var_cp[(h1, p)], var_cp[(h2, p)]
                                n1, n2 = n_cp[(h1, p)], n_cp[(h2, p)]
                                snr = max(0.0, d2 - v1 / n1 - v2 / n2) / (v1 + v2 + 1e-6)
                                d1 = float(np.sum((o - mu_raw[(h1, p)]) ** 2))
                                d2_o = float(np.sum((o - mu_raw[(h2, p)]) ** 2))
                                pred_c = h1 if d1 <= d2_o else h2
                                ok = float(pred_c == c_true)
                                if du > 1e-4:
                                    avail.append((p, snr, du, ok))
                    if len(avail) >= 2:
                        bs = max(avail, key=lambda x: x[1])
                        bbd = max(avail, key=lambda x: x[2])
                        pr = avail[int(rng.integers(0, len(avail)))]
                        s_all.append(bs[3])
                        bd_all.append(bbd[3])
                        r_all.append(pr[3])
                        if c_true in (h1, h2):
                            b_t2.append(b_ok)
                            s_t2.append(bs[3])
                            bd_t2.append(bbd[3])
                            r_t2.append(pr[3])
                    else:
                        s_all.append(b_ok)
                        bd_all.append(b_ok)
                        r_all.append(b_ok)
                res["b_all"].append(np.mean(b_all))
                res["s_all"].append(np.mean(s_all))
                res["bd_all"].append(np.mean(bd_all))
                res["r_all"].append(np.mean(r_all))
                res["b_t2"].append(np.mean(b_t2))
                res["s_t2"].append(np.mean(s_t2))
                res["bd_t2"].append(np.mean(bd_t2))
                res["r_t2"].append(np.mean(r_t2))
            print(
                f"  [{pname} | {mname}] ALL: Blind={np.mean(res['b_all']):.4f} SNR={np.mean(res['s_all']):.4f} "
                f"BareD={np.mean(res['bd_all']):.4f} Rand={np.mean(res['r_all']):.4f} | "
                f"TOP2: Blind={np.mean(res['b_t2']):.4f} SNR={np.mean(res['s_t2']):.4f} "
                f"BareD={np.mean(res['bd_t2']):.4f} Rand={np.mean(res['r_t2']):.4f}"
            )


def run_wc_trial_v2(
    drive_seq: np.ndarray,
    seg_steps: np.ndarray,
    wc_mode: int,  # 1=LG bistable+shield, 0=passive fast decay, 2=slow passive no-shield
    mid_delay_zero: bool,
    rng: np.random.Generator,
    dt: float = 0.05,
) -> tuple[int, float]:
    K = drive_seq.shape[1]
    z = np.zeros(K, dtype=np.complex128)
    wc = np.zeros(K, dtype=np.float64)
    mu_s = -0.60
    omega_0 = 1.4
    gamma_lat = 0.85
    kappa_fb = 0.72
    noise_std = 0.08
    wc_well = 3.2
    wc_theta = 0.35
    wc_lat_inh = 2.6
    wc_write_gain = 3.0
    wc_occ_inh = 2.2
    p_thresh = 0.12
    tau_fast = 2.5
    tau_slow = 18.0
    sqrt_dt = math.sqrt(dt)
    for seg_idx in range(len(seg_steps)):
        n_st = int(seg_steps[seg_idx])
        I_drive = drive_seq[seg_idx]
        for st in range(n_st):
            if mid_delay_zero and seg_idx == len(seg_steps) - 1 and st == n_st // 3:
                wc[:] = 0.0
            amp2 = z.real * z.real + z.imag * z.imag
            tot_amp2 = float(np.sum(amp2))
            dz = (mu_s - amp2 + 1j * omega_0) * z - gamma_lat * (tot_amp2 - amp2) * z + I_drive + kappa_fb * wc
            xi = noise_std * (rng.standard_normal(K) + 1j * rng.standard_normal(K)) * sqrt_dt
            z = z + dt * dz + xi
            nrm = np.abs(z)
            over = nrm > 2.5
            if np.any(over):
                z[over] = z[over] * (2.5 / nrm[over])

            p_sens = np.maximum(0.0, (z.real * z.real + z.imag * z.imag) - p_thresh)
            wc_sum = float(np.sum(wc))
            wc_other = wc_sum - wc
            if wc_mode == 1:
                occ_shield = np.maximum(0.0, 1.0 - wc_occ_inh * wc_other)
                dwc = (
                    wc_well * wc * (1.0 - wc) * (wc - wc_theta)
                    - wc_lat_inh * wc_other * wc
                    + wc_write_gain * p_sens * occ_shield * (1.0 - wc)
                )
            elif wc_mode == 0:
                dwc = -(wc / tau_fast) + wc_write_gain * p_sens * (1.0 - wc)
            else:
                dwc = -(wc / tau_slow) + wc_write_gain * p_sens * (1.0 - wc)
            wc = np.clip(wc + dt * dwc, 0.0, 1.0)
    return int(np.argmax(np.abs(z))), float(np.linalg.norm(wc))


def cal_zm2(data: dict):
    records = data["records"]
    c_cnt = Counter(r["country"] for r in records if r["country"] is not None)
    top8 = [c for c, _ in c_cnt.most_common(8)]
    top8_set = set(top8)
    c2i = {c: k for k, c in enumerate(top8)}
    print("\n=== CAL ZM2 ===")
    for mname, Z_full in [("Z_L3", data["Z_L3"]), ("Z_HAAR", data["Z_HAAR"])]:
        accs = defaultdict(list)
        for seed in DEV_SEEDS:
            tr_idx, te_idx = make_stratified_split(records, seed, "country", top8_set, test_frac=0.50)
            _, _, W_ols, proj = fit_pca_and_ols(Z_full, records, tr_idx, top8, "country", dim=32, ridge=0.1)
            X_tr = proj(tr_idx)
            X_te = proj(te_idx)
            raw_tr = X_tr @ W_ols
            mu_d = raw_tr.mean(axis=0, keepdims=True)
            sd_d = raw_tr.std(axis=0, keepdims=True) + 1e-6

            def drive_vec(x_row: np.ndarray) -> np.ndarray:
                return 0.85 * np.maximum(0.0, (x_row @ W_ols - mu_d[0]) / sd_d[0])

            te_by_c = defaultdict(list)
            for pos, idx in enumerate(te_idx):
                te_by_c[c2i[records[idx]["country"]]].append(pos)
            rng_t = np.random.default_rng(seed + 2000)
            n_trials = min(200, len(te_idx))
            targets = rng_t.choice(len(te_idx), size=n_trials, replace=False)
            seg_steps = np.array([80, 70, 70, 70, 180], dtype=np.int64)
            hl, hp, hsp, hz, hc = [], [], [], [], []
            for ti, tpos in enumerate(targets):
                ct = c2i[records[te_idx[tpos]]["country"]]
                others = [c for c in range(8) if c != ct and len(te_by_c[c]) > 0]
                dcs = rng_t.choice(others, size=3, replace=False)
                d_seq = np.zeros((5, 8), dtype=np.float64)
                d_seq[0] = drive_vec(X_te[tpos])
                for kd, dc in enumerate(dcs):
                    dpos = int(rng_t.choice(te_by_c[int(dc)]))
                    d_seq[1 + kd] = drive_vec(X_te[dpos])
                pl, _ = run_wc_trial_v2(d_seq, seg_steps, 1, False, np.random.default_rng(seed * 10000 + ti))
                pp, _ = run_wc_trial_v2(d_seq, seg_steps, 0, False, np.random.default_rng(seed * 10000 + ti))
                psp, _ = run_wc_trial_v2(d_seq, seg_steps, 2, False, np.random.default_rng(seed * 10000 + ti))
                pz, _ = run_wc_trial_v2(d_seq, seg_steps, 1, True, np.random.default_rng(seed * 10000 + ti))
                pc, _ = run_wc_trial_v2(d_seq[:1], seg_steps[:1], 1, False, np.random.default_rng(seed * 10000 + ti))
                hl.append(float(pl == ct))
                hp.append(float(pp == ct))
                hsp.append(float(psp == ct))
                hz.append(float(pz == ct))
                hc.append(float(pc == ct))
            accs["latch"].append(np.mean(hl))
            accs["passive"].append(np.mean(hp))
            accs["slow_pass"].append(np.mean(hsp))
            accs["wczero"].append(np.mean(hz))
            accs["ceil"].append(np.mean(hc))
        print(
            f"  [{mname}] Latch={np.mean(accs['latch']):.4f} | Passive={np.mean(accs['passive']):.4f} | "
            f"SlowPass_NoShield={np.mean(accs['slow_pass']):.4f} | MidDelay_WCZero={np.mean(accs['wczero']):.4f} | Ceil={np.mean(accs['ceil']):.4f}"
        )


def cal_zm3_balanced(data: dict):
    records = data["records"]
    top_langs = ["Q150", "Q1860", "Q1412", "Q7737"]  # French, English, Finnish, Russian
    top_l_set = set(top_langs)
    l2i = {l: k for k, l in enumerate(top_langs)}
    c_cnt = Counter(r["country"] for r in records if r["country"] is not None and r["lang"] in top_l_set)
    top_cs = [c for c, cnt in c_cnt.most_common(10) if cnt >= 10]
    top_c_set = set(top_cs)
    c2i = {c: k for k, c in enumerate(top_cs)}
    K_C, K_L = len(top_cs), len(top_langs)

    # Balanced selective flip:
    # Pre : French(+1), English(-1), Finnish(-1), Russian(+1)
    # Post: French(-1), English(+1), Finnish(-1), Russian(+1) -> French & English flip; Finnish & Russian UNCHANGED!
    R_pre = np.array([+1.0, -1.0, -1.0, +1.0], dtype=np.float64)
    R_post = np.array([-1.0, +1.0, -1.0, +1.0], dtype=np.float64)

    def macro_lang_acc(preds: np.ndarray, y_act: np.ndarray, y_l: np.ndarray, lang_ids: list[int]) -> float:
        vals = []
        for lid in lang_ids:
            m = (y_l == lid)
            if np.any(m):
                vals.append(float(np.mean(preds[m] == y_act[m])))
        return float(np.mean(vals))

    print("\n=== CAL ZM3 (Macro-Balanced 4-Language Selective Revaluation; Exact Chance = 0.5000) ===")
    for mname, Z_full in [("Z_L3", data["Z_L3"]), ("Z_HAAR", data["Z_HAAR"])]:
        met = defaultdict(list)
        for seed in DEV_SEEDS:
            rng = np.random.default_rng(seed + 3000)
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

            orig_tr = np.array([records[i]["orig_idx"] for i in tr_idx], dtype=np.int64)
            orig_te = np.array([records[i]["orig_idx"] for i in te_idx], dtype=np.int64)
            mu_z = Z_full[orig_tr].mean(axis=0, keepdims=True)
            _, _, Vt = np.linalg.svd(Z_full[orig_tr] - mu_z, full_matrices=False)
            P32 = Vt[:32]
            X_tr = l2_norm_rows((Z_full[orig_tr] - mu_z) @ P32.T)
            X_te = l2_norm_rows((Z_full[orig_te] - mu_z) @ P32.T)

            y_c_tr = np.array([c2i[records[i]["country"]] for i in tr_idx], dtype=np.int64)
            y_l_tr = np.array([l2i[records[i]["lang"]] for i in tr_idx], dtype=np.int64)
            y_l_te = np.array([l2i[records[i]["lang"]] for i in te_idx], dtype=np.int64)

            # Balanced ridge regression for Entity Z -> Country channel (strictly train!)
            Yc_oh = np.zeros((len(tr_idx), K_C), dtype=np.float64)
            Yc_oh[np.arange(len(tr_idx)), y_c_tr] = 1.0
            c_counts_tr = np.maximum(1.0, Yc_oh.sum(axis=0))
            sw_c = (1.0 / c_counts_tr)[y_c_tr]
            sw_c = sw_c / sw_c.mean()
            M1_tr = np.linalg.solve((X_tr.T * sw_c) @ X_tr + 0.15 * np.eye(32), (X_tr.T * sw_c) @ Yc_oh)

            H_tr = X_tr @ M1_tr
            H_te = X_te @ M1_tr
            mu_h = H_tr.mean(axis=0, keepdims=True)
            _, _, Vt_h = np.linalg.svd(H_tr - mu_h, full_matrices=False)
            P_in = Vt_h[:N_IN]
            Zin_tr = (H_tr - mu_h) @ P_in.T
            Zin_te = (H_te - mu_h) @ P_in.T
            sc_in = Zin_tr.std(axis=0, keepdims=True) + 1e-6
            phi_tr = np.clip(1.1 * (Zin_tr / sc_in), -2.2, 2.2)
            phi_te = np.clip(1.1 * (Zin_te / sc_in), -2.2, 2.2)

            # Phase 1: Forward local SR (M2_hat, w_R) & MF (w_MF) from identical train transitions
            M2_hat = np.full((K_C, K_L), 1.0 / K_L, dtype=np.float64)
            w_R = np.zeros(K_L, dtype=np.float64)
            w_MF = np.zeros(32, dtype=np.float64)
            l_counts_tr = np.array([max(1, int(np.sum(y_l_tr == k))) for k in range(K_L)], dtype=np.float64)
            l_bal = (1.0 / l_counts_tr) / np.mean(1.0 / l_counts_tr)
            for _ in range(8):
                for idx_m in rng.permutation(len(tr_idx)):
                    cm = int(y_c_tr[idx_m])
                    lm = int(y_l_tr[idx_m])
                    rm = float(R_pre[lm])
                    oh_l = np.zeros(K_L, dtype=np.float64)
                    oh_l[lm] = 1.0
                    M2_hat[cm] += 0.15 * (oh_l - M2_hat[cm])
                    w_R[lm] += 0.25 * (rm - w_R[lm])
                    vmf = float(np.dot(w_MF, X_tr[idx_m]))
                    w_MF += 0.06 * l_bal[lm] * (rm - vmf) * X_tr[idx_m]

            # Initial body W0
            W0 = np.zeros((N_OSC, N_OSC), dtype=np.float64)
            for k in range(P_BODY):
                v = float(rng.normal(0.0, 0.18))
                W0[PAIR_I[k], PAIR_J[k]] = v
                W0[PAIR_J[k], PAIR_I[k]] = v

            y_pre_tr = (R_pre[y_l_tr] > 0.0).astype(np.int64)
            y_pre_te = (R_pre[y_l_te] > 0.0).astype(np.int64)
            y_post_te = (R_post[y_l_te] > 0.0).astype(np.int64)
            w_pre_tr = l_bal[y_l_tr].copy()

            W_pre = W0.copy()
            for _ in range(18):
                ord_p = rng.permutation(len(tr_idx)).astype(np.int64)
                train_ep_epoch_nb(W_pre, phi_tr, y_pre_tr, w_pre_tr, ord_p, 0.08, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)

            pr_pre, _ = eval_ep_body_nb(W_pre, phi_te, 1e-6, 3000)
            met["pre_macro"].append(macro_lang_acc(pr_pre, y_pre_te, y_l_te, [0, 1, 2, 3]))

            # Phase 2: Terminal language reward updates ONLY (ZERO entity transitions!)
            w_R_post = w_R.copy()
            for _ in range(8):
                for lid in range(K_L):
                    w_R_post[lid] += 0.45 * (R_post[lid] - w_R_post[lid])

            # Softmax country occupancy predicted purely from entity Z (zero true country labels at Phase 2!)
            H_shift = H_tr - H_tr.max(axis=1, keepdims=True)
            sr_occ = np.exp(4.0 * H_shift)
            sr_occ /= sr_occ.sum(axis=1, keepdims=True)

            def make_balanced_targets(v_pred: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
                tgt = (v_pred > 0.0).astype(np.int64)
                n1 = max(1, int(np.sum(tgt == 1)))
                n0 = max(1, int(np.sum(tgt == 0)))
                bal = np.where(tgt == 1, 0.5 * len(tgt) / n1, 0.5 * len(tgt) / n0)
                w_out = np.minimum(2.0, bal * np.clip(np.abs(v_pred), 0.2, 1.5))
                return tgt, w_out

            v_sr = (sr_occ @ M2_hat) @ w_R_post
            tgt_sr, w_sr = make_balanced_targets(v_sr)

            # Norm-matched structural null: row-permute M2_hat (guaranteed derangement!)
            perm_r = rng.permutation(K_C)
            while np.any(perm_r == np.arange(K_C)):
                perm_r = rng.permutation(K_C)
            v_perm = (sr_occ @ M2_hat[perm_r]) @ w_R_post
            tgt_perm, w_perm = make_balanced_targets(v_perm)

            # Matched-budget Model-Free consolidation (cannot propagate terminal lang update to entities!)
            v_mf = X_tr @ w_MF
            tgt_mf, w_mf = make_balanced_targets(v_mf)

            W_sr = W_pre.copy()
            W_perm = W_pre.copy()
            W_mf = W_pre.copy()
            for _ in range(18):
                ord_r = rng.permutation(len(tr_idx)).astype(np.int64)
                train_ep_epoch_nb(W_sr, phi_tr, tgt_sr, w_sr, ord_r, 0.09, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)
                train_ep_epoch_nb(W_perm, phi_tr, tgt_perm, w_perm, ord_r, 0.09, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)
                train_ep_epoch_nb(W_mf, phi_tr, tgt_mf, w_mf, ord_r, 0.09, 1e-4, PROD_BETA, T_ACT, 1e-5, 2000)

            for tag, W_ev in [("sr", W_sr), ("mf", W_mf), ("perm", W_perm)]:
                pr, _ = eval_ep_body_nb(W_ev, phi_te, 1e-6, 3000)
                met[f"{tag}_macro"].append(macro_lang_acc(pr, y_post_te, y_l_te, [0, 1, 2, 3]))
                met[f"{tag}_flip"].append(macro_lang_acc(pr, y_post_te, y_l_te, [0, 1]))
                met[f"{tag}_unch"].append(macro_lang_acc(pr, y_post_te, y_l_te, [2, 3]))
                met[f"{tag}_raw"].append(float(np.mean(pr == y_post_te)))
        print(f"  [{mname}] Pre-flip macro={np.mean(met['pre_macro']):.4f}")
        print(f"  [{mname}] Post-Flip MACRO(4-lang): SR={np.mean(met['sr_macro']):.4f} | MF={np.mean(met['mf_macro']):.4f} | PermSR={np.mean(met['perm_macro']):.4f}")
        print(f"  [{mname}] Post-Flip FLIP (Fr,En) : SR={np.mean(met['sr_flip']):.4f} | MF={np.mean(met['mf_flip']):.4f} | PermSR={np.mean(met['perm_flip']):.4f}")
        print(f"  [{mname}] Post-Flip UNCH (Fi,Ru) : SR={np.mean(met['sr_unch']):.4f} | MF={np.mean(met['mf_unch']):.4f} | PermSR={np.mean(met['perm_unch']):.4f}")
        print(f"  [{mname}] Post-Flip RAW ALL      : SR={np.mean(met['sr_raw']):.4f} | MF={np.mean(met['mf_raw']):.4f} | PermSR={np.mean(met['perm_raw']):.4f}")


if __name__ == "__main__":
    t0 = time.perf_counter()
    data = load_real_wikidata_zmath()
    cal_zm1(data)
    cal_zm2(data)
    cal_zm3_balanced(data)
    print(f"\nTotal cal time: {time.perf_counter()-t0:.2f}s")
