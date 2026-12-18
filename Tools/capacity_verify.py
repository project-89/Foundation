"""Independent SciPy energy, shell, and step-decomposition verifier for fold-capacity."""
import numpy as np

from check_collective_return import align
from contact_panel import require
from test_capacity_model import WEIGHT, scipy_log_i0, scipy_vmin

TOL = 1e-8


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


def site_terms_scipy(law, b, r_geom, I, k, alpha):
    """Independent vectorized SciPy recomputation of (polar, v_eq, lag, align_term, coord_term)."""
    b = np.asarray(b, float)
    r_geom = np.asarray(r_geom, float)
    I = np.asarray(I, float)
    k = np.asarray(k, float)
    r = np.full_like(r_geom, 6.0) if law in (0, 1) else r_geom
    c = np.minimum(b, I)
    polar = np.zeros_like(b) if law == 1 else WEIGHT * (b - c)
    vmin_c = scipy_vmin(c, r)
    if law == 4:
        v_eq = WEIGHT * vmin_c
        lag = np.zeros_like(b)
        log_k = scipy_log_i0(k)
        align_term = -WEIGHT * c * log_k
        coord_term = WEIGHT * (k * k / r)
    else:
        log_k = scipy_log_i0(k)
        align_term = -WEIGHT * c * log_k
        coord_term = WEIGHT * (k * k / r)
        vk = k * k / r - c * log_k
        lag = WEIGHT * (vk - vmin_c)
        if law == 3:
            v_eq = WEIGHT * vmin_c
        elif law == 5:
            v_eq = WEIGHT * alpha * scipy_vmin(b, r)
        else:
            v_eq = np.zeros_like(b)
    return (
        polar.sum(axis=-1),
        v_eq.sum(axis=-1),
        lag.sum(axis=-1),
        align_term.sum(axis=-1),
        coord_term.sum(axis=-1),
    )


def verify_trial(t, trial, cfg, blind_alpha):
    """Independently verify endpoint energy, step ledger, and trace descent."""
    _, law, _, living = cfg
    sh = trial["shell"]
    b0 = np.array([z[2] for z in t["sites"]], float)
    r0 = np.asarray(t["r_eff"], float)
    b_seq = np.vstack([b0, np.asarray(sh["exposure"], float)])
    r_seq = np.vstack([r0, np.asarray(sh["r_eff"], float)])
    b_pair = np.stack((b_seq[:-1], b_seq[1:]), axis=1)   # (4, 2, n_sites)
    r_pair = np.stack((r_seq[:-1], r_seq[1:]), axis=1)
    I_pair = np.asarray(sh["I"], float)
    K_pair = np.asarray(sh["K"], float)

    off_seq = np.vstack([[0.0, 0.0], np.asarray(sh["offsets"], float)])
    off_pair = np.stack((off_seq[:-1], off_seq[1:]), axis=1)  # (4, 2, 2)
    solv_pair = off_pair.sum(axis=-1)

    polar_s, veq_s, lag_s, align_s, coord_s = site_terms_scipy(
        law, b_pair, r_pair, I_pair, K_pair, blind_alpha
    )
    # Ledger columns: [i, j, amount, count, pre(6), post(6), bb(12*n)]
    # pre/post(6): clash, polar, internal, lag, v_eq, solvent
    moves = np.asarray(trial["moves"], float)
    parts = moves[:, 4:16].reshape(4, 2, 6)

    err_polar = float(np.max(np.abs(parts[:, :, 1] - polar_s)))
    err_lag = float(np.max(np.abs(parts[:, :, 3] - lag_s)))
    err_veq = float(np.max(np.abs(parts[:, :, 4] - veq_s)))
    err_solv = float(np.max(np.abs(parts[:, :, 5] - solv_pair)))

    step_totals = parts.sum(axis=-1)  # (4, 2)
    step_drops = step_totals[:, 0] - step_totals[:, 1]
    err_drop = float(np.max(np.abs(step_drops - np.asarray(trial["steps"], float)[:, 2])))

    # Endpoint recomputation
    p_end, v_end, l_end, _, _ = site_terms_scipy(
        law, b_seq[-1], r_seq[-1], np.asarray(trial["I"], float), np.asarray(trial["K"], float), blind_alpha
    )
    err_end_p = abs(float(p_end) - trial["polar"])
    err_end_v = abs(float(v_end) - trial["v_eq"])
    err_end_l = abs(float(l_end) - trial["lag"])
    err_end_s = abs(float(off_seq[-1].sum()) - trial["solvent"])

    base_inh = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    eq_sum = trial["clash"] + trial["polar"] + trial["v_eq"] + trial["solvent"] + trial["internal"]
    err_score = abs(base_inh + eq_sum - trial["score"])
    err_decomp = abs(base_inh - t["terms"]["hb"] - t["terms"]["directional"] + eq_sum - trial["score_decomp"])

    errors = dict(
        step_polar=err_polar,
        step_lag=err_lag,
        step_veq=err_veq,
        step_solv=err_solv,
        step_drop=err_drop,
        end_polar=err_end_p,
        end_veq=err_end_v,
        end_lag=err_end_l,
        end_solv=err_end_s,
        score=err_score,
        score_decomp=err_decomp,
    )
    require(max(errors.values()) < 1e-6, f"verify_trial mismatch: {errors}")

    if not living and law != 4:
        k_end = np.asarray(trial["K"], float)
        require(np.allclose(K_pair, k_end[None, None, :], atol=1e-14, rtol=0.0), "fixed K drifted")

    return errors, dict(
        d_clash=np.diff(parts[:, :, 0], axis=1)[:, 0],
        d_polar=np.diff(parts[:, :, 1], axis=1)[:, 0],
        d_internal=np.diff(parts[:, :, 2], axis=1)[:, 0],
        d_lag=np.diff(parts[:, :, 3], axis=1)[:, 0],
        d_veq=np.diff(parts[:, :, 4], axis=1)[:, 0],
        d_burial=np.diff(off_pair[:, :, 0], axis=1)[:, 0],
        d_shielded=np.diff(off_pair[:, :, 1], axis=1)[:, 0],
        d_align=np.diff(align_s, axis=1)[:, 0],
        d_coord=np.diff(coord_s, axis=1)[:, 0],
        d_gross=WEIGHT * np.diff(b_pair.sum(axis=-1), axis=1)[:, 0],
        d_credit=WEIGHT * np.diff(np.minimum(b_pair, I_pair).sum(axis=-1), axis=1)[:, 0],
    )


def analyze_moves(t, trial, cfg, ref, blind_alpha):
    """Per-step RMSD, Ds, Rg, and term changes for one selected trial."""
    _, term_d = verify_trial(t, trial, cfg, blind_alpha)
    n = len(ref)
    frames = np.asarray(trial["moves"], float)[:, 16:].reshape(4, n, 4, 3)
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
        else:
            direction = "inward" if d_rmsd < -TOL else ("outward" if d_rmsd > TOL else "tie")
            shape_dir = "inward" if d_shape < -TOL else ("outward" if d_shape > TOL else "tie")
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
            drop=float(steps[s, 2]),
            terms={k: float(v[s]) for k, v in term_d.items()},
        ))
        prev = cur
    return out
