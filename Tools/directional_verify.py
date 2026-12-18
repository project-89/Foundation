"""Independent SciPy energy, directional-shell, HB-trajectory, phase-resolved NP-trajectory,
and 8-move step-decomposition verifier for the Rung 31 directional-shell study.
"""
import numpy as np
from scipy.special import i0e, i1e

from check_collective_return import align
from contact_panel import require
from test_capacity_model import WEIGHT, scipy_log_i0, scipy_opt_k, scipy_vmin

TOL = 1e-8
HB_WEIGHT = 22.0
HB_R = 6.0
R_CAP = 12.0
N_SWEEPS = 64
MID_SWEEP = 31


def ca_radius(bb):
    ca = np.asarray(bb, float)[:, 1, :]
    c = ca - ca.mean(axis=0, keepdims=True)
    return float(np.sqrt(np.mean(np.sum(c * c, axis=1))))


def shape_metrics(bb, ref):
    """Return (rmsd, size_normalized_Ds, rg, abs_rg_err) verifying exact scale identity."""
    x = np.asarray(bb, float)
    r = ca_radius(x)
    r0 = ca_radius(ref)
    actual = float(align(x, ref))
    normalized = float(align(x * (r0 / r), ref))
    require(abs(actual * actual - (r - r0) ** 2 - (r / r0) * normalized * normalized) < 1e-7,
            "scale identity")
    return actual, normalized, r, abs(r - r0)


def site_n_local(sites, n_res):
    res_i = np.array([int(z[0]) for z in sites], dtype=int)
    return np.minimum(2, res_i) + np.minimum(2, (n_res - 1) - res_i)


def r_sat_from_s(n_local, s_iso):
    nl = np.asarray(n_local, float)
    s = np.asarray(s_iso, float)
    H = R_CAP - nl
    return nl + (H * s) / (H + s)


def _scipy_r0(k):
    k = np.asarray(k, float)
    return i1e(k) / i0e(k)


def dir_site_terms_scipy(site_law, polar_scale, b_active, r_sat, I, k):
    """Independent vectorized SciPy recomputation of (polar, v_eq, site_lag)."""
    b = np.asarray(b_active, float)
    r = np.asarray(r_sat, float)
    I = np.asarray(I, float)
    k = np.asarray(k, float)
    c = np.minimum(b, I)
    polar = WEIGHT * float(polar_scale) * (b - c)
    if site_law == 0:  # DSITE_POLAR_ONLY
        return polar.sum(axis=-1), np.zeros(b.shape[:-1], float), np.zeros(b.shape[:-1], float)
    # DSITE_SAT_CLR (Arm 12 historical bridge; polar_scale == 1.0)
    vmin_c = scipy_vmin(c, r)
    vk = k * k / r - c * scipy_log_i0(k)
    v_eq = WEIGHT * vmin_c
    lag = WEIGHT * (vk - vmin_c)
    return polar.sum(axis=-1), v_eq.sum(axis=-1), lag.sum(axis=-1)


def replay_hb_scipy(hb_mode, hb_touched, hb_untouched, hb_eq0):
    """Independently replay all nh backbone H-bond edges across all 64 sweeps in SciPy.

    hb_touched rows (15 cols):
      [edge_idx, donor_i, acceptor_j, c0, c_post0..7, k0, k_mid, k_end]
    Returns:
      (eq_shift_pair(8,2), lag_pair(8,2), mid_shift, mid_lag, mid_eq,
       end_shift, end_lag, end_eq, errs)
    """
    n_unt = int(hb_untouched["n_untouched"])
    arr = np.asarray(hb_touched, float).reshape(-1, 15) if len(hb_touched) else np.zeros((0, 15), float)
    c_seq = arr[:, 3:12]  # (m, 9): [c0, c_post0..7]
    k0_rec = arr[:, 12]
    kmid_rec = arr[:, 13]
    kend_rec = arr[:, 14]

    hb_eq_seq = np.array([
        float(HB_WEIGHT * np.sum(scipy_vmin(c_seq[:, j], np.full(len(arr), HB_R)))) if len(arr) else 0.0
        for j in range(9)
    ])
    err_hb_eq0 = abs(hb_eq_seq[0] - float(hb_eq0))

    if hb_mode in (0, 1):  # HB_HELD or HB_EQ
        eq_shift_pair = (
            np.zeros((8, 2), float)
            if hb_mode == 0
            else (np.stack((hb_eq_seq[:-1], hb_eq_seq[1:]), axis=1) - hb_eq_seq[0])
        )
        lag_pair = np.zeros((8, 2), float)
        k0_exp = scipy_opt_k(c_seq[:, 0], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kmid_exp = scipy_opt_k(c_seq[:, 4], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kend_exp = scipy_opt_k(c_seq[:, 8], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        errs = dict(
            hb_eq0=err_hb_eq0,
            hb_k0=float(np.max(np.abs(k0_exp - k0_rec))) if len(arr) else 0.0,
            hb_kmid=float(np.max(np.abs(kmid_exp - kmid_rec))) if len(arr) else 0.0,
            hb_kend=float(np.max(np.abs(kend_exp - kend_rec))) if len(arr) else 0.0,
            hb_k0_unt=abs(float(hb_untouched["k0_untouched"]) - 0.0),
            hb_kmid_unt=abs(float(hb_untouched["k_mid_untouched"]) - 0.0),
            hb_kend_unt=abs(float(hb_untouched["k_end_untouched"]) - 0.0),
        )
        mid_sh = 0.0 if hb_mode == 0 else float(hb_eq_seq[4] - hb_eq_seq[0])
        end_sh = 0.0 if hb_mode == 0 else float(hb_eq_seq[8] - hb_eq_seq[0])
        return eq_shift_pair, lag_pair, mid_sh, 0.0, float(hb_eq_seq[4]), end_sh, 0.0, float(hb_eq_seq[8]), errs

    # HB_FIXED (2) or HB_LIVE (3): 8 warm r=6 updates from K*(0.88, 6)
    k_high = float(scipy_opt_k(np.array([0.88]), np.array([HB_R]))[0])
    k_t = np.full(len(arr), k_high, dtype=float)
    k_u = k_high
    c0 = c_seq[:, 0]
    for _ in range(8):
        if len(arr):
            k_t = k_t + c0 * _scipy_r0(k_t) - k_t / 3.0
        k_u *= 2.0 / 3.0

    err_k0 = float(np.max(np.abs(k_t - k0_rec))) if len(arr) else 0.0
    err_k0_u = abs(k_u - float(hb_untouched["k0_untouched"]))

    eq_shift_pair = np.zeros((8, 2), float)
    lag_pair = np.zeros((8, 2), float)

    def hb_total(c_vec, k_vec, k_unt):
        quad = HB_WEIGHT * (n_unt * (k_unt * k_unt) + (float(np.sum(k_vec * k_vec)) if len(k_vec) else 0.0)) / HB_R
        lin = -HB_WEIGHT * float(np.sum(c_vec * scipy_log_i0(k_vec))) if len(k_vec) else 0.0
        return quad + lin

    cur_idx = 0
    err_kmid = err_kmid_u = mid_lag = 0.0
    for s in range(N_SWEEPS):
        if s % 8 == 3:
            slot = s // 8
            tot_pre = hb_total(c_seq[:, cur_idx], k_t, k_u)
            eq_shift_pair[slot, 0] = hb_eq_seq[cur_idx] - hb_eq_seq[0]
            lag_pair[slot, 0] = tot_pre - hb_eq_seq[cur_idx]
            cur_idx = slot + 1
            tot_post = hb_total(c_seq[:, cur_idx], k_t, k_u)
            eq_shift_pair[slot, 1] = hb_eq_seq[cur_idx] - hb_eq_seq[0]
            lag_pair[slot, 1] = tot_post - hb_eq_seq[cur_idx]
        if hb_mode == 3:
            if len(arr):
                k_t = k_t + c_seq[:, cur_idx] * _scipy_r0(k_t) - k_t / 3.0
            k_u *= 2.0 / 3.0
        if s == MID_SWEEP:
            err_kmid = float(np.max(np.abs(k_t - kmid_rec))) if len(arr) else 0.0
            err_kmid_u = abs(k_u - float(hb_untouched["k_mid_untouched"]))
            mid_lag = float(hb_total(c_seq[:, 4], k_t, k_u) - hb_eq_seq[4])

    err_kend = float(np.max(np.abs(k_t - kend_rec))) if len(arr) else 0.0
    err_kend_u = abs(k_u - float(hb_untouched["k_end_untouched"]))
    end_lag = float(hb_total(c_seq[:, 8], k_t, k_u) - hb_eq_seq[8])
    errs = dict(
        hb_eq0=err_hb_eq0,
        hb_k0=err_k0,
        hb_kmid=err_kmid,
        hb_kend=err_kend,
        hb_k0_unt=err_k0_u,
        hb_kmid_unt=err_kmid_u,
        hb_kend_unt=err_kend_u,
    )
    return (
        eq_shift_pair, lag_pair,
        float(hb_eq_seq[4] - hb_eq_seq[0]), mid_lag, float(hb_eq_seq[4]),
        float(hb_eq_seq[8] - hb_eq_seq[0]), end_lag, float(hb_eq_seq[8]),
        errs,
    )


def replay_np_scipy(np_mode, np_touched, np_untouched, np_pair_eq0, np_pair_eq_rec):
    """Independently replay all phase-resolved NP states across all 64 sweeps in SciPy.

    np_touched rows (18 cols):
      [state_idx, res_a, res_b, phase_idx, edge_idx, weight, c0, c_post0..7, k0, k_mid, k_end]
    Returns:
      (np_lin_pair(8,2), np_lag_pair(8,2), mid_lag, end_lag, np_pair_eq_seq(9,), errs)
    """
    w_unt = float(np_untouched["weight_untouched_sum"])
    arr = np.asarray(np_touched, float).reshape(-1, 18) if len(np_touched) else np.zeros((0, 18), float)
    w_t = arr[:, 5]
    c_seq = arr[:, 6:15]  # (m, 9): [c0, c_post0..7]
    k0_rec = arr[:, 15]
    kmid_rec = arr[:, 16]
    kend_rec = arr[:, 17]

    pair_eq_seq = np.array([
        float(np.sum(w_t * scipy_vmin(c_seq[:, j], np.full(len(arr), HB_R)))) if len(arr) else 0.0
        for j in range(9)
    ])
    err_peq0 = abs(pair_eq_seq[0] - float(np_pair_eq0))
    err_peq_seq = float(np.max(np.abs(pair_eq_seq[1:] - np.asarray(np_pair_eq_rec, float))))

    if np_mode == 0:  # NP_EQ
        lin_pair = np.zeros((8, 2), float)
        lag_pair = np.zeros((8, 2), float)
        k0_exp = scipy_opt_k(c_seq[:, 0], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kmid_exp = scipy_opt_k(c_seq[:, 4], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kend_exp = scipy_opt_k(c_seq[:, 8], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        errs = dict(
            np_peq0=err_peq0,
            np_peq_seq=err_peq_seq,
            np_k0=float(np.max(np.abs(k0_exp - k0_rec))) if len(arr) else 0.0,
            np_kmid=float(np.max(np.abs(kmid_exp - kmid_rec))) if len(arr) else 0.0,
            np_kend=float(np.max(np.abs(kend_exp - kend_rec))) if len(arr) else 0.0,
            np_k0_unt=abs(float(np_untouched["k0_untouched"]) - 0.0),
            np_kmid_unt=abs(float(np_untouched["k_mid_untouched"]) - 0.0),
            np_kend_unt=abs(float(np_untouched["k_end_untouched"]) - 0.0),
        )
        return lin_pair, lag_pair, 0.0, 0.0, pair_eq_seq, errs

    # NP_FIXED (1) or NP_LIVE (2): 8 warm r=6 updates from K*(0.88, 6)
    k_high = float(scipy_opt_k(np.array([0.88]), np.array([HB_R]))[0])
    k_t = np.full(len(arr), k_high, dtype=float)
    k_u = k_high
    c0 = c_seq[:, 0]
    for _ in range(8):
        if len(arr):
            k_t = k_t + c0 * _scipy_r0(k_t) - k_t / 3.0
        k_u *= 2.0 / 3.0

    err_k0 = float(np.max(np.abs(k_t - k0_rec))) if len(arr) else 0.0
    err_k0_u = abs(k_u - float(np_untouched["k0_untouched"]))

    lin_pair = np.zeros((8, 2), float)
    lag_pair = np.zeros((8, 2), float)

    def np_lin_quad(c_vec, k_vec, k_unt):
        quad = (w_unt * (k_unt * k_unt) + (float(np.sum(w_t * k_vec * k_vec)) if len(k_vec) else 0.0)) / HB_R
        lin = -float(np.sum(w_t * c_vec * scipy_log_i0(k_vec))) if len(k_vec) else 0.0
        return lin, quad

    cur_idx = 0
    err_kmid = err_kmid_u = mid_lag = 0.0
    for s in range(N_SWEEPS):
        if s % 8 == 3:
            slot = s // 8
            lin_pre, quad_pre = np_lin_quad(c_seq[:, cur_idx], k_t, k_u)
            lin_pair[slot, 0] = lin_pre
            lag_pair[slot, 0] = (quad_pre + lin_pre) - pair_eq_seq[cur_idx]
            cur_idx = slot + 1
            lin_post, quad_post = np_lin_quad(c_seq[:, cur_idx], k_t, k_u)
            lin_pair[slot, 1] = lin_post
            lag_pair[slot, 1] = (quad_post + lin_post) - pair_eq_seq[cur_idx]
        if np_mode == 2:
            if len(arr):
                k_t = k_t + c_seq[:, cur_idx] * _scipy_r0(k_t) - k_t / 3.0
            k_u *= 2.0 / 3.0
        if s == MID_SWEEP:
            err_kmid = float(np.max(np.abs(k_t - kmid_rec))) if len(arr) else 0.0
            err_kmid_u = abs(k_u - float(np_untouched["k_mid_untouched"]))
            lm, qm = np_lin_quad(c_seq[:, 4], k_t, k_u)
            mid_lag = float((qm + lm) - pair_eq_seq[4])

    err_kend = float(np.max(np.abs(k_t - kend_rec))) if len(arr) else 0.0
    err_kend_u = abs(k_u - float(np_untouched["k_end_untouched"]))
    le, qe = np_lin_quad(c_seq[:, 8], k_t, k_u)
    end_lag = float((qe + le) - pair_eq_seq[8])
    errs = dict(
        np_peq0=err_peq0,
        np_peq_seq=err_peq_seq,
        np_k0=err_k0,
        np_kmid=err_kmid,
        np_kend=err_kend,
        np_k0_unt=err_k0_u,
        np_kmid_unt=err_kmid_u,
        np_kend_unt=err_kend_u,
    )
    return lin_pair, lag_pair, mid_lag, end_lag, pair_eq_seq, errs


def _verify_ckpt_scores(rec, shells_mat, I_vec, hb_eq_ckpt, hb_eq0, base_inh, base_decomp,
                        shell_mode, site_law, hb_mode, iso_amp):
    b_iso, b_fwd, b_cone, b_hemi, b_rev, r_sat = [shells_mat[:, c] for c in range(6)]
    p_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    p_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I_vec, 0.0)))
    p_iso_amp = float(WEIGHT * iso_amp * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    p_cone = float(WEIGHT * np.sum(np.maximum(b_cone - I_vec, 0.0)))
    p_hemi = float(WEIGHT * np.sum(np.maximum(b_hemi - I_vec, 0.0)))
    p_rev = float(WEIGHT * np.sum(np.maximum(b_rev - I_vec, 0.0)))
    v_sat = float(WEIGHT * np.sum(scipy_vmin(np.minimum(b_iso, I_vec), r_sat)))
    m_np = base_decomp + rec["clash"] + rec["solvent"] + rec["internal"]
    hb_own = hb_eq0 if hb_mode == 0 else hb_eq_ckpt
    return max(
        abs((m_np + p_fwd + hb_eq_ckpt) - rec["score_common"]),
        abs((m_np + p_iso + hb_eq_ckpt) - rec["score_iso_common"]),
        abs((m_np + p_iso_amp + hb_eq_ckpt) - rec["score_iso_amp_common"]),
        abs((m_np + p_cone + hb_eq_ckpt) - rec["score_cone_common"]),
        abs((m_np + p_hemi + hb_eq_ckpt) - rec["score_hemi_common"]),
        abs((m_np + p_rev + hb_eq_ckpt) - rec["score_rev_common"]),
        abs((m_np + p_iso + hb_eq_ckpt + v_sat) - rec["score_site_sat"]),
        abs((m_np + p_fwd + hb_eq_ckpt + v_sat) - rec["score_fwd_site_sat"]),
        abs((m_np + rec["polar"] + hb_own + rec["v_eq"]) - rec["score_own"]),
        abs((base_inh + rec["clash"] + rec["polar"] + rec["v_eq"]
             + rec["solvent"] + rec["internal"] + rec["hb_eq_shift"]) - rec["score_inherited"]),
    )


def verify_trial(t, trial, cfg, iso_amp):
    """Independently verify dual checkpoints, 8-step ledger, HB & NP 64-sweep replays, and scores."""
    _, shell_mode, site_law, hb_mode, np_mode = cfg
    polar_scale = float(iso_amp) if shell_mode == 2 else 1.0
    n_res = len(t["bb"])
    n_local = site_n_local(t["sites"], n_res)
    bb_mask = np.array([int(z[1]) in (3, 4) for z in t["sites"]], dtype=bool)

    sh = trial["shell"]
    b_iso_seq = np.vstack([np.asarray(t["b_iso"], float), np.asarray(sh["b_iso"], float)])
    b_fwd_seq = np.vstack([np.asarray(t["b_fwd"], float), np.asarray(sh["b_fwd"], float)])
    s_iso_seq = np.vstack([np.asarray(t["s_iso"], float), np.asarray(sh["s_iso"], float)])
    r_sat_seq = r_sat_from_s(n_local[None, :], s_iso_seq)

    b_act_seq = b_fwd_seq if shell_mode == 1 else b_iso_seq
    b_pair = np.stack((b_act_seq[:-1], b_act_seq[1:]), axis=1)
    r_sat_pair = np.stack((r_sat_seq[:-1], r_sat_seq[1:]), axis=1)
    I_pair = np.asarray(sh["I"], float)
    K_pair = np.asarray(sh["K"], float)

    off_seq = np.vstack([[0.0, 0.0], np.asarray(sh["offsets"], float)])
    off_pair = np.stack((off_seq[:-1], off_seq[1:]), axis=1)
    solv_pair = off_pair.sum(axis=-1)

    cap_seq = np.concatenate([[float(t["np_cap_avg"])], np.asarray(sh["np_cap_avg"], float)])
    peq_seq = np.concatenate([[float(t["np_pair_eq"])], np.asarray(sh["np_pair_eq"], float)])
    sh0_val = float(t["terms"]["shielded"])
    err_np_cap_id = float(np.max(np.abs((cap_seq + peq_seq) - (sh0_val + off_seq[:, 1]))))

    polar_s, veq_s, lag_s = dir_site_terms_scipy(
        site_law, polar_scale, b_pair, r_sat_pair, I_pair, K_pair
    )
    c_pair = np.minimum(b_pair, I_pair)
    polar_site_pair = WEIGHT * polar_scale * (b_pair - c_pair)
    polar_bb_pair = polar_site_pair[:, :, bb_mask].sum(axis=-1)
    polar_sc_pair = polar_site_pair[:, :, ~bb_mask].sum(axis=-1)

    # Independent 64-sweep HB replay
    (hb_eq_shift_pair, hb_lag_pair,
     mid_hb_shift, mid_hb_lag, mid_hb_eq,
     end_hb_shift, end_hb_lag, end_hb_eq, hb_errs) = replay_hb_scipy(
        hb_mode, trial["hb_touched"], trial["hb_untouched"], t["terms"]["hb"]
    )
    err_sh_hbeq = max(
        abs(float(sh["hb_eq"][3]) - mid_hb_eq),
        abs(float(sh["hb_eq"][7]) - end_hb_eq),
    )

    # Independent 64-sweep phase-resolved NP replay
    (np_lin_pair, np_lag_pair, mid_np_lag, end_np_lag,
     np_peq_calc, np_errs) = replay_np_scipy(
        np_mode, trial["np_touched"], trial["np_untouched"], t["np_pair_eq"], sh["np_pair_eq"]
    )
    err_np_lin = float(np.max(np.abs(np_lin_pair - np.asarray(sh["np_lin"], float))))

    # Ledger columns: [i, j, amount, count, pre(9), post(9), bb(12*n)]
    # pre/post(9): clash, polar, internal, site_lag, site_veq, solvent, hb_eq_shift, hb_lag, np_lag
    moves = np.asarray(trial["moves"], float)
    parts = moves[:, 4:22].reshape(8, 2, 9)

    err_polar = float(np.max(np.abs(parts[:, :, 1] - polar_s)))
    err_lag = float(np.max(np.abs(parts[:, :, 3] - lag_s)))
    err_veq = float(np.max(np.abs(parts[:, :, 4] - veq_s)))
    err_solv = float(np.max(np.abs(parts[:, :, 5] - solv_pair)))
    err_hb_sh = float(np.max(np.abs(parts[:, :, 6] - hb_eq_shift_pair)))
    err_hb_lg = float(np.max(np.abs(parts[:, :, 7] - hb_lag_pair)))
    err_np_lg = float(np.max(np.abs(parts[:, :, 8] - np_lag_pair)))

    step_totals = parts.sum(axis=-1)
    step_drops = step_totals[:, 0] - step_totals[:, 1]
    err_drop = float(np.max(np.abs(step_drops - np.asarray(trial["steps"], float)[:, 2])))

    # Mid (sweep 32) and End (sweep 64) checkpoints
    mid = trial["mid"]
    mid_sh = np.asarray(mid["shells"], float)
    end_sh = np.asarray(trial["shells"], float)
    b_mid_act = mid_sh[:, 1] if shell_mode == 1 else mid_sh[:, 0]
    b_end_act = end_sh[:, 1] if shell_mode == 1 else end_sh[:, 0]

    pm, vm, lm = dir_site_terms_scipy(
        site_law, polar_scale, b_mid_act, mid_sh[:, 5],
        np.asarray(mid["I"], float), np.asarray(mid["K"], float),
    )
    pe, ve, le = dir_site_terms_scipy(
        site_law, polar_scale, b_end_act, end_sh[:, 5],
        np.asarray(trial["I"], float), np.asarray(trial["K"], float),
    )

    hb_eq0 = float(t["terms"]["hb"])
    base_inh = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inh - hb_eq0 - t["terms"]["directional"]

    err_mid_scores = _verify_ckpt_scores(
        mid, mid_sh, np.asarray(mid["I"], float), mid_hb_eq, hb_eq0,
        base_inh, base_decomp, shell_mode, site_law, hb_mode, iso_amp,
    )
    err_end_scores = _verify_ckpt_scores(
        trial, end_sh, np.asarray(trial["I"], float), end_hb_eq, hb_eq0,
        base_inh, base_decomp, shell_mode, site_law, hb_mode, iso_amp,
    )

    errors = dict(
        np_cap_id=err_np_cap_id,
        sh_hbeq=err_sh_hbeq,
        np_lin=err_np_lin,
        step_polar=err_polar,
        step_lag=err_lag,
        step_veq=err_veq,
        step_solv=err_solv,
        step_hb_shift=err_hb_sh,
        step_hb_lag=err_hb_lg,
        step_np_lag=err_np_lg,
        step_drop=err_drop,
        mid_polar=abs(float(pm) - mid["polar"]),
        mid_veq=abs(float(vm) - mid["v_eq"]),
        mid_lag=abs(float(lm) - mid["lag"]),
        mid_solv=abs(float(off_seq[4].sum()) - mid["solvent"]),
        mid_hb_shift=abs(mid_hb_shift - mid["hb_eq_shift"]),
        mid_hb_lag=abs(mid_hb_lag - mid["hb_lag"]),
        mid_np_lag=abs(mid_np_lag - mid["np_lag"]),
        mid_scores=err_mid_scores,
        end_polar=abs(float(pe) - trial["polar"]),
        end_veq=abs(float(ve) - trial["v_eq"]),
        end_lag=abs(float(le) - trial["lag"]),
        end_solv=abs(float(off_seq[8].sum()) - trial["solvent"]),
        end_hb_shift=abs(end_hb_shift - trial["hb_eq_shift"]),
        end_hb_lag=abs(end_hb_lag - trial["hb_lag"]),
        end_np_lag=abs(end_np_lag - trial["np_lag"]),
        end_scores=err_end_scores,
        **hb_errs,
        **np_errs,
    )
    require(max(errors.values()) < 1e-6, f"verify_trial mismatch: {errors}")

    d_shielded = np.diff(off_pair[:, :, 1], axis=1)[:, 0]
    d_np_cap = np.diff(cap_seq)
    d_np_pair_eq = np.diff(np_peq_calc)
    d_np_lin = np.diff(np_lin_pair, axis=1)[:, 0]
    d_np_lag = np.diff(parts[:, :, 8], axis=1)[:, 0]
    # Net living NP change = d_shielded + d_np_lag == d_np_cap + d_np_lin (when np_mode != 0)
    d_np_live_total = d_shielded + d_np_lag
    if np_mode != 0:
        require(float(np.max(np.abs(d_np_live_total - (d_np_cap + d_np_lin)))) < 1e-7, "np live decomposition")

    return errors, dict(
        d_clash=np.diff(parts[:, :, 0], axis=1)[:, 0],
        d_polar=np.diff(parts[:, :, 1], axis=1)[:, 0],
        d_polar_bb=np.diff(polar_bb_pair, axis=1)[:, 0],
        d_polar_sc=np.diff(polar_sc_pair, axis=1)[:, 0],
        d_internal=np.diff(parts[:, :, 2], axis=1)[:, 0],
        d_lag=np.diff(parts[:, :, 3], axis=1)[:, 0],
        d_veq=np.diff(parts[:, :, 4], axis=1)[:, 0],
        d_burial=np.diff(off_pair[:, :, 0], axis=1)[:, 0],
        d_shielded=d_shielded,
        d_np_cap=d_np_cap,
        d_np_pair_eq=d_np_pair_eq,
        d_np_lin=d_np_lin,
        d_np_lag=d_np_lag,
        d_np_live_total=d_np_live_total,
        d_hb_eq=np.diff(parts[:, :, 6], axis=1)[:, 0],
        d_hb_lag=np.diff(parts[:, :, 7], axis=1)[:, 0],
        d_hb_total=np.diff(parts[:, :, 6] + parts[:, :, 7], axis=1)[:, 0],
        d_gross=WEIGHT * polar_scale * np.diff(b_pair.sum(axis=-1), axis=1)[:, 0],
        d_credit=WEIGHT * polar_scale * np.diff(c_pair.sum(axis=-1), axis=1)[:, 0],
    )


def analyze_moves(t, trial, cfg, ref, iso_amp):
    """Per-step RMSD, Ds, Rg, hinge span, peak displacement, and term changes across all 8 moves."""
    _, term_d = verify_trial(t, trial, cfg, iso_amp)
    n = len(ref)
    moves = np.asarray(trial["moves"], float)
    frames = moves[:, 22:].reshape(8, n, 4, 3)
    require(np.array_equal(frames[3], np.asarray(trial["mid"]["bb"], float)), "mid frame match")
    require(np.array_equal(frames[7], np.asarray(trial["bb"], float)), "end frame match")
    steps = np.asarray(trial["steps"], float)
    trace = np.asarray(trial["trace"], float)[1:].reshape(N_SWEEPS, 3)[3::8, :2]
    accepted = trace[:, 0] > trace[:, 1]
    require(np.array_equal(accepted, steps[:, 2] > 0.0), "accepted flags")

    prev = shape_metrics(t["bb"], ref)
    out = []
    for s in range(8):
        cur = shape_metrics(frames[s], ref)
        moved = bool(accepted[s])
        hi, hj = int(round(moves[s, 0])), int(round(moves[s, 1]))
        span = int(hj - hi) if hj > 0 else 0
        d_rmsd = cur[0] - prev[0]
        d_shape = cur[1] - prev[1]
        d_rg = cur[2] - prev[2]
        d_rerr = cur[3] - prev[3]
        if not moved:
            direction = shape_dir = rg_dir = "rejected"
        else:
            direction = "inward" if d_rmsd < -TOL else ("outward" if d_rmsd > TOL else "tie")
            shape_dir = "inward" if d_shape < -TOL else ("outward" if d_shape > TOL else "tie")
            rg_dir = "expanding" if d_rg > TOL else ("contracting" if d_rg < -TOL else "tie")
        d_sh = float(term_d["d_shielded"][s])
        d_nl = float(term_d["d_np_live_total"][s])
        np_opposes = moved and (abs(d_sh) > 1e-9) and (abs(d_nl) > 1e-9) and (d_sh * d_nl < 0.0)
        out.append(dict(
            slot=s,
            hinge_i=hi,
            hinge_j=hj,
            span=span,
            amount=float(moves[s, 2]),
            peak=float(steps[s, 1]),
            moved=moved,
            before=prev[0],
            after=cur[0],
            d_rmsd=d_rmsd,
            d_shape=d_shape,
            d_rg=d_rg,
            d_rerr=d_rerr,
            direction=direction,
            shape_dir=shape_dir,
            rg_dir=rg_dir,
            drop=float(steps[s, 2]),
            np_opposes_eq=bool(np_opposes),
            terms={k: float(v[s]) for k, v in term_d.items()},
        ))
        prev = cur
    return out
