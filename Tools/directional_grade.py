"""Unblind after choices.json.gz seal, verify independently, and grade all gates
for the Rung 31 directional water-occlusion, concerted crankshaft motion, and
joint living backbone-HB + phase-resolved nonpolar study.
"""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import ctypes as ct
from math import fsum
from pathlib import Path
from statistics import fmean, median
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from directional_calibrate import build_directional_lib, eval_directional_shell
from directional_verify import (
    HB_R,
    HB_WEIGHT,
    N_SWEEPS,
    TOL,
    _scipy_r0,
    analyze_moves,
    shape_metrics,
    verify_trial,
)
from directional_worker import ARMS, N_SHARDS, PRIMARY_ARM, WEIGHT
from fit_model import SLOTS
from test_capacity_model import scipy_log_i0, scipy_opt_k, scipy_vmin
from tip_archive import checked, pack, save
from tip_coarse import pose


SHARED_GATE_KEYS = (
    "gate_A_neutral",
    "gate_A_dynamic",
    "gate_A_dynamic_iso_sel",
    "gate_A_directional",
    "gate_B_directional",
    "gate_B_restoration",
    "gate_C_motion",
    "gate_C_native",
    "gate_C_native_mid",
    "gate_C_motion_and_native",
    "gate_D_recognition_common",
    "gate_D_recognition_own",
    "gate_E_hb_refinement",
    "gate_E_hb_recognition_common",
    "gate_E_hb_recognition_own",
    "gate_E_np_refinement",
    "gate_E_np_recognition_common",
    "gate_E_np_recognition_own",
)


def _rank_summary(gaps):
    wins = sum(g > 0.0 for g in gaps)
    ties = sum(g == 0.0 for g in gaps)
    n = len(gaps)
    return dict(
        n=n,
        wins=wins,
        ties=ties,
        accuracy=(wins + 0.5 * ties) / n if n else 0.0,
        mean_gap=fmean(gaps) if n else 0.0,
        median_gap=median(gaps) if n else 0.0,
    )


def _paired_rank_diff(gaps_a, gaps_b):
    """Count paired recognition gains/losses of A over B on identical near/far pairs."""
    require(len(gaps_a) == len(gaps_b), "paired rank diff length")
    gains = losses = both_right = both_wrong = ties_changed = 0
    for ga, gb in zip(gaps_a, gaps_b):
        sa = 1.0 if ga > 0.0 else (0.5 if ga == 0.0 else 0.0)
        sb = 1.0 if gb > 0.0 else (0.5 if gb == 0.0 else 0.0)
        if sa > sb:
            gains += 1
            if sa == 0.5 or sb == 0.5:
                ties_changed += 1
        elif sa < sb:
            losses += 1
            if sa == 0.5 or sb == 0.5:
                ties_changed += 1
        elif sa == 1.0:
            both_right += 1
        elif sa == 0.0:
            both_wrong += 1
    return dict(
        n=len(gaps_a),
        gains=gains,
        losses=losses,
        net=gains - losses,
        both_right=both_right,
        both_wrong=both_wrong,
        ties_changed=ties_changed,
    )


def _dist_summary(vals):
    n = len(vals)
    return dict(
        n=n,
        mean=fmean(vals) if n else 0.0,
        median=median(vals) if n else 0.0,
        closer=sum(x < -TOL for x in vals),
        farther=sum(x > TOL for x in vals),
        tied=sum(abs(x) <= TOL for x in vals),
    )


def _directional(d):
    return d["n"] > 0 and d["mean"] < 0.0 and d["median"] < 0.0 and d["closer"] > d["n"] / 2.0


def _marginal_bb_credit(sites, hits, b_fwd, b_iso, I_end):
    """Marginal polar credit lost when backbone-backbone heavy-atom hits are omitted."""
    site_map = {(int(i), int(g)): s for s, (i, g, *_) in enumerate(sites)}
    rem_all = np.ones(len(sites), float)
    rem_nobb = np.ones(len(sites), float)
    for i, g, j, h, val in hits:
        free = 1.0 - float(val)
        u = site_map.get((int(i), int(g)))
        v = site_map.get((int(j), int(h)))
        is_bb_bb = (int(g) in (3, 4)) and (int(h) in (3, 4))
        if u is not None:
            rem_all[u] *= free
            if not is_bb_bb:
                rem_nobb[u] *= free
        if v is not None:
            rem_all[v] *= free
            if not is_bb_bb:
                rem_nobb[v] *= free
    I_rec = 1.0 - rem_all
    I_nobb = 1.0 - rem_nobb
    err_I = float(np.max(np.abs(I_rec - I_end))) if len(sites) else 0.0
    cred_fwd = float(WEIGHT * np.sum(np.minimum(b_fwd, I_rec) - np.minimum(b_fwd, I_nobb)))
    cred_iso = float(WEIGHT * np.sum(np.minimum(b_iso, I_rec) - np.minimum(b_iso, I_nobb)))
    return cred_fwd, cred_iso, err_I


def _lattice_edge_diagnostics(c_mat, w_vec, k0, k_mid, k_end, prop_zero_sup, extra_unt_lag, mode):
    """Unified recruitment, dwell, entry-K, final-K, and energy diagnostics for HB or NP.

    mode in {"live", "fixed", "eq", "held"}:
    - "live": entry K is the exact pre-update coupling at first supercritical slot.
    - "fixed": entry K is the frozen warm coupling k0.
    - "eq" / "held": entry K is the equilibrium coupling K*(c_entry, 6) at first supercritical geometry.
    Edges that never become supercritical (first_sup == -1) are excluded from entry_n and entry_k_sum.
    """
    # c_mat shape (m, 9): [c0, c_post0..7]
    m = len(w_vec)
    if m == 0:
        empty = dict(n=0, entry_n=0, w_sum=0.0, k0_sum=0.0, k_mid_sum=0.0, k_end_sum=0.0,
                     k_star_sum=0.0, lag_sum=0.0, vmin_sum=0.0, vcur_sum=0.0,
                     entry_k_sum=0.0, dwell_sum=0, first_pos_hist={}, first_sup_hist={})
        return dict(
            n_touched=0, sup0_n=0, sup_mid_n=0, sup_end_n=0,
            ever_sup_from_zero=0, ever_sup_from_weak=0,
            prop_zero_sup=int(prop_zero_sup),
            untouched_lag=float(extra_unt_lag),
            persistent=dict(empty), lost=dict(empty),
            recruited_zero=dict(empty), recruited_weak=dict(empty),
            subcrit_touched=dict(empty),
        )

    sup = (HB_R * c_mat) > 4.0  # (m, 9)
    c0, c_mid, c_end = c_mat[:, 0], c_mat[:, 4], c_mat[:, 8]
    sup0, sup_mid, sup_end = sup[:, 0], sup[:, 4], sup[:, 8]
    dwell = sup[:, 1:].sum(axis=1)  # number of post-move slots (0..8) supercritical

    # First positive alignment slot (0..8 where 0=initial, 1..8=post-move 0..7; -1 if never)
    first_pos = np.full(m, -1, dtype=int)
    first_sup = np.full(m, -1, dtype=int)
    for idx_e in range(m):
        pos_idx = np.flatnonzero(c_mat[idx_e] > 0.0)
        if len(pos_idx):
            first_pos[idx_e] = int(pos_idx[0])
        sup_idx = np.flatnonzero(sup[idx_e])
        if len(sup_idx):
            first_sup[idx_e] = int(sup_idx[0])

    entered = first_sup >= 0
    entry_k = np.zeros(m, dtype=float)
    if mode == "live":
        init_ent = first_sup == 0
        entry_k[init_ent] = k0[init_ent]
        k_run = k0.copy()
        cur_idx = 0
        for s in range(N_SWEEPS):
            if s % 8 == 3:
                slot = s // 8
                entering = (first_sup == (slot + 1))
                if np.any(entering):
                    entry_k[entering] = k_run[entering]
                cur_idx = slot + 1
            k_run = k_run + c_mat[:, cur_idx] * _scipy_r0(k_run) - k_run / 3.0
    elif mode == "fixed":
        entry_k[entered] = k0[entered]
    else:
        # "eq" or "held": solver installs equilibrium K*(c, 6) on entry
        if np.any(entered):
            ent_idx = np.flatnonzero(entered)
            c_ent = c_mat[ent_idx, first_sup[ent_idx]]
            entry_k[ent_idx] = scipy_opt_k(c_ent, np.full(len(ent_idx), HB_R))

    pers = sup0 & sup_end
    lost = sup0 & (~sup_end)
    rec_zero = (c0 == 0.0) & sup_end
    rec_weak = (c0 > 0.0) & (~sup0) & sup_end
    sub_other = (~sup0) & (~sup_end)
    ever_sup_zero = (c0 == 0.0) & np.any(sup[:, 1:], axis=1)
    ever_sup_weak = (c0 > 0.0) & (~sup0) & np.any(sup[:, 1:], axis=1)

    k_star_end = scipy_opt_k(c_end, np.full(m, HB_R))
    vmin_end = w_vec * scipy_vmin(c_end, np.full(m, HB_R))
    vcur_end = w_vec * (k_end * k_end / HB_R - c_end * scipy_log_i0(k_end))
    lag_end = vcur_end - vmin_end

    def _pop(mask):
        n_m = int(mask.sum())
        if not n_m:
            return dict(n=0, entry_n=0, w_sum=0.0, k0_sum=0.0, k_mid_sum=0.0, k_end_sum=0.0,
                        k_star_sum=0.0, lag_sum=0.0, vmin_sum=0.0, vcur_sum=0.0,
                        entry_k_sum=0.0, dwell_sum=0, first_pos_hist={}, first_sup_hist={})
        ent_mask = mask & entered
        ent_n = int(ent_mask.sum())
        fp_h = Counter(int(x) for x in first_pos[mask])
        fs_h = Counter(int(x) for x in first_sup[mask])
        return dict(
            n=n_m,
            entry_n=ent_n,
            w_sum=float(w_vec[mask].sum()),
            k0_sum=float(k0[mask].sum()),
            k_mid_sum=float(k_mid[mask].sum()),
            k_end_sum=float(k_end[mask].sum()),
            k_star_sum=float(k_star_end[mask].sum()),
            lag_sum=float(lag_end[mask].sum()),
            vmin_sum=float(vmin_end[mask].sum()),
            vcur_sum=float(vcur_end[mask].sum()),
            entry_k_sum=float(entry_k[ent_mask].sum()) if ent_n else 0.0,
            dwell_sum=int(dwell[mask].sum()),
            first_pos_hist={str(k): int(v) for k, v in sorted(fp_h.items())},
            first_sup_hist={str(k): int(v) for k, v in sorted(fs_h.items())},
        )

    return dict(
        n_touched=int(m),
        sup0_n=int(sup0.sum()),
        sup_mid_n=int(sup_mid.sum()),
        sup_end_n=int(sup_end.sum()),
        ever_sup_from_zero=int(ever_sup_zero.sum()),
        ever_sup_from_weak=int(ever_sup_weak.sum()),
        prop_zero_sup=int(prop_zero_sup),
        untouched_lag=float(extra_unt_lag),
        persistent=_pop(pers),
        lost=_pop(lost),
        recruited_zero=_pop(rec_zero),
        recruited_weak=_pop(rec_weak),
        subcrit_touched=_pop(sub_other),
    )


def _hb_diagnostics(t, trial, hb_mode):
    arr = np.asarray(trial["hb_touched"], float).reshape(-1, 15) if len(trial["hb_touched"]) else np.zeros((0, 15))
    unt = trial["hb_untouched"]
    c_mat = arr[:, 3:12]
    w_vec = np.full(len(arr), HB_WEIGHT, float)
    k0, k_mid, k_end = arr[:, 12], arr[:, 13], arr[:, 14]
    unt_lag = float(unt["n_untouched"]) * HB_WEIGHT * (float(unt["k_end_untouched"]) ** 2) / HB_R
    hb_mode_str = {0: "held", 1: "eq", 2: "fixed", 3: "live"}[int(hb_mode)]
    diag = _lattice_edge_diagnostics(
        c_mat, w_vec, k0, k_mid, k_end, trial["diag_counts"]["hb_prop_zero_sup"], unt_lag,
        mode=hb_mode_str,
    )
    diag["n_edges"] = int(unt["n_edges"])
    diag["n_untouched"] = int(unt["n_untouched"])

    # Overlap & marginal backbone-backbone credit diagnostics
    b_iso_end = np.asarray(trial["shells"], float)[:, 0]
    b_fwd_end = np.asarray(trial["shells"], float)[:, 1]
    I_end = np.asarray(trial["I"], float)
    marg_fwd, marg_iso, err_I = _marginal_bb_credit(t["sites"], trial["hits"], b_fwd_end, b_iso_end, I_end)
    diag["marginal_bb_credit_fwd"] = marg_fwd
    diag["marginal_bb_credit_iso"] = marg_iso
    diag["hits_I_rebuild_err"] = err_I

    sup_end = (HB_R * arr[:, 11]) > 4.0 if len(arr) else np.zeros(0, bool)
    sup_idx = np.flatnonzero(sup_end)
    donor_cnt = Counter(int(arr[u, 1]) for u in sup_idx)
    acc_cnt = Counter(int(arr[u, 2]) for u in sup_idx)
    diag["shared_donor_edges"] = sum(1 for u in sup_idx if donor_cnt[int(arr[u, 1])] > 1)
    diag["shared_acc_edges"] = sum(1 for u in sup_idx if acc_cnt[int(arr[u, 2])] > 1)
    diag["shared_any_edges"] = sum(
        1 for u in sup_idx if donor_cnt[int(arr[u, 1])] > 1 or acc_cnt[int(arr[u, 2])] > 1
    )
    vmin_end = HB_WEIGHT * scipy_vmin(arr[:, 11], np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
    diag["total_hb_reward"] = float(np.sum(-vmin_end[sup_idx])) if len(sup_idx) else 0.0
    return diag


def _np_diagnostics(trial, np_mode):
    arr = np.asarray(trial["np_touched"], float).reshape(-1, 18) if len(trial["np_touched"]) else np.zeros((0, 18))
    unt = trial["np_untouched"]
    w_vec = arr[:, 5]
    c_mat = arr[:, 6:15]
    k0, k_mid, k_end = arr[:, 15], arr[:, 16], arr[:, 17]
    unt_lag = float(unt["weight_untouched_sum"]) * (float(unt["k_end_untouched"]) ** 2) / HB_R
    np_mode_str = {0: "eq", 1: "fixed", 2: "live"}[int(np_mode)]
    diag = _lattice_edge_diagnostics(
        c_mat, w_vec, k0, k_mid, k_end, trial["diag_counts"]["np_prop_zero_sup"], unt_lag,
        mode=np_mode_str,
    )
    diag["n_states"] = int(unt["n_states"])
    diag["n_untouched"] = int(unt["n_untouched"])
    # Separate CB-CB (phase == -1) vs TIP-containing (phase >= 0) touched counts
    if len(arr):
        is_tip = arr[:, 3] >= 0
        sup_end = (HB_R * arr[:, 14]) > 4.0
        diag["touched_cb_cb"] = int((~is_tip).sum())
        diag["touched_tip_phase"] = int(is_tip.sum())
        diag["sup_end_cb_cb"] = int((sup_end & (~is_tip)).sum())
        diag["sup_end_tip_phase"] = int((sup_end & is_tip).sum())
    else:
        diag["touched_cb_cb"] = diag["touched_tip_phase"] = 0
        diag["sup_end_cb_cb"] = diag["sup_end_tip_phase"] = 0
    return diag


def _first_divergence_slot(tr_a, tr_b):
    """Earliest move slot (0..7) where frames differ by > 1e-12, or -1 if endpoints identical."""
    m_a = np.asarray(tr_a["moves"], float)[:, 22:]
    m_b = np.asarray(tr_b["moves"], float)[:, 22:]
    for s in range(8):
        if float(np.max(np.abs(m_a[s] - m_b[s]))) > 1e-12:
            return s
    return -1


def check_case(item, label, row, ref, springs, lib, iso_amp, errors):
    def record(**vals):
        for k, v in vals.items():
            require(np.isfinite(v) and abs(v) < 1e-6, f"check_case {k}={v}")
            errors[k] = max(errors[k], float(abs(v)))

    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    t = row["initial"]
    require(item["bb"] == t["bb"] and set(row["arms"]) == set(ARMS), "case schema")
    for arm, trials in row["arms"].items():
        require(row["starts"][arm] == min(range(len(trials)), key=lambda k: trials[k]["score_common"]), f"starts {arm}")
        require(row["starts_iso"][arm] == min(range(len(trials)), key=lambda k: trials[k]["score_iso_common"]), f"starts_iso {arm}")
        require(row["starts_own"][arm] == min(range(len(trials)), key=lambda k: trials[k]["score_own"]), f"starts_own {arm}")
        require(row["mid_starts"][arm] == min(range(len(trials)), key=lambda k: trials[k]["mid"]["score_common"]), f"mid_starts {arm}")
        require(row["mid_starts_iso"][arm] == min(range(len(trials)), key=lambda k: trials[k]["mid"]["score_iso_common"]), f"mid_starts_iso {arm}")
        require(row["mid_starts_own"][arm] == min(range(len(trials)), key=lambda k: trials[k]["mid"]["score_own"]), f"mid_starts_own {arm}")

    before, before_ds, before_rg, before_rerr = shape_metrics(t["bb"], ref)
    record(input_rmsd=before - label["rmsd"], input_rg=before_rg - label["rg"])

    neutral = row["neutral"]
    require(neutral["state"] == label["state"] and neutral["bb"] == item["bb"], "neutral match")
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])

    # Shared warm prefix invariant across Arm 1 (primary), Arm 7 (hb_fixed), and Arm 9 (np_fixed)
    for k in range(3):
        t1 = row["arms"][PRIMARY_ARM][k]["trace"][:3]
        t7 = row["arms"]["block_fwd_hb_fixed_np_live"][k]["trace"][:3]
        t9 = row["arms"]["block_fwd_hb_live_np_fixed"][k]["trace"][:3]
        require(t1 == t7 and t1 == t9, "shared warm prefix across Arm 1 / Arm 7 / Arm 9")

    # Independent C++ shell + HB + NP rebuild cache
    cached = {}

    def rebuild_shell(frame):
        key = frame.tobytes()
        if key not in cached:
            xyz = np.ascontiguousarray(pose(aa, dict(t, bb=frame.tolist())))
            sh = eval_directional_shell(lib, aa, data, xyz, need_edges=True)
            cached[key] = (
                sh["b_iso"][idx], sh["b_fwd"][idx], sh["b_cone"][idx],
                sh["b_hemi"][idx], sh["b_rev"][idx], sh["s_iso"][idx], sh["r_sat"][idx],
                np.array([sh["burial"] - t["terms"]["burial"], sh["shielded"] - t["terms"]["shielded"]]),
                sh["np_cap_avg"], sh["np_pair_eq"], sh["hb_eq"],
                sh["hb_c"], sh["np_c"],
            )
        return cached[key]

    # Verify neutral static shell from C++ rebuild
    rb0 = rebuild_shell(np.asarray(item["bb"], float))
    record(
        neutral_b_iso=float(np.max(np.abs(rb0[0] - np.asarray(t["b_iso"], float)))),
        neutral_b_fwd=float(np.max(np.abs(rb0[1] - np.asarray(t["b_fwd"], float)))),
    )

    entries = {}
    for arm, cfg in ARMS.items():
        trials = row["arms"][arm]
        pick = row["starts"][arm]
        pick_iso = row["starts_iso"][arm]
        pick_own = row["starts_own"][arm]
        mid_pick = row["mid_starts"][arm]
        mid_pick_iso = row["mid_starts_iso"][arm]
        mid_pick_own = row["mid_starts_own"][arm]

        for k, tr in enumerate(trials):
            errs, _ = verify_trial(t, tr, cfg, iso_amp)
            record(**errs)
            # Rebuild all 8 frames for selected start, and both checkpoints (slot 3 & 7) for all starts
            slots_to_check = range(8) if k == pick else (3, 7)
            for slot in slots_to_check:
                frame = np.asarray(tr["moves"][slot][22:], float).reshape(n, 4, 3)
                (b_i, b_f, b_c, b_h, b_r, s_i, r_s, off_rb,
                 cap_rb, peq_rb, hbeq_rb, hbc_rb, npc_rb) = rebuild_shell(frame)
                record(
                    rebuild_b_iso=float(np.max(np.abs(b_i - np.asarray(tr["shell"]["b_iso"][slot], float)))),
                    rebuild_b_fwd=float(np.max(np.abs(b_f - np.asarray(tr["shell"]["b_fwd"][slot], float)))),
                    rebuild_s_iso=float(np.max(np.abs(s_i - np.asarray(tr["shell"]["s_iso"][slot], float)))),
                    rebuild_off=float(np.max(np.abs(off_rb - np.asarray(tr["shell"]["offsets"][slot], float)))),
                    rebuild_np_cap=abs(cap_rb - float(tr["shell"]["np_cap_avg"][slot])),
                    rebuild_np_peq=abs(peq_rb - float(tr["shell"]["np_pair_eq"][slot])),
                    rebuild_hbeq=abs(hbeq_rb - float(tr["shell"]["hb_eq"][slot])),
                )
                if slot in (3, 7):
                    sh_ckpt = np.asarray(tr["mid"]["shells"] if slot == 3 else tr["shells"], float)
                    exp_sh = np.column_stack([b_i, b_f, b_c, b_h, b_r, r_s])
                    record(rebuild_ckpt_shells=float(np.max(np.abs(exp_sh - sh_ckpt))))

                # Verify sparse HB and NP edge alignments against full C++ rebuild
                hb_map = {int(z[0]): float(z[4 + slot]) for z in tr["hb_touched"]}
                for e in np.flatnonzero(hbc_rb > 0.0):
                    require(int(e) in hb_map, f"missing touched hb edge {e}")
                    record(rebuild_hbc=abs(float(hbc_rb[e]) - hb_map[int(e)]))
                for e, val in hb_map.items():
                    record(rebuild_hbc=abs(float(hbc_rb[e]) - val))

                np_map = {int(z[0]): float(z[7 + slot]) for z in tr["np_touched"]}
                for u in np.flatnonzero(npc_rb > 0.0):
                    require(int(u) in np_map, f"missing touched np state {u}")
                    record(rebuild_npc=abs(float(npc_rb[u]) - np_map[int(u)]))
                for u, val in np_map.items():
                    record(rebuild_npc=abs(float(npc_rb[u]) - val))

        tr = trials[pick]
        tr_iso = trials[pick_iso]
        tr_own = trials[pick_own]
        tr_mid = trials[mid_pick]
        tr_mid_iso = trials[mid_pick_iso]
        tr_mid_own = trials[mid_pick_own]

        path = analyze_moves(t, tr, cfg, ref, iso_amp)
        path_mid = path[:4] if mid_pick == pick else analyze_moves(t, tr_mid, cfg, ref, iso_amp)[:4]
        end_metrics = [shape_metrics(v["bb"], ref) for v in trials]
        mid_metrics = [shape_metrics(v["mid"]["bb"], ref) for v in trials]
        end_rmsd, end_ds, end_rg, end_rerr = end_metrics[pick]
        iso_rmsd, iso_ds, iso_rg, iso_rerr = end_metrics[pick_iso]
        own_rmsd, own_ds, own_rg, own_rerr = end_metrics[pick_own]
        mid_rmsd, mid_ds, mid_rg, mid_rerr = mid_metrics[mid_pick]
        mid_iso_rmsd, mid_iso_ds, mid_iso_rg, mid_iso_rerr = mid_metrics[mid_pick_iso]
        record(
            end_rmsd_match=path[-1]["after"] - end_rmsd,
            mid_rmsd_match=path[3]["after"] - mid_metrics[pick][0],
            mid_sel_rmsd_match=path_mid[-1]["after"] - mid_rmsd,
        )

        hb_d = _hb_diagnostics(t, tr, cfg[3])
        record(hits_I_rebuild=hb_d["hits_I_rebuild_err"])
        np_d = _np_diagnostics(tr, cfg[4])

        def _ckpt_entry(rec_com, rec_iso, rec_own, m_com, m_iso, m_own, m_all, s_com, s_iso, s_own, bb_src):
            return dict(
                start=int(s_com),
                start_iso=int(s_iso),
                start_own=int(s_own),
                same_start_common_own=(s_com == s_own),
                same_start_common_iso=(s_com == s_iso),
                score_common=rec_com["score_common"],
                score_iso_common=rec_com["score_iso_common"],
                score_iso_amp_common=rec_com["score_iso_amp_common"],
                score_cone_common=rec_com["score_cone_common"],
                score_hemi_common=rec_com["score_hemi_common"],
                score_rev_common=rec_com["score_rev_common"],
                score_site_sat=rec_com["score_site_sat"],
                score_fwd_site_sat=rec_com["score_fwd_site_sat"],
                score_iso_selected_iso=rec_iso["score_iso_common"],
                score_iso_selected_common=rec_iso["score_common"],
                score_own=rec_own["score_own"],
                score_own_at_common=rec_com["score_own"],
                score_inherited=rec_own["score_inherited"],
                delta=float(m_com[0] - before),
                d_shape=float(m_com[1] - before_ds),
                d_rg=float(m_com[2] - before_rg),
                d_rerr=float(m_com[3] - before_rerr),
                iso_delta=float(m_iso[0] - before),
                iso_d_shape=float(m_iso[1] - before_ds),
                iso_d_rg=float(m_iso[2] - before_rg),
                iso_d_rerr=float(m_iso[3] - before_rerr),
                own_delta=float(m_own[0] - before),
                own_d_shape=float(m_own[1] - before_ds),
                own_d_rg=float(m_own[2] - before_rg),
                own_d_rerr=float(m_own[3] - before_rerr),
                travel=float(align(bb_src, t["bb"])),
                all_delta=[float(m[0] - before) for m in m_all],
                all_d_shape=[float(m[1] - before_ds) for m in m_all],
                all_d_rg=[float(m[2] - before_rg) for m in m_all],
                bb_end_hash=digest(np.asarray(bb_src, float).tobytes()),
            )

        end_e = _ckpt_entry(
            tr, tr_iso, tr_own,
            (end_rmsd, end_ds, end_rg, end_rerr),
            (iso_rmsd, iso_ds, iso_rg, iso_rerr),
            (own_rmsd, own_ds, own_rg, own_rerr),
            end_metrics, pick, pick_iso, pick_own, tr["bb"],
        )
        mid_e = _ckpt_entry(
            tr_mid["mid"], tr_mid_iso["mid"], tr_mid_own["mid"],
            (mid_rmsd, mid_ds, mid_rg, mid_rerr),
            (mid_iso_rmsd, mid_iso_ds, mid_iso_rg, mid_iso_rerr),
            mid_metrics[mid_pick_own],
            mid_metrics, mid_pick, mid_pick_iso, mid_pick_own, tr_mid["mid"]["bb"],
        )

        # Track first-divergence move slots vs Arm 1 for Gate E contrasts (evaluated across selected starts)
        entries[arm] = dict(
            **end_e,
            mid=mid_e,
            moves=path,
            moves_mid=path_mid,
            hb_diag=hb_d,
            np_diag=np_d,
            diag_counts=tr["diag_counts"],
            move_frames_hashes=[digest(np.asarray(tr["moves"][s][22:], float).tobytes()) for s in range(8)],
        )

    # Compute exact first-divergence move slots for Arm 1 vs control arms
    p1 = row["starts"][PRIMARY_ARM]
    tr1 = row["arms"][PRIMARY_ARM][p1]
    div_vs = {}
    for ctrl in (
        "block_iso_hb_live_np_live",
        "block_iso_amp_hb_live_np_live",
        "block_fwd_hb_eq_np_live",
        "block_fwd_hb_fixed_np_live",
        "block_fwd_hb_live_np_eq",
        "block_fwd_hb_live_np_fixed",
        "block_fwd_hb_held_np_live",
    ):
        pc = row["starts"][ctrl]
        div_vs[ctrl] = dict(
            selected=_first_divergence_slot(tr1, row["arms"][ctrl][pc]),
            same_start_0=_first_divergence_slot(row["arms"][PRIMARY_ARM][0], row["arms"][ctrl][0]),
            same_start_all=[
                _first_divergence_slot(row["arms"][PRIMARY_ARM][k], row["arms"][ctrl][k])
                for k in range(3)
            ],
        )

    return dict(
        pid=label["pid"],
        band=label["band"],
        stratum=label["stratum"],
        rmsd=before,
        shape=before_ds,
        rg=before_rg,
        r0=label["r0"],
        rerr=before_rerr,
        neutral={
            k: neutral[k]
            for k in (
                "polar_fwd", "polar_iso", "polar_iso_amp", "polar_cone", "polar_hemi", "polar_rev",
                "polar_fwd_bb", "polar_fwd_sc", "polar_iso_bb", "polar_iso_sc",
                "score_common", "score_iso_common", "score_iso_amp_common",
                "score_cone_common", "score_hemi_common", "score_rev_common",
                "score_site_sat", "score_fwd_site_sat", "score_inherited", "rg",
            )
        },
        arms=entries,
        first_divergence=div_vs,
    )


def _shard_worker(args):
    folder, shard_idx, binary, iso_amp = args
    lib = ct.CDLL(binary)
    i, p = ct.c_int, ct.c_void_p
    lib.directional_counts.argtypes = [i, p, p, p, p]
    lib.directional_counts.restype = i
    lib.directional_shell.argtypes = [i] + [p] * 10
    lib.directional_shell.restype = i

    inputs = read(folder / "inputs.json.gz")
    labels = read(folder / "labels.json.gz")["cases"]
    springs = np.array(inputs["springs"], float)
    refs = {pid: measured(pid)[1] for pid in ("1vii", "1crn", "1pgb")}
    rows = read(folder / f"trajectories-{shard_idx}.json.gz")
    errors = defaultdict(float)
    out = {}
    for pos, row in enumerate(rows):
        idx = shard_idx + N_SHARDS * pos
        item = inputs["items"][idx]
        lbl = labels[idx]
        out[idx] = check_case(item, lbl, row, refs[lbl["pid"]], springs, lib, iso_amp, errors)
    return out, dict(errors)


def _agg_moves(move_lists):
    flat = [m for seq in move_lists for m in seq]
    acc = [m for m in flat if m["moved"]]
    inw = [m for m in acc if m["direction"] == "inward"]
    outw = [m for m in acc if m["direction"] == "outward"]
    sh_inw = [m for m in acc if m["shape_dir"] == "inward"]
    sh_outw = [m for m in acc if m["shape_dir"] == "outward"]
    exp_m = [m for m in acc if m["rg_dir"] == "expanding"]
    con_m = [m for m in acc if m["rg_dir"] == "contracting"]
    term_keys = (
        "d_clash", "d_polar", "d_polar_bb", "d_polar_sc", "d_internal",
        "d_lag", "d_veq", "d_burial", "d_shielded",
        "d_np_cap", "d_np_pair_eq", "d_np_lin", "d_np_lag", "d_np_live_total",
        "d_hb_eq", "d_hb_lag", "d_hb_total", "d_gross", "d_credit",
    )

    def _means(sub):
        if not sub:
            return {k: 0.0 for k in term_keys}
        return {k: fmean(m["terms"][k] for m in sub) for k in term_keys}

    span_hist = Counter(int(m["span"]) for m in acc)
    np_opp_n = sum(1 for m in acc if m["np_opposes_eq"])
    return dict(
        opportunities=len(flat),
        accepted=len(acc),
        rejected=len(flat) - len(acc),
        acceptance_rate=len(acc) / len(flat) if flat else 0.0,
        rejection_rate=(len(flat) - len(acc)) / len(flat) if flat else 0.0,
        inward=len(inw),
        outward=len(outw),
        tied=len(acc) - len(inw) - len(outw),
        outward_frac=len(outw) / len(acc) if acc else 0.0,
        shape_inward=len(sh_inw),
        shape_outward=len(sh_outw),
        shape_outward_frac=len(sh_outw) / len(acc) if acc else 0.0,
        expanding=len(exp_m),
        contracting=len(con_m),
        peak_mean=fmean(m["peak"] for m in acc) if acc else 0.0,
        peak_max=max((m["peak"] for m in acc), default=0.0),
        span_hist={str(k): int(v) for k, v in sorted(span_hist.items())},
        np_opposes_eq_n=int(np_opp_n),
        np_opposes_eq_frac=np_opp_n / len(acc) if acc else 0.0,
        mean_terms_accepted=_means(acc),
        mean_terms_inward=_means(inw),
        mean_terms_outward=_means(outw),
        mean_terms_expanding=_means(exp_m),
        mean_terms_contracting=_means(con_m),
    )


def _agg_lattice_diag(rows, key):
    def _agg_pop(pkey):
        n = sum(r[key][pkey]["n"] for r in rows)
        entry_n = sum(r[key][pkey]["entry_n"] for r in rows)
        w = fsum(r[key][pkey]["w_sum"] for r in rows)
        k0 = fsum(r[key][pkey]["k0_sum"] for r in rows)
        km = fsum(r[key][pkey]["k_mid_sum"] for r in rows)
        ke = fsum(r[key][pkey]["k_end_sum"] for r in rows)
        ks = fsum(r[key][pkey]["k_star_sum"] for r in rows)
        ek = fsum(r[key][pkey]["entry_k_sum"] for r in rows)
        dw = sum(r[key][pkey]["dwell_sum"] for r in rows)
        fp = Counter()
        fs = Counter()
        for r in rows:
            for k_s, v_s in r[key][pkey]["first_pos_hist"].items():
                fp[k_s] += v_s
            for k_s, v_s in r[key][pkey]["first_sup_hist"].items():
                fs[k_s] += v_s
        return dict(
            n=n,
            entry_n=entry_n,
            w_sum=w,
            mean_k0=k0 / n if n else 0.0,
            mean_k_mid=km / n if n else 0.0,
            mean_k_end=ke / n if n else 0.0,
            mean_k_star=ks / n if n else 0.0,
            mean_entry_k=(ek / entry_n) if entry_n else None,
            mean_dwell=dw / n if n else 0.0,
            lag_sum=fsum(r[key][pkey]["lag_sum"] for r in rows),
            vmin_sum=fsum(r[key][pkey]["vmin_sum"] for r in rows),
            vcur_sum=fsum(r[key][pkey]["vcur_sum"] for r in rows),
            first_pos_hist=dict(sorted(fp.items())),
            first_sup_hist=dict(sorted(fs.items())),
        )

    out = dict(
        n_touched=sum(r[key]["n_touched"] for r in rows),
        sup0_n=sum(r[key]["sup0_n"] for r in rows),
        sup_mid_n=sum(r[key]["sup_mid_n"] for r in rows),
        sup_end_n=sum(r[key]["sup_end_n"] for r in rows),
        ever_sup_from_zero=sum(r[key]["ever_sup_from_zero"] for r in rows),
        ever_sup_from_weak=sum(r[key]["ever_sup_from_weak"] for r in rows),
        prop_zero_sup=sum(r[key]["prop_zero_sup"] for r in rows),
        untouched_lag_sum=fsum(r[key]["untouched_lag"] for r in rows),
        persistent=_agg_pop("persistent"),
        lost=_agg_pop("lost"),
        recruited_zero=_agg_pop("recruited_zero"),
        recruited_weak=_agg_pop("recruited_weak"),
        subcrit_touched=_agg_pop("subcrit_touched"),
    )
    if key == "hb_diag":
        out["n_edges"] = sum(r[key]["n_edges"] for r in rows)
        out["shared_donor_edges"] = sum(r[key]["shared_donor_edges"] for r in rows)
        out["shared_acc_edges"] = sum(r[key]["shared_acc_edges"] for r in rows)
        out["shared_any_edges"] = sum(r[key]["shared_any_edges"] for r in rows)
        out["total_hb_reward"] = fsum(r[key]["total_hb_reward"] for r in rows)
        out["marginal_bb_credit_fwd"] = fsum(r[key]["marginal_bb_credit_fwd"] for r in rows)
        out["marginal_bb_credit_iso"] = fsum(r[key]["marginal_bb_credit_iso"] for r in rows)
    else:
        out["n_states"] = sum(r[key]["n_states"] for r in rows)
        out["touched_cb_cb"] = sum(r[key]["touched_cb_cb"] for r in rows)
        out["touched_tip_phase"] = sum(r[key]["touched_tip_phase"] for r in rows)
        out["sup_end_cb_cb"] = sum(r[key]["sup_end_cb_cb"] for r in rows)
        out["sup_end_tip_phase"] = sum(r[key]["sup_end_tip_phase"] for r in rows)
    return out


def _paired_contrast(rows_a, rows_b, div_slots=None):
    rmsd_d = [a["delta"] - b["delta"] for a, b in zip(rows_a, rows_b)]
    shape_d = [a["d_shape"] - b["d_shape"] for a, b in zip(rows_a, rows_b)]
    avg_rmsd_d = [fmean(a["all_delta"]) - fmean(b["all_delta"]) for a, b in zip(rows_a, rows_b)]
    avg_shape_d = [fmean(a["all_d_shape"]) - fmean(b["all_d_shape"]) for a, b in zip(rows_a, rows_b)]
    iso_rmsd_d = [a["iso_delta"] - b["iso_delta"] for a, b in zip(rows_a, rows_b)]
    iso_shape_d = [a["iso_d_shape"] - b["iso_d_shape"] for a, b in zip(rows_a, rows_b)]
    distinct = sum(a["bb_end_hash"] != b["bb_end_hash"] for a, b in zip(rows_a, rows_b))
    out = dict(
        n=len(rows_a),
        rmsd=_dist_summary(rmsd_d),
        shape=_dist_summary(shape_d),
        restart_avg_rmsd=_dist_summary(avg_rmsd_d),
        restart_avg_shape=_dist_summary(avg_shape_d),
        iso_sel_rmsd=_dist_summary(iso_rmsd_d),
        iso_sel_shape=_dist_summary(iso_shape_d),
        distinct_endpoints=int(distinct),
        passed=(
            len(rows_a) > 0
            and distinct > 0
            and fmean(rmsd_d) < 0.0
            and fmean(shape_d) < 0.0
            and fmean(avg_rmsd_d) < 0.0
            and fmean(avg_shape_d) < 0.0
        ),
    )
    if div_slots is not None:
        hist = Counter(int(s) for s in div_slots)
        out["first_divergence_hist"] = {str(k): int(v) for k, v in sorted(hist.items())}
        out["n_diverged"] = sum(1 for s in div_slots if s >= 0)
    return out


def summarize_cell(pairs, cases, stratum, eligible_recog, native_ok_end, native_ok_mid):
    near_cases = [cases[i] for i, _ in pairs]

    def _summarize_arm_ckpt(arm, nested=None):
        rows = [c["arms"][arm] if nested is None else c["arms"][arm][nested] for c in near_cases]
        rmsd_s = _dist_summary([r["delta"] for r in rows])
        shape_s = _dist_summary([r["d_shape"] for r in rows])
        rg_s = _dist_summary([r["d_rg"] for r in rows])
        rerr_s = _dist_summary([r["d_rerr"] for r in rows])
        iso_rmsd_s = _dist_summary([r["iso_delta"] for r in rows])
        iso_shape_s = _dist_summary([r["iso_d_shape"] for r in rows])
        own_rmsd_s = _dist_summary([r["own_delta"] for r in rows])
        own_shape_s = _dist_summary([r["own_d_shape"] for r in rows])
        avg_rmsd_s = _dist_summary([fmean(r["all_delta"]) for r in rows])
        avg_shape_s = _dist_summary([fmean(r["all_d_shape"]) for r in rows])
        avg_rg_s = _dist_summary([fmean(r["all_d_rg"]) for r in rows])
        mean_travel = fmean(r["travel"] for r in rows) if rows else 0.0
        shape_per_travel = (-shape_s["mean"] / mean_travel) if mean_travel > 1e-12 else 0.0

        def _get(c, skey):
            d = c["arms"][arm] if nested is None else c["arms"][arm][nested]
            return d[skey]

        readouts = {}
        for rname, skey in (
            ("rank_common", "score_common"),
            ("rank_iso_common", "score_iso_common"),
            ("rank_iso_amp_common", "score_iso_amp_common"),
            ("rank_cone_common", "score_cone_common"),
            ("rank_hemi_common", "score_hemi_common"),
            ("rank_rev_common", "score_rev_common"),
            ("rank_site_sat", "score_site_sat"),
            ("rank_fwd_site_sat", "score_fwd_site_sat"),
            ("rank_iso_selected_iso", "score_iso_selected_iso"),
            ("rank_iso_selected_common", "score_iso_selected_common"),
            ("rank_own", "score_own"),
            ("rank_inherited", "score_inherited"),
        ):
            readouts[rname] = _rank_summary([_get(cases[j], skey) - _get(cases[i], skey) for i, j in pairs])

        rg_dir_ok = (rg_s["median"] > 0.0) if stratum == "compact" else (
            (rg_s["median"] < 0.0) if stratum == "extended" else None
        )
        rest_directional = (
            _directional(rmsd_s)
            and _directional(shape_s)
            and (rerr_s["mean"] < 0.0)
            and (rg_dir_ok is not False)
        )
        rest_strict = rest_directional and (rmsd_s["mean"] <= -0.10) and (shape_s["mean"] <= -0.03)
        return dict(
            rmsd=rmsd_s,
            shape=shape_s,
            rg=rg_s,
            rerr=rerr_s,
            iso_rmsd=iso_rmsd_s,
            iso_shape=iso_shape_s,
            own_rmsd=own_rmsd_s,
            own_shape=own_shape_s,
            restart_avg_rmsd=avg_rmsd_s,
            restart_avg_shape=avg_shape_s,
            restart_avg_rg=avg_rg_s,
            same_start_common_own=sum(r["same_start_common_own"] for r in rows),
            same_start_common_iso=sum(r["same_start_common_iso"] for r in rows),
            travel=mean_travel,
            shape_improve_per_travel=shape_per_travel,
            **readouts,
            restoration_directional=rest_directional,
            restoration_strict=rest_strict,
        )

    arms_out = {}
    for arm in ARMS:
        end_sum = _summarize_arm_ckpt(arm, nested=None)
        mid_sum = _summarize_arm_ckpt(arm, nested="mid")
        rows_full = [c["arms"][arm] for c in near_cases]
        end_sum["mid"] = mid_sum
        end_sum["moves"] = _agg_moves([r["moves"] for r in rows_full])
        end_sum["moves_mid"] = _agg_moves([r["moves_mid"] for r in rows_full])
        end_sum["hb_diag"] = _agg_lattice_diag(rows_full, "hb_diag")
        end_sum["np_diag"] = _agg_lattice_diag(rows_full, "np_diag")
        end_sum["degenerate_proposals"] = sum(r["diag_counts"]["degenerate_proposals"] for r in rows_full)
        arms_out[arm] = end_sum

    neutral_rank = {
        k: _rank_summary([cases[j]["neutral"][k] - cases[i]["neutral"][k] for i, j in pairs])
        for k in (
            "polar_fwd", "polar_iso", "polar_iso_amp", "polar_cone", "polar_hemi", "polar_rev",
            "polar_fwd_bb", "polar_fwd_sc", "polar_iso_bb", "polar_iso_sc",
            "score_common", "score_iso_common", "score_iso_amp_common",
            "score_cone_common", "score_hemi_common", "score_rev_common",
            "score_site_sat", "score_fwd_site_sat", "score_inherited",
        )
    }
    rg_baseline = dict(
        prefer_compact=_rank_summary([cases[j]["neutral"]["rg"] - cases[i]["neutral"]["rg"] for i, j in pairs]),
        prefer_extended=_rank_summary([cases[i]["neutral"]["rg"] - cases[j]["neutral"]["rg"] for i, j in pairs]),
    )

    # Gate evaluation on primary Arm 1
    A1 = PRIMARY_ARM
    A2 = "block_iso_hb_live_np_live"
    A3 = "block_iso_amp_hb_live_np_live"
    A4 = "single_fwd_hb_live_np_live"
    A5 = "single_iso_hb_live_np_live"
    A6 = "block_fwd_hb_eq_np_live"
    A7 = "block_fwd_hb_fixed_np_live"
    A8 = "block_fwd_hb_live_np_eq"
    A9 = "block_fwd_hb_live_np_fixed"
    A10 = "block_fwd_hb_held_np_live"
    A11 = "block_iso_hb_live_np_eq"
    A12 = "block_iso_hb_live_np_eq_sat_site"

    a1, a2, a3, a4 = arms_out[A1], arms_out[A2], arms_out[A3], arms_out[A4]
    a6, a7, a8, a9 = arms_out[A6], arms_out[A7], arms_out[A8], arms_out[A9]

    # Gate A: Directional specificity (neutral polar + dynamic refinement)
    np_fwd = neutral_rank["polar_fwd"]
    np_iso = neutral_rank["polar_iso"]
    np_amp = neutral_rank["polar_iso_amp"]
    np_rev = neutral_rank["polar_rev"]
    gate_A_neutral = (
        eligible_recog
        and np_fwd["mean_gap"] > 0.0
        and np_fwd["mean_gap"] > np_iso["mean_gap"]
        and np_fwd["mean_gap"] > np_amp["mean_gap"]
        and np_fwd["mean_gap"] > np_rev["mean_gap"]
        and np_fwd["accuracy"] > np_iso["accuracy"]
        and np_fwd["accuracy"] > np_rev["accuracy"]
    )
    gate_A_dynamic = (
        a1["rmsd"]["mean"] < a2["rmsd"]["mean"]
        and a1["shape"]["mean"] < a2["shape"]["mean"]
        and a1["restart_avg_rmsd"]["mean"] < a2["restart_avg_rmsd"]["mean"]
        and a1["restart_avg_shape"]["mean"] < a2["restart_avg_shape"]["mean"]
        and a1["rmsd"]["mean"] < a3["rmsd"]["mean"]
        and a1["shape"]["mean"] < a3["shape"]["mean"]
        and a1["restart_avg_rmsd"]["mean"] < a3["restart_avg_rmsd"]["mean"]
        and a1["restart_avg_shape"]["mean"] < a3["restart_avg_shape"]["mean"]
    )
    gate_A_dynamic_iso_sel = (
        a1["iso_rmsd"]["mean"] < a2["iso_rmsd"]["mean"]
        and a1["iso_shape"]["mean"] < a2["iso_shape"]["mean"]
        and a1["restart_avg_rmsd"]["mean"] < a2["restart_avg_rmsd"]["mean"]
        and a1["restart_avg_shape"]["mean"] < a2["restart_avg_shape"]["mean"]
        and a1["iso_rmsd"]["mean"] < a3["iso_rmsd"]["mean"]
        and a1["iso_shape"]["mean"] < a3["iso_shape"]["mean"]
        and a1["restart_avg_rmsd"]["mean"] < a3["restart_avg_rmsd"]["mean"]
        and a1["restart_avg_shape"]["mean"] < a3["restart_avg_shape"]["mean"]
    )
    gate_A = gate_A_neutral and gate_A_dynamic

    # Gate B: Bidirectional restoration (directional & strict)
    gate_B_dir = a1["restoration_directional"]
    gate_B = a1["restoration_strict"]

    # Gate C: Motion (Arm 1 vs Arm 4) & Native stability
    gate_C_motion = (
        a1["moves"]["accepted"] > 0
        and a4["moves"]["accepted"] > 0
        and a1["moves"]["outward_frac"] < a4["moves"]["outward_frac"]
        and a1["moves"]["inward"] >= a4["moves"]["inward"]
        and a1["rmsd"]["mean"] < a4["rmsd"]["mean"]
        and a1["shape"]["mean"] < a4["shape"]["mean"]
    )
    gate_C = gate_C_motion and bool(native_ok_end)

    # Gate D: Recognition (common + own + iso-selector sensitivity)
    acc1_com = a1["rank_common"]["accuracy"]
    gate_D_common = (
        eligible_recog
        and acc1_com > 0.50
        and a1["rank_common"]["mean_gap"] > 0.0
        and acc1_com > neutral_rank["score_common"]["accuracy"]
        and acc1_com > a2["rank_common"]["accuracy"]
        and acc1_com > a3["rank_common"]["accuracy"]
    )
    acc1_own = a1["rank_own"]["accuracy"]
    gate_D_own = (
        eligible_recog
        and acc1_own > 0.50
        and a1["rank_own"]["mean_gap"] > 0.0
        and acc1_own > neutral_rank["score_common"]["accuracy"]
        and acc1_own > a2["rank_own"]["accuracy"]
        and acc1_own > a3["rank_own"]["accuracy"]
    )

    # Gate E: Living adaptation (E-HB: 1 vs 6 & 7; E-NP: 1 vs 8 & 9)
    def rlist(arm_name):
        return [c["arms"][arm_name] for c in near_cases]

    def dlist(ctrl_name):
        return [c["first_divergence"][ctrl_name]["selected"] for c in near_cases]

    c_vs_iso = _paired_contrast(rlist(A1), rlist(A2), dlist(A2))
    c_vs_iso_amp = _paired_contrast(rlist(A1), rlist(A3), dlist(A3))
    c_vs_single = _paired_contrast(rlist(A1), rlist(A4))
    c_vs_hb_eq = _paired_contrast(rlist(A1), rlist(A6), dlist(A6))
    c_vs_hb_fix = _paired_contrast(rlist(A1), rlist(A7), dlist(A7))
    c_vs_np_eq = _paired_contrast(rlist(A1), rlist(A8), dlist(A8))
    c_vs_np_fix = _paired_contrast(rlist(A1), rlist(A9), dlist(A9))
    c_vs_hb_held = _paired_contrast(rlist(A1), rlist(A10), dlist(A10))
    c_site_bridge = _paired_contrast(rlist(A11), rlist(A12))

    # 2x2 Shell x Motion interaction: (A1 - A2) - (A4 - A5)
    inter_rmsd = _dist_summary([
        (c["arms"][A1]["delta"] - c["arms"][A2]["delta"])
        - (c["arms"][A4]["delta"] - c["arms"][A5]["delta"])
        for c in near_cases
    ])
    inter_shape = _dist_summary([
        (c["arms"][A1]["d_shape"] - c["arms"][A2]["d_shape"])
        - (c["arms"][A4]["d_shape"] - c["arms"][A5]["d_shape"])
        for c in near_cases
    ])

    gate_E_hb_ref = c_vs_hb_eq["passed"] and c_vs_hb_fix["passed"]
    gate_E_hb_rec_com = (
        eligible_recog
        and c_vs_hb_eq["distinct_endpoints"] > 0
        and c_vs_hb_fix["distinct_endpoints"] > 0
        and acc1_com > a6["rank_common"]["accuracy"]
        and acc1_com > a7["rank_common"]["accuracy"]
    )
    gate_E_hb_rec_own = (
        eligible_recog
        and c_vs_hb_eq["distinct_endpoints"] > 0
        and c_vs_hb_fix["distinct_endpoints"] > 0
        and acc1_own > a6["rank_own"]["accuracy"]
        and acc1_own > a7["rank_own"]["accuracy"]
    )
    gate_E_np_ref = c_vs_np_eq["passed"] and c_vs_np_fix["passed"]
    gate_E_np_rec_com = (
        eligible_recog
        and c_vs_np_eq["distinct_endpoints"] > 0
        and c_vs_np_fix["distinct_endpoints"] > 0
        and acc1_com > a8["rank_common"]["accuracy"]
        and acc1_com > a9["rank_common"]["accuracy"]
    )
    gate_E_np_rec_own = (
        eligible_recog
        and c_vs_np_eq["distinct_endpoints"] > 0
        and c_vs_np_fix["distinct_endpoints"] > 0
        and acc1_own > a8["rank_own"]["accuracy"]
        and acc1_own > a9["rank_own"]["accuracy"]
    )

    # Paired recognition win/loss counts (Arm 1 common vs key baselines)
    def _gaps_arm(arm_name, key="score_common"):
        return [cases[j]["arms"][arm_name][key] - cases[i]["arms"][arm_name][key] for i, j in pairs]

    def _gaps_neut(key):
        return [cases[j]["neutral"][key] - cases[i]["neutral"][key] for i, j in pairs]

    g1 = _gaps_arm(A1)
    g1_own = _gaps_arm(A1, "score_own")
    paired_recog = dict(
        arm1_vs_neutral_common=_paired_rank_diff(g1, _gaps_neut("score_common")),
        arm1_vs_arm2_common=_paired_rank_diff(g1, _gaps_arm(A2)),
        arm1_vs_arm3_common=_paired_rank_diff(g1, _gaps_arm(A3)),
        arm1_vs_arm2_own=_paired_rank_diff(g1_own, _gaps_arm(A2, "score_own")),
        arm1_vs_arm3_own=_paired_rank_diff(g1_own, _gaps_arm(A3, "score_own")),
        arm1_vs_arm6_hb_eq=_paired_rank_diff(g1, _gaps_arm(A6)),
        arm1_vs_arm7_hb_fix=_paired_rank_diff(g1, _gaps_arm(A7)),
        arm1_vs_arm8_np_eq=_paired_rank_diff(g1, _gaps_arm(A8)),
        arm1_vs_arm9_np_fix=_paired_rank_diff(g1, _gaps_arm(A9)),
        neutral_polar_fwd_vs_iso=_paired_rank_diff(_gaps_neut("polar_fwd"), _gaps_neut("polar_iso")),
        neutral_polar_fwd_vs_rev=_paired_rank_diff(_gaps_neut("polar_fwd"), _gaps_neut("polar_rev")),
        neutral_full_fwd_vs_iso=_paired_rank_diff(_gaps_neut("score_common"), _gaps_neut("score_iso_common")),
        neutral_full_fwd_vs_iso_amp=_paired_rank_diff(_gaps_neut("score_common"), _gaps_neut("score_iso_amp_common")),
    )

    gates = dict(
        primary_arm=A1,
        gate_A_neutral=gate_A_neutral,
        gate_A_dynamic=gate_A_dynamic,
        gate_A_dynamic_iso_sel=gate_A_dynamic_iso_sel,
        gate_A_directional=gate_A,
        gate_B_directional=gate_B_dir,
        gate_B_restoration=gate_B,
        gate_C_motion=gate_C_motion,
        gate_C_native=bool(native_ok_end),
        gate_C_native_mid=bool(native_ok_mid),
        gate_C_motion_and_native=gate_C,
        gate_D_recognition_common=gate_D_common,
        gate_D_recognition_own=gate_D_own,
        gate_E_hb_refinement=gate_E_hb_ref,
        gate_E_hb_recognition_common=gate_E_hb_rec_com,
        gate_E_hb_recognition_own=gate_E_hb_rec_own,
        gate_E_np_refinement=gate_E_np_ref,
        gate_E_np_recognition_common=gate_E_np_rec_com,
        gate_E_np_recognition_own=gate_E_np_rec_own,
        paired_recognition=paired_recog,
        contrasts=dict(
            vs_iso=c_vs_iso,
            vs_iso_amp=c_vs_iso_amp,
            vs_single=c_vs_single,
            shell_x_motion=dict(rmsd=inter_rmsd, shape=inter_shape),
            vs_hb_eq=c_vs_hb_eq,
            vs_hb_fixed=c_vs_hb_fix,
            vs_np_eq=c_vs_np_eq,
            vs_np_fixed=c_vs_np_fix,
            vs_hb_held=c_vs_hb_held,
            site_bridge_11_vs_12=c_site_bridge,
        ),
    )

    return dict(
        stratum=stratum,
        n_pairs=len(pairs),
        eligible_recognition=eligible_recog,
        neutral=neutral_rank,
        rg_baseline=rg_baseline,
        arms=arms_out,
        gates=gates,
    )


def recognition_eligibility(balance, stratum):
    """Strict target-wide confirmatory recognition eligibility."""
    _ = stratum
    return (
        bool(balance["ok"])
        and bool(balance["strata"]["compact"]["ok"])
        and bool(balance["strata"]["extended"]["ok"])
        and all(balance["pooled"]["gates"].values())
    )


def grade(folder):
    folder = Path(folder)
    seal = read(folder / "choices.json.gz")
    iso_amp = float(seal["iso_amp_scale"])
    require(len(seal["shards"]) == N_SHARDS, "shard count")
    for j, sha in enumerate(seal["shards"]):
        require(digest(checked(folder / f"trajectories-{j}.json.gz")) == sha, f"shard {j} seal")

    inputs = read(folder / "inputs.json.gz")
    labels_doc = read(folder / "labels.json.gz")
    labels = labels_doc["cases"]
    require(
        seal["input_sha256"] == labels_doc["input_sha256"] == digest(checked(folder / "inputs.json.gz")),
        "input seal mismatch",
    )

    native_doc = read(folder / "native.json")
    require(
        native_doc["choices_sha256"] == digest(checked(folder / "choices.json.gz")),
        "native diagnostic choices seal mismatch",
    )

    groups = defaultdict(list)
    for pair in inputs["fixtures"]:
        i, j = sorted(pair, key=lambda k: labels[k]["band"] == "far")
        a, b = labels[i], labels[j]
        require(
            a["pid"] == b["pid"]
            and a["stratum"] == b["stratum"]
            and (a["band"], b["band"]) == ("near", "far"),
            "paired fixture schema",
        )
        groups[a["pid"], a["stratum"]].append((i, j))

    require(len(inputs["items"]) == 144, "144 cases expected")
    for pid in ("1vii", "1crn", "1pgb"):
        for st in ("compact", "extended"):
            require(len(groups[pid, st]) == 12, f"{pid} {st} pair count")

    errors, rows_map = defaultdict(float), {}
    with TemporaryDirectory(dir=folder) as scratch:
        binary = build_directional_lib(Path(scratch))._name
        work = [(folder, j, binary, iso_amp) for j in range(N_SHARDS)]
        with ProcessPoolExecutor(4) as pool:
            for recs, errs in pool.map(_shard_worker, work):
                rows_map.update(recs)
                for k, v in errs.items():
                    errors[k] = max(errors[k], v)

    cases = [rows_map[i] for i in range(len(inputs["items"]))]

    # Verify EVERY sealed choice array matches exact graded scores (end AND mid!)
    choice_modes = (
        ("common", "score_common"),
        ("iso_common", "score_iso_common"),
        ("iso_amp_common", "score_iso_amp_common"),
        ("cone_common", "score_cone_common"),
        ("hemi_common", "score_hemi_common"),
        ("rev_common", "score_rev_common"),
        ("site_sat", "score_site_sat"),
        ("fwd_site_sat", "score_fwd_site_sat"),
        ("iso_selected_iso", "score_iso_selected_iso"),
        ("iso_selected_common", "score_iso_selected_common"),
        ("own", "score_own"),
        ("inherited", "score_inherited"),
    )
    for mode, key in choice_modes:
        for arm in ARMS:
            exp_end = [min(pair, key=lambda i, a=arm, k=key: cases[i]["arms"][a][k])
                       for pair in inputs["fixtures"]]
            require(seal["choices"][mode][arm] == exp_end, f"sealed end choice mismatch {mode}/{arm}")
            exp_mid = [min(pair, key=lambda i, a=arm, k=key: cases[i]["arms"][a]["mid"][k])
                       for pair in inputs["fixtures"]]
            require(seal["choices"]["mid"][mode][arm] == exp_mid, f"sealed mid choice mismatch {mode}/{arm}")

    for nk in (
        "polar_fwd", "polar_iso", "polar_iso_amp", "polar_cone", "polar_hemi", "polar_rev",
        "score_common", "score_iso_common", "score_iso_amp_common",
        "score_cone_common", "score_hemi_common", "score_rev_common",
        "score_site_sat", "score_fwd_site_sat", "score_inherited",
    ):
        expected = [min(pair, key=lambda i, f=nk: cases[i]["neutral"][f]) for pair in inputs["fixtures"]]
        require(seal["choices"]["neutral"][nk] == expected, f"sealed neutral choice {nk}")
    exp_rg_c = [min(pair, key=lambda i: cases[i]["neutral"]["rg"]) for pair in inputs["fixtures"]]
    exp_rg_e = [min(pair, key=lambda i: -cases[i]["neutral"]["rg"]) for pair in inputs["fixtures"]]
    require(seal["choices"]["rg_baseline"]["prefer_compact"] == exp_rg_c, "sealed rg_baseline compact")
    require(seal["choices"]["rg_baseline"]["prefer_extended"] == exp_rg_e, "sealed rg_baseline extended")

    save(folder / "graded.json.gz", pack(dict(
        cases=cases,
        pairs={f"{pid}_{st}": pairs for (pid, st), pairs in groups.items()},
        iso_amp_scale=iso_amp,
    )))

    provenance = labels_doc["provenance"]
    cells = {}
    for pid in ("1vii", "1crn", "1pgb"):
        cells[pid] = {}
        nat_end = bool(native_doc["targets"][pid]["gate_C_native_end"])
        nat_mid = bool(native_doc["targets"][pid]["gate_C_native_mid"])
        for st in ("compact", "extended"):
            elig = recognition_eligibility(provenance[pid]["balance"], st)
            cells[pid][st] = summarize_cell(groups[pid, st], cases, st, elig, nat_end, nat_mid)
        all_p = groups[pid, "compact"] + groups[pid, "extended"]
        elig_all = recognition_eligibility(provenance[pid]["balance"], "all")
        cells[pid]["all"] = summarize_cell(all_p, cases, "all", elig_all, nat_end, nat_mid)

    all_nat_end = bool(native_doc["all_targets_gate_C_native_end"])
    all_nat_mid = bool(native_doc["all_targets_gate_C_native_mid"])
    pooled = {}
    for st in ("compact", "extended"):
        p_st = [p for pid in ("1vii", "1crn", "1pgb") for p in groups[pid, st]]
        elig_st = all(recognition_eligibility(provenance[pid]["balance"], st)
                      for pid in ("1vii", "1crn", "1pgb"))
        pooled[st] = summarize_cell(p_st, cases, st, elig_st, all_nat_end, all_nat_mid)
    all_pairs = [p for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended") for p in groups[pid, st]]
    pooled["all"] = summarize_cell(
        all_pairs, cases, "all",
        all(recognition_eligibility(provenance[pid]["balance"], "all") for pid in ("1vii", "1crn", "1pgb")),
        all_nat_end, all_nat_mid,
    )

    elig_pairs = [
        p for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended")
        if recognition_eligibility(provenance[pid]["balance"], st)
        for p in groups[pid, st]
    ]
    expl_pairs = [
        p for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended")
        if not recognition_eligibility(provenance[pid]["balance"], st)
        for p in groups[pid, st]
    ]
    recognition_split = dict(
        eligible_strata=sum(
            int(recognition_eligibility(provenance[pid]["balance"], st))
            for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended")
        ),
        eligible_pairs=len(elig_pairs),
        exploratory_pairs=len(expl_pairs),
        eligible={
            arm: dict(
                common=_rank_summary([cases[j]["arms"][arm]["score_common"] - cases[i]["arms"][arm]["score_common"]
                                      for i, j in elig_pairs]),
                iso_common=_rank_summary([cases[j]["arms"][arm]["score_iso_common"] - cases[i]["arms"][arm]["score_iso_common"]
                                          for i, j in elig_pairs]),
                iso_amp_common=_rank_summary([cases[j]["arms"][arm]["score_iso_amp_common"] - cases[i]["arms"][arm]["score_iso_amp_common"]
                                              for i, j in elig_pairs]),
                own=_rank_summary([cases[j]["arms"][arm]["score_own"] - cases[i]["arms"][arm]["score_own"]
                                   for i, j in elig_pairs]),
            )
            for arm in ARMS
        } if elig_pairs else {},
        exploratory={
            arm: dict(
                common=_rank_summary([cases[j]["arms"][arm]["score_common"] - cases[i]["arms"][arm]["score_common"]
                                      for i, j in expl_pairs]),
                iso_common=_rank_summary([cases[j]["arms"][arm]["score_iso_common"] - cases[i]["arms"][arm]["score_iso_common"]
                                          for i, j in expl_pairs]),
                iso_amp_common=_rank_summary([cases[j]["arms"][arm]["score_iso_amp_common"] - cases[i]["arms"][arm]["score_iso_amp_common"]
                                              for i, j in expl_pairs]),
                own=_rank_summary([cases[j]["arms"][arm]["score_own"] - cases[i]["arms"][arm]["score_own"]
                                   for i, j in expl_pairs]),
            )
            for arm in ARMS
        } if expl_pairs else {},
    )

    gate_keys = SHARED_GATE_KEYS
    shared = {
        gk: all(cells[pid][st]["gates"][gk]
                for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended"))
        for gk in gate_keys
    }
    shared["pass_counts_of_6"] = {
        gk: sum(bool(cells[pid][st]["gates"][gk])
                for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended"))
        for gk in gate_keys
    }

    balance_summary = {
        pid: dict(
            ok=provenance[pid]["balance"]["ok"],
            second_pass=provenance[pid]["balance"].get("second_pass", False),
            gen_stats=provenance[pid]["gen_stats"],
            compact_gates=provenance[pid]["balance"]["strata"]["compact"]["gates"],
            extended_gates=provenance[pid]["balance"]["strata"]["extended"]["gates"],
            pooled_gates=provenance[pid]["balance"]["pooled"]["gates"],
            cross_near=provenance[pid]["balance"]["cross_near"],
        )
        for pid in ("1vii", "1crn", "1pgb")
    }

    save(folder / "results.json", encode(dict(
        iso_amp_scale=iso_amp,
        balance=balance_summary,
        targets=cells,
        pooled=pooled,
        recognition_split=recognition_split,
        shared=shared,
        counts=dict(cases=len(cases), arms=len(ARMS), trials=len(cases) * len(ARMS) * 3),
        errors=dict(errors),
    )))
