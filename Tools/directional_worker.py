"""Blind candidate-only inference worker for the Rung 31 directional water-occlusion,
concerted crankshaft motion, and joint living HB + phase-resolved NP study.

Receives ONLY shuffled anonymous backbones, sequences, common springs, and
unoriented pair indices. No target IDs, compact/extended labels, native
coordinates, native contacts, or neural models ever enter this process.
"""
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from directional_calibrate import (
    build_directional_lib,
    directional_counts,
    eval_directional_shell,
)
from fit_angles import angles
from fit_model import SLOTS, solve as inherited_solve
from funnel_model import initialize
from test_capacity_model import scipy_vmin
from tip_archive import checked, pack, save
from tip_coarse import pose


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


# Frozen amplitude-matching factor for isotropic polar control, calibrated once on
# the disjoint archived water-response geometry pool (directional_calibrate.py).
ISO_AMP_SCALE = 0.7159307648681069

WEIGHT = 1.60
HB_WEIGHT = 22.0
HB_R = 6.0

# Locked 12-arm matrix:
# (motion_code, shell_mode, site_law, hb_mode, np_mode)
# motion_code: 3 = block crankshaft (spans 4,8,12), 4 = single open torsion (phi/psi)
# shell_mode:  0 = SHELL_ISO, 1 = SHELL_FWD, 2 = SHELL_ISO_AMP (polar_scale = ISO_AMP_SCALE)
# site_law:    0 = DSITE_POLAR_ONLY (no site V), 1 = DSITE_SAT_CLR (historical Arm 14 bridge)
# hb_mode:     0 = HB_HELD, 1 = HB_EQ, 2 = HB_FIXED, 3 = HB_LIVE
# np_mode:     0 = NP_EQ,   1 = NP_FIXED, 2 = NP_LIVE
ARMS = {
    "block_fwd_hb_live_np_live":         (3, 1, 0, 3, 2),  # 1: PRIMARY
    "block_iso_hb_live_np_live":         (3, 0, 0, 3, 2),  # 2: directional effect (1 vs 2)
    "block_iso_amp_hb_live_np_live":     (3, 2, 0, 3, 2),  # 3: amplitude control (1 vs 3)
    "single_fwd_hb_live_np_live":        (4, 1, 0, 3, 2),  # 4: motion effect (1 vs 4)
    "single_iso_hb_live_np_live":        (4, 0, 0, 3, 2),  # 5: shell x motion interaction
    "block_fwd_hb_eq_np_live":           (3, 1, 0, 1, 2),  # 6: HB zero-lag control (1 vs 6)
    "block_fwd_hb_fixed_np_live":        (3, 1, 0, 2, 2),  # 7: HB adaptation control (1 vs 7)
    "block_fwd_hb_live_np_eq":           (3, 1, 0, 3, 0),  # 8: NP zero-lag control (1 vs 8)
    "block_fwd_hb_live_np_fixed":        (3, 1, 0, 3, 1),  # 9: NP adaptation control (1 vs 9)
    "block_fwd_hb_held_np_live":         (3, 1, 0, 0, 2),  # 10: cooperative HB ablation (1 vs 10)
    "block_iso_hb_live_np_eq":           (3, 0, 0, 3, 0),  # 11: historical bridge without site
    "block_iso_hb_live_np_eq_sat_site":  (3, 0, 1, 3, 0),  # 12: historical Arm 14 bridge with site
}

PRIMARY_ARM = "block_fwd_hb_live_np_live"
N_SHARDS = 8


def _ca_rg(bb):
    ca = np.asarray(bb, float)[:, 1, :]
    c = ca - ca.mean(axis=0, keepdims=True)
    return float(np.sqrt(np.mean(np.sum(c * c, axis=1))))


def _extract_hits(mat):
    return [
        [i // 3, SLOTS[i % 3], j // 3, SLOTS[j % 3], float(mat[i, j])]
        for i, j in np.argwhere(mat > 0.0).tolist()
    ]


def _starts_by(rows, key, nested=None):
    if nested is None:
        return {
            arm: min(range(len(trials)), key=lambda k: trials[k][key])
            for arm, trials in rows.items()
        }
    return {
        arm: min(range(len(trials)), key=lambda k: trials[k][nested][key])
        for arm, trials in rows.items()
    }


def _score_checkpoint(vals, I_vec, shells_mat, hb_eq0, hb_eq_ckpt, base_inherited, base_decomp,
                      shell_mode, site_law, hb_mode, iso_amp):
    """Compute F_common and all endpoint cross-scores from checkpoint coordinates/shells."""
    clash, polar, internal, site_lag, v_eq, solvent, hb_eq_shift, hb_lag, np_lag = vals
    b_iso = shells_mat[:, 0]
    b_fwd = shells_mat[:, 1]
    b_cone = shells_mat[:, 2]
    b_hemi = shells_mat[:, 3]
    b_rev = shells_mat[:, 4]
    r_sat = shells_mat[:, 5]

    polar_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    polar_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I_vec, 0.0)))
    polar_iso_amp = float(WEIGHT * iso_amp * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    polar_cone = float(WEIGHT * np.sum(np.maximum(b_cone - I_vec, 0.0)))
    polar_hemi = float(WEIGHT * np.sum(np.maximum(b_hemi - I_vec, 0.0)))
    polar_rev = float(WEIGHT * np.sum(np.maximum(b_rev - I_vec, 0.0)))

    exp_polar = polar_fwd if shell_mode == 1 else (polar_iso_amp if shell_mode == 2 else polar_iso)
    require(abs(polar - exp_polar) < 1e-8, f"checkpoint polar mismatch {polar} vs {exp_polar}")

    c_iso = np.minimum(b_iso, I_vec)
    v_sat_iso = float(WEIGHT * np.sum(scipy_vmin(c_iso, r_sat)))
    if site_law == 1:
        require(abs(v_eq - v_sat_iso) < 1e-8, "checkpoint v_eq parity for bridge Arm 12")
    else:
        require(v_eq == 0.0 and site_lag == 0.0, "polar-only site law must have zero site V/lag")

    m_no_polar = base_decomp + clash + solvent + internal
    hb_own = hb_eq0 if hb_mode == 0 else hb_eq_ckpt

    return dict(
        score_common=float(m_no_polar + polar_fwd + hb_eq_ckpt),
        score_iso_common=float(m_no_polar + polar_iso + hb_eq_ckpt),
        score_iso_amp_common=float(m_no_polar + polar_iso_amp + hb_eq_ckpt),
        score_cone_common=float(m_no_polar + polar_cone + hb_eq_ckpt),
        score_hemi_common=float(m_no_polar + polar_hemi + hb_eq_ckpt),
        score_rev_common=float(m_no_polar + polar_rev + hb_eq_ckpt),
        score_site_sat=float(m_no_polar + polar_iso + hb_eq_ckpt + v_sat_iso),
        score_fwd_site_sat=float(m_no_polar + polar_fwd + hb_eq_ckpt + v_sat_iso),
        score_own=float(m_no_polar + polar + hb_own + v_eq),
        score_inherited=float(base_inherited + clash + polar + v_eq + solvent + internal + hb_eq_shift),
        clash=float(clash),
        polar=float(polar),
        polar_fwd=polar_fwd,
        polar_iso=polar_iso,
        polar_iso_amp=polar_iso_amp,
        internal=float(internal),
        lag=float(site_lag),
        v_eq=float(v_eq),
        solvent=float(solvent),
        hb_eq_end=float(hb_eq_ckpt),
        hb_eq_shift=float(hb_eq_shift),
        hb_lag=float(hb_lag),
        np_lag=float(np_lag),
    )


def solve_arm(lib, aa, data, springs, t, sh0, idx, original_off, nh, n_np, start, cfg, iso_amp):
    n = len(aa)
    motion, shell_mode, site_law, hb_mode, np_mode = cfg
    polar_scale = float(iso_amp) if shell_mode == 2 else 1.0
    b_init = sh0["b_fwd"] if shell_mode == 1 else sh0["b_iso"]
    r_sat_init = sh0["r_sat"]

    xyz = np.ascontiguousarray(pose(aa, t))
    theta = angles(t["bb"])

    values = np.empty(9)
    state = np.empty(n, np.int32)
    field = np.zeros((3 * n, 3))
    bb = np.empty((n, 4, 3))
    shells = np.zeros((3 * n, 6))

    mid_values = np.empty(9)
    mid_state = np.empty(n, np.int32)
    mid_field = np.zeros((3 * n, 3))
    mid_bb = np.empty((n, 4, 3))
    mid_shells = np.zeros((3 * n, 6))

    result = np.empty_like(theta)
    hits = np.zeros((3 * n, 3 * n))
    init_hits = np.zeros((3 * n, 3 * n))
    trace = np.empty(193)
    steps = np.zeros((8, 3))
    ledger = np.zeros((8, 22 + 12 * n))
    history = np.zeros((8, 2, 6 + 15 * n))
    hb_meta = np.empty((nh, 2), np.int32)
    hb_trace = np.empty((nh, 12))
    np_meta = np.empty((n_np, 4), np.int32)
    np_w = np.empty(n_np)
    np_trace = np.empty((n_np, 12))
    diag_counts = np.zeros(3, np.int32)

    code = lib.directional_run(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b_init.ctypes.data, r_sat_init.ctypes.data,
        springs.ctypes.data, theta.ctypes.data,
        start, 3, motion, shell_mode, site_law, hb_mode, np_mode, polar_scale,
        values.ctypes.data, state.ctypes.data, field.ctypes.data, bb.ctypes.data, shells.ctypes.data,
        mid_values.ctypes.data, mid_state.ctypes.data, mid_field.ctypes.data, mid_bb.ctypes.data,
        mid_shells.ctypes.data,
        result.ctypes.data, hits.ctypes.data, init_hits.ctypes.data,
        trace.ctypes.data, steps.ctypes.data, ledger.ctypes.data, history.ctypes.data,
        hb_meta.ctypes.data, hb_trace.ctypes.data,
        np_meta.ctypes.data, np_w.ctypes.data, np_trace.ctypes.data,
        diag_counts.ctypes.data,
    )
    require(code == 0, f"directional_run error {code}")
    require(
        np.isfinite(values).all()
        and np.isfinite(mid_values).all()
        and np.isfinite(trace).all()
        and np.isfinite(steps).all()
        and np.isfinite(ledger).all()
        and np.isfinite(history).all()
        and np.isfinite(hb_trace).all()
        and np.isfinite(np_trace).all(),
        "nonfinite directional output",
    )

    require(abs(float(np.sum(mid_values)) - float(trace[96])) < 1e-7, "mid checkpoint descent parity")
    require(abs(float(np.sum(values)) - float(trace[-1])) < 1e-7, "end checkpoint descent parity")
    require(float(np.max(np.diff(trace))) <= 1e-8, "monotonic trace descent")
    require(
        values[3] >= -1e-8 and values[7] >= -1e-8 and values[8] >= -1e-8
        and mid_values[3] >= -1e-8 and mid_values[7] >= -1e-8 and mid_values[8] >= -1e-8,
        "nonnegative lag",
    )
    if site_law == 0:
        require(values[3] == 0.0 and values[4] == 0.0 and mid_values[3] == 0.0 and mid_values[4] == 0.0,
                "polar-only zero site terms")
    if hb_mode in (0, 1):
        require(values[7] == 0.0 and mid_values[7] == 0.0, "hb held/eq zero lag")
    if np_mode == 0:
        require(values[8] == 0.0 and mid_values[8] == 0.0, "np eq zero lag")
    if site_law == 0 and hb_mode != 3 and np_mode != 2:
        require(np.array_equal(trace[2::3], trace[3::3]), "fully frozen coupling trace")

    mid_drift = float(np.linalg.norm(mid_bb - xyz[:, :4], axis=2).max())
    drift = float(np.linalg.norm(bb - xyz[:, :4], axis=2).max())
    require(float(steps[:, 1].max()) <= 0.4 + 1e-12, "move cap")
    require(mid_drift <= float(steps[:4, 1].sum()) + 1e-8, "mid move guard")
    require(drift <= float(steps[:, 1].sum()) + 1e-8, "end move guard")

    # History: (8, 2, 6 + 15*n) -> [burial, shielded, np_cap_avg, np_pair_eq, hb_eq, np_lin,
    #                               b_iso(3n), b_fwd(3n), s_iso(3n), I(3n), K(3n)]
    fld = history[:, :, 6:].reshape(8, 2, 5, 3 * n)[:, :, :, idx]
    require(np.array_equal(fld[:, 0, 4], fld[:, 1, 4]), "site K changed across backbone step")
    require(np.array_equal(fld[:-1, 1, 0], fld[1:, 0, 0]), "b_iso changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 1], fld[1:, 0, 1]), "b_fwd changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 2], fld[1:, 0, 2]), "s_iso changed during fixed-bb sweeps")
    require(float(np.max(np.abs(history[0, 0, :5] - original_off))) < 1e-8, "initial shell/hb/np match")

    # Lossless sparse compression of HB edge trajectories
    hb_touched_mask = np.any(hb_trace[:, :9] > 0.0, axis=1)
    hb_unt_mask = ~hb_touched_mask
    n_hb_unt = int(hb_unt_mask.sum())
    if n_hb_unt > 0:
        u0, um, ue = hb_trace[hb_unt_mask, 9], hb_trace[hb_unt_mask, 10], hb_trace[hb_unt_mask, 11]
        require(np.all(u0 == u0[0]) and np.all(um == um[0]) and np.all(ue == ue[0]), "untouched hb K uniformity")
        hb_k0_u, hb_km_u, hb_ke_u = float(u0[0]), float(um[0]), float(ue[0])
    else:
        hb_k0_u = hb_km_u = hb_ke_u = 0.0

    hb_touched = [
        [int(e), int(hb_meta[e, 0]), int(hb_meta[e, 1])] + hb_trace[e].tolist()
        for e in np.flatnonzero(hb_touched_mask)
    ]
    hb_untouched = dict(
        n_edges=int(nh),
        n_untouched=n_hb_unt,
        k0_untouched=hb_k0_u,
        k_mid_untouched=hb_km_u,
        k_end_untouched=hb_ke_u,
    )

    # Lossless sparse compression of phase-resolved NP state trajectories
    np_touched_mask = np.any(np_trace[:, :9] > 0.0, axis=1)
    np_unt_mask = ~np_touched_mask
    n_np_unt = int(np_unt_mask.sum())
    if n_np_unt > 0:
        u0, um, ue = np_trace[np_unt_mask, 9], np_trace[np_unt_mask, 10], np_trace[np_unt_mask, 11]
        require(np.all(u0 == u0[0]) and np.all(um == um[0]) and np.all(ue == ue[0]), "untouched np K uniformity")
        np_k0_u, np_km_u, np_ke_u = float(u0[0]), float(um[0]), float(ue[0])
        np_w_u = float(np.sum(np_w[np_unt_mask]))
    else:
        np_k0_u = np_km_u = np_ke_u = np_w_u = 0.0

    np_touched = [
        [int(u), int(np_meta[u, 0]), int(np_meta[u, 1]), int(np_meta[u, 2]),
         int(np_meta[u, 3]), float(np_w[u])] + np_trace[u].tolist()
        for u in np.flatnonzero(np_touched_mask)
    ]
    np_untouched = dict(
        n_states=int(n_np),
        n_untouched=n_np_unt,
        weight_untouched_sum=np_w_u,
        k0_untouched=np_k0_u,
        k_mid_untouched=np_km_u,
        k_end_untouched=np_ke_u,
    )

    shell = dict(
        offsets=(history[:, 1, :2] - history[0, 0, :2]).tolist(),
        np_cap_avg=history[:, 1, 2].tolist(),
        np_pair_eq=history[:, 1, 3].tolist(),
        hb_eq=history[:, 1, 4].tolist(),
        np_lin=history[:, :, 5].tolist(),
        b_iso=fld[:, 1, 0].tolist(),
        b_fwd=fld[:, 1, 1].tolist(),
        s_iso=fld[:, 1, 2].tolist(),
        I=fld[:, :, 3].tolist(),
        K=fld[:, :, 4].tolist(),
    )

    hb_eq0 = float(t["terms"]["hb"])
    base_inherited = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inherited - hb_eq0 - t["terms"]["directional"]

    mid_I = mid_field[idx, 0]
    mid_sh_mat = mid_shells[idx]
    mid_scores = _score_checkpoint(
        mid_values.tolist(), mid_I, mid_sh_mat, hb_eq0, float(history[3, 1, 4]),
        base_inherited, base_decomp, shell_mode, site_law, hb_mode, iso_amp,
    )
    mid_rec = dict(
        **mid_scores,
        drift=mid_drift,
        I=mid_I.tolist(),
        K=mid_field[idx, 1].tolist(),
        state=mid_state.tolist(),
        bb=mid_bb.tolist(),
        shells=mid_sh_mat.tolist(),
    )

    end_I = field[idx, 0]
    end_sh_mat = shells[idx]
    end_scores = _score_checkpoint(
        values.tolist(), end_I, end_sh_mat, hb_eq0, float(history[7, 1, 4]),
        base_inherited, base_decomp, shell_mode, site_law, hb_mode, iso_amp,
    )

    return dict(
        **end_scores,
        drift=drift,
        mid=mid_rec,
        trace=trace.tolist(),
        steps=steps.tolist(),
        hits=_extract_hits(hits),
        init_hits=_extract_hits(init_hits),
        I=end_I.tolist(),
        K=field[idx, 1].tolist(),
        state=state.tolist(),
        bb=bb.tolist(),
        angles=result.tolist(),
        shells=end_sh_mat.tolist(),
        moves=ledger.tolist(),
        shell=shell,
        hb_touched=hb_touched,
        hb_untouched=hb_untouched,
        np_touched=np_touched,
        np_untouched=np_untouched,
        diag_counts=dict(
            degenerate_proposals=int(diag_counts[0]),
            hb_prop_zero_sup=int(diag_counts[1]),
            np_prop_zero_sup=int(diag_counts[2]),
        ),
    )


def predict(lib, springs, item, iso_amp=ISO_AMP_SCALE):
    require(set(item) == {"bb", "sequence"}, "anonymous case schema")
    require(iso_amp > 0.0 and np.isfinite(iso_amp), "iso_amp must be > 0")
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    t = initialize(lib, aa, data, springs, item["bb"])
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
    bb_mask = np.array([int(z[1]) in (3, 4) for z in t["sites"]], dtype=bool)
    xyz0 = np.ascontiguousarray(pose(aa, t))
    sh0 = eval_directional_shell(lib, aa, data, xyz0, need_edges=False)
    nh, n_np = directional_counts(lib, aa, data)
    original_off = np.array([
        t["terms"]["burial"],
        t["terms"]["shielded"],
        sh0["np_cap_avg"],
        sh0["np_pair_eq"],
        t["terms"]["hb"],
    ])
    require(
        abs(sh0["burial"] - t["terms"]["burial"]) < 1e-8
        and abs(sh0["shielded"] - t["terms"]["shielded"]) < 1e-8
        and abs(sh0["hb_eq"] - t["terms"]["hb"]) < 1e-8
        and abs((sh0["np_cap_avg"] + sh0["np_pair_eq"]) - sh0["shielded"]) < 1e-10,
        "initial directional shell parity",
    )
    t["b_iso"] = sh0["b_iso"][idx].tolist()
    t["b_fwd"] = sh0["b_fwd"][idx].tolist()
    t["b_cone"] = sh0["b_cone"][idx].tolist()
    t["b_hemi"] = sh0["b_hemi"][idx].tolist()
    t["b_rev"] = sh0["b_rev"][idx].tolist()
    t["s_iso"] = sh0["s_iso"][idx].tolist()
    t["s_fwd"] = sh0["s_fwd"][idx].tolist()
    t["r_sat"] = sh0["r_sat"][idx].tolist()
    t["np_cap_avg"] = float(sh0["np_cap_avg"])
    t["np_pair_eq"] = float(sh0["np_pair_eq"])
    t["nh"] = int(nh)
    t["n_np"] = int(n_np)

    rows = {
        arm: [
            solve_arm(lib, aa, data, springs, t, sh0, idx, original_off, nh, n_np, k, cfg, iso_amp)
            for k in range(3)
        ]
        for arm, cfg in ARMS.items()
    }

    # Static steric prepack readout (no backbone motion, no K updates)
    neutral = inherited_solve(lib, aa, data, springs, t, 0, (3, 0, False),
                              detail=np.zeros((4, 12 + 12 * n)))
    for key in ("trace", "steps", "K", "lag"):
        neutral.pop(key)
    I0 = np.asarray(neutral["I"], float)
    b_iso0 = sh0["b_iso"][idx]
    b_fwd0 = sh0["b_fwd"][idx]
    b_cone0 = sh0["b_cone"][idx]
    b_hemi0 = sh0["b_hemi"][idx]
    b_rev0 = sh0["b_rev"][idx]
    r_sat0 = sh0["r_sat"][idx]

    p_iso_vec = WEIGHT * np.maximum(b_iso0 - I0, 0.0)
    p_fwd_vec = WEIGHT * np.maximum(b_fwd0 - I0, 0.0)
    p_iso0 = float(p_iso_vec.sum())
    p_fwd0 = float(p_fwd_vec.sum())
    p_iso_amp0 = float(iso_amp * p_iso0)
    p_cone0 = float(WEIGHT * np.sum(np.maximum(b_cone0 - I0, 0.0)))
    p_hemi0 = float(WEIGHT * np.sum(np.maximum(b_hemi0 - I0, 0.0)))
    p_rev0 = float(WEIGHT * np.sum(np.maximum(b_rev0 - I0, 0.0)))
    require(abs(p_iso0 - float(neutral["polar"])) < 1e-8, "neutral iso polar parity")

    hb_eq0 = float(t["terms"]["hb"])
    base_inh = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inh - hb_eq0 - t["terms"]["directional"]
    m0_no_polar = float(base_decomp + neutral["clash"])
    v_sat0 = float(WEIGHT * np.sum(scipy_vmin(np.minimum(b_iso0, I0), r_sat0)))

    neutral["polar_iso"] = p_iso0
    neutral["polar_fwd"] = p_fwd0
    neutral["polar_iso_amp"] = p_iso_amp0
    neutral["polar_cone"] = p_cone0
    neutral["polar_hemi"] = p_hemi0
    neutral["polar_rev"] = p_rev0
    neutral["polar_iso_bb"] = float(p_iso_vec[bb_mask].sum())
    neutral["polar_iso_sc"] = float(p_iso_vec[~bb_mask].sum())
    neutral["polar_fwd_bb"] = float(p_fwd_vec[bb_mask].sum())
    neutral["polar_fwd_sc"] = float(p_fwd_vec[~bb_mask].sum())

    neutral["score_common"] = float(m0_no_polar + p_fwd0 + hb_eq0)
    neutral["score_iso_common"] = float(m0_no_polar + p_iso0 + hb_eq0)
    neutral["score_iso_amp_common"] = float(m0_no_polar + p_iso_amp0 + hb_eq0)
    neutral["score_cone_common"] = float(m0_no_polar + p_cone0 + hb_eq0)
    neutral["score_hemi_common"] = float(m0_no_polar + p_hemi0 + hb_eq0)
    neutral["score_rev_common"] = float(m0_no_polar + p_rev0 + hb_eq0)
    neutral["score_site_sat"] = float(m0_no_polar + p_iso0 + hb_eq0 + v_sat0)
    neutral["score_fwd_site_sat"] = float(m0_no_polar + p_fwd0 + hb_eq0 + v_sat0)
    neutral["score_inherited"] = float(neutral["score"])
    neutral["rg"] = _ca_rg(item["bb"])

    return dict(
        initial=t,
        arms=rows,
        starts=_starts_by(rows, "score_common"),
        starts_iso=_starts_by(rows, "score_iso_common"),
        starts_own=_starts_by(rows, "score_own"),
        mid_starts=_starts_by(rows, "score_common", nested="mid"),
        mid_starts_iso=_starts_by(rows, "score_iso_common", nested="mid"),
        mid_starts_own=_starts_by(rows, "score_own", nested="mid"),
        neutral=neutral,
    )


def choose_all(rows, fixtures):
    # Primary sealed choices at sweep 64 (end) and sweep 32 (mid)
    common_modes = (
        ("common", "score_common"),
        ("iso_common", "score_iso_common"),
        ("iso_amp_common", "score_iso_amp_common"),
        ("cone_common", "score_cone_common"),
        ("hemi_common", "score_hemi_common"),
        ("rev_common", "score_rev_common"),
        ("site_sat", "score_site_sat"),
        ("fwd_site_sat", "score_fwd_site_sat"),
    )

    def _pack_ckpt(starts_key, starts_iso_key, starts_own_key, nested=None):
        out = {m: {} for m, _ in common_modes}
        out["iso_selected_iso"] = {}
        out["iso_selected_common"] = {}
        out["own"] = {}
        out["inherited"] = {}

        def _get(i, arm, st_key, sc_key):
            tr = rows[i]["arms"][arm][rows[i][st_key][arm]]
            return tr[sc_key] if nested is None else tr[nested][sc_key]

        for mode, key in common_modes:
            for arm in ARMS:
                out[mode][arm] = [min(pair, key=lambda i, a=arm, k=key: _get(i, a, starts_key, k))
                                  for pair in fixtures]
        for arm in ARMS:
            out["iso_selected_iso"][arm] = [
                min(pair, key=lambda i, a=arm: _get(i, a, starts_iso_key, "score_iso_common"))
                for pair in fixtures
            ]
            out["iso_selected_common"][arm] = [
                min(pair, key=lambda i, a=arm: _get(i, a, starts_iso_key, "score_common"))
                for pair in fixtures
            ]
            out["own"][arm] = [
                min(pair, key=lambda i, a=arm: _get(i, a, starts_own_key, "score_own"))
                for pair in fixtures
            ]
            out["inherited"][arm] = [
                min(pair, key=lambda i, a=arm: _get(i, a, starts_own_key, "score_inherited"))
                for pair in fixtures
            ]
        return out

    out = _pack_ckpt("starts", "starts_iso", "starts_own", nested=None)
    out["mid"] = _pack_ckpt("mid_starts", "mid_starts_iso", "mid_starts_own", nested="mid")
    out["neutral"] = {
        k: [min(pair, key=lambda i, f=k: rows[i]["neutral"][f]) for pair in fixtures]
        for k in (
            "polar_fwd", "polar_iso", "polar_iso_amp", "polar_cone", "polar_hemi", "polar_rev",
            "score_common", "score_iso_common", "score_iso_amp_common",
            "score_cone_common", "score_hemi_common", "score_rev_common",
            "score_site_sat", "score_fwd_site_sat", "score_inherited",
        )
    }
    out["rg_baseline"] = dict(
        prefer_compact=[min(pair, key=lambda i: rows[i]["neutral"]["rg"]) for pair in fixtures],
        prefer_extended=[min(pair, key=lambda i: -rows[i]["neutral"]["rg"]) for pair in fixtures],
    )
    return out


def run(scratch, source, dest, iso_amp=None):
    scale = ISO_AMP_SCALE if iso_amp is None else float(iso_amp)
    raw = checked(Path(source))
    packet = json.loads(gzip.decompress(raw))
    require(set(packet) == {"springs", "items", "fixtures"}, "inference schema")
    fixtures = packet["fixtures"]
    require(
        all(len(x) == 2 for x in fixtures)
        and sorted(i for x in fixtures for i in x) == list(range(len(packet["items"]))),
        "pair schedule",
    )
    lib = build_directional_lib(Path(scratch))
    springs = np.array(packet["springs"], float)
    with ThreadPoolExecutor(4) as pool:
        rows = []
        for row in pool.map(lambda x: predict(lib, springs, x, scale), packet["items"]):
            rows.append(row)
            if len(rows) % 12 == 0:
                print("anonymous cases", len(rows), flush=True)
    folder = Path(dest)
    shards = []
    for j in range(N_SHARDS):
        body = pack(rows[j::N_SHARDS])
        save(folder / f"trajectories-{j}.json.gz", body)
        shards.append(digest(body))
    save(
        folder / "choices.json.gz",
        pack(dict(
            input_sha256=digest(raw),
            iso_amp_scale=scale,
            shards=shards,
            choices=choose_all(rows, fixtures),
        )),
    )


if __name__ == "__main__":
    run(*sys.argv[1:])
