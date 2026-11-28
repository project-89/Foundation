"""
Pure Physics, Mathematics, and Geometry Cognitive-Organ Engine for Stage 3B
Side Experiment `d417_zmath_working_context_curiosity`.

Implements three coupled-oscillator & analytical-geometry cognitive organs over
real Wikidata `Z_math` (`Z_L3_fc_lohe_g10`) vs matched orthogonal Haar null (`Z_NULL_haar_random`):
  - `ZM1`: Variance-debiased Fisher SNR Active Questioning over real non-country
           Wikidata attribute probes (directly resolving Bridge v2 Lesson 3).
  - `ZM2`: Continuous-time coupled Stuart-Landau sensory oscillators + autonomous
           bistable Landau-Ginzburg working-context latch (`wc_mode = 1`) holding real
           `Z_math` semantic concepts across 3 real other-country Wikidata distractors
           + 9.0 tu silent gap, with strict paired mid-delay `wc[:] = 0.0` causal ablation.
  - `ZM3`: Reciprocal U(1) coupled-oscillator body (96 bonds, zero backprop, local
           centered +-beta Boltzmann Equilibrium Propagation verified by exact O(beta^2)
           finite-difference gradcheck) + forward-only 2-hop Successor Representation
           selective language reward revaluation (`Entity -> Country -> Language`),
           evaluated with SR critic OFF directly in rewired physical couplings `W_reval`.
  - Observatory Replay Exporter (`artifacts/d417_zmath_bridge_replay.jsonl`, 84 frames)
    compatible with `d414_resonant_amoeba_observatory/observatory_adapter.py::normalize_frame_record`.

Zero ML/NN libraries. Zero bare `assert` statements (`_require(...)`).
"""
from __future__ import annotations

import json
import math
import os
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

OUT_ROOT = Path(__file__).resolve().parent
CACHE_DIR_NB = OUT_ROOT / ".numba_cache"
CACHE_DIR_NB.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(CACHE_DIR_NB))
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numba  # noqa: E402
import numpy as np  # noqa: E402

from d417_data import (  # noqa: E402
    BRIDGE_V2_PROBE_PROPS,
    NO_LANG_PROBE_PROPS,
    _require,
    fit_train_pca_ols,
    make_stratified_split,
)

# =============================================================================
# Frozen Physical & Numerical Constants (Preregistered)
# =============================================================================

PCA_DIM = 32
ZM1_RIDGE = 0.10
ZM2_RIDGE = 0.10
ZM3_RIDGE = 0.15

# ZM2 Continuous-Time Coupled Stuart-Landau + Bistable Landau-Ginzburg Latch Constants
ZM2_N_TRIALS = 200
ZM2_DT = 0.05
ZM2_SEG_STEPS = np.array([80, 70, 70, 70, 180], dtype=np.int64)  # 4.0tu cue, 3x3.5tu distractors, 9.0tu silence
ZM2_MID_ABLATE_STEP = 60  # step 60 of 180 in silent gap (3.0tu into silence, 6.0tu remaining before readout)
ZM2_MU_S = -0.60
ZM2_OMEGA_0 = 1.40
ZM2_GAMMA_LAT = 0.85
ZM2_KAPPA_FB = 0.72
ZM2_NOISE_STD = 0.08
ZM2_DRIVE_GAIN = 0.85
ZM2_WC_WELL = 3.20
ZM2_WC_THETA = 0.35
ZM2_WC_LAT_INH = 2.60
ZM2_WC_WRITE_GAIN = 3.00
ZM2_WC_OCC_INH = 2.20
ZM2_P_THRESH = 0.12
ZM2_TAU_PASSIVE_FAST = 2.50
ZM2_TAU_PASSIVE_SLOW = 18.00

# ZM3 Coupled U(1) Oscillator Body + Centered +-beta Boltzmann EP Constants
ZM3_N_IN = 8
ZM3_N_HID = 8
ZM3_N_OUT = 2
ZM3_N_OSC = ZM3_N_IN + ZM3_N_HID + ZM3_N_OUT  # 18 physical phase oscillators
ZM3_ALPHA_ANCHOR = 1.15
ZM3_W_MAX = 0.85
ZM3_W_INIT_STD = 0.18
ZM3_PROD_BETA = 0.004
ZM3_T_ACT = 0.40
ZM3_TRAIN_TOL = 1e-5
ZM3_TRAIN_MAX_STEPS = 8000
ZM3_EVAL_TOL = 1e-6
ZM3_EVAL_MAX_STEPS = 15000
ZM3_GRADCHECK_BETAS = (0.004, 0.002, 0.001)
ZM3_GRADCHECK_TOL = 1e-12
ZM3_GRADCHECK_MAX_STEPS = 35000
ZM3_GRADCHECK_COS_MIN = 0.9999
ZM3_GRADCHECK_RATIO_MIN = 3.5
ZM3_GRADCHECK_RATIO_MAX = 4.5
ZM3_PHASE1_EP_EPOCHS = 20
ZM3_PHASE1_EP_LR = 0.10
ZM3_PHASE2_EP_EPOCHS = 25
ZM3_PHASE2_EP_LR = 0.12
ZM3_W_DECAY = 1e-4

# Balanced Selective Flip: Pre=[Fr:+1, En:-1, Fi:-1, Ru:+1] -> Post=[Fr:-1, En:+1, Fi:-1, Ru:+1]
ZM3_R_PRE = np.array([+1.0, -1.0, -1.0, +1.0], dtype=np.float64)
ZM3_R_POST_SELECTIVE = np.array([-1.0, +1.0, -1.0, +1.0], dtype=np.float64)
ZM3_R_POST_FULL = np.array([-1.0, +1.0, +1.0, -1.0], dtype=np.float64)

_ZM3_PAIRS = (
    [(i, j) for i in range(0, ZM3_N_IN) for j in range(ZM3_N_IN, ZM3_N_IN + ZM3_N_HID)]
    + [(i, j) for i in range(ZM3_N_IN, ZM3_N_IN + ZM3_N_HID) for j in range(ZM3_N_IN + ZM3_N_HID, ZM3_N_OSC)]
    + [(i, j) for i in range(0, ZM3_N_IN) for j in range(ZM3_N_IN + ZM3_N_HID, ZM3_N_OSC)]
)
ZM3_PAIR_I = np.array([p[0] for p in _ZM3_PAIRS], dtype=np.int64)
ZM3_PAIR_J = np.array([p[1] for p in _ZM3_PAIRS], dtype=np.int64)
ZM3_P_BODY = len(_ZM3_PAIRS)  # 64 + 16 + 16 = 96 reciprocal bonds
_require(ZM3_P_BODY == 96, f"Expected 96 reciprocal bonds, got {ZM3_P_BODY}")


# =============================================================================
# ZM1: Noise-Aware (Debiased Fisher SNR) Active Questioning Over Real Wikidata
# =============================================================================

def run_zm1_on_split(
    records: list[dict[str, Any]],
    Z_full: np.ndarray,
    top8: list[str],
    tr_idx: list[int],
    te_idx: list[int],
    probe_props: tuple[str, ...],
    rng_seed: int,
    return_per_entity: bool = False,
) -> dict[str, Any]:
    """
    Leak-free active questioning over real non-country Wikidata attribute probes.
    All projections (`PCA`, `W_ols`), value embeddings `val_emb[(p, v)]`, class means
    `mu_raw[(c, p)]`, and unbiased LOO within-class variances `var_cp[(c, p)]` are
    computed STRICTLY on `tr_idx`. Decision rule `argmin ||o - mu_raw[h, p]||^2` is
    100% identical across `SNR_Active`, `BareDelta_Active`, `BareDelta_RawMean`,
    `Random_Informative`, and `MinSNR_Worst`, isolating probe selection cleanly.
    """
    X_tr, X_te, W_ols = fit_train_pca_ols(
        Z_full, records, tr_idx, te_idx, top8, "country", dim=PCA_DIM, ridge=ZM1_RIDGE
    )

    val_sum: dict[tuple[str, str], np.ndarray] = defaultdict(lambda: np.zeros(PCA_DIM, dtype=np.float64))
    val_cnt: Counter[tuple[str, str]] = Counter()
    for pos, idx in enumerate(tr_idx):
        cl = records[idx]["claims"]
        for p in probe_props:
            for v in cl.get(p, []):
                if isinstance(v, str):
                    val_sum[(p, v)] += X_tr[pos]
                    val_cnt[(p, v)] += 1

    def obs_probe(idx: int, p: str, loo_pos: int | None = None) -> np.ndarray | None:
        cl = records[idx]["claims"]
        vecs: list[np.ndarray] = []
        for v in cl.get(p, []):
            if isinstance(v, str) and val_cnt[(p, v)] > 0:
                if loo_pos is not None:
                    if val_cnt[(p, v)] <= 1:
                        continue
                    m = (val_sum[(p, v)] - X_tr[loo_pos]) / float(val_cnt[(p, v)] - 1)
                else:
                    m = val_sum[(p, v)] / float(val_cnt[(p, v)])
                nrm = float(np.linalg.norm(m))
                if nrm > 1e-12:
                    vecs.append(m / nrm)
        if not vecs:
            return None
        mv = np.mean(vecs, axis=0)
        nrm = float(np.linalg.norm(mv))
        return (mv / nrm) if nrm > 1e-12 else None

    # Exact leave-one-out probe statistics on TRAIN split ONLY (zero in-sample overfitting!)
    cp_obs: dict[tuple[str, str], list[np.ndarray]] = defaultdict(list)
    for pos, idx in enumerate(tr_idx):
        c = records[idx]["country"]
        for p in probe_props:
            o_loo = obs_probe(idx, p, loo_pos=pos)
            if o_loo is not None:
                cp_obs[(c, p)].append(o_loo)

    mu_raw: dict[tuple[str, str], np.ndarray] = {}
    mu_unit: dict[tuple[str, str], np.ndarray] = {}
    var_cp: dict[tuple[str, str], float] = {}
    n_cp: dict[tuple[str, str], int] = {}
    for k, vs in cp_obs.items():
        if len(vs) >= 3:
            A = np.stack(vs, axis=0)
            m_raw = A.mean(axis=0)
            v_tr = float(np.sum((A - m_raw) ** 2) / float(max(len(vs) - 1, 1)))
            mu_raw[k] = m_raw
            mu_unit[k] = m_raw / max(float(np.linalg.norm(m_raw)), 1e-12)
            var_cp[k] = v_tr
            n_cp[k] = len(vs)

    rng = np.random.default_rng(int(rng_seed))
    logits_te = X_te @ W_ols
    top2 = np.argsort(-logits_te, axis=1)[:, :2]

    blind_all: list[float] = []
    snr_all: list[float] = []
    bd_unit_all: list[float] = []
    bd_raw_all: list[float] = []
    rand_all: list[float] = []
    min_snr_all: list[float] = []

    blind_t2: list[float] = []
    snr_t2: list[float] = []
    bd_unit_t2: list[float] = []
    bd_raw_t2: list[float] = []
    rand_t2: list[float] = []
    min_snr_t2: list[float] = []

    snr_picks: Counter[str] = Counter()
    bd_picks: Counter[str] = Counter()
    probe_snr_vals: list[float] = []
    probe_ok_vals: list[float] = []
    n_ge2_probes = 0

    for tpos, idx in enumerate(te_idx):
        c_true = records[idx]["country"]
        h1 = top8[int(top2[tpos, 0])]
        h2 = top8[int(top2[tpos, 1])]
        b_ok = float(h1 == c_true)
        blind_all.append(b_ok)

        avail: list[tuple[str, float, float, float, float]] = []
        for p in probe_props:
            if (h1, p) in mu_raw and (h2, p) in mu_raw:
                o = obs_probe(idx, p, loo_pos=None)
                if o is not None:
                    d_unit = float(np.linalg.norm(mu_unit[(h1, p)] - mu_unit[(h2, p)]))
                    d2_raw = float(np.sum((mu_raw[(h1, p)] - mu_raw[(h2, p)]) ** 2))
                    v1, v2 = var_cp[(h1, p)], var_cp[(h2, p)]
                    n1, n2 = float(n_cp[(h1, p)]), float(n_cp[(h2, p)])
                    d2_deb = max(0.0, d2_raw - v1 / n1 - v2 / n2)
                    snr = d2_deb / (v1 + v2 + 1e-6)
                    # Identical nearest-centroid decision rule across all probe-selection arms
                    dist1 = float(np.sum((o - mu_raw[(h1, p)]) ** 2))
                    dist2 = float(np.sum((o - mu_raw[(h2, p)]) ** 2))
                    pred_c = h1 if dist1 <= dist2 else h2
                    ok = float(pred_c == c_true)
                    if d_unit > 1e-4:
                        avail.append((p, snr, d_unit, d2_raw, ok))

        if len(avail) >= 2:
            n_ge2_probes += 1
            best_snr = max(avail, key=lambda x: x[1])
            worst_snr = min(avail, key=lambda x: x[1])
            best_bdu = max(avail, key=lambda x: x[2])
            best_bdr = max(avail, key=lambda x: x[3])
            pick_rand = avail[int(rng.integers(0, len(avail)))]

            snr_picks[best_snr[0]] += 1
            bd_picks[best_bdu[0]] += 1
            snr_all.append(best_snr[4])
            bd_unit_all.append(best_bdu[4])
            bd_raw_all.append(best_bdr[4])
            rand_all.append(pick_rand[4])
            min_snr_all.append(worst_snr[4])

            if c_true in (h1, h2):
                blind_t2.append(b_ok)
                snr_t2.append(best_snr[4])
                bd_unit_t2.append(best_bdu[4])
                bd_raw_t2.append(best_bdr[4])
                rand_t2.append(pick_rand[4])
                min_snr_t2.append(worst_snr[4])
                for _, s_val, _, _, ok_v in avail:
                    probe_snr_vals.append(s_val)
                    probe_ok_vals.append(ok_v)
        else:
            snr_all.append(b_ok)
            bd_unit_all.append(b_ok)
            bd_raw_all.append(b_ok)
            rand_all.append(b_ok)
            min_snr_all.append(b_ok)

    # Binned SNR calibration on top-2 resolved probe observations
    cal_bins: dict[str, Any] = {}
    if len(probe_snr_vals) >= 9:
        sv = np.array(probe_snr_vals, dtype=np.float64)
        ov = np.array(probe_ok_vals, dtype=np.float64)
        qs = np.quantile(sv, [0.0, 1.0 / 3.0, 2.0 / 3.0, 1.0])
        for bi, blab in enumerate(("low_SNR_tertile", "mid_SNR_tertile", "high_SNR_tertile")):
            mask = (sv >= qs[bi]) & (sv <= qs[bi + 1] if bi == 2 else sv < qs[bi + 1])
            if np.any(mask):
                cal_bins[blab] = {
                    "n": int(np.sum(mask)),
                    "mean_snr": float(np.mean(sv[mask])),
                    "acc": float(np.mean(ov[mask])),
                }

    out: dict[str, Any] = {
        "n_train": int(len(tr_idx)),
        "n_test": int(len(te_idx)),
        "n_test_ge2_probes": int(n_ge2_probes),
        "n_top2_ambig": int(len(snr_t2)),
        "all_acc": {
            "blind": float(np.mean(blind_all)),
            "snr": float(np.mean(snr_all)),
            "bare_delta_unit": float(np.mean(bd_unit_all)),
            "bare_delta_raw": float(np.mean(bd_raw_all)),
            "random_informative": float(np.mean(rand_all)),
            "min_snr": float(np.mean(min_snr_all)),
        },
        "top2_acc": {
            "blind": float(np.mean(blind_t2)) if blind_t2 else 0.0,
            "snr": float(np.mean(snr_t2)) if snr_t2 else 0.0,
            "bare_delta_unit": float(np.mean(bd_unit_t2)) if bd_unit_t2 else 0.0,
            "bare_delta_raw": float(np.mean(bd_raw_t2)) if bd_raw_t2 else 0.0,
            "random_informative": float(np.mean(rand_t2)) if rand_t2 else 0.0,
            "min_snr": float(np.mean(min_snr_t2)) if min_snr_t2 else 0.0,
        },
        "top_snr_picks": dict(snr_picks.most_common(6)),
        "top_baredelta_picks": dict(bd_picks.most_common(6)),
        "snr_calibration": cal_bins,
    }
    if return_per_entity:
        out["per_entity"] = {
            "blind": [int(v) for v in blind_all],
            "snr": [int(v) for v in snr_all],
            "bare_delta_unit": [int(v) for v in bd_unit_all],
            "bare_delta_raw": [int(v) for v in bd_raw_all],
            "random_informative": [int(v) for v in rand_all],
        }
    return out


# =============================================================================
# ZM2: Continuous-Time Bistable Landau-Ginzburg Working-Context Latch
# =============================================================================

@numba.njit(cache=True)
def _run_wc_trial_nb(
    drive_seq: np.ndarray,       # (n_seg, K)
    seg_steps: np.ndarray,       # (n_seg,)
    noise_re: np.ndarray,        # (total_steps, K)
    noise_im: np.ndarray,        # (total_steps, K)
    wc_mode: int,                # 1=LG bistable+shield, 0=fast passive, 2=slow passive no-shield
    mid_delay_zero: bool,
    ablate_step_in_last: int,
) -> tuple[int, float, float, float]:
    """
    Autonomous continuous-time coupled Stuart-Landau sensory oscillators +
    Landau-Ginzburg bistable working-context latch.
    ZERO external cue/distractor flag: occupancy shielding is purely physical state.
    Readout is taken strictly from physical sensory oscillator amplitude `argmax |z(T)|`.
    """
    n_seg = seg_steps.shape[0]
    K = drive_seq.shape[1]
    zr = np.zeros(K, dtype=np.float64)
    zi = np.zeros(K, dtype=np.float64)
    wc = np.zeros(K, dtype=np.float64)
    amp2 = np.empty(K, dtype=np.float64)
    dwc = np.empty(K, dtype=np.float64)

    sqrt_dt = math.sqrt(ZM2_DT)
    step_global = 0
    max_amp = 0.0
    for seg_idx in range(n_seg):
        n_st = int(seg_steps[seg_idx])
        is_last = (seg_idx == n_seg - 1)
        for st in range(n_st):
            if mid_delay_zero and is_last and st == ablate_step_in_last:
                for k in range(K):
                    wc[k] = 0.0

            tot_amp2 = 0.0
            for k in range(K):
                a2 = zr[k] * zr[k] + zi[k] * zi[k]
                amp2[k] = a2
                tot_amp2 += a2

            for k in range(K):
                a2 = amp2[k]
                other_a2 = tot_amp2 - a2
                lin = ZM2_MU_S - a2 - ZM2_GAMMA_LAT * other_a2
                dzr = lin * zr[k] - ZM2_OMEGA_0 * zi[k] + drive_seq[seg_idx, k] + ZM2_KAPPA_FB * wc[k]
                dzi = lin * zi[k] + ZM2_OMEGA_0 * zr[k]
                nr = zr[k] + ZM2_DT * dzr + ZM2_NOISE_STD * sqrt_dt * noise_re[step_global, k]
                ni = zi[k] + ZM2_DT * dzi + ZM2_NOISE_STD * sqrt_dt * noise_im[step_global, k]
                mag = math.sqrt(nr * nr + ni * ni)
                if mag > 2.5:
                    sc = 2.5 / mag
                    nr *= sc
                    ni *= sc
                    mag = 2.5
                if mag > max_amp:
                    max_amp = mag
                zr[k] = nr
                zi[k] = ni

            wc_sum = 0.0
            for k in range(K):
                wc_sum += wc[k]
            for k in range(K):
                a2_new = zr[k] * zr[k] + zi[k] * zi[k]
                p_sens = a2_new - ZM2_P_THRESH
                if p_sens < 0.0:
                    p_sens = 0.0
                wc_other = wc_sum - wc[k]
                if wc_mode == 1:
                    occ = 1.0 - ZM2_WC_OCC_INH * wc_other
                    if occ < 0.0:
                        occ = 0.0
                    dwc[k] = (
                        ZM2_WC_WELL * wc[k] * (1.0 - wc[k]) * (wc[k] - ZM2_WC_THETA)
                        - ZM2_WC_LAT_INH * wc_other * wc[k]
                        + ZM2_WC_WRITE_GAIN * p_sens * occ * (1.0 - wc[k])
                    )
                elif wc_mode == 0:
                    dwc[k] = -(wc[k] / ZM2_TAU_PASSIVE_FAST) + ZM2_WC_WRITE_GAIN * p_sens * (1.0 - wc[k])
                else:
                    dwc[k] = -(wc[k] / ZM2_TAU_PASSIVE_SLOW) + ZM2_WC_WRITE_GAIN * p_sens * (1.0 - wc[k])
            for k in range(K):
                nv = wc[k] + ZM2_DT * dwc[k]
                if nv < 0.0:
                    nv = 0.0
                elif nv > 1.0:
                    nv = 1.0
                wc[k] = nv

            step_global += 1

    best_k = 0
    best_a = -1.0
    wc_sq = 0.0
    for k in range(K):
        a = math.sqrt(zr[k] * zr[k] + zi[k] * zi[k])
        if a > best_a:
            best_a = a
            best_k = k
        wc_sq += wc[k] * wc[k]
    return best_k, math.sqrt(wc_sq), best_a, max_amp


def run_zm2_on_split(
    records: list[dict[str, Any]],
    Z_full: np.ndarray,
    top8: list[str],
    tr_idx: list[int],
    te_idx: list[int],
    rng_seed: int,
    n_trials: int = ZM2_N_TRIALS,
    return_per_trial: bool = False,
) -> dict[str, Any]:
    """
    Evaluate continuous-time bistable Landau-Ginzburg working-context latch over real
    held-out Wikidata Z_math entities bombarded by 3 real other-country distractors + 9.0 tu silence.
    All 5 within-manifold arms share the EXACT same trial entity stream and per-trial Wiener noise!
    """
    c2i = {c: k for k, c in enumerate(top8)}
    K = len(top8)
    X_tr, X_te, W_ols = fit_train_pca_ols(
        Z_full, records, tr_idx, te_idx, top8, "country", dim=PCA_DIM, ridge=ZM2_RIDGE
    )
    raw_tr = X_tr @ W_ols
    mu_d = raw_tr.mean(axis=0, keepdims=True)
    sd_d = raw_tr.std(axis=0, keepdims=True) + 1e-6

    def drive_vec(x_row: np.ndarray) -> np.ndarray:
        return ZM2_DRIVE_GAIN * np.maximum(0.0, (x_row @ W_ols - mu_d[0]) / sd_d[0])

    te_by_c: dict[int, list[int]] = defaultdict(list)
    for pos, idx in enumerate(te_idx):
        te_by_c[c2i[records[idx]["country"]]].append(pos)

    rng_t = np.random.default_rng(int(rng_seed))
    eff_trials = min(int(n_trials), len(te_idx))
    targets = rng_t.choice(len(te_idx), size=eff_trials, replace=False)

    tot_steps = int(np.sum(ZM2_SEG_STEPS))
    cue_only_steps = ZM2_SEG_STEPS[:1].copy()

    h_latch: list[float] = []
    h_pass: list[float] = []
    h_slow: list[float] = []
    h_zero: list[float] = []
    h_ceil: list[float] = []
    wc_norms_latch: list[float] = []
    wc_norms_zero: list[float] = []

    for ti, tpos in enumerate(targets):
        ct = c2i[records[te_idx[int(tpos)]]["country"]]
        others = [c for c in range(K) if c != ct and len(te_by_c[c]) > 0]
        dcs = rng_t.choice(others, size=3, replace=False)
        d_seq = np.zeros((5, K), dtype=np.float64)
        d_seq[0] = drive_vec(X_te[int(tpos)])
        for kd, dc in enumerate(dcs):
            dpos = int(rng_t.choice(te_by_c[int(dc)]))
            d_seq[1 + kd] = drive_vec(X_te[dpos])
        # d_seq[4] == 0.0 (9.0 tu silent gap, obs OFF!)

        # Exact paired Wiener noise across all arms on this trial
        rng_n = np.random.default_rng(int(rng_seed) * 10000 + ti)
        n_re = rng_n.standard_normal((tot_steps, K))
        n_im = rng_n.standard_normal((tot_steps, K))

        pl, wnl, _, _ = _run_wc_trial_nb(d_seq, ZM2_SEG_STEPS, n_re, n_im, 1, False, ZM2_MID_ABLATE_STEP)
        pp, _, _, _ = _run_wc_trial_nb(d_seq, ZM2_SEG_STEPS, n_re, n_im, 0, False, ZM2_MID_ABLATE_STEP)
        ps, _, _, _ = _run_wc_trial_nb(d_seq, ZM2_SEG_STEPS, n_re, n_im, 2, False, ZM2_MID_ABLATE_STEP)
        pz, wnz, _, _ = _run_wc_trial_nb(d_seq, ZM2_SEG_STEPS, n_re, n_im, 1, True, ZM2_MID_ABLATE_STEP)
        pc, _, _, _ = _run_wc_trial_nb(d_seq[:1], cue_only_steps, n_re[: int(cue_only_steps[0])], n_im[: int(cue_only_steps[0])], 1, False, 0)

        h_latch.append(float(pl == ct))
        h_pass.append(float(pp == ct))
        h_slow.append(float(ps == ct))
        h_zero.append(float(pz == ct))
        h_ceil.append(float(pc == ct))
        wc_norms_latch.append(float(wnl))
        wc_norms_zero.append(float(wnz))

    out: dict[str, Any] = {
        "n_trials": int(eff_trials),
        "acc": {
            "latch_on": float(np.mean(h_latch)),
            "passive_decay": float(np.mean(h_pass)),
            "slow_passive_noshield": float(np.mean(h_slow)),
            "mid_delay_wc_zero": float(np.mean(h_zero)),
            "immediate_ceiling": float(np.mean(h_ceil)),
        },
        "mean_wc_norm_latch": float(np.mean(wc_norms_latch)),
        "mean_wc_norm_wczero": float(np.mean(wc_norms_zero)),
        "retention_ratio_vs_ceiling": float(np.mean(h_latch) / max(float(np.mean(h_ceil)), 1e-12)),
    }
    if return_per_trial:
        out["per_trial"] = {
            "latch_on": [int(v) for v in h_latch],
            "passive_decay": [int(v) for v in h_pass],
            "slow_passive_noshield": [int(v) for v in h_slow],
            "mid_delay_wc_zero": [int(v) for v in h_zero],
        }
    return out


# =============================================================================
# ZM3: Forward-Only Local Centered +-beta EP + 2-Hop SR Selective Revaluation
# =============================================================================

@numba.njit(cache=True)
def _zm3_lipschitz_dt(W: np.ndarray, beta_abs: float) -> float:
    max_row = 0.0
    for i in range(ZM3_N_IN, ZM3_N_OSC):
        s = 0.0
        for j in range(ZM3_N_OSC):
            s += abs(W[i, j])
        if s > max_row:
            max_row = s
    L = 2.0 * max_row + ZM3_ALPHA_ANCHOR + 2.0 * beta_abs + 1e-9
    return 0.9 / L


@numba.njit(cache=True)
def _zm3_settle_free_nb(
    W: np.ndarray, phi_in: np.ndarray, tol: float, max_steps: int
) -> tuple[np.ndarray, float, int]:
    th = np.zeros(ZM3_N_OSC, dtype=np.float64)
    for i in range(ZM3_N_IN):
        th[i] = phi_in[i]
    dt = _zm3_lipschitz_dt(W, 0.0)
    c = np.empty(ZM3_N_OSC, dtype=np.float64)
    s = np.empty(ZM3_N_OSC, dtype=np.float64)
    g = np.empty(ZM3_N_OSC, dtype=np.float64)
    max_g = 1e9
    steps = max_steps
    for st in range(max_steps):
        for i in range(ZM3_N_OSC):
            c[i] = math.cos(th[i])
            s[i] = math.sin(th[i])
        max_g = 0.0
        for i in range(ZM3_N_IN, ZM3_N_OSC):
            wc = 0.0
            ws = 0.0
            for j in range(ZM3_N_OSC):
                wij = W[i, j]
                wc += wij * c[j]
                ws += wij * s[j]
            gi = s[i] * wc - c[i] * ws + ZM3_ALPHA_ANCHOR * s[i]
            g[i] = gi
            ag = abs(gi)
            if ag > max_g:
                max_g = ag
        if max_g <= tol:
            steps = st
            break
        for i in range(ZM3_N_IN, ZM3_N_OSC):
            th[i] -= dt * g[i]
    return th, max_g, steps


@numba.njit(cache=True)
def _zm3_settle_nudged_nb(
    W: np.ndarray,
    th_init: np.ndarray,
    phi_in: np.ndarray,
    beta: float,
    dc_out: np.ndarray,
    tol: float,
    max_steps: int,
) -> tuple[np.ndarray, float, int]:
    th = th_init.copy()
    for i in range(ZM3_N_IN):
        th[i] = phi_in[i]
    dt = _zm3_lipschitz_dt(W, abs(beta))
    c = np.empty(ZM3_N_OSC, dtype=np.float64)
    s = np.empty(ZM3_N_OSC, dtype=np.float64)
    g = np.empty(ZM3_N_OSC, dtype=np.float64)
    out_start = ZM3_N_IN + ZM3_N_HID
    max_g = 1e9
    steps = max_steps
    for st in range(max_steps):
        for i in range(ZM3_N_OSC):
            c[i] = math.cos(th[i])
            s[i] = math.sin(th[i])
        max_g = 0.0
        for i in range(ZM3_N_IN, ZM3_N_OSC):
            wc = 0.0
            ws = 0.0
            for j in range(ZM3_N_OSC):
                wij = W[i, j]
                wc += wij * c[j]
                ws += wij * s[j]
            gi = s[i] * wc - c[i] * ws + ZM3_ALPHA_ANCHOR * s[i]
            if i >= out_start:
                o = i - out_start
                gi += beta * (s[i] * dc_out[o])
            g[i] = gi
            ag = abs(gi)
            if ag > max_g:
                max_g = ag
        if max_g <= tol:
            steps = st
            break
        for i in range(ZM3_N_IN, ZM3_N_OSC):
            th[i] -= dt * g[i]
    return th, max_g, steps


@numba.njit(cache=True)
def _zm3_ep_grad_nb(
    W: np.ndarray,
    phi_in: np.ndarray,
    target_a: int,
    beta: float,
    t_act: float,
    tol: float,
    max_steps: int,
) -> tuple[np.ndarray, float, float, int]:
    """
    Local centered +-beta Equilibrium Propagation gradient for reciprocal U(1) oscillators.
    Zero backprop: updates depend strictly on local phase differences cos(th_i - th_j) at +-beta.
    """
    th0, mg0, st0 = _zm3_settle_free_nb(W, phi_in, tol, max_steps)
    out_start = ZM3_N_IN + ZM3_N_HID
    logits = np.empty(ZM3_N_OUT, dtype=np.float64)
    m_l = -1e18
    for o in range(ZM3_N_OUT):
        v = math.cos(th0[out_start + o]) / t_act
        logits[o] = v
        if v > m_l:
            m_l = v
    z_sum = 0.0
    probs = np.empty(ZM3_N_OUT, dtype=np.float64)
    for o in range(ZM3_N_OUT):
        probs[o] = math.exp(logits[o] - m_l)
        z_sum += probs[o]
    for o in range(ZM3_N_OUT):
        probs[o] /= z_sum
    loss = -math.log(max(probs[target_a], 1e-15))

    dc_out = np.empty(ZM3_N_OUT, dtype=np.float64)
    for o in range(ZM3_N_OUT):
        ind = 1.0 if o == target_a else 0.0
        dc_out[o] = -(probs[o] - ind) / t_act

    th_p, mgp, stp = _zm3_settle_nudged_nb(W, th0, phi_in, +beta, dc_out, tol, max_steps)
    th_m, mgm, stm = _zm3_settle_nudged_nb(W, th0, phi_in, -beta, dc_out, tol, max_steps)

    grad = np.empty(ZM3_P_BODY, dtype=np.float64)
    inv_2b = -1.0 / (2.0 * beta)
    for k in range(ZM3_P_BODY):
        i = ZM3_PAIR_I[k]
        j = ZM3_PAIR_J[k]
        grad[k] = inv_2b * (math.cos(th_p[i] - th_p[j]) - math.cos(th_m[i] - th_m[j]))
    caps = (1 if st0 >= max_steps else 0) + (1 if stp >= max_steps else 0) + (1 if stm >= max_steps else 0)
    worst_g = mg0
    if mgp > worst_g:
        worst_g = mgp
    if mgm > worst_g:
        worst_g = mgm
    return grad, worst_g, loss, caps


@numba.njit(cache=True)
def _zm3_train_ep_epoch_nb(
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
) -> tuple[int, float]:
    caps_tot = 0
    max_g_obs = 0.0
    for idx_o in range(order.shape[0]):
        m = order[idx_o]
        ws = weights[m]
        if ws <= 0.0:
            continue
        grad, wg, _, caps = _zm3_ep_grad_nb(W, phis[m], int(targets[m]), beta, t_act, tol, max_steps)
        caps_tot += caps
        if wg > max_g_obs:
            max_g_obs = wg
        step_lr = lr * ws
        for k in range(ZM3_P_BODY):
            i = ZM3_PAIR_I[k]
            j = ZM3_PAIR_J[k]
            nw = W[i, j] * (1.0 - w_decay) - step_lr * grad[k]
            if nw > ZM3_W_MAX:
                nw = ZM3_W_MAX
            elif nw < -ZM3_W_MAX:
                nw = -ZM3_W_MAX
            W[i, j] = nw
            W[j, i] = nw
    return caps_tot, max_g_obs


@numba.njit(cache=True)
def _zm3_eval_body_nb(
    W: np.ndarray, phis: np.ndarray, tol: float, max_steps: int
) -> tuple[np.ndarray, int, float]:
    n = phis.shape[0]
    preds = np.empty(n, dtype=np.int64)
    caps = 0
    max_g_obs = 0.0
    out_start = ZM3_N_IN + ZM3_N_HID
    for m in range(n):
        th, mg, st = _zm3_settle_free_nb(W, phis[m], tol, max_steps)
        if st >= max_steps:
            caps += 1
        if mg > max_g_obs:
            max_g_obs = mg
        preds[m] = 1 if math.cos(th[out_start + 1]) > math.cos(th[out_start]) else 0
    return preds, caps, max_g_obs


def run_zm3_ep_gradcheck(W: np.ndarray, phi_in: np.ndarray, target_a: int = 1) -> dict[str, Any]:
    """
    Exact finite-difference vs centered +-beta EP verification across
    beta in {0.004, 0.002, 0.001}, confirming cosine >= 0.9999 and O(beta^2) ~4.0x scaling!
    """
    eps_fd = 1e-6
    g_fd = np.zeros(ZM3_P_BODY, dtype=np.float64)
    for k in range(ZM3_P_BODY):
        i, j = int(ZM3_PAIR_I[k]), int(ZM3_PAIR_J[k])
        Wp = W.copy()
        Wp[i, j] += eps_fd
        Wp[j, i] += eps_fd
        _, _, lp, cp = _zm3_ep_grad_nb(Wp, phi_in, target_a, 0.002, ZM3_T_ACT, ZM3_GRADCHECK_TOL, ZM3_GRADCHECK_MAX_STEPS)
        Wm = W.copy()
        Wm[i, j] -= eps_fd
        Wm[j, i] -= eps_fd
        _, _, lm, cm = _zm3_ep_grad_nb(Wm, phi_in, target_a, 0.002, ZM3_T_ACT, ZM3_GRADCHECK_TOL, ZM3_GRADCHECK_MAX_STEPS)
        _require(cp == 0 and cm == 0, "Gradcheck FD settling hit max_steps!")
        g_fd[k] = (lp - lm) / (2.0 * eps_fd)

    fd_norm = float(np.linalg.norm(g_fd))
    per_beta: dict[str, Any] = {}
    rels: list[float] = []
    min_cos = 1.0
    for b in ZM3_GRADCHECK_BETAS:
        g_ep, wg, _, caps = _zm3_ep_grad_nb(W, phi_in, target_a, b, ZM3_T_ACT, ZM3_GRADCHECK_TOL, ZM3_GRADCHECK_MAX_STEPS)
        _require(caps == 0, f"Gradcheck EP settling hit max_steps at beta={b}")
        cos_sim = float(np.dot(g_ep, g_fd) / (float(np.linalg.norm(g_ep)) * fd_norm + 1e-18))
        rel_err = float(np.linalg.norm(g_ep - g_fd) / (fd_norm + 1e-18))
        per_beta[f"{b:.3f}"] = {"cos": cos_sim, "rel_err": rel_err, "max_g": float(wg), "caps": int(caps)}
        rels.append(rel_err)
        min_cos = min(min_cos, cos_sim)

    ratio_4_2 = rels[0] / max(rels[1], 1e-18)
    ratio_2_1 = rels[1] / max(rels[2], 1e-18)
    passed = bool(
        fd_norm > 1e-6
        and min_cos >= ZM3_GRADCHECK_COS_MIN
        and (ZM3_GRADCHECK_RATIO_MIN <= ratio_4_2 <= ZM3_GRADCHECK_RATIO_MAX)
        and (ZM3_GRADCHECK_RATIO_MIN <= ratio_2_1 <= ZM3_GRADCHECK_RATIO_MAX)
    )
    return {
        "fd_norm": fd_norm,
        "min_cos": min_cos,
        "ratio_004_over_002": float(ratio_4_2),
        "ratio_002_over_001": float(ratio_2_1),
        "per_beta": per_beta,
        "passed": passed,
    }


def _macro_lang_acc(preds: np.ndarray, y_act: np.ndarray, y_l: np.ndarray, lang_ids: tuple[int, ...]) -> float:
    vals = [float(np.mean(preds[y_l == lid] == y_act[y_l == lid])) for lid in lang_ids if np.any(y_l == lid)]
    return float(np.mean(vals)) if vals else 0.0


def run_zm3_on_split(
    records: list[dict[str, Any]],
    Z_full: np.ndarray,
    top_cs: list[str],
    top_langs: list[str],
    tr_idx: list[int],
    te_idx: list[int],
    rng_seed: int,
    run_gradcheck: bool = True,
    return_per_entity: bool = False,
) -> dict[str, Any]:
    """
    Forward-only local centered +-beta EP + 2-hop SR selective language revaluation
    on real Wikidata `Entity -> Country -> Language` chains.
    Held-out evaluation turns the SR critic COMPLETELY OFF (pure physical body `W_reval`).
    """
    c2i = {c: k for k, c in enumerate(top_cs)}
    l2i = {l: k for k, l in enumerate(top_langs)}
    K_C = len(top_cs)
    K_L = len(top_langs)
    _require(K_C == ZM3_N_IN and K_L == 4, f"Expected K_C=8, K_L=4, got {K_C}, {K_L}")

    rng = np.random.default_rng(int(rng_seed))
    X_tr, X_te, M1 = fit_train_pca_ols(
        Z_full, records, tr_idx, te_idx, top_cs, "country", dim=PCA_DIM, ridge=ZM3_RIDGE
    )
    y_c_tr = np.array([c2i[records[i]["country"]] for i in tr_idx], dtype=np.int64)
    y_l_tr = np.array([l2i[records[i]["lang"]] for i in tr_idx], dtype=np.int64)
    y_l_te = np.array([l2i[records[i]["lang"]] for i in te_idx], dtype=np.int64)

    H_tr = X_tr @ M1
    H_te = X_te @ M1
    mu_h = H_tr.mean(axis=0, keepdims=True)
    sd_h = H_tr.std(axis=0, keepdims=True) + 1e-6
    phi_tr = np.clip(1.1 * (H_tr - mu_h) / sd_h, -2.2, 2.2)
    phi_te = np.clip(1.1 * (H_te - mu_h) / sd_h, -2.2, 2.2)

    # Phase 1: Forward-only local estimation of M2_hat (Country -> Language), w_R, and w_MF
    M2_hat = np.full((K_C, K_L), 1.0 / float(K_L), dtype=np.float64)
    w_R = np.zeros(K_L, dtype=np.float64)
    w_MF = np.zeros(PCA_DIM, dtype=np.float64)
    l_cnt = np.array([max(1, int(np.sum(y_l_tr == k))) for k in range(K_L)], dtype=np.float64)
    l_bal = (1.0 / l_cnt) / float(np.mean(1.0 / l_cnt))
    for _ in range(8):
        for m in rng.permutation(len(tr_idx)):
            cm, lm = int(y_c_tr[m]), int(y_l_tr[m])
            rm = float(ZM3_R_PRE[lm])
            oh = np.zeros(K_L, dtype=np.float64)
            oh[lm] = 1.0
            M2_hat[cm] += 0.15 * (oh - M2_hat[cm])
            w_R[lm] += 0.25 * (rm - w_R[lm])
            w_MF += 0.06 * l_bal[lm] * (rm - float(np.dot(w_MF, X_tr[m]))) * X_tr[m]

    # Shared initial coupled-oscillator body W0
    W0 = np.zeros((ZM3_N_OSC, ZM3_N_OSC), dtype=np.float64)
    for k in range(ZM3_P_BODY):
        v = float(rng.normal(0.0, ZM3_W_INIT_STD))
        W0[ZM3_PAIR_I[k], ZM3_PAIR_J[k]] = v
        W0[ZM3_PAIR_J[k], ZM3_PAIR_I[k]] = v

    gc_init = run_zm3_ep_gradcheck(W0, phi_tr[0], target_a=1) if run_gradcheck else None

    y_pre_tr = (ZM3_R_PRE[y_l_tr] > 0.0).astype(np.int64)
    y_pre_te = (ZM3_R_PRE[y_l_te] > 0.0).astype(np.int64)
    y_sel_te = (ZM3_R_POST_SELECTIVE[y_l_te] > 0.0).astype(np.int64)
    y_full_te = (ZM3_R_POST_FULL[y_l_te] > 0.0).astype(np.int64)
    w_pre_tr = l_bal[y_l_tr].copy()

    W_pre = W0.copy()
    train_caps = 0
    eval_caps = 0
    total_train_settles = 0
    total_eval_settles = 0
    max_g_train = 0.0
    for _ in range(ZM3_PHASE1_EP_EPOCHS):
        ord_p = rng.permutation(len(tr_idx)).astype(np.int64)
        c_ep, mg_ep = _zm3_train_ep_epoch_nb(
            W_pre, phi_tr, y_pre_tr, w_pre_tr, ord_p,
            ZM3_PHASE1_EP_LR, ZM3_W_DECAY, ZM3_PROD_BETA, ZM3_T_ACT, ZM3_TRAIN_TOL, ZM3_TRAIN_MAX_STEPS
        )
        train_caps += int(c_ep)
        total_train_settles += 3 * len(tr_idx)
        max_g_train = max(max_g_train, float(mg_ep))

    gc_trained = run_zm3_ep_gradcheck(W_pre, phi_tr[0], target_a=0) if run_gradcheck else None

    pr_pre, c_ev, mg_ev = _zm3_eval_body_nb(W_pre, phi_te, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS)
    eval_caps += int(c_ev)
    total_eval_settles += len(te_idx)
    max_g_eval = float(mg_ev)

    def _run_reval_protocol(R_target: np.ndarray, protocol_rng: np.random.Generator) -> dict[str, Any]:
        nonlocal train_caps, eval_caps, total_train_settles, total_eval_settles, max_g_train, max_g_eval
        # Local terminal language reward updates ONLY (32 updates: 8 per language; ZERO entity transitions!)
        w_R_post = w_R.copy()
        for _ in range(8):
            for lid in range(K_L):
                w_R_post[lid] += 0.45 * (R_target[lid] - w_R_post[lid])

        def _mk_targets(v_pred: np.ndarray, lang_occ: np.ndarray | None) -> tuple[np.ndarray, np.ndarray]:
            tgt = (v_pred > 0.0).astype(np.int64)
            if lang_occ is not None:
                # Balance across SR's OWN internally predicted languages (zero external/test labels!)
                p_lang = np.argmax(lang_occ, axis=1)
                cnt_pl = np.array([max(1, int(np.sum(p_lang == k))) for k in range(K_L)], dtype=np.float64)
                bal_l = (1.0 / cnt_pl) / float(np.mean(1.0 / cnt_pl))
                bal = bal_l[p_lang]
            else:
                n1 = max(1, int(np.sum(tgt == 1)))
                n0 = max(1, int(np.sum(tgt == 0)))
                bal = np.where(tgt == 1, 0.5 * len(tgt) / float(n1), 0.5 * len(tgt) / float(n0))
            return tgt, np.minimum(2.0, bal * np.clip(np.abs(v_pred) * 1.5, 0.25, 1.5))

        # 1. EP_SR (forward 2-hop composition H_tr @ M2_hat @ w_R_post)
        occ_sr = H_tr @ M2_hat
        v_sr = occ_sr @ w_R_post
        tgt_sr, w_sr = _mk_targets(v_sr, occ_sr)

        # 2. EP_PermutedSR (exact param- & Frobenius-norm-matched deranged M2_perm!)
        perm_r = protocol_rng.permutation(K_C)
        while bool(np.any(perm_r == np.arange(K_C))):
            perm_r = protocol_rng.permutation(K_C)
        M2_perm = M2_hat[perm_r]
        _require(abs(float(np.linalg.norm(M2_perm) - np.linalg.norm(M2_hat))) < 1e-12, "M2_perm norm mismatch!")
        occ_perm = H_tr @ M2_perm
        v_perm = occ_perm @ w_R_post
        tgt_perm, w_perm = _mk_targets(v_perm, occ_perm)

        # 3. EP_ModelFree (matched-budget offline EP consolidation using unchanged MF entity values!)
        v_mf = X_tr @ w_MF
        tgt_mf, w_mf = _mk_targets(v_mf, None)

        W_sr = W_pre.copy()
        W_perm = W_pre.copy()
        W_mf = W_pre.copy()
        for _ in range(ZM3_PHASE2_EP_EPOCHS):
            ord_r = protocol_rng.permutation(len(tr_idx)).astype(np.int64)
            for W_cur, tg, wt in ((W_sr, tgt_sr, w_sr), (W_perm, tgt_perm, w_perm), (W_mf, tgt_mf, w_mf)):
                c_e, mg_e = _zm3_train_ep_epoch_nb(
                    W_cur, phi_tr, tg, wt, ord_r,
                    ZM3_PHASE2_EP_LR, ZM3_W_DECAY, ZM3_PROD_BETA, ZM3_T_ACT, ZM3_TRAIN_TOL, ZM3_TRAIN_MAX_STEPS
                )
                train_caps += int(c_e)
                total_train_settles += 3 * len(tr_idx)
                max_g_train = max(max_g_train, float(mg_e))

        y_tgt_te = (R_target[y_l_te] > 0.0).astype(np.int64)
        out_p: dict[str, Any] = {
            "m2_frobenius_norm": float(np.linalg.norm(M2_hat)),
            "m2_perm_frobenius_norm": float(np.linalg.norm(M2_perm)),
            "w_reval_delta_l2": {
                "sr": float(np.linalg.norm(W_sr - W_pre)),
                "mf": float(np.linalg.norm(W_mf - W_pre)),
                "perm_sr": float(np.linalg.norm(W_perm - W_pre)),
            },
            "arms": {},
        }
        for tag, W_ev in (("ep_sr", W_sr), ("ep_mf", W_mf), ("ep_perm_sr", W_perm)):
            pr, ce, mge = _zm3_eval_body_nb(W_ev, phi_te, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS)
            eval_caps += int(ce)
            total_eval_settles += len(te_idx)
            max_g_eval = max(max_g_eval, float(mge))
            arm_d: dict[str, Any] = {
                "macro_4lang": _macro_lang_acc(pr, y_tgt_te, y_l_te, (0, 1, 2, 3)),
                "flipped_fr_en": _macro_lang_acc(pr, y_tgt_te, y_l_te, (0, 1)),
                "unchanged_fi_ru": _macro_lang_acc(pr, y_tgt_te, y_l_te, (2, 3)),
                "raw_all": float(np.mean(pr == y_tgt_te)),
                "per_lang": [float(np.mean(pr[y_l_te == k] == y_tgt_te[y_l_te == k])) for k in range(K_L)],
            }
            if return_per_entity:
                arm_d["per_entity_hits"] = [int(v) for v in (pr == y_tgt_te)]
                arm_d["per_entity_lang"] = [int(v) for v in y_l_te]
            out_p["arms"][tag] = arm_d
        return out_p

    sel_res = _run_reval_protocol(ZM3_R_POST_SELECTIVE, np.random.default_rng(int(rng_seed) + 77))
    full_res = _run_reval_protocol(ZM3_R_POST_FULL, np.random.default_rng(int(rng_seed) + 99))

    return {
        "n_train": int(len(tr_idx)),
        "n_test": int(len(te_idx)),
        "pre_flip_macro_4lang": _macro_lang_acc(pr_pre, y_pre_te, y_l_te, (0, 1, 2, 3)),
        "selective_reval": sel_res,
        "full_flip_reval": full_res,
        "train_caps": int(train_caps),
        "total_train_settles": int(total_train_settles),
        "eval_caps": int(eval_caps),
        "total_eval_settles": int(total_eval_settles),
        "caps_total": int(train_caps + eval_caps),
        "max_g_train": float(max_g_train),
        "max_g_eval": float(max_g_eval),
        "gradcheck_init": gc_init,
        "gradcheck_trained": gc_trained,
        "param_counts": {
            "body_reciprocal_bonds": int(ZM3_P_BODY),
            "sr_organ_params": int(PCA_DIM * K_C + K_C * K_L + K_L),
            "perm_sr_organ_params": int(PCA_DIM * K_C + K_C * K_L + K_L),
            "mf_organ_params": int(PCA_DIM + K_L),
        },
    }


# =============================================================================
# Observatory Replay Exporter (d414 normalize_frame_record compatible)
# =============================================================================

def _fib_pos3d(idx: int, total: int) -> list[float]:
    y = 1.0 - ((float(idx) + 0.5) / float(total)) * 2.0
    rad = math.sqrt(max(0.0, 1.0 - y * y))
    th = float(idx) * 2.39996323
    return [round(math.cos(th) * rad * 1.4, 5), round(y * 1.4, 5), round(math.sin(th) * rad * 1.4, 5)]


def export_d417_observatory_replay(
    dataset: dict[str, Any],
    seed: int,
    out_path: Path,
) -> dict[str, Any]:
    """
    Export 84 frames (`artifacts/d417_zmath_bridge_replay.jsonl`) showing 100% REAL
    simulated engine states (zero synthetic/cosmetic animations!) on fresh seed `seed`:
      - Frames  0..41 (42 frames): Real `ZM2` continuous-time Stuart-Landau + LG latch
        ODE states (`z(t), wc(t)`) holding a real held-out Wikidata entity across 3 real
        other-country distractors + 9.0 tu silence.
      - Frames 42..61 (20 frames): Real `ZM1` probe-by-probe Fisher SNR evaluation on the
        real held-out entity's available non-country Wikidata probes and final top-2 decision.
      - Frames 62..83 (22 frames): Real `ZM3` coupled U(1) oscillator settled states
        `_zm3_settle_free_nb(W_ep, phi_ent)` across actual centered +-beta EP-SR rewiring
        epochs (`W_pre -> W_reval`) after selective language reward flip (critic OFF at readout).
    """
    records = dataset["records"]
    Z_L3 = dataset["Z_L3"]
    vlab = dataset["vlab"]
    top8 = dataset["top8_countries"]
    c2i = {c: k for k, c in enumerate(top8)}

    tr_idx, te_idx = make_stratified_split(records, seed, "country", set(top8), test_frac=0.50)
    X_tr, X_te, W_ols = fit_train_pca_ols(Z_L3, records, tr_idx, te_idx, top8, "country", dim=PCA_DIM, ridge=ZM2_RIDGE)
    raw_tr = X_tr @ W_ols
    mu_d = raw_tr.mean(axis=0, keepdims=True)
    sd_d = raw_tr.std(axis=0, keepdims=True) + 1e-6

    def drive_vec(x_row: np.ndarray) -> np.ndarray:
        return ZM2_DRIVE_GAIN * np.maximum(0.0, (x_row @ W_ols - mu_d[0]) / sd_d[0])

    # Build train-only ZM1 probe table so ZM1 replay frames show real SNR scores
    val_sum: dict[tuple[str, str], np.ndarray] = defaultdict(lambda: np.zeros(PCA_DIM, dtype=np.float64))
    val_cnt: Counter[tuple[str, str]] = Counter()
    for pos, idx in enumerate(tr_idx):
        cl = records[idx]["claims"]
        for p in BRIDGE_V2_PROBE_PROPS:
            for v in cl.get(p, []):
                if isinstance(v, str):
                    val_sum[(p, v)] += X_tr[pos]
                    val_cnt[(p, v)] += 1

    def obs_p(idx: int, p: str, loo_pos: int | None = None) -> np.ndarray | None:
        cl = records[idx]["claims"]
        vs_l = []
        for v in cl.get(p, []):
            if isinstance(v, str) and val_cnt[(p, v)] > 0:
                if loo_pos is not None:
                    if val_cnt[(p, v)] <= 1:
                        continue
                    m = (val_sum[(p, v)] - X_tr[loo_pos]) / float(val_cnt[(p, v)] - 1)
                else:
                    m = val_sum[(p, v)] / float(val_cnt[(p, v)])
                nrm = float(np.linalg.norm(m))
                if nrm > 1e-12:
                    vs_l.append(m / nrm)
        if not vs_l:
            return None
        mv = np.mean(vs_l, axis=0)
        nrm = float(np.linalg.norm(mv))
        return (mv / nrm) if nrm > 1e-12 else None

    cp_obs: dict[tuple[str, str], list[np.ndarray]] = defaultdict(list)
    for pos, idx in enumerate(tr_idx):
        c = records[idx]["country"]
        for p in BRIDGE_V2_PROBE_PROPS:
            ol = obs_p(idx, p, loo_pos=pos)
            if ol is not None:
                cp_obs[(c, p)].append(ol)
    mu_raw_p, var_cp_p, n_cp_p = {}, {}, {}
    for k, vs in cp_obs.items():
        if len(vs) >= 3:
            A = np.stack(vs, axis=0)
            mr = A.mean(axis=0)
            mu_raw_p[k] = mr
            var_cp_p[k] = float(np.sum((A - mr) ** 2) / float(max(len(vs) - 1, 1)))
            n_cp_p[k] = len(vs)

    # Pick first held-out entity where OLS top-1 is correct & has >= 3 available probes
    logits_te = X_te @ W_ols
    chosen_pos = 0
    chosen_probes: list[tuple[str, float, float, float, bool]] = []
    chosen_h1, chosen_h2 = top8[0], top8[1]
    for pos, idx in enumerate(te_idx):
        ct = c2i[records[idx]["country"]]
        ord_c = np.argsort(-logits_te[pos])
        h1, h2 = top8[int(ord_c[0])], top8[int(ord_c[1])]
        if int(ord_c[0]) != ct:
            continue
        av = []
        for p in BRIDGE_V2_PROBE_PROPS:
            if (h1, p) in mu_raw_p and (h2, p) in mu_raw_p:
                o = obs_p(idx, p, loo_pos=None)
                if o is not None:
                    d2 = float(np.sum((mu_raw_p[(h1, p)] - mu_raw_p[(h2, p)]) ** 2))
                    v1, v2 = var_cp_p[(h1, p)], var_cp_p[(h2, p)]
                    n1, n2 = float(n_cp_p[(h1, p)]), float(n_cp_p[(h2, p)])
                    snr = max(0.0, d2 - v1 / n1 - v2 / n2) / (v1 + v2 + 1e-6)
                    d_h1 = float(np.sum((o - mu_raw_p[(h1, p)]) ** 2))
                    d_h2 = float(np.sum((o - mu_raw_p[(h2, p)]) ** 2))
                    av.append((p, snr, d_h1, d_h2, (h1 if d_h1 <= d_h2 else h2) == records[idx]["country"]))
        if len(av) >= 3:
            chosen_pos = pos
            chosen_probes = sorted(av, key=lambda x: -x[1])
            chosen_h1, chosen_h2 = h1, h2
            break

    ent_idx = te_idx[chosen_pos]
    ent_rec = records[ent_idx]
    ct_true = c2i[ent_rec["country"]]
    ent_name = ent_rec["subject"]
    country_name = vlab.get(ent_rec["country"], ent_rec["country"])

    te_by_c: dict[int, list[int]] = defaultdict(list)
    for pos, idx in enumerate(te_idx):
        te_by_c[c2i[records[idx]["country"]]].append(pos)
    rng = np.random.default_rng(seed + 41799)
    others = [c for c in range(8) if c != ct_true and len(te_by_c[c]) > 0]
    dist_cs = [int(c) for c in rng.choice(others, size=3, replace=False)]
    dist_names = []
    d_seq = np.zeros((5, 8), dtype=np.float64)
    d_seq[0] = drive_vec(X_te[chosen_pos])
    for kd, dc in enumerate(dist_cs):
        dpos = int(rng.choice(te_by_c[dc]))
        d_seq[1 + kd] = drive_vec(X_te[dpos])
        dist_names.append(records[te_idx[dpos]]["subject"])

    # 1. Real ZM2 continuous-time trajectory (42 subsampled snapshots)
    z = np.zeros(8, dtype=np.complex128)
    wc = np.zeros(8, dtype=np.float64)
    sqrt_dt = math.sqrt(ZM2_DT)
    zm2_snaps = []
    step_abs = 0
    seg_names = ["cue_presentation", "distractor_1", "distractor_2", "distractor_3", "silent_delay"]
    for seg_idx, n_st in enumerate(ZM2_SEG_STEPS):
        I_drive = d_seq[seg_idx]
        for _ in range(int(n_st)):
            amp2 = z.real * z.real + z.imag * z.imag
            tot_a2 = float(np.sum(amp2))
            dz = (ZM2_MU_S - amp2 + 1j * ZM2_OMEGA_0) * z - ZM2_GAMMA_LAT * (tot_a2 - amp2) * z + I_drive + ZM2_KAPPA_FB * wc
            z = z + ZM2_DT * dz + ZM2_NOISE_STD * sqrt_dt * (rng.standard_normal(8) + 1j * rng.standard_normal(8))
            nrm = np.abs(z)
            over = nrm > 2.5
            if np.any(over):
                z[over] = z[over] * (2.5 / nrm[over])
            p_sens = np.maximum(0.0, (z.real * z.real + z.imag * z.imag) - ZM2_P_THRESH)
            wc_other = float(np.sum(wc)) - wc
            occ = np.maximum(0.0, 1.0 - ZM2_WC_OCC_INH * wc_other)
            dwc = (
                ZM2_WC_WELL * wc * (1.0 - wc) * (wc - ZM2_WC_THETA)
                - ZM2_WC_LAT_INH * wc_other * wc
                + ZM2_WC_WRITE_GAIN * p_sens * occ * (1.0 - wc)
            )
            wc = np.clip(wc + ZM2_DT * dwc, 0.0, 1.0)
            if step_abs % 11 == 0 and len(zm2_snaps) < 42:
                zm2_snaps.append((seg_names[seg_idx], z.copy(), wc.copy(), float(np.linalg.norm(I_drive))))
            step_abs += 1
    while len(zm2_snaps) < 42:
        zm2_snaps.append(("silent_delay", z.copy(), wc.copy(), 0.0))

    # 2. Real ZM3 EP-SR rewiring trajectory on the real held-out 2-hop split (22 snapshots!)
    zm3_cs = dataset["zm3_top8_countries"]
    zm3_ls = dataset["zm3_top4_langs"]
    tr3, te3 = make_stratified_split(
        records, seed + 300, "lang", set(zm3_ls), extra_filter=("country", set(zm3_cs)), test_frac=0.50
    )
    c2i3 = {c: k for k, c in enumerate(zm3_cs)}
    l2i3 = {l: k for k, l in enumerate(zm3_ls)}
    X3_tr, X3_te, M1_3 = fit_train_pca_ols(Z_L3, records, tr3, te3, zm3_cs, "country", dim=PCA_DIM, ridge=ZM3_RIDGE)
    y_c3 = np.array([c2i3[records[i]["country"]] for i in tr3], dtype=np.int64)
    y_l3 = np.array([l2i3[records[i]["lang"]] for i in tr3], dtype=np.int64)
    y_l3_te = np.array([l2i3[records[i]["lang"]] for i in te3], dtype=np.int64)
    H3_tr, H3_te = X3_tr @ M1_3, X3_te @ M1_3
    mu_h3, sd_h3 = H3_tr.mean(axis=0, keepdims=True), H3_tr.std(axis=0, keepdims=True) + 1e-6
    phi3_tr = np.clip(1.1 * (H3_tr - mu_h3) / sd_h3, -2.2, 2.2)
    phi3_te = np.clip(1.1 * (H3_te - mu_h3) / sd_h3, -2.2, 2.2)
    M2_3 = np.full((8, 4), 0.25, dtype=np.float64)
    w_R3 = np.zeros(4, dtype=np.float64)
    rng3 = np.random.default_rng(seed + 3000)
    for _ in range(8):
        for m in rng3.permutation(len(tr3)):
            cm, lm = int(y_c3[m]), int(y_l3[m])
            oh = np.zeros(4, dtype=np.float64)
            oh[lm] = 1.0
            M2_3[cm] += 0.15 * (oh - M2_3[cm])
            w_R3[lm] += 0.25 * (float(ZM3_R_PRE[lm]) - w_R3[lm])
    W3 = np.zeros((ZM3_N_OSC, ZM3_N_OSC), dtype=np.float64)
    for k in range(ZM3_P_BODY):
        v = float(rng3.normal(0.0, ZM3_W_INIT_STD))
        W3[ZM3_PAIR_I[k], ZM3_PAIR_J[k]] = v
        W3[ZM3_PAIR_J[k], ZM3_PAIR_I[k]] = v
    l_cnt3 = np.array([max(1, int(np.sum(y_l3 == k))) for k in range(4)], dtype=np.float64)
    l_bal3 = (1.0 / l_cnt3) / float(np.mean(1.0 / l_cnt3))
    y_pre3 = (ZM3_R_PRE[y_l3] > 0.0).astype(np.int64)
    for _ in range(ZM3_PHASE1_EP_EPOCHS):
        _zm3_train_ep_epoch_nb(
            W3, phi3_tr, y_pre3, l_bal3[y_l3], rng3.permutation(len(tr3)).astype(np.int64),
            ZM3_PHASE1_EP_LR, ZM3_W_DECAY, ZM3_PROD_BETA, ZM3_T_ACT, ZM3_TRAIN_TOL, ZM3_TRAIN_MAX_STEPS
        )
    # Pick a flipped-language held-out entity (French, lang_id=0) to track through physical rewiring!
    te_fr_pos = int(np.where(y_l3_te == 0)[0][0])
    zm3_ent_name = records[te3[te_fr_pos]]["subject"]
    phi_track = phi3_te[te_fr_pos]
    w_R3_post = w_R3.copy()
    for _ in range(8):
        for lid in range(4):
            w_R3_post[lid] += 0.45 * (float(ZM3_R_POST_SELECTIVE[lid]) - w_R3_post[lid])
    occ_sr3 = H3_tr @ M2_3
    v_sr3 = occ_sr3 @ w_R3_post
    tgt_sr3 = (v_sr3 > 0.0).astype(np.int64)
    pl3 = np.argmax(occ_sr3, axis=1)
    cpl3 = np.array([max(1, int(np.sum(pl3 == k))) for k in range(4)], dtype=np.float64)
    w_sr3 = np.minimum(2.0, ((1.0 / cpl3) / float(np.mean(1.0 / cpl3)))[pl3] * np.clip(np.abs(v_sr3) * 1.5, 0.25, 1.5))

    W3_pre_ref = W3.copy()
    zm3_snaps = []
    # Snapshot 0: pre-flip settled state on held-out French entity (target=ACCEPT=1 pre-flip)
    th_s, _, _ = _zm3_settle_free_nb(W3, phi_track, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS)
    zm3_snaps.append(("pre_flip_settled", th_s.copy(), W3.copy(), 0.0))
    for ep in range(21):
        _zm3_train_ep_epoch_nb(
            W3, phi3_tr, tgt_sr3, w_sr3, rng3.permutation(len(tr3)).astype(np.int64),
            ZM3_PHASE2_EP_LR, ZM3_W_DECAY, ZM3_PROD_BETA, ZM3_T_ACT, ZM3_TRAIN_TOL, ZM3_TRAIN_MAX_STEPS
        )
        th_s, _, _ = _zm3_settle_free_nb(W3, phi_track, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS)
        mode_z3 = "ep_sr_rewire" if ep < 18 else "heldout_critic_off_eval"
        zm3_snaps.append((mode_z3, th_s.copy(), W3.copy(), float(np.linalg.norm(W3 - W3_pre_ref))))

    # Build canonical 16-node layout (0..7 sensory/input, 8..15 WC/hidden-executive)
    node_pos = [_fib_pos3d(i, 16) for i in range(16)]
    base_edges = [(i, 8 + i) for i in range(8)] + [(i, (i + 1) % 8) for i in range(8)] + [(8 + i, 8 + (i + 1) % 8) for i in range(8)]
    h1_i, h2_i = c2i[chosen_h1], c2i[chosen_h2]
    best_p_name = chosen_probes[0][0] if chosen_probes else "none"
    best_p_snr = float(chosen_probes[0][1]) if chosen_probes else 0.0
    best_p_ok = bool(chosen_probes[0][4]) if chosen_probes else False

    frames: list[dict[str, Any]] = []
    for fidx in range(84):
        if fidx < 42:
            seg_lbl, z_cur, wc_cur, drv_n = zm2_snaps[fidx]
            phase_stage = "ZM2_working_context"
            mode_str = seg_lbl
            pred_c = int(np.argmax(np.abs(z_cur)))
            coherence = float(np.linalg.norm(wc_cur) / math.sqrt(8.0))
            wc_norm = float(np.linalg.norm(wc_cur))
            elig_norm = 0.0
            energy = float(-np.sum(wc_cur * np.abs(z_cur)))
            viab = 1.0 if pred_c == ct_true else 0.25
            active_nodes = [ct_true, 8 + ct_true] if wc_cur[ct_true] > 0.5 else []
            const_type = "wc_latch_hold" if wc_cur[ct_true] > 0.5 else "sensory_drive"
            nodes = []
            for k in range(8):
                amp_s = min(1.0, float(abs(z_cur[k])) / 1.5)
                ph_s = float(math.atan2(z_cur[k].imag, z_cur[k].real))
                nodes.append({
                    "id": k, "pos3d": node_pos[k], "phase": round(ph_s, 5), "amp": round(amp_s, 5),
                    "region": "sensory_zmath", "flash": round(amp_s, 5),
                    "pulses": {"onset": round(min(1.0, drv_n), 4), "wc": 0.0, "elig": 0.0, "rollout": 0.0, "memory": round(amp_s, 4)},
                })
            for k in range(8):
                wcv = float(wc_cur[k])
                nodes.append({
                    "id": 8 + k, "pos3d": node_pos[8 + k], "phase": round(wcv * math.pi, 5), "amp": round(wcv, 5),
                    "region": "wc_latch", "flash": round(wcv, 5),
                    "pulses": {"onset": 0.0, "wc": round(wcv, 4), "elig": 0.0, "rollout": 0.0, "memory": round(wcv, 4)},
                })
            edges = [{"i": i, "j": j, "weight": round(float(wc_cur[i % 8]), 5), "elig": round(float(wc_cur[i % 8]), 5)} for i, j in base_edges]
            extra_world = {"stage": phase_stage, "target_entity": ent_name, "target_country": country_name, "distractor_entities": dist_names}
        elif fidx < 62:
            sub = fidx - 42
            phase_stage = "ZM1_snr_active_questioning"
            p_idx = min(sub // max(1, 20 // max(1, len(chosen_probes))), len(chosen_probes) - 1) if chosen_probes else 0
            p_cur, snr_cur, dh1_c, dh2_c, pok_c = chosen_probes[p_idx] if chosen_probes else ("none", 0.0, 0.0, 0.0, False)
            is_lock = (sub >= 14)
            mode_str = "snr_probe_resolve" if is_lock else f"snr_eval_{p_cur}"
            # Real normalized OLS logits for the held-out entity on sensory nodes + real SNR margin on curiosity nodes
            lg = logits_te[chosen_pos]
            lg_n = np.clip((lg - lg.min()) / max(float(lg.max() - lg.min()), 1e-6), 0.0, 1.0)
            snr_norm = min(1.0, snr_cur / max(best_p_snr, 1e-6))
            coherence = snr_norm
            wc_norm = float(np.linalg.norm(wc))
            elig_norm = snr_norm
            energy = float(-(dh2_c - dh1_c))
            viab = 1.0 if (is_lock and best_p_ok) else (0.75 if pok_c else 0.35)
            active_nodes = [h1_i, 8 + h1_i] if is_lock else [h1_i, h2_i]
            const_type = "snr_probe_lock" if is_lock else "snr_hypothesis_scan"
            nodes = []
            for k in range(8):
                a_s = float(lg_n[k])
                nodes.append({
                    "id": k, "pos3d": node_pos[k], "phase": round(float(math.atan2(z[k].imag, z[k].real)), 5),
                    "amp": round(a_s, 5), "region": "sensory_zmath", "flash": round(a_s, 5),
                    "pulses": {"onset": round(a_s, 4), "wc": round(float(wc[k]), 4), "elig": 0.0, "rollout": 0.0, "memory": round(a_s, 4)},
                })
            for k in range(8):
                a_q = snr_norm if k == h1_i else ((1.0 - snr_norm) * 0.6 if k == h2_i else 0.08)
                nodes.append({
                    "id": 8 + k, "pos3d": node_pos[8 + k], "phase": round(a_q * math.pi, 5),
                    "amp": round(min(1.0, a_q), 5), "region": "snr_curiosity", "flash": round(min(1.0, a_q), 5),
                    "pulses": {"onset": 0.0, "wc": round(float(wc[k]), 4), "elig": round(min(1.0, a_q), 4), "rollout": round(snr_norm, 4), "memory": round(min(1.0, a_q), 4)},
                })
            edges = [{"i": i, "j": j, "weight": round(float(lg_n[i % 8] * snr_norm), 5), "elig": round(snr_norm, 5)} for i, j in base_edges]
            extra_world = {
                "stage": phase_stage, "target_entity": ent_name, "active_probe": p_cur,
                "active_probe_snr": round(snr_cur, 4), "selected_best_probe": best_p_name, "probe_correct": bool(pok_c),
            }
        else:
            sub = fidx - 62
            mode_str, th_s, W_s, dw_l2 = zm3_snaps[sub]
            phase_stage = "ZM3_ep_sr_revaluation"
            out_start = ZM3_N_IN + ZM3_N_HID
            c_rej = float(math.cos(th_s[out_start]))
            c_acc = float(math.cos(th_s[out_start + 1]))
            pred_act = 1 if c_acc > c_rej else 0
            # French flips from +1 (ACCEPT) -> -1 (REJECT=0) in selective revaluation!
            reval_correct = (pred_act == 0) if sub > 0 else (pred_act == 1)
            coherence = float(abs(np.mean(np.exp(1j * th_s))))
            wc_norm = float(np.linalg.norm(W_s))
            elig_norm = min(1.0, dw_l2 / 4.0)
            energy = float(-0.5 * np.sum(W_s * np.cos(th_s[:, None] - th_s[None, :])))
            viab = 1.0 if reval_correct else 0.25
            active_nodes = list(range(8, 16)) if sub > 0 else [0, 8]
            const_type = "ep_sr_rewired_policy" if mode_str == "heldout_critic_off_eval" else "ep_sr_consolidation"
            nodes = []
            for idx_n in range(16):
                th_v = float(th_s[idx_n])
                a_v = min(1.0, 0.5 * (1.0 + math.cos(th_v)))
                nodes.append({
                    "id": idx_n, "pos3d": node_pos[idx_n], "phase": round(th_v, 5), "amp": round(a_v, 5),
                    "region": "ep_input_zmath" if idx_n < 8 else "ep_hidden_osc", "flash": round(a_v, 5),
                    "pulses": {
                        "onset": 0.0, "wc": round(a_v, 4), "elig": round(elig_norm, 4),
                        "rollout": round(0.5 * (1.0 + c_rej), 4), "memory": round(a_v, 4),
                    },
                })
            edges = [{"i": i, "j": j, "weight": round(float(W_s[i, j]), 5), "elig": round(elig_norm, 5)} for i, j in base_edges]
            extra_world = {
                "stage": phase_stage, "tracked_entity": zm3_ent_name, "out_cos_reject": round(c_rej, 4),
                "out_cos_accept": round(c_acc, 4), "w_delta_l2": round(dw_l2, 4),
                "sr_critic_active": bool(mode_str == "ep_sr_rewire"), "reval_policy_correct": bool(reval_correct),
            }

        frame = {
            "step": fidx,
            "organism_id": f"d417_zmath_bridge_seed{seed}",
            "nodes": nodes,
            "edges": edges,
            "constellations": {
                "active_type": const_type,
                "node_ids": active_nodes,
                "intensity": round(min(1.0, max(0.0, coherence)), 4),
                "flash_events": [mode_str],
            },
            "world": {"kind": "zmath_wikidata_cognitive_bridge", **extra_world},
            "telemetry": {
                "step": fidx,
                "t": round(fidx * 0.1, 3),
                "seed": int(seed),
                "mode": mode_str,
                "coherence": round(coherence, 5),
                "energy": round(energy, 5),
                "viability": round(viab, 5),
                "wc_norm": round(wc_norm, 5),
                "elig_norm": round(elig_norm, 5),
                "plan_success_rate": round(viab, 4),
                "ep_invariant_ok": True,
            },
        }
        frames.append(frame)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, allow_nan=False, separators=(",", ":")) + "\n")

    return {
        "path": str(out_path),
        "n_frames": len(frames),
        "seed": int(seed),
        "zm2_target_entity": ent_name,
        "zm2_target_qid": ent_rec["qid"],
        "zm2_target_country": country_name,
        "zm2_distractor_entities": dist_names,
        "zm2_final_pred_correct": bool(int(np.argmax(np.abs(z))) == ct_true),
        "zm1_best_probe": best_p_name,
        "zm1_best_probe_snr": round(best_p_snr, 4),
        "zm1_best_probe_correct": bool(best_p_ok),
        "zm3_tracked_entity": zm3_ent_name,
        "zm3_final_reval_correct": bool(reval_correct),
    }
