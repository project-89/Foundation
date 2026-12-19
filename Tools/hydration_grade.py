"""Unblind after choices.json.gz seal, independently verify every trajectory via SciPy,
and grade all preregistered Gates A-E for the Rung 31 split first-shell hydration &
living-cap hydrophobic study (`docs/audits/hydration-shell`).
"""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import fsum
from pathlib import Path
from statistics import fmean, median
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from directional_grade import (
    _directional,
    _dist_summary,
    _lattice_edge_diagnostics,
    _paired_rank_diff,
    _rank_summary,
    recognition_eligibility,
)
from hydration_calibrate import build_hydration_lib, eval_hydration_shell
from hydration_verify import (
    HB_R,
    HB_WEIGHT,
    TOL,
    analyze_moves,
    shape_metrics,
    verify_trial,
)
from hydration_worker import ARMS, N_SHARDS, PRIMARY_ARM, WEIGHT
from fit_model import SLOTS
from test_capacity_model import scipy_vmin
from tip_archive import checked, pack, save
from tip_coarse import pose


SHARED_GATE_KEYS = (
    "gate_A_neutral_sc",
    "gate_A_neutral_full",
    "gate_A_dynamic",
    "gate_A_geometry",
    "gate_B_directional",
    "gate_B_restoration",
    "gate_C_native",
    "gate_C_native_mid",
    "gate_D_recognition_common",
    "gate_D_recognition_own",
    "gate_E_cap_refinement",
    "gate_E_cap_recognition_common",
    "gate_E_cap_recognition_own",
    "gate_E_np_refinement",
    "gate_E_np_recognition_common",
    "gate_E_np_recognition_own",
    "gate_E_hb_refinement",
    "gate_E_hb_recognition_common",
    "gate_E_hb_recognition_own",
)

GEOMETRY_CTRLS_2_TO_6 = (
    "split_iso_hb_live_np_live_cap_live",
    "uniform_iso_hb_live_np_live_cap_live",
    "uniform_fwd_hb_live_np_live_cap_live",
    "split_iso_amp_hb_live_np_live_cap_live",
    "iso_amp_fs40_hb_live_np_live_cap_live",
)
GEOMETRY_CTRLS_2_TO_7 = GEOMETRY_CTRLS_2_TO_6 + (
    "fs40_bb_iso_sc_hb_live_np_live_cap_live",
)
NEUTRAL_CTRL_SCORE_KEYS_2_TO_6 = (
    "score_split_iso_common",
    "score_iso_common",
    "score_fwd_common",
    "score_split_iso_amp_common",
    "score_iso_amp_fs40_common",
)
ARM_CAP_EQ = "split_fs40_hb_live_np_live_cap_eq"
ARM_NP_EQ = "split_fs40_hb_live_np_eq_cap_eq"
ARM_NP_FIXED = "split_fs40_hb_live_np_fixed_cap_live"
ARM_HB_EQ = "split_fs40_hb_eq_np_live_cap_live"
ARM_HB_FIXED = "split_fs40_hb_fixed_np_live_cap_live"


def _marginal_bb_credit(sites, hits, b_fs40, b_iso, I_end):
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
    cred_fs40 = float(WEIGHT * np.sum(np.minimum(b_fs40, I_rec) - np.minimum(b_fs40, I_nobb)))
    cred_iso = float(WEIGHT * np.sum(np.minimum(b_iso, I_rec) - np.minimum(b_iso, I_nobb)))
    return cred_fs40, cred_iso, err_I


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
    diag["n_edges"] = int(unt["nh_total"])
    diag["n_untouched"] = int(unt["n_untouched"])

    b_iso_end = np.asarray(trial["shells"], float)[:, 0]
    b_fs40_end = np.asarray(trial["shells"], float)[:, 2]
    I_end = np.asarray(trial["I"], float)
    marg_fs40, marg_iso, err_I = _marginal_bb_credit(t["sites"], trial["hits"], b_fs40_end, b_iso_end, I_end)
    diag["marginal_bb_credit_fs40"] = marg_fs40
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
    arr = np.asarray(trial["np_touched"], float).reshape(-1, 19) if len(trial["np_touched"]) else np.zeros((0, 19))
    unt = trial["np_untouched"]
    w_vec = arr[:, 6]  # avg_weight
    c_mat = arr[:, 7:16]
    k0, k_mid, k_end = arr[:, 16], arr[:, 17], arr[:, 18]
    unt_lag = float(unt["weight_untouched_sum"]) * (float(unt["k_end_untouched"]) ** 2) / HB_R
    np_mode_str = {0: "eq", 1: "fixed", 2: "live"}[int(np_mode)]
    diag = _lattice_edge_diagnostics(
        c_mat, w_vec, k0, k_mid, k_end, trial["diag_counts"]["np_prop_zero_sup"], unt_lag,
        mode=np_mode_str,
    )
    diag["n_states"] = int(unt["n_np_total"])
    diag["n_untouched"] = int(unt["n_untouched"])
    diag["n_tip_states_touched"] = int(np.sum(arr[:, 3] >= 0)) if len(arr) else 0
    diag["n_invar_states_touched"] = int(np.sum(arr[:, 3] < 0)) if len(arr) else 0
    diag["np_cap_live_end"] = float(trial["np_cap_live"])
    diag["np_pair_lag_end"] = float(trial["np_pair_lag"])
    diag["np_lag_end"] = float(trial["np_lag"])
    return diag


def _rebuild_endpoint_check(lib, aa, data, t, trial, cfg, alpha_bb, alpha_all):
    """Independently rebuild endpoint shells, c_hb, c_np from saved bb coordinates."""
    _, bb_shell, sc_shell, _, _, _, _ = cfg
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
    t_end = dict(t, bb=trial["bb"])
    xyz_end = np.ascontiguousarray(pose(aa, t_end))
    sh = eval_hydration_shell(lib, aa, data, xyz_end, need_edges=True)
    sh_rec = np.asarray(trial["shells"], float)
    err_b_iso = float(np.max(np.abs(sh["b_iso"][idx] - sh_rec[:, 0])))
    err_b_fwd = float(np.max(np.abs(sh["b_fwd"][idx] - sh_rec[:, 1])))
    err_b_fs40 = float(np.max(np.abs(sh["b_fs40"][idx] - sh_rec[:, 2])))
    err_b_fs35 = float(np.max(np.abs(sh["b_fs35"][idx] - sh_rec[:, 3])))
    err_b_rev = float(np.max(np.abs(sh["b_rev"][idx] - sh_rec[:, 4])))

    hb_arr = np.asarray(trial["hb_touched"], float).reshape(-1, 15) if len(trial["hb_touched"]) else np.zeros((0, 15))
    hb_c_rec = np.zeros_like(sh["hb_c"])
    if len(hb_arr):
        hb_c_rec[hb_arr[:, 0].astype(int)] = hb_arr[:, 11]
    err_hbc = float(np.max(np.abs(sh["hb_c"] - hb_c_rec))) if len(sh["hb_c"]) else 0.0

    np_arr = np.asarray(trial["np_touched"], float).reshape(-1, 19) if len(trial["np_touched"]) else np.zeros((0, 19))
    np_c_rec = np.zeros_like(sh["np_c"])
    if len(np_arr):
        np_c_rec[np_arr[:, 0].astype(int)] = np_arr[:, 15]
    err_npc = float(np.max(np.abs(sh["np_c"] - np_c_rec))) if len(sh["np_c"]) else 0.0

    return dict(
        rebuild_b_iso=err_b_iso,
        rebuild_b_fwd=err_b_fwd,
        rebuild_b_fs40=err_b_fs40,
        rebuild_b_fs35=err_b_fs35,
        rebuild_b_rev=err_b_rev,
        rebuild_hbc=err_hbc,
        rebuild_npc=err_npc,
    )


def check_case(args):
    idx, item, label, row, alpha_bb, alpha_all, lib_dir = args
    aa = np.array(item["sequence"], np.int32)
    data = properties(aa)
    ref = measured(label["target"])[1]
    t = row["initial"]
    start_rmsd, start_ds, start_rg, start_rerr, start_rgsq, start_dssq = shape_metrics(t["bb"], ref)
    require(abs(start_rmsd - float(label["rmsd"])) < 1e-8, f"label rmsd mismatch case {idx}")

    neu = row["neutral"]
    hb_eq0_n = float(t["terms"]["hb"])
    base_decomp_n = (
        float(t["eq"])
        - sum(float(t["terms"][k]) for k in ("clash", "polar", "disulfide"))
        - hb_eq0_n
        - float(t["terms"]["directional"])
    )
    exp_neu_com = base_decomp_n + float(neu["clash"]) + hb_eq0_n + float(neu["polar_split_fs40"])
    require(abs(float(neu["score_common"]) - exp_neu_com) < 1e-8, f"neutral score_common parity case {idx}")
    neu_summary = dict(
        rg=float(start_rg),
        rmsd=float(start_rmsd),
        d_shape=float(start_ds),
        abs_rg_err=float(start_rerr),
        rg_sq=float(start_rgsq),
        ds_sq=float(start_dssq),
        clash=float(neu["clash"]),
        internal=float(neu["internal"]),
        burial=float(t["terms"]["burial"]),
        shielded=float(t["terms"]["shielded"]),
        hb_eq=float(t["hb_eq"]),
    )
    for k in (
        "score_common", "score_split_iso_common", "score_iso_common", "score_fwd_common",
        "score_split_iso_amp_common", "score_iso_amp_fs40_common", "score_fs40_iso_sc_common",
        "score_fs35_common", "score_rev_sc_common",
        "polar_split_fs40", "polar_split_iso", "polar_iso", "polar_fwd",
        "polar_split_iso_amp", "polar_iso_amp_fs40", "polar_fs40_iso_sc",
        "polar_fs35", "polar_rev_sc",
        "polar_fs40_bb", "polar_iso_bb", "polar_fwd_bb", "polar_fs35_bb",
        "polar_fwd_sc", "polar_iso_sc", "polar_rev_sc_only",
    ):
        neu_summary[k] = float(neu[k])

    max_err = {}
    arms_out = {}

    lib = build_hydration_lib(Path(lib_dir))
    for arm, cfg in ARMS.items():
        _, _, _, _, hb_mode, np_mode, _ = cfg
        trials = row["arms"][arm]
        for tr in trials:
            errs, _ = verify_trial(t, aa, tr, cfg, alpha_bb, alpha_all)
            for ek, ev in errs.items():
                max_err[ek] = max(max_err.get(ek, 0.0), float(ev))

        pick = int(row["starts"][arm])
        pick_iso = int(row["starts_iso"][arm])
        pick_own = int(row["starts_own"][arm])
        mid_pick = int(row["mid_starts"][arm])
        mid_pick_iso = int(row["mid_starts_iso"][arm])
        mid_pick_own = int(row["mid_starts_own"][arm])

        tr_sel = trials[pick]
        tr_iso = trials[pick_iso]
        tr_own = trials[pick_own]
        tr_mid = trials[mid_pick]
        tr_mid_iso = trials[mid_pick_iso]
        tr_mid_own = trials[mid_pick_own]

        # Independent coordinate-level rebuild check on selected endpoint
        rb_errs = _rebuild_endpoint_check(lib, aa, data, t, tr_sel, cfg, alpha_bb, alpha_all)
        for ek, ev in rb_errs.items():
            require(ev < 1e-8, f"rebuild {ek}={ev} case={idx} arm={arm}")
            max_err[ek] = max(max_err.get(ek, 0.0), float(ev))

        def _deltas(bb_mat):
            r, ds, rg, re, rgsq, dssq = shape_metrics(bb_mat, ref)
            return dict(
                delta=float(r - start_rmsd),
                d_shape=float(ds - start_ds),
                d_rg=float(rg - start_rg),
                d_rerr=float(re - start_rerr),
                d_rg_sq=float(rgsq - start_rgsq),
                d_ds_sq=float(dssq - start_dssq),
            )

        all_end = [_deltas(tr["bb"]) for tr in trials]
        all_mid = [_deltas(tr["mid"]["bb"]) for tr in trials]
        end_sel = all_end[pick]
        end_iso = all_end[pick_iso]
        end_own = all_end[pick_own]
        mid_sel = all_mid[mid_pick]
        mid_iso = all_mid[mid_pick_iso]
        mid_own = all_mid[mid_pick_own]

        moves = analyze_moves(t, aa, tr_sel, cfg, ref, alpha_bb, alpha_all)
        moves_mid = (
            moves[:4]
            if mid_pick == pick
            else analyze_moves(t, aa, tr_mid, cfg, ref, alpha_bb, alpha_all)[:4]
        )
        hb_d = _hb_diagnostics(t, tr_sel, hb_mode)
        np_d = _np_diagnostics(tr_sel, np_mode)
        max_err["hits_I_rebuild"] = max(max_err.get("hits_I_rebuild", 0.0), float(hb_d["hits_I_rebuild_err"]))

        arms_out[arm] = dict(
            start=pick,
            start_iso=pick_iso,
            start_own=pick_own,
            same_start_common_iso=bool(pick == pick_iso),
            same_start_common_own=bool(pick == pick_own),
            score_common=float(tr_sel["score_common"]),
            score_split_iso_common=float(tr_sel["score_split_iso_common"]),
            score_iso_common=float(tr_sel["score_iso_common"]),
            score_fwd_common=float(tr_sel["score_fwd_common"]),
            score_split_iso_amp_common=float(tr_sel["score_split_iso_amp_common"]),
            score_iso_amp_fs40_common=float(tr_sel["score_iso_amp_fs40_common"]),
            score_fs40_iso_sc_common=float(tr_sel["score_fs40_iso_sc_common"]),
            score_rev_sc_common=float(tr_sel["score_rev_sc_common"]),
            score_own=float(tr_own["score_own"]),
            score_own_at_common=float(tr_sel["score_own"]),
            score_iso_selected_iso=float(tr_iso["score_iso_common"]),
            score_iso_selected_common=float(tr_iso["score_common"]),
            clash=float(tr_sel["clash"]),
            polar=float(tr_sel["polar"]),
            hb_lag=float(tr_sel["hb_lag"]),
            np_lag=float(tr_sel["np_lag"]),
            np_pair_lag=float(tr_sel["np_pair_lag"]),
            np_cap_live=float(tr_sel["np_cap_live"]),
            travel=float(align(tr_sel["bb"], t["bb"])),
            bb_end_hash=digest(encode(tr_sel["bb"])),
            bb_end_hashes=[digest(encode(tr["bb"])) for tr in trials],
            **end_sel,
            iso_delta=end_iso["delta"],
            iso_d_shape=end_iso["d_shape"],
            iso_d_rg=end_iso["d_rg"],
            iso_d_rerr=end_iso["d_rerr"],
            own_delta=end_own["delta"],
            own_d_shape=end_own["d_shape"],
            own_d_rg=end_own["d_rg"],
            own_d_rerr=end_own["d_rerr"],
            all_delta=[x["delta"] for x in all_end],
            all_d_shape=[x["d_shape"] for x in all_end],
            all_d_rg=[x["d_rg"] for x in all_end],
            all_d_rerr=[x["d_rerr"] for x in all_end],
            all_d_rg_sq=[x["d_rg_sq"] for x in all_end],
            all_d_ds_sq=[x["d_ds_sq"] for x in all_end],
            mid=dict(
                start=mid_pick,
                start_iso=mid_pick_iso,
                start_own=mid_pick_own,
                score_common=float(tr_mid["mid"]["score_common"]),
                score_iso_common=float(tr_mid_iso["mid"]["score_iso_common"]),
                score_own=float(tr_mid_own["mid"]["score_own"]),
                **mid_sel,
                iso_delta=mid_iso["delta"],
                iso_d_shape=mid_iso["d_shape"],
                own_delta=mid_own["delta"],
                own_d_shape=mid_own["d_shape"],
                all_delta=[x["delta"] for x in all_mid],
                all_d_shape=[x["d_shape"] for x in all_mid],
                all_d_rg=[x["d_rg"] for x in all_mid],
            ),
            moves=moves,
            moves_mid=moves_mid,
            hb_diag=hb_d,
            np_diag=np_d,
            diag_counts=tr_sel["diag_counts"],
        )

    return idx, dict(
        index=int(idx),
        target=label["target"],
        band=label["band"],
        stratum=label["stratum"],
        neutral=neu_summary,
        arms=arms_out,
    ), max_err


def _summarize_moves(move_lists):
    flat = [m for ml in move_lists for m in ml]
    moved = [m for m in flat if m["moved"]]
    term_keys = (
        "d_clash", "d_polar", "d_polar_bb", "d_polar_sc",
        "d_gross", "d_gross_bb", "d_gross_sc", "d_credit", "d_internal",
        "d_burial", "d_shielded", "d_np_cap_eq", "d_np_cap_live",
        "d_np_pair_eq", "d_np_pair_lag", "d_np_lag", "d_np_lin", "d_np_live_total",
        "d_hb_eq", "d_hb_lag", "d_hb_total",
    )
    drv_keys = ("d_total", "d_polar_bb", "d_polar_sc", "d_clash", "d_hb", "d_np", "d_burial", "d_internal")

    def _agg(sub):
        if not sub:
            return dict(n=0)
        return dict(
            n=len(sub),
            mean_d_rmsd=fmean(m["d_rmsd"] for m in sub),
            mean_d_shape=fmean(m["d_shape"] for m in sub),
            mean_d_rg=fmean(m["d_rg"] for m in sub),
            mean_d_rg_sq=fmean(m["d_rg_sq"] for m in sub),
            mean_d_ds_sq=fmean(m["d_ds_sq"] for m in sub),
            mean_drop=fmean(m["drop"] for m in sub),
            mean_peak=fmean(m["peak"] for m in sub),
            terms={k: fmean(m["terms"][k] for m in sub) for k in term_keys},
            derivs={k: fmean(m["derivs"][k] for m in sub) for k in drv_keys},
            abs_derivs={k: fmean(abs(m["derivs"][k]) for m in sub) for k in drv_keys},
        )

    def _opp_partition(sub):
        by_cls = {}
        for cls in ("all_nonneg", "all_nonpos", "mixed", "unchanged"):
            s = [m for m in sub if m["c_dir_class"] == cls]
            by_cls[cls] = dict(
                n=len(s),
                opposes_eq=sum(1 for m in s if m["np_opposes_eq"]),
            )
        return dict(
            n=len(sub),
            opposes_eq=sum(1 for m in sub if m["np_opposes_eq"]),
            by_class=by_cls,
        )

    by_dir = {d: _agg([m for m in moved if m["rg_dir"] == d]) for d in ("expanding", "contracting", "tied")}
    return dict(
        total_slots=len(flat),
        accepted=len(moved),
        closer_rmsd=sum(1 for m in moved if m["direction"] == "closer"),
        closer_shape=sum(1 for m in moved if m["shape_dir"] == "closer"),
        expanding=sum(1 for m in moved if m["rg_dir"] == "expanding"),
        contracting=sum(1 for m in moved if m["rg_dir"] == "contracting"),
        np_opposes_eq_accepted=_opp_partition(moved),
        np_opposes_eq_all_slots=_opp_partition(flat),
        by_rg_dir=by_dir,
        all_accepted=_agg(moved),
    )


def _clash_bin_summary(near_cases, arm):
    """Prespecified descriptive neutral-prepack clash0 bins: <4, [4,8), >=8 + continuous Pearson r."""
    bins = {"lt_4": [], "4_to_8": [], "ge_8": []}
    c0s, drgs, drmsds, dshapes = [], [], [], []
    for c in near_cases:
        c0 = float(c["neutral"]["clash"])
        a = c["arms"][arm]
        rec = (c0, float(a["d_rg"]), float(a["delta"]), float(a["d_shape"]), float(a["clash"]))
        c0s.append(c0)
        drgs.append(rec[1])
        drmsds.append(rec[2])
        dshapes.append(rec[3])
        if c0 < 4.0:
            bins["lt_4"].append(rec)
        elif c0 < 8.0:
            bins["4_to_8"].append(rec)
        else:
            bins["ge_8"].append(rec)

    def _corr(xs, ys):
        if len(xs) < 2:
            return None
        ax, ay = np.asarray(xs, float), np.asarray(ys, float)
        sx, sy = float(np.std(ax)), float(np.std(ay))
        if sx <= 1e-12 or sy <= 1e-12:
            return None
        return float(np.corrcoef(ax, ay)[0, 1])

    out_bins = {}
    for k, rows in bins.items():
        if not rows:
            out_bins[k] = dict(n=0)
        else:
            out_bins[k] = dict(
                n=len(rows),
                mean_clash0=fmean(r[0] for r in rows),
                mean_clash_end=fmean(r[4] for r in rows),
                mean_d_rg=fmean(r[1] for r in rows),
                median_d_rg=median(r[1] for r in rows),
                contracting=sum(1 for r in rows if r[1] < -TOL),
                mean_delta=fmean(r[2] for r in rows),
                mean_d_shape=fmean(r[3] for r in rows),
            )
    return dict(
        bins=out_bins,
        corr_clash0_d_rg=_corr(c0s, drgs),
        corr_clash0_delta=_corr(c0s, drmsds),
        corr_clash0_d_shape=_corr(c0s, dshapes),
    )


def _paired_refinement_contrast(near_cases, arm_a, arm_b):
    """Exact paired contrast A - B (negative = A better) on common-selected, avg3, iso, own."""
    d_rmsd_com = [c["arms"][arm_a]["delta"] - c["arms"][arm_b]["delta"] for c in near_cases]
    d_ds_com = [c["arms"][arm_a]["d_shape"] - c["arms"][arm_b]["d_shape"] for c in near_cases]
    d_rmsd_avg3 = [
        fmean(c["arms"][arm_a]["all_delta"]) - fmean(c["arms"][arm_b]["all_delta"])
        for c in near_cases
    ]
    d_ds_avg3 = [
        fmean(c["arms"][arm_a]["all_d_shape"]) - fmean(c["arms"][arm_b]["all_d_shape"])
        for c in near_cases
    ]
    d_rmsd_iso = [c["arms"][arm_a]["iso_delta"] - c["arms"][arm_b]["iso_delta"] for c in near_cases]
    d_ds_iso = [c["arms"][arm_a]["iso_d_shape"] - c["arms"][arm_b]["iso_d_shape"] for c in near_cases]
    d_rmsd_own = [c["arms"][arm_a]["own_delta"] - c["arms"][arm_b]["own_delta"] for c in near_cases]
    d_ds_own = [c["arms"][arm_a]["own_d_shape"] - c["arms"][arm_b]["own_d_shape"] for c in near_cases]

    same_start_div_any = sum(
        1 for c in near_cases
        if any(ha != hb for ha, hb in zip(c["arms"][arm_a]["bb_end_hashes"], c["arms"][arm_b]["bb_end_hashes"]))
    )
    same_start_div_s0 = sum(
        1 for c in near_cases
        if c["arms"][arm_a]["bb_end_hashes"][0] != c["arms"][arm_b]["bb_end_hashes"][0]
    )
    selected_div = sum(
        1 for c in near_cases
        if c["arms"][arm_a]["bb_end_hash"] != c["arms"][arm_b]["bb_end_hash"]
    )

    return dict(
        n=len(near_cases),
        same_start_diverged_any=int(same_start_div_any),
        same_start_diverged_start0=int(same_start_div_s0),
        selected_diverged=int(selected_div),
        common_d_rmsd=fmean(d_rmsd_com) if d_rmsd_com else 0.0,
        common_d_shape=fmean(d_ds_com) if d_ds_com else 0.0,
        avg3_d_rmsd=fmean(d_rmsd_avg3) if d_rmsd_avg3 else 0.0,
        avg3_d_shape=fmean(d_ds_avg3) if d_ds_avg3 else 0.0,
        iso_d_rmsd=fmean(d_rmsd_iso) if d_rmsd_iso else 0.0,
        iso_d_shape=fmean(d_ds_iso) if d_ds_iso else 0.0,
        own_d_rmsd=fmean(d_rmsd_own) if d_rmsd_own else 0.0,
        own_d_shape=fmean(d_ds_own) if d_ds_own else 0.0,
        a_beats_b_common_and_avg3=bool(
            len(near_cases) > 0
            and fmean(d_rmsd_com) < 0.0 and fmean(d_ds_com) < 0.0
            and fmean(d_rmsd_avg3) < 0.0 and fmean(d_ds_avg3) < 0.0
        ),
    )


def _agg_hyd_lattice_diag(rows, key):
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
        out["marginal_bb_credit_fs40"] = fsum(r[key]["marginal_bb_credit_fs40"] for r in rows)
        out["marginal_bb_credit_iso"] = fsum(r[key]["marginal_bb_credit_iso"] for r in rows)
    else:
        out["n_states"] = sum(r[key]["n_states"] for r in rows)
        out["n_tip_states_touched"] = sum(r[key]["n_tip_states_touched"] for r in rows)
        out["n_invar_states_touched"] = sum(r[key]["n_invar_states_touched"] for r in rows)
        out["np_cap_live_end_mean"] = fmean(r[key]["np_cap_live_end"] for r in rows) if rows else 0.0
        out["np_pair_lag_end_mean"] = fmean(r[key]["np_pair_lag_end"] for r in rows) if rows else 0.0
        out["np_lag_end_mean"] = fmean(r[key]["np_lag_end"] for r in rows) if rows else 0.0
    return out


def _cell_summary(cases, pairs, target, stratum, eligible, native_target):
    near_cases = [cases[i] for i, _ in pairs]
    n_near = len(near_cases)
    is_compact = (stratum == "compact")

    # Neutral ranking summaries
    neu_scores = {}
    for key in (
        "score_common", "score_split_iso_common", "score_iso_common", "score_fwd_common",
        "score_split_iso_amp_common", "score_iso_amp_fs40_common", "score_fs40_iso_sc_common",
        "score_fs35_common", "score_rev_sc_common",
        "polar_split_fs40", "polar_split_iso", "polar_iso", "polar_fwd",
        "polar_fs40_bb", "polar_iso_bb", "polar_fwd_bb", "polar_fs35_bb",
        "polar_fwd_sc", "polar_iso_sc", "polar_rev_sc_only",
    ):
        gaps = [cases[j]["neutral"][key] - cases[i]["neutral"][key] for i, j in pairs]
        neu_scores[key] = _rank_summary(gaps)

    # Per-arm refinement, recognition, squared scale decomposition, moves, clash bins, lattice diag
    arms_summary = {}
    for arm in ARMS:
        gaps_com = [cases[j]["arms"][arm]["score_common"] - cases[i]["arms"][arm]["score_common"] for i, j in pairs]
        gaps_own = [cases[j]["arms"][arm]["score_own"] - cases[i]["arms"][arm]["score_own"] for i, j in pairs]
        gaps_iso = [cases[j]["arms"][arm]["score_iso_selected_iso"] - cases[i]["arms"][arm]["score_iso_selected_iso"] for i, j in pairs]
        gaps_mid = [cases[j]["arms"][arm]["mid"]["score_common"] - cases[i]["arms"][arm]["mid"]["score_common"] for i, j in pairs]

        d_rmsd = _dist_summary([c["arms"][arm]["delta"] for c in near_cases])
        d_shape = _dist_summary([c["arms"][arm]["d_shape"] for c in near_cases])
        d_rg = _dist_summary([c["arms"][arm]["d_rg"] for c in near_cases])
        d_rerr = _dist_summary([c["arms"][arm]["d_rerr"] for c in near_cases])
        d_rg_sq = _dist_summary([c["arms"][arm]["d_rg_sq"] for c in near_cases])
        d_ds_sq = _dist_summary([c["arms"][arm]["d_ds_sq"] for c in near_cases])

        avg3_rmsd = _dist_summary([fmean(c["arms"][arm]["all_delta"]) for c in near_cases])
        avg3_shape = _dist_summary([fmean(c["arms"][arm]["all_d_shape"]) for c in near_cases])
        avg3_rg = _dist_summary([fmean(c["arms"][arm]["all_d_rg"]) for c in near_cases])
        iso_rmsd = _dist_summary([c["arms"][arm]["iso_delta"] for c in near_cases])
        iso_shape = _dist_summary([c["arms"][arm]["iso_d_shape"] for c in near_cases])
        own_rmsd = _dist_summary([c["arms"][arm]["own_delta"] for c in near_cases])
        own_shape = _dist_summary([c["arms"][arm]["own_d_shape"] for c in near_cases])

        mid_rmsd = _dist_summary([c["arms"][arm]["mid"]["delta"] for c in near_cases])
        mid_shape = _dist_summary([c["arms"][arm]["mid"]["d_shape"] for c in near_cases])
        mid_rg = _dist_summary([c["arms"][arm]["mid"]["d_rg"] for c in near_cases])

        mv_end = _summarize_moves([c["arms"][arm]["moves"] for c in near_cases])
        mv_mid = _summarize_moves([c["arms"][arm]["moves_mid"] for c in near_cases])
        arm_rows = [c["arms"][arm] for c in near_cases]
        hb_agg = _agg_hyd_lattice_diag(arm_rows, "hb_diag")
        np_agg = _agg_hyd_lattice_diag(arm_rows, "np_diag")

        arms_summary[arm] = dict(
            recognition_common=_rank_summary(gaps_com),
            recognition_own=_rank_summary(gaps_own),
            recognition_iso=_rank_summary(gaps_iso),
            recognition_mid_common=_rank_summary(gaps_mid),
            delta=d_rmsd,
            d_shape=d_shape,
            d_rg=d_rg,
            d_rerr=d_rerr,
            d_rg_sq=d_rg_sq,
            d_ds_sq=d_ds_sq,
            avg3_delta=avg3_rmsd,
            avg3_d_shape=avg3_shape,
            avg3_d_rg=avg3_rg,
            iso_delta=iso_rmsd,
            iso_d_shape=iso_shape,
            own_delta=own_rmsd,
            own_d_shape=own_shape,
            mid_delta=mid_rmsd,
            mid_d_shape=mid_shape,
            mid_d_rg=mid_rg,
            same_start_common_iso=sum(1 for c in near_cases if c["arms"][arm]["same_start_common_iso"]),
            same_start_common_own=sum(1 for c in near_cases if c["arms"][arm]["same_start_common_own"]),
            mean_hb_lag=fmean(c["arms"][arm]["hb_lag"] for c in near_cases),
            mean_np_lag=fmean(c["arms"][arm]["np_lag"] for c in near_cases),
            mean_np_pair_lag=fmean(c["arms"][arm]["np_pair_lag"] for c in near_cases),
            mean_np_cap_live=fmean(c["arms"][arm]["np_cap_live"] for c in near_cases),
            moves=mv_end,
            moves_mid=mv_mid,
            clash_bins=_clash_bin_summary(near_cases, arm),
            hb_diag=hb_agg,
            np_diag=np_agg,
            degenerate_proposals=sum(c["arms"][arm]["diag_counts"]["degenerate_proposals"] for c in near_cases),
        )

    # Principal pairwise causal contrasts (Arm 1 vs every control + factorial pieces)
    contrasts = {
        f"1_vs_{k}": _paired_refinement_contrast(near_cases, PRIMARY_ARM, arm_b)
        for k, arm_b in (
            ("2_split_iso", "split_iso_hb_live_np_live_cap_live"),
            ("3_uniform_iso", "uniform_iso_hb_live_np_live_cap_live"),
            ("4_uniform_fwd", "uniform_fwd_hb_live_np_live_cap_live"),
            ("5_split_iso_amp", "split_iso_amp_hb_live_np_live_cap_live"),
            ("6_iso_amp_fs40", "iso_amp_fs40_hb_live_np_live_cap_live"),
            ("7_fs40_bb_iso_sc", "fs40_bb_iso_sc_hb_live_np_live_cap_live"),
            ("8_cap_eq", ARM_CAP_EQ),
            ("9_np_eq", ARM_NP_EQ),
            ("10_np_fixed", ARM_NP_FIXED),
            ("11_hb_eq", ARM_HB_EQ),
            ("12_hb_fixed", ARM_HB_FIXED),
        )
    }
    contrasts["2_vs_3_sc_dir_long_bb"] = _paired_refinement_contrast(
        near_cases, "split_iso_hb_live_np_live_cap_live", "uniform_iso_hb_live_np_live_cap_live"
    )
    contrasts["2_vs_4_bb_fwd_ablation"] = _paired_refinement_contrast(
        near_cases, "split_iso_hb_live_np_live_cap_live", "uniform_fwd_hb_live_np_live_cap_live"
    )
    contrasts["7_vs_3_bb_radial_iso_sc"] = _paired_refinement_contrast(
        near_cases, "fs40_bb_iso_sc_hb_live_np_live_cap_live", "uniform_iso_hb_live_np_live_cap_live"
    )
    # BB radial x SC directional interaction: (1 - 2) - (7 - 3)
    contrasts["interaction_bb_radial_x_sc_dir"] = dict(
        common_d_rmsd=contrasts["1_vs_2_split_iso"]["common_d_rmsd"] - contrasts["7_vs_3_bb_radial_iso_sc"]["common_d_rmsd"],
        common_d_shape=contrasts["1_vs_2_split_iso"]["common_d_shape"] - contrasts["7_vs_3_bb_radial_iso_sc"]["common_d_shape"],
        avg3_d_rmsd=contrasts["1_vs_2_split_iso"]["avg3_d_rmsd"] - contrasts["7_vs_3_bb_radial_iso_sc"]["avg3_d_rmsd"],
        avg3_d_shape=contrasts["1_vs_2_split_iso"]["avg3_d_shape"] - contrasts["7_vs_3_bb_radial_iso_sc"]["avg3_d_shape"],
    )

    # Paired recognition diffs of Arm 1 vs key controls
    a1_com_gaps = [cases[j]["arms"][PRIMARY_ARM]["score_common"] - cases[i]["arms"][PRIMARY_ARM]["score_common"] for i, j in pairs]
    a1_own_gaps = [cases[j]["arms"][PRIMARY_ARM]["score_own"] - cases[i]["arms"][PRIMARY_ARM]["score_own"] for i, j in pairs]
    neu_a1_gaps = [cases[j]["neutral"]["score_common"] - cases[i]["neutral"]["score_common"] for i, j in pairs]
    paired_recog = dict(
        common_vs_neutral=_paired_rank_diff(a1_com_gaps, neu_a1_gaps),
        own_vs_neutral=_paired_rank_diff(a1_own_gaps, neu_a1_gaps),
    )
    for arm_b in ARMS:
        if arm_b == PRIMARY_ARM:
            continue
        b_com = [cases[j]["arms"][arm_b]["score_common"] - cases[i]["arms"][arm_b]["score_common"] for i, j in pairs]
        b_own = [cases[j]["arms"][arm_b]["score_own"] - cases[i]["arms"][arm_b]["score_own"] for i, j in pairs]
        paired_recog[f"common_vs_{arm_b}"] = _paired_rank_diff(a1_com_gaps, b_com)
        paired_recog[f"own_vs_{arm_b}"] = _paired_rank_diff(a1_own_gaps, b_own)

    # === EXACT PREREGISTERED GATES A-E (matching SHARED_GATE_KEYS verbatim!) ===
    # Gate A — Geometry (strict target-wide eligibility governs both neutral recognition sub-gates)
    sc_fwd = neu_scores["polar_fwd_sc"]
    sc_iso = neu_scores["polar_iso_sc"]
    sc_rev = neu_scores["polar_rev_sc_only"]
    gate_A_neutral_sc = bool(
        eligible
        and sc_fwd["mean_gap"] > 0.0
        and sc_fwd["mean_gap"] > sc_iso["mean_gap"]
        and sc_fwd["accuracy"] > sc_iso["accuracy"]
        and sc_fwd["mean_gap"] > sc_rev["mean_gap"]
        and sc_fwd["accuracy"] > sc_rev["accuracy"]
    )
    neu_a1 = neu_scores["score_common"]
    gate_A_neutral_full = bool(
        eligible
        and neu_a1["mean_gap"] > 0.0
        and all(neu_a1["accuracy"] > neu_scores[k]["accuracy"] for k in NEUTRAL_CTRL_SCORE_KEYS_2_TO_6)
    )
    gate_A_dynamic = bool(
        all(
            contrasts[ck]["a_beats_b_common_and_avg3"]
            for ck in (
                "1_vs_2_split_iso", "1_vs_3_uniform_iso", "1_vs_4_uniform_fwd",
                "1_vs_5_split_iso_amp", "1_vs_6_iso_amp_fs40", "1_vs_7_fs40_bb_iso_sc",
            )
        )
    )
    gate_A_geometry = bool(gate_A_neutral_sc and gate_A_neutral_full and gate_A_dynamic)

    # Gate B — Restoration (verbatim Phase 4 thresholds on near-band Arm 1;
    # undefined on mixed-stratum pooled "all" where compact/extended R_g signs oppose)
    a1 = arms_summary[PRIMARY_ARM]
    if stratum in ("compact", "extended"):
        rg_sign_ok = (a1["d_rg"]["median"] > 0.0) if is_compact else (a1["d_rg"]["median"] < 0.0)
        gate_B_directional = bool(
            _directional(a1["delta"])
            and _directional(a1["d_shape"])
            and a1["d_rerr"]["mean"] < 0.0
            and rg_sign_ok
        )
        gate_B_restoration = bool(
            gate_B_directional
            and a1["delta"]["mean"] <= -0.10
            and a1["d_shape"]["mean"] <= -0.03
        )
    else:
        gate_B_directional = None
        gate_B_restoration = None

    # Gate C — Native stability (post-seal, per target)
    gate_C_native = bool(native_target["gate_C_native_end"])
    gate_C_native_mid = bool(native_target["gate_C_native_mid"])

    # Gate D — Dynamic recognition (strict target-wide eligibility)
    a1_rc = a1["recognition_common"]
    a1_ro = a1["recognition_own"]
    gate_D_recognition_common = bool(
        eligible
        and a1_rc["accuracy"] > 0.5
        and a1_rc["mean_gap"] > 0.0
        and a1_rc["accuracy"] > neu_a1["accuracy"]
        and all(a1_rc["accuracy"] > arms_summary[ctrl]["recognition_common"]["accuracy"]
                for ctrl in GEOMETRY_CTRLS_2_TO_6)
    )
    gate_D_recognition_own = bool(
        eligible
        and a1_ro["accuracy"] > 0.5
        and a1_ro["mean_gap"] > 0.0
        and a1_ro["accuracy"] > neu_a1["accuracy"]
        and all(a1_ro["accuracy"] > arms_summary[ctrl]["recognition_own"]["accuracy"]
                for ctrl in GEOMETRY_CTRLS_2_TO_6)
    )

    # Gate E — Living adaptation (cap consistency, NP, HB separated cleanly)
    c_cap = contrasts["1_vs_8_cap_eq"]
    c_np_eq = contrasts["1_vs_9_np_eq"]
    c_np_fx = contrasts["1_vs_10_np_fixed"]
    c_hb_eq = contrasts["1_vs_11_hb_eq"]
    c_hb_fx = contrasts["1_vs_12_hb_fixed"]

    gate_E_cap_refinement = bool(
        c_cap["same_start_diverged_any"] > 0 and c_cap["a_beats_b_common_and_avg3"]
    )
    gate_E_cap_recognition_common = bool(
        eligible and a1_rc["accuracy"] > arms_summary[ARM_CAP_EQ]["recognition_common"]["accuracy"]
    )
    gate_E_cap_recognition_own = bool(
        eligible and a1_ro["accuracy"] > arms_summary[ARM_CAP_EQ]["recognition_own"]["accuracy"]
    )

    gate_E_np_refinement = bool(
        c_np_eq["same_start_diverged_any"] > 0 and c_np_eq["a_beats_b_common_and_avg3"]
        and c_np_fx["same_start_diverged_any"] > 0 and c_np_fx["a_beats_b_common_and_avg3"]
    )
    gate_E_np_recognition_common = bool(
        eligible
        and a1_rc["accuracy"] > arms_summary[ARM_NP_EQ]["recognition_common"]["accuracy"]
        and a1_rc["accuracy"] > arms_summary[ARM_NP_FIXED]["recognition_common"]["accuracy"]
    )
    gate_E_np_recognition_own = bool(
        eligible
        and a1_ro["accuracy"] > arms_summary[ARM_NP_EQ]["recognition_own"]["accuracy"]
        and a1_ro["accuracy"] > arms_summary[ARM_NP_FIXED]["recognition_own"]["accuracy"]
    )

    gate_E_hb_refinement = bool(
        c_hb_eq["same_start_diverged_any"] > 0 and c_hb_eq["a_beats_b_common_and_avg3"]
        and c_hb_fx["same_start_diverged_any"] > 0 and c_hb_fx["a_beats_b_common_and_avg3"]
    )
    gate_E_hb_recognition_common = bool(
        eligible
        and a1_rc["accuracy"] > arms_summary[ARM_HB_EQ]["recognition_common"]["accuracy"]
        and a1_rc["accuracy"] > arms_summary[ARM_HB_FIXED]["recognition_common"]["accuracy"]
    )
    gate_E_hb_recognition_own = bool(
        eligible
        and a1_ro["accuracy"] > arms_summary[ARM_HB_EQ]["recognition_own"]["accuracy"]
        and a1_ro["accuracy"] > arms_summary[ARM_HB_FIXED]["recognition_own"]["accuracy"]
    )

    gates = dict(
        gate_A_neutral_sc=gate_A_neutral_sc,
        gate_A_neutral_full=gate_A_neutral_full,
        gate_A_dynamic=gate_A_dynamic,
        gate_A_geometry=gate_A_geometry,
        gate_B_directional=gate_B_directional,
        gate_B_restoration=gate_B_restoration,
        gate_C_native=gate_C_native,
        gate_C_native_mid=gate_C_native_mid,
        gate_D_recognition_common=gate_D_recognition_common,
        gate_D_recognition_own=gate_D_recognition_own,
        gate_E_cap_refinement=gate_E_cap_refinement,
        gate_E_cap_recognition_common=gate_E_cap_recognition_common,
        gate_E_cap_recognition_own=gate_E_cap_recognition_own,
        gate_E_np_refinement=gate_E_np_refinement,
        gate_E_np_recognition_common=gate_E_np_recognition_common,
        gate_E_np_recognition_own=gate_E_np_recognition_own,
        gate_E_hb_refinement=gate_E_hb_refinement,
        gate_E_hb_recognition_common=gate_E_hb_recognition_common,
        gate_E_hb_recognition_own=gate_E_hb_recognition_own,
    )
    require(tuple(gates.keys()) == SHARED_GATE_KEYS, "gate key mismatch")

    return dict(
        target=target,
        stratum=stratum,
        n_pairs=len(pairs),
        n_near=n_near,
        recognition_eligible=bool(eligible),
        neutral=neu_scores,
        arms=arms_summary,
        contrasts=contrasts,
        paired_recognition=paired_recog,
        gates=gates,
    )


def grade(folder, jobs=4):
    folder = Path(folder)
    inputs = read(folder / "inputs.json.gz")
    labels = read(folder / "labels.json.gz")
    choices = read(folder / "choices.json.gz")
    native = read(folder / "native.json")

    input_sha = digest(checked(folder / "inputs.json.gz"))
    require(labels["input_sha256"] == input_sha, "labels input sha")
    require(choices["input_sha256"] == input_sha, "choices input sha")
    require(native["choices_sha256"] == digest(checked(folder / "choices.json.gz")), "native choices sha")

    alpha_bb = float(choices["alpha_bb"])
    alpha_all = float(choices["alpha_all"])
    require(abs(alpha_bb - float(native["alpha_bb"])) < 1e-15, "native alpha_bb mismatch")
    require(abs(alpha_all - float(native["alpha_all"])) < 1e-15, "native alpha_all mismatch")

    # Reassemble sharded trajectories & verify shard digests
    rows = [None] * len(inputs["items"])
    require(len(choices["shards"]) == N_SHARDS, "shard count")
    for k, sh_meta in enumerate(choices["shards"]):
        blob = checked(folder / sh_meta["file"])
        require(digest(blob) == sh_meta["sha256"], f"shard {k} sha")
        part = read(folder / sh_meta["file"])
        require(len(part) == sh_meta["count"], f"shard {k} count")
        for pos, r in enumerate(part):
            rows[k + N_SHARDS * pos] = r
    require(all(r is not None for r in rows), "incomplete shard reassembly")

    # Verify choices.json.gz matches reassembled trajectories BEFORE grading
    pairs = inputs["pairs"]
    require(choices["pairs"] == pairs, "pairs mismatch")
    for arm in ARMS:
        for k, (a, b) in enumerate(pairs):
            sa = rows[a]["arms"][arm][rows[a]["starts"][arm]]["score_common"]
            sb = rows[b]["arms"][arm][rows[b]["starts"][arm]]["score_common"]
            exp_c = a if sa <= sb else b
            require(choices["arms_common"][arm][k] == exp_c, f"sealed common choice mismatch {arm} {k}")

    # Compile shared C++ library ONCE, then verify and extract per-case metrics in parallel
    cases = [None] * len(rows)
    max_errors = {}
    with TemporaryDirectory(dir=folder) as td:
        build_hydration_lib(Path(td))
        work = [
            (i, inputs["items"][i], labels["cases"][i], rows[i], alpha_bb, alpha_all, td)
            for i in range(len(rows))
        ]
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            for idx, rec, errs in pool.map(check_case, work):
                cases[idx] = rec
                for ek, ev in errs.items():
                    max_errors[ek] = max(max_errors.get(ek, 0.0), float(ev))

    # Build oriented (near, far) pairs per target_stratum cell
    cell_pairs = {}
    for a, b in pairs:
        la, lb = labels["cases"][a], labels["cases"][b]
        require(la["target"] == lb["target"] and la["stratum"] == lb["stratum"], "cross-cell pair")
        require({la["band"], lb["band"]} == {"near", "far"}, "non-near/far pair")
        near_i, far_i = (a, b) if la["band"] == "near" else (b, a)
        key = f"{la['target']}_{la['stratum']}"
        cell_pairs.setdefault(key, []).append([near_i, far_i])
    for key in cell_pairs:
        cell_pairs[key].sort()

    # Strict target-wide recognition eligibility
    eligibility = {}
    for pid, prov in labels["provenance"].items():
        bal = prov["matching"]
        elig_ok = bool(recognition_eligibility(bal, "compact"))
        require(elig_ok == bool(recognition_eligibility(bal, "extended")), "target-wide elig invariant")
        eligibility[pid] = dict(
            target_eligible=elig_ok,
            compact=elig_ok,
            extended=elig_ok,
            second_pass=bool(bal.get("second_pass", False)),
            pooled_ok=bool(all(bal["pooled"]["gates"].values())),
        )

    cells = {}
    for pid in sorted(labels["provenance"].keys()):
        for stratum in ("compact", "extended"):
            ck = f"{pid}_{stratum}"
            elig_ok = bool(eligibility[pid]["target_eligible"])
            cells[ck] = _cell_summary(
                cases, cell_pairs[ck], pid, stratum, elig_ok, native["targets"][pid]
            )

    # Pooled summaries (all 72 pairs, compact 36, extended 36)
    pooled_all = [p for plist in cell_pairs.values() for p in plist]
    pooled_cmp = [p for ck, plist in cell_pairs.items() if ck.endswith("_compact") for p in plist]
    pooled_ext = [p for ck, plist in cell_pairs.items() if ck.endswith("_extended") for p in plist]
    dummy_native = dict(
        gate_C_native_end=bool(native["all_targets_gate_C_native_end"]),
        gate_C_native_mid=bool(native["all_targets_gate_C_native_mid"]),
    )
    all_elig = all(v["target_eligible"] for v in eligibility.values())
    pooled = dict(
        all=_cell_summary(cases, pooled_all, "pooled", "all", all_elig, dummy_native),
        compact=_cell_summary(cases, pooled_cmp, "pooled", "compact", all_elig, dummy_native),
        extended=_cell_summary(cases, pooled_ext, "pooled", "extended", all_elig, dummy_native),
    )

    shared_gates = {}
    for gk in SHARED_GATE_KEYS:
        passed = [ck for ck, cv in sorted(cells.items()) if cv["gates"][gk]]
        shared_gates[gk] = dict(
            pass_count=len(passed),
            total=len(cells),
            all_pass=bool(len(passed) == len(cells)),
            passed_cells=passed,
        )

    graded_blob = pack(dict(
        input_sha256=input_sha,
        choices_sha256=digest(checked(folder / "choices.json.gz")),
        alpha_bb=alpha_bb,
        alpha_all=alpha_all,
        pairs=cell_pairs,
        cases=cases,
    ))
    save(folder / "graded.json.gz", graded_blob)

    results = dict(
        input_sha256=input_sha,
        choices_sha256=digest(checked(folder / "choices.json.gz")),
        graded_sha256=digest(graded_blob),
        native_sha256=digest(checked(folder / "native.json")),
        alpha_bb=alpha_bb,
        alpha_all=alpha_all,
        eligibility=eligibility,
        errors=max_errors,
        native_errors=native["max_errors"],
        shared_gates=shared_gates,
        cells=cells,
        pooled=pooled,
    )
    save(folder / "results.json", encode(results))
    return results
