"""Blind candidate-only inference worker for the Rung 31 split first-shell hydration
and living-cap hydrophobic study (`docs/audits/hydration-shell`).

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
from fit_angles import angles
from fit_model import SLOTS, solve as inherited_solve
from funnel_model import initialize
from hydration_calibrate import (
    build_hydration_lib,
    compose_burial,
    eval_hydration_shell,
    hydration_counts,
)
from hydration_verify import arm_scales
from tip_archive import checked, pack, save
from tip_coarse import pose


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


# Frozen amplitude-matching ratios calibrated once on the disjoint archived
# water-response geometry pool (Tools/hydration_calibrate.py, WATER_PIN).
ALPHA_BB = 0.2541140426273098
ALPHA_ALL = 0.30454999433209495

WEIGHT = 1.60
HB_WEIGHT = 22.0
HB_R = 6.0

# Locked 12-arm factorial matrix:
# (motion, bb_shell, sc_shell, scale_code, hb_mode, np_mode, cap_mode)
# motion:     3 = block crankshaft (spans {4, 8, 12})
# bb_shell:   0 = ISO [5.5, 10.5] K=6, 1 = FWD [5.5, 10.5] K=1.5, 2 = FS40 [4.0, 7.0] K=6
# sc_shell:   0 = ISO [5.5, 10.5] K=6, 1 = FWD [5.5, 10.5] K=1.5
# scale_code: 0 = (1.0, 1.0), 1 = (ALPHA_BB, 1.0), 2 = (ALPHA_ALL, ALPHA_ALL)
# hb_mode:    1 = HB_EQ, 2 = HB_FIXED, 3 = HB_LIVE
# np_mode:    0 = NP_EQ, 1 = NP_FIXED, 2 = NP_LIVE
# cap_mode:   0 = CAP_EQ, 1 = CAP_LIVE
ARMS = {
    "split_fs40_hb_live_np_live_cap_live":     (3, 2, 1, 0, 3, 2, 1),  # 1: PRIMARY
    "split_iso_hb_live_np_live_cap_live":      (3, 0, 1, 0, 3, 2, 1),  # 2: BB radial (1 vs 2)
    "uniform_iso_hb_live_np_live_cap_live":    (3, 0, 0, 0, 3, 2, 1),  # 3: SC dir long BB (2 vs 3)
    "uniform_fwd_hb_live_np_live_cap_live":    (3, 1, 1, 0, 3, 2, 1),  # 4: BB fwd ablation (2 vs 4)
    "split_iso_amp_hb_live_np_live_cap_live":  (3, 0, 1, 1, 3, 2, 1),  # 5: BB amplitude ctrl (1 vs 5)
    "iso_amp_fs40_hb_live_np_live_cap_live":   (3, 0, 0, 2, 3, 2, 1),  # 6: global amp ctrl (1 vs 6)
    "fs40_bb_iso_sc_hb_live_np_live_cap_live": (3, 2, 0, 0, 3, 2, 1),  # 7: SC dir short BB (1 vs 7)
    "split_fs40_hb_live_np_live_cap_eq":       (3, 2, 1, 0, 3, 2, 0),  # 8: cap consistency (1 vs 8)
    "split_fs40_hb_live_np_eq_cap_eq":         (3, 2, 1, 0, 3, 0, 0),  # 9: NP zero-lag (1 vs 9)
    "split_fs40_hb_live_np_fixed_cap_live":    (3, 2, 1, 0, 3, 1, 1),  # 10: NP adaptation (1 vs 10)
    "split_fs40_hb_eq_np_live_cap_live":       (3, 2, 1, 0, 1, 2, 1),  # 11: HB zero-lag (1 vs 11)
    "split_fs40_hb_fixed_np_live_cap_live":    (3, 2, 1, 0, 2, 2, 1),  # 12: HB adaptation (1 vs 12)
}

PRIMARY_ARM = "split_fs40_hb_live_np_live_cap_live"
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


def _descent_energy(v):
    # v[9]: [clash, polar, internal, np_cap_live, np_pair_lag, solvent, hb_eq_shift, hb_lag, np_lag]
    return float(v[0] + v[1] + v[2] + v[5] + v[6] + v[7] + v[8])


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


def _base_decomp(t):
    hb_eq0 = float(t["terms"]["hb"])
    base_inherited = float(t["eq"]) - sum(
        float(t["terms"][k]) for k in ("clash", "polar", "disulfide")
    )
    return base_inherited - hb_eq0 - float(t["terms"]["directional"]), hb_eq0


def _score_checkpoint(vals, I_vec, shells_mat, bb_mask, hb_eq0, hb_eq_ckpt, base_decomp,
                      bb_shell, sc_shell, scale_code, hb_mode, alpha_bb, alpha_all):
    """Compute F_common and all endpoint cross-scores from checkpoint coordinates/shells."""
    clash, polar, internal, np_cap_live, np_pair_lag, solvent, hb_eq_shift, hb_lag, np_lag = vals
    b_iso, b_fwd, b_fs40, _b_fs35, b_rev = [shells_mat[:, c] for c in range(5)]

    b_split_fs40 = np.where(bb_mask, b_fs40, b_fwd)
    b_split_iso = np.where(bb_mask, b_iso, b_fwd)
    b_fs40_iso_sc = np.where(bb_mask, b_fs40, b_iso)
    b_rev_sc = np.where(bb_mask, b_fs40, b_rev)

    polar_split_fs40 = float(WEIGHT * np.sum(np.maximum(b_split_fs40 - I_vec, 0.0)))
    polar_split_iso = float(WEIGHT * np.sum(np.maximum(b_split_iso - I_vec, 0.0)))
    polar_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    polar_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I_vec, 0.0)))
    polar_split_iso_amp = float(
        WEIGHT * float(alpha_bb) * np.sum(np.maximum(b_iso[bb_mask] - I_vec[bb_mask], 0.0))
        + WEIGHT * np.sum(np.maximum(b_fwd[~bb_mask] - I_vec[~bb_mask], 0.0))
    )
    polar_iso_amp_fs40 = float(WEIGHT * float(alpha_all) * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    polar_fs40_iso_sc = float(WEIGHT * np.sum(np.maximum(b_fs40_iso_sc - I_vec, 0.0)))
    polar_rev_sc = float(WEIGHT * np.sum(np.maximum(b_rev_sc - I_vec, 0.0)))

    bb_sc, sc_sc = arm_scales(bb_shell, sc_shell, scale_code, alpha_bb, alpha_all)
    b_act = np.where(
        bb_mask,
        b_fs40 if bb_shell == 2 else (b_fwd if bb_shell == 1 else b_iso),
        b_fwd if sc_shell == 1 else b_iso,
    )
    scales = np.where(bb_mask, bb_sc, sc_sc)
    exp_polar = float(WEIGHT * np.sum(scales * np.maximum(b_act - I_vec, 0.0)))
    require(abs(float(polar) - exp_polar) < 1e-8, f"checkpoint polar mismatch {polar} vs {exp_polar}")

    m_no_polar = base_decomp + float(clash) + float(solvent) + float(internal)
    hb_own = hb_eq0 if hb_mode == 0 else hb_eq_ckpt

    return dict(
        score_common=float(m_no_polar + polar_split_fs40 + hb_eq_ckpt),
        score_split_iso_common=float(m_no_polar + polar_split_iso + hb_eq_ckpt),
        score_iso_common=float(m_no_polar + polar_iso + hb_eq_ckpt),
        score_fwd_common=float(m_no_polar + polar_fwd + hb_eq_ckpt),
        score_split_iso_amp_common=float(m_no_polar + polar_split_iso_amp + hb_eq_ckpt),
        score_iso_amp_fs40_common=float(m_no_polar + polar_iso_amp_fs40 + hb_eq_ckpt),
        score_fs40_iso_sc_common=float(m_no_polar + polar_fs40_iso_sc + hb_eq_ckpt),
        score_rev_sc_common=float(m_no_polar + polar_rev_sc + hb_eq_ckpt),
        score_own=float(m_no_polar + float(polar) + hb_own),
        clash=float(clash),
        polar=float(polar),
        polar_split_fs40=polar_split_fs40,
        polar_split_iso=polar_split_iso,
        polar_iso=polar_iso,
        polar_fwd=polar_fwd,
        internal=float(internal),
        np_cap_live=float(np_cap_live),
        np_pair_lag=float(np_pair_lag),
        solvent=float(solvent),
        hb_eq_end=float(hb_eq_ckpt),
        hb_eq_shift=float(hb_eq_shift),
        hb_lag=float(hb_lag),
        np_lag=float(np_lag),
    )


def solve_arm(lib, aa, data, springs, t, sh0, idx, bb_mask, original_off, nh, n_np,
              start, cfg, alpha_bb, alpha_all):
    n = len(aa)
    motion, bb_shell, sc_shell, scale_code, hb_mode, np_mode, cap_mode = cfg
    bb_scale, sc_scale = arm_scales(bb_shell, sc_shell, scale_code, alpha_bb, alpha_all)
    b_init = np.ascontiguousarray(compose_burial(bb_shell, sc_shell, sh0), float)

    xyz = np.ascontiguousarray(pose(aa, t))
    theta = angles(t["bb"])

    values = np.empty(9)
    state = np.empty(n, np.int32)
    field = np.zeros((3 * n, 3))
    bb = np.empty((n, 4, 3))
    shells = np.zeros((3 * n, 5))

    mid_values = np.empty(9)
    mid_state = np.empty(n, np.int32)
    mid_field = np.zeros((3 * n, 3))
    mid_bb = np.empty((n, 4, 3))
    mid_shells = np.zeros((3 * n, 5))

    result = np.empty_like(theta)
    hits = np.zeros((3 * n, 3 * n))
    init_hits = np.zeros((3 * n, 3 * n))
    trace = np.empty(193)
    steps = np.zeros((8, 3))
    ledger = np.zeros((8, 30 + 12 * n))
    history = np.zeros((8, 2, 8 + 15 * n))
    hb_meta = np.empty((nh, 2), np.int32)
    hb_trace = np.empty((nh, 12))
    np_meta = np.empty((n_np, 4), np.int32)
    np_w = np.empty((n_np, 2))
    np_trace = np.empty((n_np, 12))
    diag_counts = np.zeros(3, np.int32)

    code = lib.hydration_run(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
        start, 3, motion, bb_shell, sc_shell, hb_mode, np_mode, cap_mode,
        float(bb_scale), float(sc_scale),
        values.ctypes.data, state.ctypes.data, field.ctypes.data, bb.ctypes.data, shells.ctypes.data,
        mid_values.ctypes.data, mid_state.ctypes.data, mid_field.ctypes.data, mid_bb.ctypes.data,
        mid_shells.ctypes.data,
        result.ctypes.data, hits.ctypes.data, init_hits.ctypes.data,
        trace.ctypes.data, steps.ctypes.data, ledger.ctypes.data, history.ctypes.data,
        hb_meta.ctypes.data, hb_trace.ctypes.data,
        np_meta.ctypes.data, np_w.ctypes.data, np_trace.ctypes.data,
        diag_counts.ctypes.data,
    )
    require(code == 0, f"hydration_run error {code}")
    require(
        np.isfinite(values).all()
        and np.isfinite(mid_values).all()
        and np.isfinite(trace).all()
        and np.isfinite(steps).all()
        and np.isfinite(ledger).all()
        and np.isfinite(history).all()
        and np.isfinite(hb_trace).all()
        and np.isfinite(np_trace).all(),
        "nonfinite hydration output",
    )

    require(abs(_descent_energy(mid_values) - float(trace[96])) < 1e-7, "mid checkpoint descent parity")
    require(abs(_descent_energy(values) - float(trace[-1])) < 1e-7, "end checkpoint descent parity")
    require(float(np.max(np.diff(trace))) <= 1e-8, "monotonic trace descent")
    require(
        values[4] >= -1e-8 and values[7] >= -1e-8 and values[8] >= -1e-8
        and mid_values[4] >= -1e-8 and mid_values[7] >= -1e-8 and mid_values[8] >= -1e-8,
        "nonnegative lag",
    )
    if cap_mode == 1 and np_mode != 0:
        require(
            values[8] <= values[4] + 1e-8 and mid_values[8] <= mid_values[4] + 1e-8,
            "cap_live lag exceeds pair lag",
        )
    if hb_mode in (0, 1):
        require(values[7] == 0.0 and mid_values[7] == 0.0, "hb eq zero lag")
    if np_mode == 0:
        require(values[8] == 0.0 and mid_values[8] == 0.0 and values[4] == 0.0 and mid_values[4] == 0.0,
                "np eq zero lag")
    if hb_mode != 3 and np_mode != 2:
        require(np.array_equal(trace[2::3], trace[3::3]), "fully frozen coupling trace")

    mid_drift = float(np.linalg.norm(mid_bb - xyz[:, :4], axis=2).max())
    drift = float(np.linalg.norm(bb - xyz[:, :4], axis=2).max())
    require(float(steps[:, 1].max()) <= 0.4 + 1e-12, "move cap")
    require(mid_drift <= float(steps[:4, 1].sum()) + 1e-8, "mid move guard")
    require(drift <= float(steps[:, 1].sum()) + 1e-8, "end move guard")

    # History: (8, 2, 8 + 15*n) -> [burial, shielded, np_cap_eq, np_pair_eq, hb_eq, np_lin,
    #                               np_cap_live, np_pair_lag,
    #                               b_iso(3n), b_fwd(3n), b_fs40(3n), I(3n), s_fs40(3n)]
    fld = history[:, :, 8:].reshape(8, 2, 5, 3 * n)[:, :, :, idx]
    require(np.array_equal(fld[:-1, 1, 0], fld[1:, 0, 0]), "b_iso changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 1], fld[1:, 0, 1]), "b_fwd changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 2], fld[1:, 0, 2]), "b_fs40 changed during fixed-bb sweeps")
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
        [int(e), int(hb_meta[e, 0]), int(hb_meta[e, 1])] + [float(x) for x in hb_trace[e]]
        for e in np.flatnonzero(hb_touched_mask).tolist()
    ]

    # Lossless sparse compression of phase-resolved NP state trajectories (19 cols per row)
    np_touched_mask = np.any(np_trace[:, :9] > 0.0, axis=1)
    np_unt_mask = ~np_touched_mask
    n_np_unt = int(np_unt_mask.sum())
    if n_np_unt > 0:
        u0, um, ue = np_trace[np_unt_mask, 9], np_trace[np_unt_mask, 10], np_trace[np_unt_mask, 11]
        require(np.all(u0 == u0[0]) and np.all(um == um[0]) and np.all(ue == ue[0]), "untouched np K uniformity")
        np_k0_u, np_km_u, np_ke_u = float(u0[0]), float(um[0]), float(ue[0])
        np_w_unt_sum = float(np.sum(np_w[np_unt_mask, 1]))  # avg_weight sum
    else:
        np_k0_u = np_km_u = np_ke_u = np_w_unt_sum = 0.0
    np_touched = [
        [int(s), int(np_meta[s, 0]), int(np_meta[s, 1]), int(np_meta[s, 2]), int(np_meta[s, 3]),
         float(np_w[s, 0]), float(np_w[s, 1])] + [float(x) for x in np_trace[s]]
        for s in np.flatnonzero(np_touched_mask).tolist()
    ]

    base_decomp, hb_eq0 = _base_decomp(t)
    mid_hb_eq = float(history[3, 1, 4])
    end_hb_eq = float(history[7, 1, 4])

    mid_scores = _score_checkpoint(
        mid_values, mid_field[idx, 0], mid_shells[idx], bb_mask, hb_eq0, mid_hb_eq,
        base_decomp, bb_shell, sc_shell, scale_code, hb_mode, alpha_bb, alpha_all,
    )
    end_scores = _score_checkpoint(
        values, field[idx, 0], shells[idx], bb_mask, hb_eq0, end_hb_eq,
        base_decomp, bb_shell, sc_shell, scale_code, hb_mode, alpha_bb, alpha_all,
    )

    return dict(
        **end_scores,
        drift=drift,
        state=state.tolist(),
        I=field[idx, 0].tolist(),
        s_iso=field[idx, 1].tolist(),
        s_fs40=field[idx, 2].tolist(),
        shells=shells[idx].tolist(),
        bb=bb.tolist(),
        angles=result.tolist(),
        hits=_extract_hits(hits),
        init_hits=_extract_hits(init_hits),
        mid=dict(
            **mid_scores,
            drift=mid_drift,
            state=mid_state.tolist(),
            I=mid_field[idx, 0].tolist(),
            s_iso=mid_field[idx, 1].tolist(),
            s_fs40=mid_field[idx, 2].tolist(),
            shells=mid_shells[idx].tolist(),
            bb=mid_bb.tolist(),
        ),
        trace=trace.tolist(),
        steps=steps.tolist(),
        moves=ledger.tolist(),
        shell=dict(
            offsets=(history[:, 1, :2] - original_off[:2]).tolist(),
            np_cap_eq=history[:, 1, 2].tolist(),
            np_pair_eq=history[:, 1, 3].tolist(),
            hb_eq=history[:, 1, 4].tolist(),
            np_lin=history[:, :, 5].tolist(),
            np_cap_live=history[:, :, 6].tolist(),
            np_pair_lag=history[:, :, 7].tolist(),
            b_iso=fld[:, 1, 0].tolist(),
            b_fwd=fld[:, 1, 1].tolist(),
            b_fs40=fld[:, 1, 2].tolist(),
            I=fld[:, :, 3].tolist(),
            s_fs40=fld[:, 1, 4].tolist(),
        ),
        hb_touched=hb_touched,
        hb_untouched=dict(
            nh_total=int(nh),
            n_untouched=n_hb_unt,
            k0_untouched=hb_k0_u,
            k_mid_untouched=hb_km_u,
            k_end_untouched=hb_ke_u,
        ),
        np_touched=np_touched,
        np_untouched=dict(
            n_np_total=int(n_np),
            n_untouched=n_np_unt,
            weight_untouched_sum=np_w_unt_sum,
            k0_untouched=np_k0_u,
            k_mid_untouched=np_km_u,
            k_end_untouched=np_ke_u,
        ),
        diag_counts=dict(
            degenerate_proposals=int(diag_counts[0]),
            hb_prop_zero_sup=int(diag_counts[1]),
            np_prop_zero_sup=int(diag_counts[2]),
        ),
    )


def predict(lib, springs, item, alpha_bb=ALPHA_BB, alpha_all=ALPHA_ALL):
    require(set(item.keys()) == {"sequence", "bb"}, "blind item schema")
    aa = np.array(item["sequence"], np.int32)
    n = len(aa)
    data = properties(aa)
    t = initialize(lib, aa, data, springs, item["bb"])
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
    bb_mask = (idx % 3) != 2

    xyz = np.ascontiguousarray(pose(aa, t))
    nh, n_np = hydration_counts(lib, aa, data)
    sh0 = eval_hydration_shell(lib, aa, data, xyz, need_edges=False)
    require(
        abs(sh0["burial"] - float(t["terms"]["burial"])) < 1e-8
        and abs(sh0["shielded"] - float(t["terms"]["shielded"])) < 1e-8
        and abs(sh0["hb_eq"] - float(t["terms"]["hb"])) < 1e-8,
        "initial burial/shielded/hb parity",
    )
    original_off = np.array(
        [sh0["burial"], sh0["shielded"], sh0["np_cap_eq"], sh0["np_pair_eq"], sh0["hb_eq"]],
        dtype=float,
    )

    t = dict(
        t,
        b_iso=sh0["b_iso"][idx].tolist(),
        b_fwd=sh0["b_fwd"][idx].tolist(),
        b_fs40=sh0["b_fs40"][idx].tolist(),
        b_fs35=sh0["b_fs35"][idx].tolist(),
        b_rev=sh0["b_rev"][idx].tolist(),
        s_iso=sh0["s_iso"][idx].tolist(),
        s_fs40=sh0["s_fs40"][idx].tolist(),
        s_fwd=sh0["s_fwd"][idx].tolist(),
        hb_eq=sh0["hb_eq"],
        np_cap_eq=sh0["np_cap_eq"],
        np_pair_eq=sh0["np_pair_eq"],
        nh=nh,
        n_np=n_np,
    )

    # Neutral blind prepack (identical geometry, zero backbone motion)
    neutral = inherited_solve(lib, aa, data, springs, t, 0, (3, 0, False),
                              detail=np.zeros((4, 12 + 12 * n)))
    I0 = np.asarray(neutral["I"], float)
    b_iso0 = sh0["b_iso"][idx]
    b_fwd0 = sh0["b_fwd"][idx]
    b_fs400 = sh0["b_fs40"][idx]
    b_fs350 = sh0["b_fs35"][idx]
    b_rev0 = sh0["b_rev"][idx]

    p_fs40_bb = float(WEIGHT * np.sum(np.maximum(b_fs400[bb_mask] - I0[bb_mask], 0.0)))
    p_iso_bb = float(WEIGHT * np.sum(np.maximum(b_iso0[bb_mask] - I0[bb_mask], 0.0)))
    p_fwd_bb = float(WEIGHT * np.sum(np.maximum(b_fwd0[bb_mask] - I0[bb_mask], 0.0)))
    p_fs35_bb = float(WEIGHT * np.sum(np.maximum(b_fs350[bb_mask] - I0[bb_mask], 0.0)))

    p_fwd_sc = float(WEIGHT * np.sum(np.maximum(b_fwd0[~bb_mask] - I0[~bb_mask], 0.0)))
    p_iso_sc = float(WEIGHT * np.sum(np.maximum(b_iso0[~bb_mask] - I0[~bb_mask], 0.0)))
    p_rev_sc_only = float(WEIGHT * np.sum(np.maximum(b_rev0[~bb_mask] - I0[~bb_mask], 0.0)))

    p_split_fs40 = p_fs40_bb + p_fwd_sc
    p_split_iso = p_iso_bb + p_fwd_sc
    p_iso = p_iso_bb + p_iso_sc
    p_fwd = p_fwd_bb + p_fwd_sc
    p_split_iso_amp = float(alpha_bb) * p_iso_bb + p_fwd_sc
    p_iso_amp_fs40 = float(alpha_all) * p_iso
    p_fs40_iso_sc = p_fs40_bb + p_iso_sc
    p_fs35 = p_fs35_bb + p_fwd_sc
    p_rev_sc = p_fs40_bb + p_rev_sc_only

    require(abs(p_iso - float(neutral["polar"])) < 1e-8, "neutral polar parity")
    require(abs(float(neutral["internal"])) < 1e-12, "neutral internal must be zero")
    base_decomp, hb_eq0 = _base_decomp(t)
    m_neu = base_decomp + float(neutral["clash"]) + hb_eq0

    neutral = dict(
        neutral,
        polar_split_fs40=p_split_fs40,
        polar_split_iso=p_split_iso,
        polar_iso=p_iso,
        polar_fwd=p_fwd,
        polar_split_iso_amp=p_split_iso_amp,
        polar_iso_amp_fs40=p_iso_amp_fs40,
        polar_fs40_iso_sc=p_fs40_iso_sc,
        polar_fs35=p_fs35,
        polar_rev_sc=p_rev_sc,
        polar_fs40_bb=p_fs40_bb,
        polar_iso_bb=p_iso_bb,
        polar_fwd_bb=p_fwd_bb,
        polar_fs35_bb=p_fs35_bb,
        polar_fwd_sc=p_fwd_sc,
        polar_iso_sc=p_iso_sc,
        polar_rev_sc_only=p_rev_sc_only,
        score_common=float(m_neu + p_split_fs40),
        score_split_iso_common=float(m_neu + p_split_iso),
        score_iso_common=float(m_neu + p_iso),
        score_fwd_common=float(m_neu + p_fwd),
        score_split_iso_amp_common=float(m_neu + p_split_iso_amp),
        score_iso_amp_fs40_common=float(m_neu + p_iso_amp_fs40),
        score_fs40_iso_sc_common=float(m_neu + p_fs40_iso_sc),
        score_fs35_common=float(m_neu + p_fs35),
        score_rev_sc_common=float(m_neu + p_rev_sc),
        rg=_ca_rg(item["bb"]),
    )

    arms_out = {
        name: [
            solve_arm(lib, aa, data, springs, t, sh0, idx, bb_mask, original_off, nh, n_np,
                      s, cfg, alpha_bb, alpha_all)
            for s in range(3)
        ]
        for name, cfg in ARMS.items()
    }
    starts = _starts_by(arms_out, "score_common")
    starts_iso = _starts_by(arms_out, "score_iso_common")
    starts_own = _starts_by(arms_out, "score_own")
    mid_starts = _starts_by(arms_out, "score_common", nested="mid")
    mid_starts_iso = _starts_by(arms_out, "score_iso_common", nested="mid")
    mid_starts_own = _starts_by(arms_out, "score_own", nested="mid")

    return dict(
        initial=t,
        neutral=neutral,
        arms=arms_out,
        starts=starts,
        starts_iso=starts_iso,
        starts_own=starts_own,
        mid_starts=mid_starts,
        mid_starts_iso=mid_starts_iso,
        mid_starts_own=mid_starts_own,
    )


def _pair_choices(pairs, rows, fn):
    return [int(a if fn(rows[a]) <= fn(rows[b]) else b) for a, b in pairs]


def run(scratch, input_path, folder, jobs=4, alpha_bb=ALPHA_BB, alpha_all=ALPHA_ALL):
    scratch, folder = Path(scratch), Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    raw = checked(input_path)
    packet = json.loads(gzip.decompress(raw))
    require(set(packet.keys()) == {"springs", "items", "pairs"}, "blind packet schema")
    springs = np.array(packet["springs"], float)
    lib = build_hydration_lib(scratch)
    items = packet["items"]
    for it in items:
        require(set(it.keys()) == {"sequence", "bb"}, "blind item schema")

    with ThreadPoolExecutor(jobs) as pool:
        rows = list(pool.map(lambda it: predict(lib, springs, it, alpha_bb, alpha_all), items))

    shards = []
    for k in range(N_SHARDS):
        name = f"trajectories-{k}.json.gz"
        blob = pack(rows[k::N_SHARDS])
        save(folder / name, blob)
        shards.append(dict(file=name, sha256=digest(blob), count=len(rows[k::N_SHARDS])))

    pairs = packet["pairs"]
    neutral_choices = {
        key: _pair_choices(pairs, rows, lambda r, k=key: r["neutral"][k])
        for key in (
            "score_common",
            "score_split_iso_common",
            "score_iso_common",
            "score_fwd_common",
            "score_split_iso_amp_common",
            "score_iso_amp_fs40_common",
            "score_fs40_iso_sc_common",
            "score_fs35_common",
            "score_rev_sc_common",
            "polar_split_fs40",
            "polar_split_iso",
            "polar_iso",
            "polar_fwd",
            "polar_fwd_sc",
            "polar_iso_sc",
            "polar_rev_sc_only",
            "polar_fs40_bb",
            "polar_iso_bb",
            "polar_fwd_bb",
        )
    }

    arm_choices_common = {
        arm: _pair_choices(pairs, rows, lambda r, a=arm: r["arms"][a][r["starts"][a]]["score_common"])
        for arm in ARMS
    }
    arm_choices_iso = {
        arm: _pair_choices(pairs, rows, lambda r, a=arm: r["arms"][a][r["starts_iso"][a]]["score_iso_common"])
        for arm in ARMS
    }
    arm_choices_own = {
        arm: _pair_choices(pairs, rows, lambda r, a=arm: r["arms"][a][r["starts_own"][a]]["score_own"])
        for arm in ARMS
    }
    mid_choices_common = {
        arm: _pair_choices(pairs, rows, lambda r, a=arm: r["arms"][a][r["mid_starts"][a]]["mid"]["score_common"])
        for arm in ARMS
    }

    choices_blob = pack(dict(
        input_sha256=digest(raw),
        alpha_bb=float(alpha_bb),
        alpha_all=float(alpha_all),
        shards=shards,
        pairs=pairs,
        neutral=neutral_choices,
        arms_common=arm_choices_common,
        arms_iso=arm_choices_iso,
        arms_own=arm_choices_own,
        mid_common=mid_choices_common,
        starts=[r["starts"] for r in rows],
        starts_iso=[r["starts_iso"] for r in rows],
        starts_own=[r["starts_own"] for r in rows],
        mid_starts=[r["mid_starts"] for r in rows],
        mid_starts_iso=[r["mid_starts_iso"] for r in rows],
        mid_starts_own=[r["mid_starts_own"] for r in rows],
    ))
    save(folder / "choices.json.gz", choices_blob)
    return digest(choices_blob)


if __name__ == "__main__":
    run(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
