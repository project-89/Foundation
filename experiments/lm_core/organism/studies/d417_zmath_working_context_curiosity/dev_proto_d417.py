"""
Dev-Only Exploration & Mechanism Calibration for d417 (`ZM1`, `ZM2`, `ZM3`).
Strictly restricted to dev seeds [41701, 41702, 41703] — NEVER touches fresh seeds 41711..41730!
Pure NumPy/SciPy/Numba, zero ML libraries, zero bare asserts.
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import numpy as np

CACHE_DIR = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/"
    "coherence_lattice/experiments/zero_nn_platonic_plm/cache"
)
DEV_SEEDS = [41701, 41702, 41703]


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def l2_norm_rows(x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    return x / np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), eps)


def load_real_wikidata_zmath() -> dict:
    with open(CACHE_DIR / "v4_unified_dataset.json", "r", encoding="utf-8") as fh:
        items = json.load(fh)["items"]
    with open(CACHE_DIR / "wikidata_raw.json", "r", encoding="utf-8") as fh:
        wd1 = json.load(fh)
    with open(CACHE_DIR / "v4_fresh_wikidata_raw.json", "r", encoding="utf-8") as fh:
        wd2 = json.load(fh)
    wd_all = {**wd1, **wd2}
    with open(CACHE_DIR / "wikidata_value_labels.json", "r", encoding="utf-8") as fh:
        vl1 = json.load(fh)
    with open(CACHE_DIR / "v4_fresh_value_labels.json", "r", encoding="utf-8") as fh:
        vl2 = json.load(fh)
    vlab = {**vl1, **vl2}
    npz = np.load(CACHE_DIR / "zero_nn_manifolds_v4_frozen.npz")
    Z_L3 = npz["Z_L3_fc_lohe_g10"].astype(np.float64)
    Z_HAAR = npz["Z_NULL_haar_random"].astype(np.float64)

    lbl_to_qid = {v.get("label"): q for q, v in wd_all.items() if v.get("label")}
    records = []
    seen_qids = set()
    for i, it in enumerate(items):
        q = it.get("qid") or lbl_to_qid.get(it["subject"])
        if not q or q not in wd_all or q in seen_qids:
            continue
        seen_qids.add(q)
        cl = wd_all[q].get("claims", {})
        country = None
        for p in ("P27", "P17"):
            vs = [v for v in cl.get(p, []) if isinstance(v, str) and v.startswith("Q")]
            if vs:
                country = vs[0]
                break
        lang = None
        for p in ("P1412", "P103", "P37"):
            vs = [v for v in cl.get(p, []) if isinstance(v, str) and v.startswith("Q")]
            if vs:
                lang = vs[0]
                break
        records.append({
            "orig_idx": i,
            "qid": q,
            "subject": it["subject"],
            "v4_split": it["split"],
            "country": country,
            "lang": lang,
            "claims": cl,
        })
    return {
        "records": records,
        "Z_L3": Z_L3,
        "Z_HAAR": Z_HAAR,
        "vlab": vlab,
    }


def make_stratified_split(records: list[dict], seed: int, label_key: str, valid_labels: set[str], test_frac: float = 0.50):
    """
    Zero-leakage split respecting Z_L3 construction:
      - ALL v4_split == 'train' entities stay strictly in train (never evaluated as test!).
      - Out-of-sample entities (val/test/fresh_test) with label in valid_labels are split
        stratified by label_key into (seed_train_oos, seed_test_oos).
    """
    rng = np.random.default_rng(seed)
    tr_base = [idx for idx, r in enumerate(records) if r["v4_split"] == "train" and r[label_key] in valid_labels]
    oos_by_lbl = defaultdict(list)
    for idx, r in enumerate(records):
        if r["v4_split"] != "train" and r[label_key] in valid_labels:
            oos_by_lbl[r[label_key]].append(idx)
    tr_oos, te_oos = [], []
    for lbl in sorted(oos_by_lbl.keys()):
        arr = np.array(oos_by_lbl[lbl], dtype=np.int64)
        rng.shuffle(arr)
        n_te = max(1, int(round(len(arr) * test_frac)))
        te_oos.extend(arr[:n_te].tolist())
        tr_oos.extend(arr[n_te:].tolist())
    tr_all = sorted(tr_base + tr_oos)
    te_all = sorted(te_oos)
    _require(set(tr_all).isdisjoint(set(te_all)), "Train/test overlap!")
    return tr_all, te_all


def fit_pca_and_ols(Z_full: np.ndarray, records: list[dict], tr_idx: list[int], labels: list[str], label_key: str, dim: int = 32, ridge: float = 1e-2):
    lbl2i = {c: k for k, c in enumerate(labels)}
    K = len(labels)
    orig_tr = np.array([records[i]["orig_idx"] for i in tr_idx], dtype=np.int64)
    X_raw_tr = Z_full[orig_tr]
    mu = X_raw_tr.mean(axis=0, keepdims=True)
    _, _, Vt = np.linalg.svd(X_raw_tr - mu, full_matrices=False)
    P = Vt[:dim]

    def proj(idxs: list[int]) -> np.ndarray:
        oi = np.array([records[i]["orig_idx"] for i in idxs], dtype=np.int64)
        return l2_norm_rows((Z_full[oi] - mu) @ P.T)

    X_tr = proj(tr_idx)
    y_tr = np.array([lbl2i[records[i][label_key]] for i in tr_idx], dtype=np.int64)
    Y_oh = np.zeros((len(tr_idx), K), dtype=np.float64)
    Y_oh[np.arange(len(tr_idx)), y_tr] = 1.0
    # Center-weighted class-balanced ridge OLS readout: X_tr -> class logits
    W_ols = np.linalg.solve(X_tr.T @ X_tr + ridge * np.eye(dim), X_tr.T @ Y_oh)
    return mu, P, W_ols, proj


# ==============================================================================
# DEV TEST ZM1: SNR/Fisher Active Questioning vs BareDelta vs Random Informative
# ==============================================================================
def dev_test_zm1(data: dict):
    records = data["records"]
    # Top 8 countries
    c_cnt = Counter(r["country"] for r in records if r["country"] is not None)
    top8 = [c for c, _ in c_cnt.most_common(8)]
    top8_set = set(top8)
    c2i = {c: k for k, c in enumerate(top8)}
    PROBE_PROPS = ["P31", "P106", "P1412", "P131", "P19", "P735", "P69", "P166", "P21", "P103", "P20", "P463"]

    print("=== DEV ZM1: SNR Active Questioning over Real Wikidata Z_math ===")
    for mname, Z_full in [("Z_L3", data["Z_L3"]), ("Z_HAAR", data["Z_HAAR"])]:
        res_all = defaultdict(list)
        for seed in DEV_SEEDS:
            tr_idx, te_idx = make_stratified_split(records, seed, "country", top8_set, test_frac=0.50)
            mu, P, W_ols, proj = fit_pca_and_ols(Z_full, records, tr_idx, top8, "country", dim=32, ridge=0.1)
            X_tr = proj(tr_idx)
            X_te = proj(te_idx)
            tr_pos = {idx: pos for pos, idx in enumerate(tr_idx)}

            # Build train-only value sum & count tables for exact LOO probe observation on train!
            val_sum = defaultdict(lambda: np.zeros(32, dtype=np.float64))
            val_cnt = Counter()
            for pos, idx in enumerate(tr_idx):
                cl = records[idx]["claims"]
                for p in PROBE_PROPS:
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

            # Estimate per-(country, probe) centroid & within-class variance strictly via LOO on train!
            cp_obs_loo = defaultdict(list)
            cp_obs_full = defaultdict(list)
            for pos, idx in enumerate(tr_idx):
                c = records[idx]["country"]
                for p in PROBE_PROPS:
                    o_loo = obs_probe(idx, p, loo_pos=pos)
                    if o_loo is not None:
                        cp_obs_loo[(c, p)].append(o_loo)
                    o_full = obs_probe(idx, p, loo_pos=None)
                    if o_full is not None:
                        cp_obs_full[(c, p)].append(o_full)

            # Unnormalized mean vectors & within-class variances (NO noise-amplifying unit normalization for SNR!)
            mu_raw = {}
            mu_unit = {}
            var_cp = {}
            n_cp = {}
            for k, vs in cp_obs_loo.items():
                if len(vs) >= 3:
                    A = np.stack(vs, axis=0)
                    m_raw = A.mean(axis=0)
                    # Unbiased within-class variance (trace of covariance = mean squared distance to mean)
                    v_tr = float(np.sum((A - m_raw) ** 2) / max(len(vs) - 1, 1))
                    mu_raw[k] = m_raw
                    mu_unit[k] = m_raw / max(np.linalg.norm(m_raw), 1e-12)
                    var_cp[k] = v_tr
                    n_cp[k] = len(vs)

            # Also compute train LOO accuracy of each probe for each pair (h1, h2) for comparison
            # Evaluate on held-out test entities!
            rng = np.random.default_rng(seed + 1000)
            logits_te = X_te @ W_ols
            top2 = np.argsort(-logits_te, axis=1)[:, :2]
            blind_hits = []
            snr_hits, baredelta_hits, rand_hits, min_snr_hits = [], [], [], []
            snr_all_hits, baredelta_all_hits, rand_all_hits = [], [], []
            probe_picks_snr = Counter()
            probe_picks_bd = Counter()

            for tpos, idx in enumerate(te_idx):
                c_true = records[idx]["country"]
                h1 = top8[int(top2[tpos, 0])]
                h2 = top8[int(top2[tpos, 1])]
                blind_ok = float(h1 == c_true)
                blind_hits.append(blind_ok)

                avail = []
                for p in PROBE_PROPS:
                    if (h1, p) in mu_raw and (h2, p) in mu_raw:
                        o = obs_probe(idx, p, loo_pos=None)
                        if o is not None:
                            # Bare unit centroid separation (Bridge v2 E3 formula!)
                            delta_unit = float(np.linalg.norm(mu_unit[(h1, p)] - mu_unit[(h2, p)]))
                            # Debiased Fisher SNR on raw un-inflated means & LOO variances!
                            d2 = float(np.sum((mu_raw[(h1, p)] - mu_raw[(h2, p)]) ** 2))
                            v1, v2 = var_cp[(h1, p)], var_cp[(h2, p)]
                            n1, n2 = n_cp[(h1, p)], n_cp[(h2, p)]
                            d2_deb = max(0.0, d2 - v1 / n1 - v2 / n2)
                            snr = d2_deb / (v1 + v2 + 1e-6)
                            # Identical decision rule across ALL arms: nearest raw mean (squared dist)!
                            d_h1 = float(np.sum((o - mu_raw[(h1, p)]) ** 2))
                            d_h2 = float(np.sum((o - mu_raw[(h2, p)]) ** 2))
                            pred_c = h1 if d_h1 <= d_h2 else h2
                            ok = float(pred_c == c_true)
                            if delta_unit > 1e-4:
                                avail.append((p, snr, delta_unit, ok))

                if len(avail) >= 2:
                    best_snr = max(avail, key=lambda x: x[1])
                    worst_snr = min(avail, key=lambda x: x[1])
                    best_bd = max(avail, key=lambda x: x[2])
                    pick_r = avail[int(rng.integers(0, len(avail)))]
                    probe_picks_snr[best_snr[0]] += 1
                    probe_picks_bd[best_bd[0]] += 1
                    snr_all_hits.append(best_snr[3])
                    baredelta_all_hits.append(best_bd[3])
                    rand_all_hits.append(pick_r[3])
                    if c_true in (h1, h2):
                        snr_hits.append(best_snr[3])
                        baredelta_hits.append(best_bd[3])
                        rand_hits.append(pick_r[3])
                        min_snr_hits.append(worst_snr[3])
                else:
                    snr_all_hits.append(blind_ok)
                    baredelta_all_hits.append(blind_ok)
                    rand_all_hits.append(blind_ok)

            res_all["blind"].append(np.mean(blind_hits))
            res_all["snr_all"].append(np.mean(snr_all_hits))
            res_all["bd_all"].append(np.mean(baredelta_all_hits))
            res_all["rand_all"].append(np.mean(rand_all_hits))
            res_all["snr_top2"].append(np.mean(snr_hits))
            res_all["bd_top2"].append(np.mean(baredelta_hits))
            res_all["rand_top2"].append(np.mean(rand_hits))
            res_all["min_snr_top2"].append(np.mean(min_snr_hits))
            res_all["n_top2"].append(len(snr_hits))
            if seed == DEV_SEEDS[0] and mname == "Z_L3":
                print("  Seed 41701 top SNR picks:", probe_picks_snr.most_common(6))
                print("  Seed 41701 top BareDelta picks:", probe_picks_bd.most_common(6))
        print(f"  [{mname}] ALL held-out ({len(te_idx)}): Blind={np.mean(res_all['blind']):.4f} | SNR={np.mean(res_all['snr_all']):.4f} | BareDelta={np.mean(res_all['bd_all']):.4f} | Rand={np.mean(res_all['rand_all']):.4f}")
        print(f"  [{mname}] TOP-2 ambig (n~{np.mean(res_all['n_top2']):.0f}): SNR={np.mean(res_all['snr_top2']):.4f} | BareDelta={np.mean(res_all['bd_top2']):.4f} | Rand={np.mean(res_all['rand_top2']):.4f} | MinSNR={np.mean(res_all['min_snr_top2']):.4f}")
        print(f"  [{mname}] SNR-Rand (all)={np.mean(np.array(res_all['snr_all'])-np.array(res_all['rand_all'])):+.4f} | SNR-BareDelta (all)={np.mean(np.array(res_all['snr_all'])-np.array(res_all['bd_all'])):+.4f}")


# ==============================================================================
# DEV TEST ZM2: Bistable LG Working-Context Latch across Real Z_math Distractors
# ==============================================================================
def run_wc_trial(
    drive_seq: np.ndarray,   # (n_seg, K)
    seg_steps: np.ndarray,   # (n_seg,)
    wc_mode: int,            # 1=bistable LG latch, 0=passive leaky trace
    mid_delay_zero: bool,
    rng: np.random.Generator,
    dt: float = 0.05,
) -> tuple[int, float, float]:
    K = drive_seq.shape[1]
    z = np.zeros(K, dtype=np.complex128)
    wc = np.zeros(K, dtype=np.float64)
    # Physical parameters (pure continuous-time coupled oscillator + LG latch)
    mu_s = -0.35
    omega_0 = 1.4
    gamma_lat = 0.85
    kappa_fb = 0.65
    noise_std = 0.06
    # LG bistable latch params
    wc_well = 3.2
    wc_theta = 0.35
    wc_lat_inh = 2.6
    wc_write_gain = 2.8
    wc_occ_inh = 2.2
    p_thresh = 0.15
    tau_passive = 3.0  # passive decay time constant when wc_mode == 0

    sqrt_dt = math.sqrt(dt)
    for seg_idx in range(len(seg_steps)):
        n_st = int(seg_steps[seg_idx])
        I_drive = drive_seq[seg_idx]
        for st in range(n_st):
            # Strict causal mid-delay ablation halfway through the final silent gap (seg_idx == last)
            if mid_delay_zero and seg_idx == len(seg_steps) - 1 and st == n_st // 2:
                wc[:] = 0.0
            amp2 = (z.real * z.real + z.imag * z.imag)
            tot_amp2 = float(np.sum(amp2))
            # Sensory coupled Stuart-Landau oscillators with lateral competition + WC feedback
            fb = kappa_fb * wc
            dz = (mu_s - amp2 + 1j * omega_0) * z - gamma_lat * (tot_amp2 - amp2) * z + I_drive + fb
            xi = noise_std * (rng.standard_normal(K) + 1j * rng.standard_normal(K)) * sqrt_dt
            z = z + dt * dz + xi
            # Soft physical rail cap
            nrm = np.abs(z)
            over = nrm > 2.5
            if np.any(over):
                z[over] = z[over] * (2.5 / nrm[over])

            # Working-context ODE (autonomous — zero cue/distractor flag!)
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
            else:
                dwc = -(wc / tau_passive) + wc_write_gain * p_sens * (1.0 - wc)
            wc = np.clip(wc + dt * dwc, 0.0, 1.0)

    # Readout strictly from physical sensory/readout oscillator amplitude |z(T)|!
    readout_amp = np.abs(z)
    pred = int(np.argmax(readout_amp))
    return pred, float(np.linalg.norm(wc)), float(readout_amp[pred])


def dev_test_zm2(data: dict):
    records = data["records"]
    c_cnt = Counter(r["country"] for r in records if r["country"] is not None)
    top8 = [c for c, _ in c_cnt.most_common(8)]
    top8_set = set(top8)
    c2i = {c: k for k, c in enumerate(top8)}
    print("\n=== DEV ZM2: Bistable LG Working-Context Latch over Real Z_math Distractors + Silence ===")
    for mname, Z_full in [("Z_L3", data["Z_L3"]), ("Z_HAAR", data["Z_HAAR"])]:
        accs = defaultdict(list)
        for seed in DEV_SEEDS:
            tr_idx, te_idx = make_stratified_split(records, seed, "country", top8_set, test_frac=0.50)
            _, _, W_ols, proj = fit_pca_and_ols(Z_full, records, tr_idx, top8, "country", dim=32, ridge=0.1)
            X_tr = proj(tr_idx)
            X_te = proj(te_idx)
            # Standardize drive scale strictly on train!
            raw_tr = X_tr @ W_ols
            mu_d = raw_tr.mean(axis=0, keepdims=True)
            sd_d = raw_tr.std(axis=0, keepdims=True) + 1e-6

            def drive_vec(x_row: np.ndarray) -> np.ndarray:
                z_sc = (x_row @ W_ols - mu_d[0]) / sd_d[0]
                # Positive semantic drive push into sensory layer
                return 0.75 * np.maximum(0.0, z_sc)

            # Group held-out test indices by country to draw genuine OTHER-country distractors
            te_by_c = defaultdict(list)
            for pos, idx in enumerate(te_idx):
                te_by_c[c2i[records[idx]["country"]]].append(pos)

            rng_trials = np.random.default_rng(seed + 2000)
            n_trials = min(200, len(te_idx))
            trial_targets = rng_trials.choice(len(te_idx), size=n_trials, replace=False)

            seg_steps = np.array([80, 70, 70, 70, 120], dtype=np.int64)  # Cue (4tu), 3 real distractors (3.5tu each), silent delay (6tu)
            h_latch, h_pass, h_zero, h_ceil = [], [], [], []
            for ti, tpos in enumerate(trial_targets):
                c_true = c2i[records[te_idx[tpos]]["country"]]
                other_cs = [c for c in range(8) if c != c_true and len(te_by_c[c]) > 0]
                dist_cs = rng_trials.choice(other_cs, size=3, replace=False)
                d_seq = np.zeros((5, 8), dtype=np.float64)
                d_seq[0] = drive_vec(X_te[tpos])
                for k_d, dc in enumerate(dist_cs):
                    dpos = int(rng_trials.choice(te_by_c[int(dc)]))
                    d_seq[1 + k_d] = drive_vec(X_te[dpos])
                # d_seq[4] is zeros (silent gap, obs OFF!)

                # Identical RNG seed per trial for paired causal comparison!
                p_l, _, _ = run_wc_trial(d_seq, seg_steps, wc_mode=1, mid_delay_zero=False, rng=np.random.default_rng(seed * 10000 + ti))
                p_p, _, _ = run_wc_trial(d_seq, seg_steps, wc_mode=0, mid_delay_zero=False, rng=np.random.default_rng(seed * 10000 + ti))
                p_z, _, _ = run_wc_trial(d_seq, seg_steps, wc_mode=1, mid_delay_zero=True, rng=np.random.default_rng(seed * 10000 + ti))
                # Immediate readout ceiling (no distractors, no delay)
                p_c, _, _ = run_wc_trial(d_seq[:1], seg_steps[:1], wc_mode=1, mid_delay_zero=False, rng=np.random.default_rng(seed * 10000 + ti))
                h_latch.append(float(p_l == c_true))
                h_pass.append(float(p_p == c_true))
                h_zero.append(float(p_z == c_true))
                h_ceil.append(float(p_c == c_true))
            accs["latch"].append(np.mean(h_latch))
            accs["passive"].append(np.mean(h_pass))
            accs["wczero"].append(np.mean(h_zero))
            accs["ceil"].append(np.mean(h_ceil))
        print(f"  [{mname}] Latch_ON={np.mean(accs['latch']):.4f} | Passive={np.mean(accs['passive']):.4f} | MidDelay_WCZero={np.mean(accs['wczero']):.4f} | ImmediateCeil={np.mean(accs['ceil']):.4f}")


if __name__ == "__main__":
    t0 = time.perf_counter()
    data = load_real_wikidata_zmath()
    print(f"Loaded {len(data['records'])} unique Wikidata entities in {time.perf_counter()-t0:.2f}s")
    dev_test_zm1(data)
    dev_test_zm2(data)
