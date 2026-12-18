"""Independent SciPy energy, shell, HB-trajectory, and step-decomposition verifier
for the Rung 31 responsive backbone-binding + bounded 3D coordination study.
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


def coord_transforms(n_local, s_raw):
    nl = np.asarray(n_local, float)
    s = np.asarray(s_raw, float)
    H = R_CAP - nl
    r_unb = nl + s
    r_sat = nl + (H * s) / (H + s)
    r_tanh = nl + H * np.tanh(s / H)
    return r_unb, r_sat, r_tanh


def site_terms_scipy(coord_mode, site_law, b, r_unb, r_sat, I, k, alpha):
    """Independent vectorized SciPy recomputation of (polar, v_eq, lag, align_term, coord_term)."""
    b = np.asarray(b, float)
    r_unb = np.asarray(r_unb, float)
    r_sat = np.asarray(r_sat, float)
    I = np.asarray(I, float)
    k = np.asarray(k, float)
    if coord_mode == 0:
        r = np.full_like(r_sat, 6.0)
    elif coord_mode == 1:
        r = r_unb
    else:
        r = r_sat
    c = np.minimum(b, I)
    polar = WEIGHT * (b - c)
    vmin_c = scipy_vmin(c, r)
    log_k = scipy_log_i0(k)
    align_term = -WEIGHT * c * log_k
    coord_term = WEIGHT * (k * k / r)
    if site_law == 2:  # SITE_EQ
        v_eq = WEIGHT * vmin_c
        lag = np.zeros_like(b)
    else:
        vk = k * k / r - c * log_k
        lag = WEIGHT * (vk - vmin_c)
        if site_law == 1:  # SITE_CLR
            v_eq = WEIGHT * vmin_c
        elif site_law == 3:  # SITE_BLIND
            v_eq = WEIGHT * alpha * scipy_vmin(b, r)
        else:  # SITE_LAG
            v_eq = np.zeros_like(b)
    return (
        polar.sum(axis=-1),
        v_eq.sum(axis=-1),
        lag.sum(axis=-1),
        align_term.sum(axis=-1),
        coord_term.sum(axis=-1),
    )


def _scipy_r0(k):
    k = np.asarray(k, float)
    return i1e(k) / i0e(k)


def replay_hb_scipy(hb_mode, hb_touched, hb_untouched, hb_eq0):
    """Independently replay all nh backbone H-bond edges across all 32 sweeps in SciPy.

    hb_touched rows: [edge_idx, donor_i, acceptor_j, c0, c_slot0, c_slot1, c_slot2, c_slot3, k0, k_end]
    Returns (hb_eq_shift_pair(4,2), hb_lag_pair(4,2), end_hb_eq_shift, end_hb_lag, end_hb_eq, errs).
    """
    n_unt = int(hb_untouched["n_untouched"])
    arr = np.asarray(hb_touched, float).reshape(-1, 10) if len(hb_touched) else np.zeros((0, 10), float)
    c_seq = arr[:, 3:8]  # shape (m, 5): [c0, c_post0, c_post1, c_post2, c_post3]
    k0_rec = arr[:, 8]
    kend_rec = arr[:, 9]

    hb_eq_seq = np.array([
        float(HB_WEIGHT * np.sum(scipy_vmin(c_seq[:, idx], np.full(len(arr), HB_R)))) if len(arr) else 0.0
        for idx in range(5)
    ])
    err_hb_eq0 = abs(hb_eq_seq[0] - float(hb_eq0))

    if hb_mode == 0:  # HB_HELD
        eq_shift_pair = np.zeros((4, 2), float)
        lag_pair = np.zeros((4, 2), float)
        k0_exp = scipy_opt_k(c_seq[:, 0], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kend_exp = scipy_opt_k(c_seq[:, 4], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        errs = dict(
            hb_eq0=err_hb_eq0,
            hb_k0=float(np.max(np.abs(k0_exp - k0_rec))) if len(arr) else 0.0,
            hb_kend=float(np.max(np.abs(kend_exp - kend_rec))) if len(arr) else 0.0,
            hb_k0_unt=abs(float(hb_untouched["k0_untouched"]) - 0.0),
            hb_kend_unt=abs(float(hb_untouched["k_end_untouched"]) - 0.0),
        )
        return eq_shift_pair, lag_pair, 0.0, 0.0, float(hb_eq_seq[4]), errs

    if hb_mode == 1:  # HB_EQ
        eq_shift_pair = np.stack((hb_eq_seq[:-1], hb_eq_seq[1:]), axis=1) - hb_eq_seq[0]
        lag_pair = np.zeros((4, 2), float)
        k0_exp = scipy_opt_k(c_seq[:, 0], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        kend_exp = scipy_opt_k(c_seq[:, 4], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
        errs = dict(
            hb_eq0=err_hb_eq0,
            hb_k0=float(np.max(np.abs(k0_exp - k0_rec))) if len(arr) else 0.0,
            hb_kend=float(np.max(np.abs(kend_exp - kend_rec))) if len(arr) else 0.0,
            hb_k0_unt=abs(float(hb_untouched["k0_untouched"]) - 0.0),
            hb_kend_unt=abs(float(hb_untouched["k_end_untouched"]) - 0.0),
        )
        return eq_shift_pair, lag_pair, float(hb_eq_seq[4] - hb_eq_seq[0]), 0.0, float(hb_eq_seq[4]), errs

    # HB_FIXED (2) or HB_LIVE (3): warm init 8 r=6 updates from K*(0.88, 6)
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

    eq_shift_pair = np.zeros((4, 2), float)
    lag_pair = np.zeros((4, 2), float)

    def hb_total(c_vec, k_vec, k_unt):
        quad = HB_WEIGHT * (n_unt * (k_unt * k_unt) + (float(np.sum(k_vec * k_vec)) if len(k_vec) else 0.0)) / HB_R
        lin = -HB_WEIGHT * float(np.sum(c_vec * scipy_log_i0(k_vec))) if len(k_vec) else 0.0
        return quad + lin

    cur_idx = 0
    for s in range(32):
        if s % 8 == 3:
            slot = s // 8
            # Pre-move (side 0): c_seq[:, cur_idx]
            tot_pre = hb_total(c_seq[:, cur_idx], k_t, k_u)
            eq_shift_pair[slot, 0] = hb_eq_seq[cur_idx] - hb_eq_seq[0]
            lag_pair[slot, 0] = tot_pre - hb_eq_seq[cur_idx]
            # Post-move (side 1): c_seq[:, slot + 1] at unchanged k_t, k_u
            cur_idx = slot + 1
            tot_post = hb_total(c_seq[:, cur_idx], k_t, k_u)
            eq_shift_pair[slot, 1] = hb_eq_seq[cur_idx] - hb_eq_seq[0]
            lag_pair[slot, 1] = tot_post - hb_eq_seq[cur_idx]
        if hb_mode == 3:
            if len(arr):
                k_t = k_t + c_seq[:, cur_idx] * _scipy_r0(k_t) - k_t / 3.0
            k_u *= 2.0 / 3.0

    err_kend = float(np.max(np.abs(k_t - kend_rec))) if len(arr) else 0.0
    err_kend_u = abs(k_u - float(hb_untouched["k_end_untouched"]))
    tot_end = hb_total(c_seq[:, 4], k_t, k_u)
    end_eq_shift = float(hb_eq_seq[4] - hb_eq_seq[0])
    end_lag = float(tot_end - hb_eq_seq[4])
    errs = dict(
        hb_eq0=err_hb_eq0,
        hb_k0=err_k0,
        hb_kend=err_kend,
        hb_k0_unt=err_k0_u,
        hb_kend_unt=err_kend_u,
    )
    return eq_shift_pair, lag_pair, end_eq_shift, end_lag, float(hb_eq_seq[4]), errs


def verify_trial(t, trial, cfg, blind_alpha):
    """Independently verify endpoint energy, step ledger, HB replay, and trace descent."""
    _, coord_mode, site_law, _, site_live, hb_mode = cfg
    n_res = len(t["bb"])
    n_local = site_n_local(t["sites"], n_res)
    bb_mask = np.array([int(z[1]) in (3, 4) for z in t["sites"]], dtype=bool)

    sh = trial["shell"]
    b0 = np.array([z[2] for z in t["sites"]], float)
    s0 = np.asarray(t["s_raw"], float)
    b_seq = np.vstack([b0, np.asarray(sh["exposure"], float)])
    s_seq = np.vstack([s0, np.asarray(sh["s_raw"], float)])
    r_unb_seq, r_sat_seq, _ = coord_transforms(n_local[None, :], s_seq)
    err_rsat_rec = float(np.max(np.abs(r_sat_seq[1:] - np.asarray(sh["r_sat"], float))))

    b_pair = np.stack((b_seq[:-1], b_seq[1:]), axis=1)
    r_unb_pair = np.stack((r_unb_seq[:-1], r_unb_seq[1:]), axis=1)
    r_sat_pair = np.stack((r_sat_seq[:-1], r_sat_seq[1:]), axis=1)
    I_pair = np.asarray(sh["I"], float)
    K_pair = np.asarray(sh["K"], float)

    off_seq = np.vstack([[0.0, 0.0], np.asarray(sh["offsets"], float)])
    off_pair = np.stack((off_seq[:-1], off_seq[1:]), axis=1)
    solv_pair = off_pair.sum(axis=-1)

    polar_s, veq_s, lag_s, align_s, coord_s = site_terms_scipy(
        coord_mode, site_law, b_pair, r_unb_pair, r_sat_pair, I_pair, K_pair, blind_alpha
    )
    # Backbone vs side-chain polar deficit decomposition
    c_pair = np.minimum(b_pair, I_pair)
    polar_site_pair = WEIGHT * (b_pair - c_pair)
    polar_bb_pair = polar_site_pair[:, :, bb_mask].sum(axis=-1)
    polar_sc_pair = polar_site_pair[:, :, ~bb_mask].sum(axis=-1)

    # Independent 32-sweep HB replay
    hb_eq_shift_pair, hb_lag_pair, end_hb_shift, end_hb_lag, end_hb_eq, hb_errs = replay_hb_scipy(
        hb_mode, trial["hb_touched"], trial["hb_untouched"], t["terms"]["hb"]
    )
    err_sh_hbeq = abs(float(sh["hb_eq"][-1]) - end_hb_eq)

    # Ledger columns: [i, j, amount, count, pre(8), post(8), bb(12*n)]
    # pre/post(8): clash, polar, internal, site_lag, site_veq, solvent, hb_eq_shift, hb_lag
    moves = np.asarray(trial["moves"], float)
    parts = moves[:, 4:20].reshape(4, 2, 8)

    err_polar = float(np.max(np.abs(parts[:, :, 1] - polar_s)))
    err_lag = float(np.max(np.abs(parts[:, :, 3] - lag_s)))
    err_veq = float(np.max(np.abs(parts[:, :, 4] - veq_s)))
    err_solv = float(np.max(np.abs(parts[:, :, 5] - solv_pair)))
    err_hb_sh = float(np.max(np.abs(parts[:, :, 6] - hb_eq_shift_pair)))
    err_hb_lg = float(np.max(np.abs(parts[:, :, 7] - hb_lag_pair)))

    step_totals = parts.sum(axis=-1)
    step_drops = step_totals[:, 0] - step_totals[:, 1]
    err_drop = float(np.max(np.abs(step_drops - np.asarray(trial["steps"], float)[:, 2])))

    # Endpoint recomputation
    p_end, v_end, l_end, _, _ = site_terms_scipy(
        coord_mode, site_law, b_seq[-1], r_unb_seq[-1], r_sat_seq[-1],
        np.asarray(trial["I"], float), np.asarray(trial["K"], float), blind_alpha
    )
    err_end_p = abs(float(p_end) - trial["polar"])
    err_end_v = abs(float(v_end) - trial["v_eq"])
    err_end_l = abs(float(l_end) - trial["lag"])
    err_end_s = abs(float(off_seq[-1].sum()) - trial["solvent"])
    err_end_hsh = abs(end_hb_shift - trial["hb_eq_shift"])
    err_end_hlg = abs(end_hb_lag - trial["hb_lag"])

    # Score recomputation (common, own, inherited)
    base_inh = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inh - t["terms"]["hb"] - t["terms"]["directional"]
    m_end = base_decomp + trial["clash"] + trial["polar"] + trial["solvent"] + trial["internal"]
    c_end = np.minimum(b_seq[-1], np.asarray(trial["I"], float))
    v_sat_end = float(WEIGHT * np.sum(scipy_vmin(c_end, r_sat_seq[-1])))
    hb_own = float(t["terms"]["hb"]) if hb_mode == 0 else end_hb_eq

    err_common = abs((m_end + end_hb_eq + v_sat_end) - trial["score_common"])
    err_own = abs((m_end + hb_own + trial["v_eq"]) - trial["score_own"])
    err_inh = abs((base_inh + trial["clash"] + trial["polar"] + trial["v_eq"]
                   + trial["solvent"] + trial["internal"] + trial["hb_eq_shift"]) - trial["score_inherited"])

    errors = dict(
        rsat_rec=err_rsat_rec,
        sh_hbeq=err_sh_hbeq,
        step_polar=err_polar,
        step_lag=err_lag,
        step_veq=err_veq,
        step_solv=err_solv,
        step_hb_shift=err_hb_sh,
        step_hb_lag=err_hb_lg,
        step_drop=err_drop,
        end_polar=err_end_p,
        end_veq=err_end_v,
        end_lag=err_end_l,
        end_solv=err_end_s,
        end_hb_shift=err_end_hsh,
        end_hb_lag=err_end_hlg,
        score_common=err_common,
        score_own=err_own,
        score_inherited=err_inh,
        **hb_errs,
    )
    require(max(errors.values()) < 1e-6, f"verify_trial mismatch: {errors}")

    if not site_live and site_law != 2:
        k_end = np.asarray(trial["K"], float)
        require(np.allclose(K_pair, k_end[None, None, :], atol=1e-14, rtol=0.0), "fixed site K drifted")

    return errors, dict(
        d_clash=np.diff(parts[:, :, 0], axis=1)[:, 0],
        d_polar=np.diff(parts[:, :, 1], axis=1)[:, 0],
        d_polar_bb=np.diff(polar_bb_pair, axis=1)[:, 0],
        d_polar_sc=np.diff(polar_sc_pair, axis=1)[:, 0],
        d_internal=np.diff(parts[:, :, 2], axis=1)[:, 0],
        d_lag=np.diff(parts[:, :, 3], axis=1)[:, 0],
        d_veq=np.diff(parts[:, :, 4], axis=1)[:, 0],
        d_burial=np.diff(off_pair[:, :, 0], axis=1)[:, 0],
        d_shielded=np.diff(off_pair[:, :, 1], axis=1)[:, 0],
        d_hb_eq=np.diff(parts[:, :, 6], axis=1)[:, 0],
        d_hb_lag=np.diff(parts[:, :, 7], axis=1)[:, 0],
        d_hb_total=np.diff(parts[:, :, 6] + parts[:, :, 7], axis=1)[:, 0],
        d_align=np.diff(align_s, axis=1)[:, 0],
        d_coord=np.diff(coord_s, axis=1)[:, 0],
        d_gross=WEIGHT * np.diff(b_pair.sum(axis=-1), axis=1)[:, 0],
        d_credit=WEIGHT * np.diff(c_pair.sum(axis=-1), axis=1)[:, 0],
    )


def analyze_moves(t, trial, cfg, ref, blind_alpha):
    """Per-step RMSD, Ds, Rg, and term changes for one selected trial."""
    _, term_d = verify_trial(t, trial, cfg, blind_alpha)
    n = len(ref)
    frames = np.asarray(trial["moves"], float)[:, 20:].reshape(4, n, 4, 3)
    require(np.array_equal(frames[-1], np.asarray(trial["bb"], float)), "endpoint frame match")
    steps = np.asarray(trial["steps"], float)
    trace = np.asarray(trial["trace"], float)[1:].reshape(32, 3)[3::8, :2]
    accepted = trace[:, 0] > trace[:, 1]
    require(np.array_equal(accepted, steps[:, 2] > 0.0), "accepted flags")

    prev = shape_metrics(t["bb"], ref)
    out = []
    for s in range(4):
        cur = shape_metrics(frames[s], ref)
        moved = bool(accepted[s])
        d_rmsd = cur[0] - prev[0]
        d_shape = cur[1] - prev[1]
        d_rg = cur[2] - prev[2]
        d_rerr = cur[3] - prev[3]
        if not moved:
            direction = "rejected"
            shape_dir = "rejected"
            rg_dir = "rejected"
        else:
            direction = "inward" if d_rmsd < -TOL else ("outward" if d_rmsd > TOL else "tie")
            shape_dir = "inward" if d_shape < -TOL else ("outward" if d_shape > TOL else "tie")
            rg_dir = "expanding" if d_rg > TOL else ("contracting" if d_rg < -TOL else "tie")
        out.append(dict(
            slot=s,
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
            terms={k: float(v[s]) for k, v in term_d.items()},
        ))
        prev = cur
    return out
