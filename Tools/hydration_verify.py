"""Independent SciPy energy, split-hydration shell, HB-trajectory, phase-resolved
living-cap NP trajectory (rebuilding full residue loads at every sweep), 4-way
opposition partition, and 8-move derivative/step verifier for docs/audits/hydration-shell.
"""
import numpy as np
from scipy.special import i0e, i1e

from bend_model import properties
from check_collective_return import align
from contact_panel import require
from test_capacity_model import WEIGHT, scipy_log_i0, scipy_opt_k, scipy_vmin

TOL = 1e-8
HB_WEIGHT = 22.0
HB_R = 6.0
N_SWEEPS = 64
MID_SWEEP = 31


def ca_radius(bb):
    ca = np.asarray(bb, float)[:, 1, :]
    c = ca - ca.mean(axis=0, keepdims=True)
    return float(np.sqrt(np.mean(np.sum(c * c, axis=1))))


def shape_metrics(bb, ref):
    """Return (rmsd, size_normalized_Ds, rg, abs_rg_err, rg_sq, ds_sq) verifying exact scale identity."""
    x = np.asarray(bb, float)
    r = ca_radius(x)
    r0 = ca_radius(ref)
    actual = float(align(x, ref))
    normalized = float(align(x * (r0 / r), ref))
    rg_sq = (r - r0) ** 2
    ds_sq = (r / r0) * normalized * normalized
    require(abs(actual * actual - rg_sq - ds_sq) < 1e-7, "scale identity")
    return actual, normalized, r, abs(r - r0), float(rg_sq), float(ds_sq)


def _scipy_r0(k):
    k = np.asarray(k, float)
    return i1e(k) / i0e(k)


def arm_scales(bb_shell, sc_shell, scale_code, alpha_bb, alpha_all):
    """Return (bb_scale, sc_scale) from arm scale_code: 0=(1,1), 1=(alpha_bb,1), 2=(alpha_all,alpha_all)."""
    if scale_code == 1:
        return float(alpha_bb), 1.0
    if scale_code == 2:
        return float(alpha_all), float(alpha_all)
    return 1.0, 1.0


def compose_active_burial(bb_shell, sc_shell, b_iso, b_fwd, b_fs40, bb_mask):
    """Compose active-site burial array from BB and SC shell choices (supports 1D or 2D+ arrays)."""
    bb_src = b_fs40 if bb_shell == 2 else (b_fwd if bb_shell == 1 else b_iso)
    sc_src = b_fwd if sc_shell == 1 else b_iso
    return np.where(bb_mask, bb_src, sc_src)


def polar_terms_scipy(bb_scale, sc_scale, b_active, I, bb_mask):
    """Vectorized group-scaled polar energy (scales applied OUTSIDE max(B - I, 0))."""
    b = np.asarray(b_active, float)
    I_arr = np.asarray(I, float)
    scales = np.where(bb_mask, float(bb_scale), float(sc_scale))
    c = np.minimum(b, I_arr)
    gross_site = WEIGHT * scales * b
    credit_site = WEIGHT * scales * c
    polar_site = WEIGHT * scales * (b - c)
    return polar_site, gross_site, credit_site


def eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c_vec, k_vec, h_cap, w_unt_avg=0.0, k_unt=0.0):
    """Independent 3-phase living-cap NP evaluation rebuilding full residue loads per phase.

    Reconstructs each phase p in {0, 1, 2} with full physical edge weights `w_full`,
    replicates phase-invariant (`ph_idx == -1`) states into all 3 phases, accumulates
    half-gains `g = max(0, -0.5 * w_full * V(K, c))` onto `res_a` and `res_b`, applies
    `excess_i(z) = z^2 / (h_i + z)` independently per phase, and averages over 3 phases.
    Also verifies exact positive-part rewrite identity:
        sum(w V) + sum(z^2 / (h + z)) == sum(max(w V, 0)) - sum(h z / (h + z)).
    Untouched edges have c == 0 identically, so g == 0 and they add `w_unt_avg * k_unt^2 / 6`
    purely to the positive-overshoot / pair term.
    """
    n = len(h_cap)
    m = len(w_full)
    unt_quad = float(w_unt_avg) * (float(k_unt) ** 2) / HB_R
    if m == 0:
        return unt_quad, 0.0, unt_quad, 0.0
    v_arr = (k_vec * k_vec) / HB_R - np.where(c_vec > 0.0, c_vec * scipy_log_i0(k_vec), 0.0)
    ve_arr = w_full * v_arr
    pair_avg = 0.0
    cap_avg = 0.0
    energy = 0.0
    max_rewrite_err = 0.0
    for p in (0, 1, 2):
        mask = (ph_idx == -1) | (ph_idx == p)
        ve_p = ve_arr[mask]
        pair_p = float(np.sum(ve_p))
        pos_p = float(np.sum(np.maximum(ve_p, 0.0)))
        neg_mask = ve_p < 0.0
        loads = np.zeros(n, float)
        if np.any(neg_mask):
            g_neg = -0.5 * ve_p[neg_mask]
            ra = res_a[mask][neg_mask]
            rb = res_b[mask][neg_mask]
            np.add.at(loads, ra, g_neg)
            np.add.at(loads, rb, g_neg)
        pos_l = loads > 0.0
        cap_p = float(np.sum((loads[pos_l] ** 2) / (h_cap[pos_l] + loads[pos_l]))) if np.any(pos_l) else 0.0
        sat_p = float(np.sum((h_cap[pos_l] * loads[pos_l]) / (h_cap[pos_l] + loads[pos_l]))) if np.any(pos_l) else 0.0
        e_p = pair_p + cap_p
        alt_p = pos_p - sat_p
        max_rewrite_err = max(max_rewrite_err, abs(e_p - alt_p))
        pair_avg += pair_p / 3.0
        cap_avg += cap_p / 3.0
        energy += e_p / 3.0
    pair_avg += unt_quad
    energy += unt_quad
    return float(energy), float(cap_avg), float(pair_avg), float(max_rewrite_err)


def replay_hb_scipy(hb_mode, hb_touched, hb_untouched, hb_eq0):
    """Independently replay all nh backbone H-bond edges across all 64 sweeps in SciPy."""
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
        eq_shift_pair = np.zeros((8, 2), float)
        if hb_mode == 1:
            for slot in range(8):
                eq_shift_pair[slot, 0] = hb_eq_seq[slot] - hb_eq_seq[0]
                eq_shift_pair[slot, 1] = hb_eq_seq[slot + 1] - hb_eq_seq[0]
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
            eq_shift_pair[slot, 0] = hb_eq_seq[cur_idx] - hb_eq_seq[0]
            lag_pair[slot, 0] = hb_total(c_seq[:, cur_idx], k_t, k_u) - hb_eq_seq[cur_idx]
            cur_idx = slot + 1
            eq_shift_pair[slot, 1] = hb_eq_seq[cur_idx] - hb_eq_seq[0]
            lag_pair[slot, 1] = hb_total(c_seq[:, cur_idx], k_t, k_u) - hb_eq_seq[cur_idx]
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


def replay_np_scipy(np_mode, cap_mode, np_touched, np_untouched, h_cap,
                    np_pair_eq0, np_cap_eq0, np_pair_eq_rec, np_cap_eq_rec):
    """Independently replay all phase-resolved NP states AND full per-phase residue loads
    across all 64 sweeps in SciPy.

    np_touched rows (19 cols):
      [state_idx, res_a, res_b, phase_idx, edge_idx, full_weight, avg_weight,
       c0, c_post0..7, k0, k_mid, k_end]
    Verifies at every recorded state AND after every fixed-geometry CLR step:
      - Exact equilibrium identity |E_cap_live(K*, c) - (np_pair_eq + np_cap_eq)|
      - Exact positive-part rewrite identity
      - Exact living-cap lag bounds: 0 <= L_NP <= L_pair
      - Exact discrete fixed-geometry Lyapunov descent: E_live(K', c) <= E_live(K, c)
    """
    w_unt = float(np_untouched["weight_untouched_sum"])
    arr = np.asarray(np_touched, float).reshape(-1, 19) if len(np_touched) else np.zeros((0, 19), float)
    res_a = arr[:, 1].astype(int)
    res_b = arr[:, 2].astype(int)
    ph_idx = arr[:, 3].astype(int)
    w_full = arr[:, 5]
    w_avg = arr[:, 6]
    c_seq = arr[:, 7:16]  # (m, 9): [c0, c_post0..7]
    k0_rec = arr[:, 16]
    kmid_rec = arr[:, 17]
    kend_rec = arr[:, 18]

    # Equilibrium quantities at all 9 geometries, including independent residue-load rebuild!
    pair_eq_seq = np.zeros(9, float)
    cap_eq_seq = np.zeros(9, float)
    shielded_seq = np.zeros(9, float)
    max_rewrite_err = 0.0
    for j in range(9):
        if len(arr):
            k_star = scipy_opt_k(c_seq[:, j], np.full(len(arr), HB_R))
            e_eq, c_eq, p_eq, rw_err = eval_np_cap_live_scipy(
                res_a, res_b, ph_idx, w_full, c_seq[:, j], k_star, h_cap, 0.0, 0.0
            )
            max_rewrite_err = max(max_rewrite_err, rw_err)
        else:
            e_eq = c_eq = p_eq = 0.0
        pair_eq_seq[j] = p_eq
        cap_eq_seq[j] = c_eq
        shielded_seq[j] = e_eq

    err_peq0 = abs(pair_eq_seq[0] - float(np_pair_eq0))
    err_ceq0 = abs(cap_eq_seq[0] - float(np_cap_eq0))
    err_peq_seq = float(np.max(np.abs(pair_eq_seq[1:] - np.asarray(np_pair_eq_rec, float))))
    err_ceq_seq = float(np.max(np.abs(cap_eq_seq[1:] - np.asarray(np_cap_eq_rec, float))))

    if np_mode == 0:  # NP_EQ
        lin_pair = np.zeros((8, 2), float)
        pair_lag_pair = np.zeros((8, 2), float)
        lag_pair = np.zeros((8, 2), float)
        cap_live_pair = np.stack((cap_eq_seq[:-1], cap_eq_seq[1:]), axis=1)
        k0_exp = scipy_opt_k(c_seq[:, 0], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kmid_exp = scipy_opt_k(c_seq[:, 4], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kend_exp = scipy_opt_k(c_seq[:, 8], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        errs = dict(
            np_peq0=err_peq0,
            np_ceq0=err_ceq0,
            np_peq_seq=err_peq_seq,
            np_ceq_seq=err_ceq_seq,
            np_rewrite=max_rewrite_err,
            np_k0=float(np.max(np.abs(k0_exp - k0_rec))) if len(arr) else 0.0,
            np_kmid=float(np.max(np.abs(kmid_exp - kmid_rec))) if len(arr) else 0.0,
            np_kend=float(np.max(np.abs(kend_exp - kend_rec))) if len(arr) else 0.0,
            np_k0_unt=abs(float(np_untouched["k0_untouched"]) - 0.0),
            np_kmid_unt=abs(float(np_untouched["k_mid_untouched"]) - 0.0),
            np_kend_unt=abs(float(np_untouched["k_end_untouched"]) - 0.0),
            np_lag_neg_viol=0.0,
            np_lag_upper_viol=0.0,
            np_lyap_viol=0.0,
        )
        return (
            lin_pair, pair_lag_pair, lag_pair, cap_live_pair,
            0.0, 0.0, float(cap_eq_seq[4]),
            0.0, 0.0, float(cap_eq_seq[8]),
            pair_eq_seq, cap_eq_seq, shielded_seq, errs,
        )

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
    pair_lag_pair = np.zeros((8, 2), float)
    lag_pair = np.zeros((8, 2), float)
    cap_live_pair = np.zeros((8, 2), float)

    lag_neg_viol = 0.0
    lag_upper_viol = 0.0
    lyap_viol = 0.0

    def eval_state(col, k_vec, k_unt):
        nonlocal max_rewrite_err, lag_neg_viol, lag_upper_viol
        c_vec = c_seq[:, col]
        quad = (w_unt * (k_unt * k_unt) + (float(np.sum(w_avg * k_vec * k_vec)) if len(k_vec) else 0.0)) / HB_R
        lin = -float(np.sum(w_avg * c_vec * scipy_log_i0(k_vec))) if len(k_vec) else 0.0
        p_lag = (quad + lin) - pair_eq_seq[col]
        if cap_mode == 0:
            lag_neg_viol = max(lag_neg_viol, max(0.0, -p_lag))
            return lin, p_lag, p_lag, cap_eq_seq[col], (quad + lin) + cap_eq_seq[col]
        e_live, c_live, p_live, rw_err = eval_np_cap_live_scipy(
            res_a, res_b, ph_idx, w_full, c_vec, k_vec, h_cap, w_unt, k_unt
        )
        max_rewrite_err = max(max_rewrite_err, rw_err, abs(p_live - (quad + lin)))
        n_lag = e_live - shielded_seq[col]
        lag_neg_viol = max(lag_neg_viol, max(0.0, -n_lag), max(0.0, -p_lag))
        lag_upper_viol = max(lag_upper_viol, max(0.0, n_lag - p_lag))
        return lin, p_lag, n_lag, c_live, e_live

    cur_idx = 0
    err_kmid = err_kmid_u = 0.0
    mid_pair_lag = mid_lag = mid_cap_live = 0.0
    for s in range(N_SWEEPS):
        if s % 8 == 3:
            slot = s // 8
            lin0, pl0, nl0, cl0, _ = eval_state(cur_idx, k_t, k_u)
            lin_pair[slot, 0] = lin0
            pair_lag_pair[slot, 0] = pl0
            lag_pair[slot, 0] = nl0
            cap_live_pair[slot, 0] = cl0
            cur_idx = slot + 1
            lin1, pl1, nl1, cl1, _ = eval_state(cur_idx, k_t, k_u)
            lin_pair[slot, 1] = lin1
            pair_lag_pair[slot, 1] = pl1
            lag_pair[slot, 1] = nl1
            cap_live_pair[slot, 1] = cl1

        _, _, _, _, e_pre = eval_state(cur_idx, k_t, k_u)
        if np_mode == 2:
            if len(arr):
                k_t = k_t + c_seq[:, cur_idx] * _scipy_r0(k_t) - k_t / 3.0
            k_u *= 2.0 / 3.0
        _, _, _, _, e_post = eval_state(cur_idx, k_t, k_u)
        lyap_viol = max(lyap_viol, max(0.0, e_post - e_pre))

        if s == MID_SWEEP:
            err_kmid = float(np.max(np.abs(k_t - kmid_rec))) if len(arr) else 0.0
            err_kmid_u = abs(k_u - float(np_untouched["k_mid_untouched"]))
            _, mid_pair_lag, mid_lag, mid_cap_live, _ = eval_state(4, k_t, k_u)

    err_kend = float(np.max(np.abs(k_t - kend_rec))) if len(arr) else 0.0
    err_kend_u = abs(k_u - float(np_untouched["k_end_untouched"]))
    _, end_pair_lag, end_lag, end_cap_live, _ = eval_state(8, k_t, k_u)

    errs = dict(
        np_peq0=err_peq0,
        np_ceq0=err_ceq0,
        np_peq_seq=err_peq_seq,
        np_ceq_seq=err_ceq_seq,
        np_rewrite=max_rewrite_err,
        np_k0=err_k0,
        np_kmid=err_kmid,
        np_kend=err_kend,
        np_k0_unt=err_k0_u,
        np_kmid_unt=err_kmid_u,
        np_kend_unt=err_kend_u,
        np_lag_neg_viol=float(lag_neg_viol),
        np_lag_upper_viol=float(lag_upper_viol),
        np_lyap_viol=float(lyap_viol),
    )
    return (
        lin_pair, pair_lag_pair, lag_pair, cap_live_pair,
        float(mid_pair_lag), float(mid_lag), float(mid_cap_live),
        float(end_pair_lag), float(end_lag), float(end_cap_live),
        pair_eq_seq, cap_eq_seq, shielded_seq, errs,
    )


def _classify_c_dir(dc):
    if len(dc) == 0:
        return "unchanged"
    has_pos = bool(np.any(dc > 1e-12))
    has_neg = bool(np.any(dc < -1e-12))
    if not has_pos and not has_neg:
        return "unchanged"
    if has_pos and not has_neg:
        return "all_nonneg"
    if has_neg and not has_pos:
        return "all_nonpos"
    return "mixed"


def _np_opposes(moved, d_shielded, d_np_live_total):
    return bool(
        moved
        and (abs(d_shielded) > 1e-9)
        and (abs(d_np_live_total) > 1e-9)
        and (d_shielded * d_np_live_total < 0.0)
    )


def _verify_ckpt_scores(rec, shells_mat, I_vec, bb_mask, hb_eq_ckpt, hb_eq0,
                        base_decomp, hb_mode, alpha_bb, alpha_all):
    """Independently recompute all cross-scores at a checkpoint (mid or end)."""
    require("score_fs35_common" not in rec, "fs35 must remain strictly neutral-only")
    b_iso, b_fwd, b_fs40, _b_fs35, b_rev = [shells_mat[:, c] for c in range(5)]
    b_split_fs40 = np.where(bb_mask, b_fs40, b_fwd)
    b_split_iso = np.where(bb_mask, b_iso, b_fwd)
    b_fs40_iso_sc = np.where(bb_mask, b_fs40, b_iso)
    b_rev_sc = np.where(bb_mask, b_fs40, b_rev)

    p_split_fs40 = float(WEIGHT * np.sum(np.maximum(b_split_fs40 - I_vec, 0.0)))
    p_split_iso = float(WEIGHT * np.sum(np.maximum(b_split_iso - I_vec, 0.0)))
    p_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    p_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I_vec, 0.0)))
    p_split_iso_amp = float(
        WEIGHT * float(alpha_bb) * np.sum(np.maximum(b_iso[bb_mask] - I_vec[bb_mask], 0.0))
        + WEIGHT * np.sum(np.maximum(b_fwd[~bb_mask] - I_vec[~bb_mask], 0.0))
    )
    p_iso_amp_fs40 = float(WEIGHT * float(alpha_all) * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    p_fs40_iso_sc = float(WEIGHT * np.sum(np.maximum(b_fs40_iso_sc - I_vec, 0.0)))
    p_rev_sc = float(WEIGHT * np.sum(np.maximum(b_rev_sc - I_vec, 0.0)))

    m_np = base_decomp + rec["clash"] + rec["solvent"] + rec["internal"]
    hb_own = hb_eq0 if hb_mode == 0 else hb_eq_ckpt
    return max(
        abs((m_np + p_split_fs40 + hb_eq_ckpt) - rec["score_common"]),
        abs((m_np + p_split_iso + hb_eq_ckpt) - rec["score_split_iso_common"]),
        abs((m_np + p_iso + hb_eq_ckpt) - rec["score_iso_common"]),
        abs((m_np + p_fwd + hb_eq_ckpt) - rec["score_fwd_common"]),
        abs((m_np + p_split_iso_amp + hb_eq_ckpt) - rec["score_split_iso_amp_common"]),
        abs((m_np + p_iso_amp_fs40 + hb_eq_ckpt) - rec["score_iso_amp_fs40_common"]),
        abs((m_np + p_fs40_iso_sc + hb_eq_ckpt) - rec["score_fs40_iso_sc_common"]),
        abs((m_np + p_rev_sc + hb_eq_ckpt) - rec["score_rev_sc_common"]),
        abs((m_np + rec["polar"] + hb_own) - rec["score_own"]),
    )


def verify_trial(t, aa, trial, cfg, alpha_bb, alpha_all):
    """Independently verify dual checkpoints, 8-step ledger, HB & living-cap NP 64-sweep replays, and scores."""
    _, bb_shell, sc_shell, scale_code, hb_mode, np_mode, cap_mode = cfg
    bb_scale, sc_scale = arm_scales(bb_shell, sc_shell, scale_code, alpha_bb, alpha_all)
    bb_mask = np.array([int(z[1]) in (3, 4) for z in t["sites"]], dtype=bool)
    h_cap = 1.60 * properties(np.asarray(aa, np.int32))[:, 2]

    sh = trial["shell"]
    b_iso_seq = np.vstack([np.asarray(t["b_iso"], float), np.asarray(sh["b_iso"], float)])
    b_fwd_seq = np.vstack([np.asarray(t["b_fwd"], float), np.asarray(sh["b_fwd"], float)])
    b_fs40_seq = np.vstack([np.asarray(t["b_fs40"], float), np.asarray(sh["b_fs40"], float)])
    b_act_seq = compose_active_burial(bb_shell, sc_shell, b_iso_seq, b_fwd_seq, b_fs40_seq, bb_mask[None, :])
    b_pair = np.stack((b_act_seq[:-1], b_act_seq[1:]), axis=1)
    I_pair = np.asarray(sh["I"], float)

    off_seq = np.vstack([[0.0, 0.0], np.asarray(sh["offsets"], float)])
    off_pair = np.stack((off_seq[:-1], off_seq[1:]), axis=1)
    solv_pair = off_pair.sum(axis=-1)

    cap_eq_seq = np.concatenate([[float(t["np_cap_eq"])], np.asarray(sh["np_cap_eq"], float)])
    peq_seq = np.concatenate([[float(t["np_pair_eq"])], np.asarray(sh["np_pair_eq"], float)])
    sh0_val = float(t["terms"]["shielded"])
    err_np_cap_id = float(np.max(np.abs((cap_eq_seq + peq_seq) - (sh0_val + off_seq[:, 1]))))

    polar_site_pair, gross_site_pair, credit_site_pair = polar_terms_scipy(
        bb_scale, sc_scale, b_pair, I_pair, bb_mask[None, None, :]
    )
    polar_s = polar_site_pair.sum(axis=-1)
    gross_s = gross_site_pair.sum(axis=-1)
    credit_s = credit_site_pair.sum(axis=-1)

    (hb_shift_pair, hb_lag_pair, mid_hb_sh, mid_hb_lag, mid_hb_eq,
     end_hb_sh, end_hb_lag, end_hb_eq, hb_errs) = replay_hb_scipy(
        hb_mode, trial["hb_touched"], trial["hb_untouched"], t["hb_eq"]
    )
    (np_lin_pair, np_plag_pair, np_lag_pair, np_clive_pair,
     mid_np_plag, mid_np_lag, mid_np_clive,
     end_np_plag, end_np_lag, end_np_clive,
     pair_eq_seq, cap_eq_rec_seq, shielded_seq, np_errs) = replay_np_scipy(
        np_mode, cap_mode, trial["np_touched"], trial["np_untouched"], h_cap,
        t["np_pair_eq"], t["np_cap_eq"], sh["np_pair_eq"], sh["np_cap_eq"]
    )

    err_np_lin = float(np.max(np.abs(np_lin_pair - np.asarray(sh["np_lin"], float))))
    err_np_clive_h = float(np.max(np.abs(np_clive_pair - np.asarray(sh["np_cap_live"], float))))
    err_np_plag_h = float(np.max(np.abs(np_plag_pair - np.asarray(sh["np_pair_lag"], float))))

    # Check 8-move ledger (pre & post 9-tuples):
    # [clash, polar, internal, np_cap_live, np_pair_lag, solvent, hb_eq_shift, hb_lag, np_lag]
    led = np.asarray(trial["moves"], float)
    pre = led[:, 4:13]
    post = led[:, 13:22]
    pair_arr = np.stack((pre, post), axis=1)
    err_step_polar = float(np.max(np.abs(pair_arr[:, :, 1] - polar_s)))
    err_step_clive = float(np.max(np.abs(pair_arr[:, :, 3] - np_clive_pair)))
    err_step_plag = float(np.max(np.abs(pair_arr[:, :, 4] - np_plag_pair)))
    err_step_solv = float(np.max(np.abs(pair_arr[:, :, 5] - solv_pair)))
    err_step_hb_sh = float(np.max(np.abs(pair_arr[:, :, 6] - hb_shift_pair)))
    err_step_hb_lag = float(np.max(np.abs(pair_arr[:, :, 7] - hb_lag_pair)))
    err_step_np_lag = float(np.max(np.abs(pair_arr[:, :, 8] - np_lag_pair)))

    # Monotonic descent check on trace (193 entries: 1 + 3*64)
    trace = np.asarray(trial["trace"], float)
    require(len(trace) == 1 + 3 * N_SWEEPS, f"trace length {len(trace)}")
    ascent = float(np.max(np.maximum(0.0, np.diff(trace))))

    # Check step drop consistency against ledger pre/post total energies (excluding diagnostic cols 3,4)
    def _tot(arr9):
        return arr9[:, 0] + arr9[:, 1] + arr9[:, 2] + arr9[:, 5] + arr9[:, 6] + arr9[:, 7] + arr9[:, 8]

    steps = np.asarray(trial["steps"], float)
    pre_e = _tot(pre)
    post_e = _tot(post)
    err_drop = float(np.max(np.abs((pre_e - post_e) - steps[:, 2])))

    # Enforce zero same-direction opposition across ALL 8 slots of EVERY replayed trial on cap_live
    if cap_mode == 1:
        np_arr_t = (
            np.asarray(trial["np_touched"], float).reshape(-1, 19)
            if len(trial["np_touched"])
            else np.zeros((0, 19), float)
        )
        c_np_t = np_arr_t[:, 7:16] if len(np_arr_t) else np.zeros((0, 9), float)
        for slot in range(8):
            dc = c_np_t[:, slot + 1] - c_np_t[:, slot] if len(c_np_t) else np.zeros(0, float)
            c_cls = _classify_c_dir(dc)
            if c_cls in ("all_nonneg", "all_nonpos"):
                d_sh = float(off_pair[slot, 1, 1] - off_pair[slot, 0, 1])
                d_nl = d_sh + float(np_lag_pair[slot, 1] - np_lag_pair[slot, 0])
                moved_s = bool(steps[slot, 2] > 0.0)
                require(
                    not _np_opposes(moved_s, d_sh, d_nl),
                    f"cap_live same-direction opposition in verify_trial: slot={slot} "
                    f"class={c_cls} d_eq={d_sh} d_live={d_nl}",
                )

    # Check midpoint (move 4 / sweep 32) and endpoint (move 8 / sweep 64)
    hb_eq0 = float(t["terms"]["hb"])
    base_inherited = float(t["eq"]) - sum(
        float(t["terms"][k]) for k in ("clash", "polar", "disulfide")
    )
    base_decomp = base_inherited - hb_eq0 - float(t["terms"]["directional"])
    ckpt_errs = {}
    for label, rec, exp_hb_sh, exp_hb_lag, exp_hb_eq, exp_np_plag, exp_np_lag, exp_np_clive in (
        ("mid", trial["mid"], mid_hb_sh, mid_hb_lag, mid_hb_eq, mid_np_plag, mid_np_lag, mid_np_clive),
        ("end", trial, end_hb_sh, end_hb_lag, end_hb_eq, end_np_plag, end_np_lag, end_np_clive),
    ):
        I_c = np.asarray(rec["I"], float)
        sh_m = np.asarray(rec["shells"], float)
        b_act_c = compose_active_burial(bb_shell, sc_shell, sh_m[:, 0], sh_m[:, 1], sh_m[:, 2], bb_mask)
        p_c, _, _ = polar_terms_scipy(bb_scale, sc_scale, b_act_c, I_c, bb_mask)
        ckpt_errs[f"{label}_polar"] = abs(float(p_c.sum()) - float(rec["polar"]))
        ckpt_errs[f"{label}_hb_sh"] = abs(exp_hb_sh - float(rec["hb_eq_shift"]))
        ckpt_errs[f"{label}_hb_lag"] = abs(exp_hb_lag - float(rec["hb_lag"]))
        ckpt_errs[f"{label}_hb_eq"] = abs(exp_hb_eq - float(rec["hb_eq_end"]))
        ckpt_errs[f"{label}_np_plag"] = abs(exp_np_plag - float(rec["np_pair_lag"]))
        ckpt_errs[f"{label}_np_lag"] = abs(exp_np_lag - float(rec["np_lag"]))
        ckpt_errs[f"{label}_np_clive"] = abs(exp_np_clive - float(rec["np_cap_live"]))
        ckpt_errs[f"{label}_scores"] = _verify_ckpt_scores(
            rec, sh_m, I_c, bb_mask, exp_hb_eq, hb_eq0,
            base_decomp, hb_mode, alpha_bb, alpha_all
        )

    errs = dict(
        np_cap_id=err_np_cap_id,
        np_lin=err_np_lin,
        np_clive_h=err_np_clive_h,
        np_plag_h=err_np_plag_h,
        step_polar=err_step_polar,
        step_clive=err_step_clive,
        step_plag=err_step_plag,
        step_solv=err_step_solv,
        step_hb_sh=err_step_hb_sh,
        step_hb_lag=err_step_hb_lag,
        step_np_lag=err_step_np_lag,
        ascent=ascent,
        drop=err_drop,
        **hb_errs,
        **np_errs,
        **ckpt_errs,
    )
    for k, v in errs.items():
        require(np.isfinite(v) and v < 1e-6, f"verify_trial error {k}={v}")

    aux = dict(
        polar_site_pair=polar_site_pair,
        gross_site_pair=gross_site_pair,
        credit_site_pair=credit_site_pair,
        gross_s=gross_s,
        credit_s=credit_s,
        off_pair=off_pair,
        cap_eq_pair=np.stack((cap_eq_seq[:-1], cap_eq_seq[1:]), axis=1),
        peq_pair=np.stack((peq_seq[:-1], peq_seq[1:]), axis=1),
        np_lin_pair=np_lin_pair,
        np_plag_pair=np_plag_pair,
        np_lag_pair=np_lag_pair,
        np_clive_pair=np_clive_pair,
        hb_shift_pair=hb_shift_pair,
        hb_lag_pair=hb_lag_pair,
        shielded_seq=shielded_seq,
    )
    return errs, aux


def analyze_moves(t, aa, trial, cfg, ref, alpha_bb, alpha_all):
    """Per-slot move decomposition including squared scale identity, directional derivatives,
    and 4-way NP alignment-direction / opposition partition."""
    _, bb_shell, sc_shell, scale_code, hb_mode, np_mode, cap_mode = cfg
    _, aux = verify_trial(t, aa, trial, cfg, alpha_bb, alpha_all)
    bb_mask = np.array([int(z[1]) in (3, 4) for z in t["sites"]], dtype=bool)
    n_res = len(t["bb"])
    led = np.asarray(trial["moves"], float)
    steps = np.asarray(trial["steps"], float)
    np_arr = np.asarray(trial["np_touched"], float).reshape(-1, 19) if len(trial["np_touched"]) else np.zeros((0, 19), float)
    c_np_seq = np_arr[:, 7:16] if len(np_arr) else np.zeros((0, 9), float)

    prev_bb = np.asarray(t["bb"], float)
    r_prev, ds_prev, rg_prev, re_prev, rgsq_prev, dssq_prev = shape_metrics(prev_bb, ref)
    out = []
    for slot in range(8):
        hinge_i = int(round(led[slot, 0]))
        hinge_j = int(round(led[slot, 1]))
        amount = float(led[slot, 2])
        pre = led[slot, 4:13]
        post = led[slot, 13:22]
        drv = led[slot, 22:30]
        cur_bb = led[slot, 30:].reshape(n_res, 4, 3)
        moved = bool(steps[slot, 2] > 0.0)

        r_cur, ds_cur, rg_cur, re_cur, rgsq_cur, dssq_cur = shape_metrics(cur_bb, ref)
        d_rmsd = r_cur - r_prev
        d_shape = ds_cur - ds_prev
        d_rg = rg_cur - rg_prev
        d_rerr = re_cur - re_prev
        d_rg_sq = rgsq_cur - rgsq_prev
        d_ds_sq = dssq_cur - dssq_prev

        d_clash = float(post[0] - pre[0])
        d_polar = float(post[1] - pre[1])
        d_internal = float(post[2] - pre[2])
        d_burial = float(aux["off_pair"][slot, 1, 0] - aux["off_pair"][slot, 0, 0])
        d_shielded = float(aux["off_pair"][slot, 1, 1] - aux["off_pair"][slot, 0, 1])
        d_np_cap_eq = float(aux["cap_eq_pair"][slot, 1] - aux["cap_eq_pair"][slot, 0])
        d_np_cap_live = float(aux["np_clive_pair"][slot, 1] - aux["np_clive_pair"][slot, 0])
        d_np_pair_eq = float(aux["peq_pair"][slot, 1] - aux["peq_pair"][slot, 0])
        d_np_pair_lag = float(aux["np_plag_pair"][slot, 1] - aux["np_plag_pair"][slot, 0])
        d_np_lag = float(aux["np_lag_pair"][slot, 1] - aux["np_lag_pair"][slot, 0])
        d_np_lin = float(aux["np_lin_pair"][slot, 1] - aux["np_lin_pair"][slot, 0])
        d_np_live_total = float(d_shielded + d_np_lag)

        d_hb_eq = float(aux["hb_shift_pair"][slot, 1] - aux["hb_shift_pair"][slot, 0])
        d_hb_lag = float(aux["hb_lag_pair"][slot, 1] - aux["hb_lag_pair"][slot, 0])
        d_hb_total = float(d_hb_eq + d_hb_lag)

        ps0, ps1 = aux["polar_site_pair"][slot, 0], aux["polar_site_pair"][slot, 1]
        gs0, gs1 = aux["gross_site_pair"][slot, 0], aux["gross_site_pair"][slot, 1]
        cs0, cs1 = aux["credit_site_pair"][slot, 0], aux["credit_site_pair"][slot, 1]
        d_polar_bb = float(np.sum(ps1[bb_mask] - ps0[bb_mask]))
        d_polar_sc = float(np.sum(ps1[~bb_mask] - ps0[~bb_mask]))
        d_gross = float(aux["gross_s"][slot, 1] - aux["gross_s"][slot, 0])
        d_gross_bb = float(np.sum(gs1[bb_mask] - gs0[bb_mask]))
        d_gross_sc = float(np.sum(gs1[~bb_mask] - gs0[~bb_mask]))
        d_credit = float(aux["credit_s"][slot, 1] - aux["credit_s"][slot, 0])

        # 4-way NP alignment-change partition
        dc = c_np_seq[:, slot + 1] - c_np_seq[:, slot] if len(c_np_seq) else np.zeros(0, float)
        c_dir_class = _classify_c_dir(dc)
        np_opposes_eq = _np_opposes(moved, d_shielded, d_np_live_total)
        if cap_mode == 1 and c_dir_class in ("all_nonneg", "all_nonpos"):
            require(
                not np_opposes_eq,
                f"cap_live same-direction opposition violation: slot={slot} class={c_dir_class} "
                f"d_eq={d_shielded} d_live={d_np_live_total}",
            )

        out.append(dict(
            slot=slot,
            moved=moved,
            hinge_i=hinge_i,
            hinge_j=hinge_j,
            span=int(hinge_j - hinge_i) if hinge_j > 0 else 0,
            amount=amount,
            peak=float(steps[slot, 1]),
            drop=float(steps[slot, 2]),
            before=float(r_prev),
            after=float(r_cur),
            d_rmsd=float(d_rmsd),
            d_shape=float(d_shape),
            d_rg=float(d_rg),
            d_rerr=float(d_rerr),
            d_rg_sq=float(d_rg_sq),
            d_ds_sq=float(d_ds_sq),
            direction="closer" if d_rmsd < -TOL else ("farther" if d_rmsd > TOL else "tied"),
            shape_dir="closer" if d_shape < -TOL else ("farther" if d_shape > TOL else "tied"),
            rg_dir="expanding" if d_rg > TOL else ("contracting" if d_rg < -TOL else "tied"),
            c_dir_class=c_dir_class,
            np_opposes_eq=np_opposes_eq,
            derivs=dict(
                d_total=float(drv[0]),
                d_polar_bb=float(drv[1]),
                d_polar_sc=float(drv[2]),
                d_clash=float(drv[3]),
                d_hb=float(drv[4]),
                d_np=float(drv[5]),
                d_burial=float(drv[6]),
                d_internal=float(drv[7]),
            ),
            terms=dict(
                d_clash=d_clash,
                d_polar=d_polar,
                d_polar_bb=d_polar_bb,
                d_polar_sc=d_polar_sc,
                d_gross=d_gross,
                d_gross_bb=d_gross_bb,
                d_gross_sc=d_gross_sc,
                d_credit=d_credit,
                d_internal=d_internal,
                d_burial=d_burial,
                d_shielded=d_shielded,
                d_np_cap_eq=d_np_cap_eq,
                d_np_cap_live=d_np_cap_live,
                d_np_pair_eq=d_np_pair_eq,
                d_np_pair_lag=d_np_pair_lag,
                d_np_lag=d_np_lag,
                d_np_lin=d_np_lin,
                d_np_live_total=d_np_live_total,
                d_hb_eq=d_hb_eq,
                d_hb_lag=d_hb_lag,
                d_hb_total=d_hb_total,
            ),
        ))
        prev_bb = cur_bb
        r_prev, ds_prev, rg_prev, re_prev, rgsq_prev, dssq_prev = (
            r_cur, ds_cur, rg_cur, re_cur, rgsq_cur, dssq_cur
        )
    return out
