"""Unblind after choices.json.gz seal, verify independently, and grade all gates
for the Rung 31 responsive backbone-binding + bounded 3D coordination study.
"""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import ctypes as ct
from math import fsum
from pathlib import Path
from statistics import fmean, median
from tempfile import TemporaryDirectory

import numpy as np

from backbone_calibrate import build_backbone_lib, eval_backbone_shell
from backbone_verify import (
    HB_R,
    HB_WEIGHT,
    TOL,
    analyze_moves,
    coord_transforms,
    shape_metrics,
    site_n_local,
    verify_trial,
)
from backbone_worker import ARMS, WEIGHT
from bend_model import properties
from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from fit_model import SLOTS
from test_capacity_model import scipy_opt_k, scipy_vmin
from tip_archive import checked, pack, save
from tip_coarse import pose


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


def _site_role_breakdown(aa, sites, coord_mode, site_law, b_end, r_unb_end, r_sat_end, I_end, blind_alpha):
    """Arm-actual breakdown of site v_eq by backbone vs side-chain (neutral/charged)."""
    if site_law == 0:  # SITE_LAG
        return dict(backbone=0.0, sidechain_neutral=0.0, sidechain_charged=0.0, total=0.0)
    r_use = np.full_like(r_sat_end, 6.0) if coord_mode == 0 else (r_unb_end if coord_mode == 1 else r_sat_end)
    if site_law == 3:  # SITE_BLIND
        v = WEIGHT * float(blind_alpha) * scipy_vmin(b_end, r_use)
    else:  # SITE_CLR / SITE_EQ
        c = np.minimum(b_end, I_end)
        v = WEIGHT * scipy_vmin(c, r_use)
    charged_ids = {2, 3, 8, 14}  # D, E, K, R
    bb_val = sc_un_val = sc_ch_val = 0.0
    for idx_s, (res_i, slot, *_) in enumerate(sites):
        if slot in (3, 4):
            bb_val += float(v[idx_s])
        elif int(aa[int(res_i)]) in charged_ids:
            sc_ch_val += float(v[idx_s])
        else:
            sc_un_val += float(v[idx_s])
    return dict(
        backbone=bb_val,
        sidechain_neutral=sc_un_val,
        sidechain_charged=sc_ch_val,
        total=bb_val + sc_un_val + sc_ch_val,
    )


def _partner_turnover(sites, init_hits, end_hits, pers_mask):
    site_map = {(int(i), int(g)): idx for idx, (i, g, *_) in enumerate(sites)}
    n_sites = len(sites)

    def top_partners(hits):
        deg = Counter()
        best = {}
        for i, g, j, h, val in hits:
            if val <= 0.05:
                continue
            u = site_map.get((int(i), int(g)))
            v = site_map.get((int(j), int(h)))
            if u is not None:
                deg[u] += 1
                if u not in best or val > best[u][1]:
                    best[u] = ((int(j), int(h)), float(val))
            if v is not None:
                deg[v] += 1
                if v not in best or val > best[v][1]:
                    best[v] = ((int(i), int(g)), float(val))
        return deg, best

    init_deg, init_best = top_partners(init_hits)
    end_deg, end_best = top_partners(end_hits)

    m_hist = Counter()
    switched_all = paired_both = 0
    super_total = super_switched = 0
    for s in range(n_sites):
        m_hist[end_deg.get(s, 0)] += 1
        sw = False
        if s in init_best and s in end_best:
            paired_both += 1
            if init_best[s][0] != end_best[s][0]:
                switched_all += 1
                sw = True
        if pers_mask[s]:
            super_total += 1
            if sw:
                super_switched += 1

    return dict(
        n_sites=n_sites,
        m_hist={str(k): int(v) for k, v in sorted(m_hist.items())},
        paired_both=paired_both,
        partner_switched=switched_all,
        super_persistent=super_total,
        super_switched=super_switched,
        init_has_contact=[int(init_deg.get(s, 0) > 0) for s in range(n_sites)],
    )


def _activation_stats(t, trial, coord_mode, init_has_contact):
    n_res = len(t["bb"])
    n_local = site_n_local(t["sites"], n_res)
    sh = trial["shell"]
    b_pre = np.vstack([np.array([z[2] for z in t["sites"]], float), np.asarray(sh["exposure"], float)[:-1]])
    b_post = np.asarray(sh["exposure"], float)
    s_pre = np.vstack([np.asarray(t["s_raw"], float), np.asarray(sh["s_raw"], float)[:-1]])
    s_post = np.asarray(sh["s_raw"], float)
    r_unb_pre, r_sat_pre, _ = coord_transforms(n_local[None, :], s_pre)
    r_unb_post, r_sat_post, _ = coord_transforms(n_local[None, :], s_post)
    if coord_mode == 0:
        r_pre = np.full_like(r_sat_pre, 6.0)
        r_post = np.full_like(r_sat_post, 6.0)
    elif coord_mode == 1:
        r_pre, r_post = r_unb_pre, r_unb_post
    else:
        r_pre, r_post = r_sat_pre, r_sat_post

    I_pair = np.asarray(sh["I"], float)
    c_slot0 = np.minimum(b_pre[0], I_pair[0, 0])
    c_slots = np.minimum(b_post, I_pair[:, 1])  # (4, n_sites) post-step
    c_slot3 = c_slots[3]
    r0_eff = r_pre[0]
    r3_eff = r_post[3]
    k_end = np.asarray(trial["K"], float)
    c_end = np.minimum(b_post[3], np.asarray(trial["I"], float))

    cr0 = c_slot0 * r0_eff
    cr_slots = c_slots * r_post
    cr3 = c_slot3 * r3_eff
    cr_end = c_end * r3_eff

    sup_slot3 = cr3 > 4.0
    sup_end = cr_end > 4.0
    fast_end = cr_end > 8.0
    disc_end = (r3_eff > 2.0) & (c_end * r3_eff * (r3_eff - 2.0) > 8.0 * (r3_eff - 1.0))

    persistent_mask = (cr0 > 4.0) & sup_end
    # Check if any persistent site dipped <= 4 at intermediate post-move slots 0..2
    pers_dip = persistent_mask & np.any(cr_slots[:3] <= 4.0, axis=0)
    recruited_mask = (cr0 <= 4.0) & sup_end
    init_c_arr = np.asarray(init_has_contact, dtype=bool)
    recruited_precontact = recruited_mask & init_c_arr

    r_geom_end = r_sat_post[3] if coord_mode != 1 else r_unb_post[3]
    r_lt4 = r_geom_end < 4.0
    r_eq2_zero = (r_geom_end <= 2.0 + 1e-12) & (k_end == 0.0)

    return dict(
        n_sites=int(len(k_end)),
        sup_slot3=int(sup_slot3.sum()),
        sup_end=int(sup_end.sum()),
        fast_end=int(fast_end.sum()),
        disc_end=int(disc_end.sum()),
        persistent_n=int(persistent_mask.sum()),
        persistent_dip_n=int(pers_dip.sum()),
        persistent_k_sum=float(k_end[persistent_mask].sum()),
        persistent_pos=int((k_end[persistent_mask] > 0.0).sum()),
        recruited_n=int(recruited_mask.sum()),
        recruited_precontact_n=int(recruited_precontact.sum()),
        recruited_k_sum=float(k_end[recruited_mask].sum()),
        recruited_pos=int((k_end[recruited_mask] > 0.0).sum()),
        r_lt4_n=int(r_lt4.sum()),
        r_eq2_zero_n=int(r_eq2_zero.sum()),
        k_all_sum=float(k_end.sum()),
        k_end_vec=k_end.tolist(),
        pers_mask=persistent_mask.tolist(),
    )


def _hb_diagnostics(t, trial):
    """Per-trial backbone H-bond activation, recruitment, lag, and heavy-atom overlap diagnostics."""
    arr = np.asarray(trial["hb_touched"], float).reshape(-1, 10) if len(trial["hb_touched"]) else np.zeros((0, 10))
    unt = trial["hb_untouched"]
    c0 = arr[:, 3]
    c3 = arr[:, 7]
    k0 = arr[:, 8]
    k_end = arr[:, 9]
    sup0 = (HB_R * c0) > 4.0
    sup3 = (HB_R * c3) > 4.0

    pers = sup0 & sup3
    lost = sup0 & (~sup3)
    rec_zero = (c0 == 0.0) & sup3
    rec_weak = (c0 > 0.0) & (~sup0) & sup3
    sub_other = (~sup0) & (~sup3)

    k_star_end = scipy_opt_k(c3, np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
    vmin_end = HB_WEIGHT * scipy_vmin(c3, np.full(len(arr), HB_R)) if len(arr) else np.zeros(0)
    from test_capacity_model import scipy_log_i0
    v_cur_end = HB_WEIGHT * (k_end * k_end / HB_R - c3 * scipy_log_i0(k_end)) if len(arr) else np.zeros(0)
    lag_end = v_cur_end - vmin_end

    def pop_stats(mask):
        n_m = int(mask.sum())
        return dict(
            n=n_m,
            k0_sum=float(k0[mask].sum()) if n_m else 0.0,
            k_end_sum=float(k_end[mask].sum()) if n_m else 0.0,
            k_star_sum=float(k_star_end[mask].sum()) if n_m else 0.0,
            lag_sum=float(lag_end[mask].sum()) if n_m else 0.0,
            vmin_sum=float(vmin_end[mask].sum()) if n_m else 0.0,
        )

    # Overlap diagnostics: shared donors/acceptors among favorable (sup3) HB edges,
    # and fraction of HB equilibrium reward overlapping already-satisfied heavy-atom backbone sites
    # (and direct heavy-atom NH-O pair hits > 0.05).
    site_idx = {(int(i), int(slot)): s for s, (i, slot, *_) in enumerate(t["sites"])}
    b_end = np.asarray(trial["shell"]["exposure"][-1], float)
    I_end = np.asarray(trial["I"], float)
    pair_hit = {}
    for i, g, j, h, val in trial["hits"]:
        if val > 0.05:
            pair_hit[(int(i), int(g), int(j), int(h))] = float(val)
            pair_hit[(int(j), int(h), int(i), int(g))] = float(val)

    donor_cnt = Counter()
    acc_cnt = Counter()
    sup_idx = np.flatnonzero(sup3)
    for u in sup_idx:
        donor_cnt[int(arr[u, 1])] += 1
        acc_cnt[int(arr[u, 2])] += 1

    shared_donor_edges = sum(1 for u in sup_idx if donor_cnt[int(arr[u, 1])] > 1)
    shared_acc_edges = sum(1 for u in sup_idx if acc_cnt[int(arr[u, 2])] > 1)
    shared_any_edges = sum(
        1 for u in sup_idx if donor_cnt[int(arr[u, 1])] > 1 or acc_cnt[int(arr[u, 2])] > 1
    )

    total_hb_reward = float(np.sum(-vmin_end[sup_idx])) if len(sup_idx) else 0.0
    overlap_sat_reward = 0.0
    overlap_pair_reward = 0.0
    overlap_sat_edges = 0
    overlap_pair_edges = 0
    for u in sup_idx:
        di, aj = int(arr[u, 1]), int(arr[u, 2])
        rew = float(-vmin_end[u])
        s_d = site_idx.get((di, 4))  # HYD=4
        s_a = site_idx.get((aj, 3))  # OXY=3
        sat_d = (s_d is not None) and (I_end[s_d] >= max(0.5, b_end[s_d] - 1e-9))
        sat_a = (s_a is not None) and (I_end[s_a] >= max(0.5, b_end[s_a] - 1e-9))
        if sat_d or sat_a:
            overlap_sat_reward += rew
            overlap_sat_edges += 1
        if (di, 4, aj, 3) in pair_hit:
            overlap_pair_reward += rew
            overlap_pair_edges += 1

    unt_lag = float(unt["n_untouched"]) * HB_WEIGHT * (float(unt["k_end_untouched"]) ** 2) / HB_R

    return dict(
        n_edges=int(unt["n_edges"]),
        n_touched=int(len(arr)),
        n_untouched=int(unt["n_untouched"]),
        sup0_n=int(sup0.sum()),
        sup3_n=int(sup3.sum()),
        persistent=pop_stats(pers),
        lost=pop_stats(lost),
        recruited_zero=pop_stats(rec_zero),
        recruited_weak=pop_stats(rec_weak),
        subcrit_touched=pop_stats(sub_other),
        untouched_lag=unt_lag,
        shared_donor_edges=int(shared_donor_edges),
        shared_acc_edges=int(shared_acc_edges),
        shared_any_edges=int(shared_any_edges),
        total_hb_reward=total_hb_reward,
        overlap_sat_reward=overlap_sat_reward,
        overlap_pair_reward=overlap_pair_reward,
        overlap_sat_edges=int(overlap_sat_edges),
        overlap_pair_edges=int(overlap_pair_edges),
    )


def check_case(item, label, row, ref, springs, lib, blind_alpha, errors):
    def record(**vals):
        for k, v in vals.items():
            require(np.isfinite(v) and abs(v) < 1e-6, f"check_case {k}={v}")
            errors[k] = max(errors[k], float(abs(v)))

    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    t = row["initial"]
    require(item["bb"] == t["bb"] and set(row["arms"]) == set(ARMS), "case schema")
    for arm, trials in row["arms"].items():
        s_com = min(range(len(trials)), key=lambda k: trials[k]["score_common"])
        s_own = min(range(len(trials)), key=lambda k: trials[k]["score_own"])
        require(row["starts"][arm] == s_com and row["starts_own"][arm] == s_own, f"starts mismatch {arm}")

    before, before_ds, before_rg, before_rerr = shape_metrics(t["bb"], ref)
    record(input_rmsd=before - label["rmsd"], input_rg=before_rg - label["rg"])

    neutral = row["neutral"]
    require(neutral["state"] == label["state"] and neutral["bb"] == item["bb"], "neutral match")
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])

    # Shared prefix invariants across primary (#6), hb_fixed (#8), and site_fixed (#9)
    for k in range(3):
        t6 = row["arms"]["single_hb_live_sat_clr_live_warm"][k]["trace"][:3]
        t8 = row["arms"]["single_hb_fixed_sat_clr_live_warm"][k]["trace"][:3]
        t9 = row["arms"]["single_hb_live_sat_clr_fixed_warm"][k]["trace"][:3]
        require(t6 == t8 and t6 == t9, "shared warm prefix across #6/#8/#9")

    # Independent C++ shell + HB rebuild cache
    cached = {}

    def rebuild_shell(frame):
        key = frame.tobytes()
        if key not in cached:
            xyz = np.ascontiguousarray(pose(aa, dict(t, bb=frame.tolist())))
            b_f, s_f, r_unb_f, r_sat_f, off_f, _, hb_c_f = eval_backbone_shell(
                lib, aa, data, xyz, need_hb=True
            )
            cached[key] = (
                b_f[idx], s_f[idx], r_sat_f[idx],
                off_f[:2] - np.array([t["terms"]["burial"], t["terms"]["shielded"]]),
                float(off_f[2]),
                hb_c_f,
            )
        return cached[key]

    entries = {}
    for arm, cfg in ARMS.items():
        _, coord_mode, site_law, _, _, hb_mode = cfg
        trials = row["arms"][arm]
        pick = row["starts"][arm]
        pick_own = row["starts_own"][arm]

        for k, tr in enumerate(trials):
            errs, _ = verify_trial(t, tr, cfg, blind_alpha)
            record(**errs)
            for slot in (range(4) if k == pick else (3,)):
                frame = np.asarray(tr["moves"][slot][20:], float).reshape(n, 4, 3)
                b_rb, s_rb, rsat_rb, off_rb, hbeq_rb, hbc_rb = rebuild_shell(frame)
                record(
                    rebuild_b=float(np.max(np.abs(b_rb - np.asarray(tr["shell"]["exposure"][slot], float)))),
                    rebuild_s=float(np.max(np.abs(s_rb - np.asarray(tr["shell"]["s_raw"][slot], float)))),
                    rebuild_rsat=float(np.max(np.abs(rsat_rb - np.asarray(tr["shell"]["r_sat"][slot], float)))),
                    rebuild_off=float(np.max(np.abs(off_rb - np.asarray(tr["shell"]["offsets"][slot], float)))),
                    rebuild_hbeq=abs(hbeq_rb - float(tr["shell"]["hb_eq"][slot])),
                )
                # Verify sparse HB alignments match full C++ rebuild identically
                touched = tr["hb_touched"]
                touched_edges = {int(z[0]): float(z[4 + slot]) for z in touched}
                nz = np.flatnonzero(hbc_rb > 0.0)
                for e in nz:
                    require(int(e) in touched_edges, f"missing touched hb edge {e}")
                    record(rebuild_hbc=abs(float(hbc_rb[e]) - touched_edges[int(e)]))
                for e, val in touched_edges.items():
                    record(rebuild_hbc=abs(float(hbc_rb[e]) - val))

        tr = trials[pick]
        tr_own = trials[pick_own]
        path = analyze_moves(t, tr, cfg, ref, blind_alpha)
        end_metrics = [shape_metrics(v["bb"], ref) for v in trials]
        end_rmsd, end_ds, end_rg, end_rerr = end_metrics[pick]
        own_rmsd, own_ds, own_rg, own_rerr = end_metrics[pick_own]
        record(end_rmsd_match=path[-1]["after"] - end_rmsd)

        b_end = np.asarray(tr["shell"]["exposure"][-1], float)
        r_sat_end = np.asarray(tr["shell"]["r_sat"][-1], float)
        r_unb_end = np.asarray(tr["r_unb"], float)
        I_end = np.asarray(tr["I"], float)
        role_veq = _site_role_breakdown(
            aa, t["sites"], coord_mode, site_law, b_end, r_unb_end, r_sat_end, I_end, blind_alpha
        )
        record(role_veq_total=role_veq["total"] - tr["v_eq"])

        # Build activation & turnover
        # Need pers_mask first -> compute turnover init contacts first
        turn_prelim = _partner_turnover(t["sites"], tr["init_hits"], tr["hits"], [False] * len(t["sites"]))
        act = _activation_stats(t, tr, coord_mode, turn_prelim["init_has_contact"])
        turn = _partner_turnover(t["sites"], tr["init_hits"], tr["hits"], act["pers_mask"])
        turn.pop("init_has_contact")

        entries[arm] = dict(
            start=pick,
            start_own=pick_own,
            same_start_common_own=(pick == pick_own),
            score_common=tr["score_common"],
            score_own=tr_own["score_own"],
            score_own_at_common=tr["score_own"],
            score_common_no_hb=tr["score_common_no_hb"],
            score_common_held_hb=tr["score_common_held_hb"],
            score_common_r6=tr["score_common_r6"],
            score_common_unb=tr["score_common_unb"],
            score_common_tanh12=tr["score_common_tanh12"],
            score_common_blind=tr["score_common_blind"],
            score_inherited=tr_own["score_inherited"],
            delta=float(end_rmsd - before),
            d_shape=float(end_ds - before_ds),
            d_rg=float(end_rg - before_rg),
            d_rerr=float(end_rerr - before_rerr),
            own_delta=float(own_rmsd - before),
            own_d_shape=float(own_ds - before_ds),
            own_d_rg=float(own_rg - before_rg),
            own_d_rerr=float(own_rerr - before_rerr),
            travel=float(align(tr["bb"], t["bb"])),
            all_delta=[float(m[0] - before) for m in end_metrics],
            all_d_shape=[float(m[1] - before_ds) for m in end_metrics],
            bb_end_hash=digest(np.asarray(tr["bb"], float).tobytes()),
            moves=path,
            activation=act,
            hb_diag=_hb_diagnostics(t, tr),
            role_veq=role_veq,
            turnover=turn,
        )

    return dict(
        pid=label["pid"],
        band=label["band"],
        stratum=label["stratum"],
        before=before,
        before_ds=before_ds,
        before_rg=before_rg,
        r0=label["r0"],
        arms=entries,
        neutral={
            k: neutral[k] for k in (
                "score_common", "score_common_no_hb", "score_common_r6",
                "score_common_unb", "score_common_tanh12", "score_common_blind",
                "score_inherited", "rg",
            )
        },
    )


def _shard_worker(args):
    folder, j, binary, blind_alpha = args
    inputs = read(folder / "inputs.json.gz")
    labels = read(folder / "labels.json.gz")["cases"]
    lib = ct.CDLL(str(binary))
    i, p = ct.c_int, ct.c_void_p
    lib.funnel_offset.argtypes = [i] + [p] * 6
    lib.funnel_offset.restype = i
    lib.backbone_nh.argtypes = [i, p, p, p]
    lib.backbone_nh.restype = i
    lib.backbone_shell.argtypes = [i] + [p] * 10
    lib.backbone_shell.restype = i

    refs = {pid: measured(pid)[1] for pid in ("1vii", "1crn", "1pgb")}
    springs = np.array(inputs["springs"], float)
    errors = defaultdict(float)
    out = {}
    rows = read(folder / f"trajectories-{j}.json.gz")
    for k, row in enumerate(rows):
        idx = j + 4 * k
        label = labels[idx]
        out[idx] = check_case(inputs["items"][idx], label, row, refs[label["pid"]],
                              springs, lib, blind_alpha, errors)
        if (k + 1) % 12 == 0:
            print("graded shard", j, k + 1, flush=True)
    return out, dict(errors)


def _move_summary(rows):
    acc = [m for r in rows for m in r["moves"] if m["moved"]]
    rej = 4 * len(rows) - len(acc)
    term_keys = (
        "d_clash", "d_polar", "d_polar_bb", "d_polar_sc", "d_internal",
        "d_lag", "d_veq", "d_burial", "d_shielded",
        "d_hb_eq", "d_hb_lag", "d_hb_total",
        "d_align", "d_coord", "d_gross", "d_credit",
    )

    def bucket(ms):
        return dict(
            n=len(ms),
            terms={k: fsum(m["terms"][k] for m in ms) for k in term_keys},
            mean_d_hb_eq=fmean(m["terms"]["d_hb_eq"] for m in ms) if ms else 0.0,
            median_d_hb_eq=median(m["terms"]["d_hb_eq"] for m in ms) if ms else 0.0,
            mean_d_hb_total=fmean(m["terms"]["d_hb_total"] for m in ms) if ms else 0.0,
            median_d_hb_total=median(m["terms"]["d_hb_total"] for m in ms) if ms else 0.0,
        )

    by_rmsd = {d: bucket([m for m in acc if m["direction"] == d]) for d in ("inward", "outward", "tie")}
    by_rg = {d: bucket([m for m in acc if m["rg_dir"] == d]) for d in ("expanding", "contracting", "tie")}
    by_shape = {d: sum(1 for m in acc if m["shape_dir"] == d) for d in ("inward", "outward", "tie")}
    return dict(
        opportunities=4 * len(rows),
        accepted=len(acc),
        rejected=rej,
        inward=by_rmsd["inward"]["n"],
        outward=by_rmsd["outward"]["n"],
        tie=by_rmsd["tie"]["n"],
        shape_inward=by_shape["inward"],
        shape_outward=by_shape["outward"],
        shape_tie=by_shape["tie"],
        expanding=by_rg["expanding"]["n"],
        contracting=by_rg["contracting"]["n"],
        audit_by_rmsd=by_rmsd,
        audit_by_rg=by_rg,
    )


def _wrong_way_beats(m_new, m_ref):
    return (
        m_new["outward"] < m_ref["outward"]
        and m_new["inward"] >= m_ref["inward"]
        and m_new["outward"] * m_ref["accepted"] < m_ref["outward"] * m_new["accepted"]
    )


def _paired_contrast(rows_a, rows_b):
    d_rmsd = _dist_summary([u["delta"] - v["delta"] for u, v in zip(rows_a, rows_b, strict=True)])
    d_shape = _dist_summary([u["d_shape"] - v["d_shape"] for u, v in zip(rows_a, rows_b, strict=True)])
    avg_rmsd = _dist_summary([
        fmean(u["all_delta"]) - fmean(v["all_delta"])
        for u, v in zip(rows_a, rows_b, strict=True)
    ])
    avg_shape = _dist_summary([
        fmean(u["all_d_shape"]) - fmean(v["all_d_shape"])
        for u, v in zip(rows_a, rows_b, strict=True)
    ])
    own_rmsd = _dist_summary([u["own_delta"] - v["own_delta"] for u, v in zip(rows_a, rows_b, strict=True)])
    own_shape = _dist_summary([u["own_d_shape"] - v["own_d_shape"] for u, v in zip(rows_a, rows_b, strict=True)])
    same_start = sum(u["start"] == v["start"] for u, v in zip(rows_a, rows_b, strict=True))
    distinct_end = sum(u["bb_end_hash"] != v["bb_end_hash"] for u, v in zip(rows_a, rows_b, strict=True))
    passed_sel = _directional(d_rmsd) and _directional(d_shape)
    passed_avg = _directional(avg_rmsd) and _directional(avg_shape)
    return dict(
        selected_rmsd=d_rmsd,
        selected_shape=d_shape,
        restart_avg_rmsd=avg_rmsd,
        restart_avg_shape=avg_shape,
        own_sel_rmsd=own_rmsd,
        own_sel_shape=own_shape,
        same_start=same_start,
        distinct_endpoints=distinct_end,
        passed_selected=passed_sel,
        passed_restart_avg=passed_avg,
        passed=passed_sel and passed_avg,
    )


def _agg_hb_diag(rows):
    pops = ("persistent", "lost", "recruited_zero", "recruited_weak", "subcrit_touched")
    pop_out = {}
    for p in pops:
        n_p = sum(r["hb_diag"][p]["n"] for r in rows)
        k0_s = fsum(r["hb_diag"][p]["k0_sum"] for r in rows)
        ke_s = fsum(r["hb_diag"][p]["k_end_sum"] for r in rows)
        ks_s = fsum(r["hb_diag"][p]["k_star_sum"] for r in rows)
        lg_s = fsum(r["hb_diag"][p]["lag_sum"] for r in rows)
        vm_s = fsum(r["hb_diag"][p]["vmin_sum"] for r in rows)
        pop_out[p] = dict(
            n=n_p,
            mean_k0=k0_s / n_p if n_p else 0.0,
            mean_k_end=ke_s / n_p if n_p else 0.0,
            mean_k_star=ks_s / n_p if n_p else 0.0,
            mean_lag=lg_s / n_p if n_p else 0.0,
            total_lag=lg_s,
            total_vmin=vm_s,
        )
    tot_rew = fsum(r["hb_diag"]["total_hb_reward"] for r in rows)
    ov_sat = fsum(r["hb_diag"]["overlap_sat_reward"] for r in rows)
    ov_pair = fsum(r["hb_diag"]["overlap_pair_reward"] for r in rows)
    return dict(
        n_edges=sum(r["hb_diag"]["n_edges"] for r in rows),
        n_touched=sum(r["hb_diag"]["n_touched"] for r in rows),
        n_untouched=sum(r["hb_diag"]["n_untouched"] for r in rows),
        sup0_n=sum(r["hb_diag"]["sup0_n"] for r in rows),
        sup3_n=sum(r["hb_diag"]["sup3_n"] for r in rows),
        populations=pop_out,
        untouched_lag_total=fsum(r["hb_diag"]["untouched_lag"] for r in rows),
        shared_donor_edges=sum(r["hb_diag"]["shared_donor_edges"] for r in rows),
        shared_acc_edges=sum(r["hb_diag"]["shared_acc_edges"] for r in rows),
        shared_any_edges=sum(r["hb_diag"]["shared_any_edges"] for r in rows),
        total_hb_reward=tot_rew,
        overlap_sat_reward=ov_sat,
        overlap_sat_frac=ov_sat / tot_rew if tot_rew > 0.0 else 0.0,
        overlap_sat_edges=sum(r["hb_diag"]["overlap_sat_edges"] for r in rows),
        overlap_pair_reward=ov_pair,
        overlap_pair_frac=ov_pair / tot_rew if tot_rew > 0.0 else 0.0,
        overlap_pair_edges=sum(r["hb_diag"]["overlap_pair_edges"] for r in rows),
    )


def summarize_cell(pairs, cases, stratum, eligible_recog):
    near_cases = [cases[i] for i, _ in pairs]
    arms_out = {}
    for arm in ARMS:
        rows = [c["arms"][arm] for c in near_cases]
        rmsd_s = _dist_summary([r["delta"] for r in rows])
        shape_s = _dist_summary([r["d_shape"] for r in rows])
        rg_s = _dist_summary([r["d_rg"] for r in rows])
        rerr_s = _dist_summary([r["d_rerr"] for r in rows])
        own_rmsd_s = _dist_summary([r["own_delta"] for r in rows])
        own_shape_s = _dist_summary([r["own_d_shape"] for r in rows])
        avg_rmsd_s = _dist_summary([fmean(r["all_delta"]) for r in rows])
        avg_shape_s = _dist_summary([fmean(r["all_d_shape"]) for r in rows])
        mv = _move_summary(rows)

        # Recognition under common, own, and all diagnostic cross-scores
        readouts = {}
        for rname, skey in (
            ("rank_common", "score_common"),
            ("rank_own", "score_own"),
            ("rank_common_no_hb", "score_common_no_hb"),
            ("rank_common_held_hb", "score_common_held_hb"),
            ("rank_common_r6", "score_common_r6"),
            ("rank_common_unb", "score_common_unb"),
            ("rank_common_tanh12", "score_common_tanh12"),
            ("rank_common_blind", "score_common_blind"),
            ("rank_inherited", "score_inherited"),
        ):
            readouts[rname] = _rank_summary([
                cases[j]["arms"][arm][skey] - cases[i]["arms"][arm][skey]
                for i, j in pairs
            ])

        # Site activation aggregation
        n_sites = sum(r["activation"]["n_sites"] for r in rows)
        sup_slot3 = sum(r["activation"]["sup_slot3"] for r in rows)
        sup_end = sum(r["activation"]["sup_end"] for r in rows)
        fast_end = sum(r["activation"]["fast_end"] for r in rows)
        disc_end = sum(r["activation"]["disc_end"] for r in rows)
        pers_n = sum(r["activation"]["persistent_n"] for r in rows)
        pers_dip = sum(r["activation"]["persistent_dip_n"] for r in rows)
        pers_k = fsum(r["activation"]["persistent_k_sum"] for r in rows)
        pers_pos = sum(r["activation"]["persistent_pos"] for r in rows)
        rec_n = sum(r["activation"]["recruited_n"] for r in rows)
        rec_pre = sum(r["activation"]["recruited_precontact_n"] for r in rows)
        rec_k = fsum(r["activation"]["recruited_k_sum"] for r in rows)
        rec_pos = sum(r["activation"]["recruited_pos"] for r in rows)
        r_lt4_n = sum(r["activation"]["r_lt4_n"] for r in rows)
        r_eq2_z = sum(r["activation"]["r_eq2_zero_n"] for r in rows)
        k_all = fsum(r["activation"]["k_all_sum"] for r in rows)

        role_sum = {
            k: fsum(r["role_veq"][k] for r in rows) / len(rows)
            for k in ("backbone", "sidechain_neutral", "sidechain_charged", "total")
        }
        m_hist = Counter()
        for r in rows:
            for mk, mv_cnt in r["turnover"]["m_hist"].items():
                m_hist[mk] += mv_cnt
        turn_agg = dict(
            m_hist=dict(sorted(m_hist.items())),
            paired_both=sum(r["turnover"]["paired_both"] for r in rows),
            partner_switched=sum(r["turnover"]["partner_switched"] for r in rows),
            super_persistent=sum(r["turnover"]["super_persistent"] for r in rows),
            super_switched=sum(r["turnover"]["super_switched"] for r in rows),
        )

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

        arms_out[arm] = dict(
            rmsd=rmsd_s,
            shape=shape_s,
            rg=rg_s,
            rerr=rerr_s,
            own_rmsd=own_rmsd_s,
            own_shape=own_shape_s,
            restart_avg_rmsd=avg_rmsd_s,
            restart_avg_shape=avg_shape_s,
            same_start_common_own=sum(r["same_start_common_own"] for r in rows),
            travel=fmean(r["travel"] for r in rows),
            moves=mv,
            **readouts,
            activation=dict(
                n_sites=n_sites,
                sup_slot3=sup_slot3,
                frac_sup_slot3=sup_slot3 / n_sites if n_sites else 0.0,
                sup_end=sup_end,
                frac_sup_end=sup_end / n_sites if n_sites else 0.0,
                fast_end=fast_end,
                frac_fast_end=fast_end / n_sites if n_sites else 0.0,
                disc_end=disc_end,
                frac_disc_end=disc_end / n_sites if n_sites else 0.0,
                persistent_n=pers_n,
                persistent_dip_n=pers_dip,
                persistent_pos=pers_pos,
                persistent_mean_k=pers_k / pers_n if pers_n else 0.0,
                recruited_n=rec_n,
                recruited_precontact_n=rec_pre,
                recruited_pos=rec_pos,
                recruited_mean_k=rec_k / rec_n if rec_n else 0.0,
                r_lt4_n=r_lt4_n,
                r_eq2_zero_n=r_eq2_z,
                mean_k=k_all / n_sites if n_sites else 0.0,
            ),
            hb_diag=_agg_hb_diag(rows),
            role_veq_mean=role_sum,
            turnover=turn_agg,
            restoration_directional=rest_directional,
            restoration_strict=rest_strict,
        )

    neutral_rank = {
        k: _rank_summary([cases[j]["neutral"][k] - cases[i]["neutral"][k] for i, j in pairs])
        for k in (
            "score_common", "score_common_no_hb", "score_common_r6",
            "score_common_unb", "score_common_tanh12", "score_common_blind",
            "score_inherited",
        )
    }
    rg_baseline = dict(
        prefer_compact=_rank_summary([cases[j]["neutral"]["rg"] - cases[i]["neutral"]["rg"] for i, j in pairs]),
        prefer_extended=_rank_summary([cases[i]["neutral"]["rg"] - cases[j]["neutral"]["rg"] for i, j in pairs]),
    )

    # Primary Arm 6 gate evaluation
    A6 = "single_hb_live_sat_clr_live_warm"
    A1 = "single_hb_held_r6_lag_live_high"
    A2 = "single_hb_held_unb_clr_live_warm"
    A3 = "single_hb_held_sat_clr_live_warm"
    A4 = "single_hb_live_r6_lag_live_high"
    A5 = "single_hb_live_unb_clr_live_warm"
    A7 = "single_hb_eq_sat_clr_live_warm"
    A8 = "single_hb_fixed_sat_clr_live_warm"
    A9 = "single_hb_live_sat_clr_fixed_warm"
    A10 = "single_hb_live_sat_clr_eq"
    A11 = "single_hb_live_sat_blind_live_warm"
    B12 = "block_hb_held_sat_clr_live_warm"
    B13 = "block_hb_live_unb_clr_live_warm"
    B14 = "block_hb_live_sat_clr_live_warm"

    a6, a4, a11 = arms_out[A6], arms_out[A4], arms_out[A11]
    a7, a8, a9, a10 = arms_out[A7], arms_out[A8], arms_out[A9], arms_out[A10]
    a3, a5, a1 = arms_out[A3], arms_out[A5], arms_out[A1]

    # Gate A: Arm 6 vs Arm 4 (same living HB) on Arm 6's persistent supercritical indices
    pers_k6, pers_k4 = [], []
    for c in near_cases:
        act6 = c["arms"][A6]["activation"]
        act4 = c["arms"][A4]["activation"]
        for s_i, is_pers in enumerate(act6["pers_mask"]):
            if is_pers:
                pers_k6.append(act6["k_end_vec"][s_i])
                pers_k4.append(act4["k_end_vec"][s_i])
    mean_k_sup_live = fmean(pers_k6) if pers_k6 else 0.0
    mean_k_sup_r6 = fmean(pers_k4) if pers_k4 else 0.0

    gate_A = (
        a6["activation"]["frac_sup_slot3"] >= 0.05
        and a6["activation"]["persistent_n"] > 0
        and a6["activation"]["persistent_pos"] == a6["activation"]["persistent_n"]
        and mean_k_sup_live > 0.50
        and mean_k_sup_live > 2.0 * mean_k_sup_r6
    )

    # Gate B
    gate_B_dir = a6["restoration_directional"]
    gate_B = a6["restoration_strict"]

    # Gate C: Arm 6 beats Arm 4 (r6_lag+hb_live) AND Arm 11 (sat_blind+hb_live)
    gate_C_vs_r6 = _wrong_way_beats(a6["moves"], a4["moves"])
    gate_C_vs_blind = _wrong_way_beats(a6["moves"], a11["moves"])
    gate_C_vs_hb_held = _wrong_way_beats(a6["moves"], a3["moves"])
    gate_C_vs_unb = _wrong_way_beats(a6["moves"], a5["moves"])
    gate_C = gate_C_vs_r6 and gate_C_vs_blind

    # Gate D: Common-score AND Own-law published separately
    acc6_com = a6["rank_common"]["accuracy"]
    gate_D_common = (
        eligible_recog
        and acc6_com > 0.50
        and acc6_com > a4["rank_common"]["accuracy"]
        and acc6_com > a11["rank_common"]["accuracy"]
    )
    acc6_own = a6["rank_own"]["accuracy"]
    gate_D_own = (
        eligible_recog
        and acc6_own > 0.50
        and acc6_own > a4["rank_own"]["accuracy"]
        and acc6_own > a11["rank_own"]["accuracy"]
    )

    # Gate E: Isolated HB adaptation (vs 7, 8) and Site adaptation (vs 9, 10)
    def rlist(arm_name):
        return [c["arms"][arm_name] for c in near_cases]

    c_vs_hb_eq = _paired_contrast(rlist(A6), rlist(A7))
    c_vs_hb_fix = _paired_contrast(rlist(A6), rlist(A8))
    c_vs_site_fix = _paired_contrast(rlist(A6), rlist(A9))
    c_vs_site_eq = _paired_contrast(rlist(A6), rlist(A10))
    c_vs_blind = _paired_contrast(rlist(A6), rlist(A11))
    c_vs_r6_hb = _paired_contrast(rlist(A6), rlist(A4))
    c_vs_hb_held = _paired_contrast(rlist(A6), rlist(A3))
    c_vs_unb = _paired_contrast(rlist(A6), rlist(A5))
    c_vs_hist = _paired_contrast(rlist(A6), rlist(A1))
    c_vs_old_pri = _paired_contrast(rlist(A6), rlist(A2))
    c_blk_hb = _paired_contrast(rlist(B14), rlist(B12))
    c_blk_sat = _paired_contrast(rlist(B14), rlist(B13))

    # 2x2 interaction: (A6 - A5) - (A3 - A2)
    inter_rmsd = _dist_summary([
        (c["arms"][A6]["delta"] - c["arms"][A5]["delta"])
        - (c["arms"][A3]["delta"] - c["arms"][A2]["delta"])
        for c in near_cases
    ])
    inter_shape = _dist_summary([
        (c["arms"][A6]["d_shape"] - c["arms"][A5]["d_shape"])
        - (c["arms"][A3]["d_shape"] - c["arms"][A2]["d_shape"])
        for c in near_cases
    ])

    gate_E_hb_ref = c_vs_hb_eq["passed"] and c_vs_hb_fix["passed"]
    gate_E_hb_rec_com = (
        eligible_recog
        and acc6_com > a7["rank_common"]["accuracy"]
        and acc6_com > a8["rank_common"]["accuracy"]
    )
    gate_E_hb_rec_own = (
        eligible_recog
        and acc6_own > a7["rank_own"]["accuracy"]
        and acc6_own > a8["rank_own"]["accuracy"]
    )
    gate_E_site_ref = c_vs_site_fix["passed"] and c_vs_site_eq["passed"]
    gate_E_site_rec_com = (
        eligible_recog
        and acc6_com > a9["rank_common"]["accuracy"]
        and acc6_com > a10["rank_common"]["accuracy"]
    )
    gate_E_site_rec_own = (
        eligible_recog
        and acc6_own > a9["rank_own"]["accuracy"]
        and acc6_own > a10["rank_own"]["accuracy"]
    )

    gates = dict(
        primary_arm=A6,
        mean_k_sup_live=mean_k_sup_live,
        mean_k_sup_r6=mean_k_sup_r6,
        gate_A_activation=gate_A,
        gate_B_restoration=gate_B,
        gate_B_directional=gate_B_dir,
        gate_C_wrong_way=gate_C,
        gate_C_vs_r6=gate_C_vs_r6,
        gate_C_vs_blind=gate_C_vs_blind,
        gate_C_vs_hb_held=gate_C_vs_hb_held,
        gate_C_vs_unb=gate_C_vs_unb,
        gate_D_recognition_common=gate_D_common,
        gate_D_recognition_own=gate_D_own,
        gate_E_hb_refinement=gate_E_hb_ref,
        gate_E_hb_recognition_common=gate_E_hb_rec_com,
        gate_E_hb_recognition_own=gate_E_hb_rec_own,
        gate_E_site_refinement=gate_E_site_ref,
        gate_E_site_recognition_common=gate_E_site_rec_com,
        gate_E_site_recognition_own=gate_E_site_rec_own,
        contrasts=dict(
            hb_under_sat=c_vs_hb_held,
            sat_under_hb=c_vs_unb,
            hb_x_sat_interaction=dict(rmsd=inter_rmsd, shape=inter_shape),
            vs_hb_eq=c_vs_hb_eq,
            vs_hb_fixed=c_vs_hb_fix,
            vs_site_fixed=c_vs_site_fix,
            vs_site_eq=c_vs_site_eq,
            vs_blind=c_vs_blind,
            vs_r6_hb_live=c_vs_r6_hb,
            vs_historical=c_vs_hist,
            vs_old_primary=c_vs_old_pri,
            block_hb_under_sat=c_blk_hb,
            block_sat_under_hb=c_blk_sat,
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
    """Strict target-wide confirmatory recognition eligibility.

    Requires BOTH within-stratum balance gates (compact AND extended) AND target
    pooled balance gates to pass. If any mandatory gate misses, the entire target
    is marked exploratory across both strata and excluded from eligible aggregates.
    """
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
    blind_alpha = float(seal["blind_alpha"])
    require(len(seal["shards"]) == 4, "shard count")
    for j, sha in enumerate(seal["shards"]):
        require(digest(checked(folder / f"trajectories-{j}.json.gz")) == sha, f"shard {j} seal")

    inputs = read(folder / "inputs.json.gz")
    labels_doc = read(folder / "labels.json.gz")
    labels = labels_doc["cases"]
    require(
        seal["input_sha256"] == labels_doc["input_sha256"] == digest(checked(folder / "inputs.json.gz")),
        "input seal mismatch",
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
        binary = build_backbone_lib(Path(scratch))._name
        work = [(folder, j, binary, blind_alpha) for j in range(4)]
        with ProcessPoolExecutor(4) as pool:
            for recs, errs in pool.map(_shard_worker, work):
                rows_map.update(recs)
                for k, v in errs.items():
                    errors[k] = max(errors[k], v)

    cases = [rows_map[i] for i in range(len(inputs["items"]))]

    # Verify EVERY sealed choice array matches exact graded scores
    for mode, key in (
        ("common", "score_common"),
        ("common_no_hb", "score_common_no_hb"),
        ("common_held_hb", "score_common_held_hb"),
        ("common_r6", "score_common_r6"),
        ("common_unb", "score_common_unb"),
        ("common_tanh12", "score_common_tanh12"),
        ("common_blind", "score_common_blind"),
        ("own", "score_own"),
        ("inherited", "score_inherited"),
    ):
        for arm in ARMS:
            expected = [min(pair, key=lambda i, a=arm, k=key: cases[i]["arms"][a][k])
                        for pair in inputs["fixtures"]]
            require(seal["choices"][mode][arm] == expected, f"sealed choice mismatch {mode}/{arm}")
    for nk in (
        "score_common", "score_common_no_hb", "score_common_r6",
        "score_common_unb", "score_common_tanh12", "score_common_blind",
        "score_inherited",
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
        blind_alpha=blind_alpha,
    )))

    provenance = labels_doc["provenance"]
    cells = {}
    for pid in ("1vii", "1crn", "1pgb"):
        cells[pid] = {}
        for st in ("compact", "extended"):
            elig = recognition_eligibility(provenance[pid]["balance"], st)
            cells[pid][st] = summarize_cell(groups[pid, st], cases, st, elig)
        all_p = groups[pid, "compact"] + groups[pid, "extended"]
        elig_all = recognition_eligibility(provenance[pid]["balance"], "all")
        cells[pid]["all"] = summarize_cell(all_p, cases, "all", elig_all)

    pooled = {}
    for st in ("compact", "extended"):
        p_st = [p for pid in ("1vii", "1crn", "1pgb") for p in groups[pid, st]]
        elig_st = all(recognition_eligibility(provenance[pid]["balance"], st)
                      for pid in ("1vii", "1crn", "1pgb"))
        pooled[st] = summarize_cell(p_st, cases, st, elig_st)
    all_pairs = [p for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended") for p in groups[pid, st]]
    pooled["all"] = summarize_cell(
        all_pairs, cases, "all",
        all(recognition_eligibility(provenance[pid]["balance"], "all") for pid in ("1vii", "1crn", "1pgb")),
    )

    # Explicit eligible-vs-exploratory recognition split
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
                own=_rank_summary([cases[j]["arms"][arm]["score_own"] - cases[i]["arms"][arm]["score_own"]
                                   for i, j in elig_pairs]),
                common_no_hb=_rank_summary([cases[j]["arms"][arm]["score_common_no_hb"] - cases[i]["arms"][arm]["score_common_no_hb"]
                                            for i, j in elig_pairs]),
                common_unb=_rank_summary([cases[j]["arms"][arm]["score_common_unb"] - cases[i]["arms"][arm]["score_common_unb"]
                                          for i, j in elig_pairs]),
                common_tanh12=_rank_summary([cases[j]["arms"][arm]["score_common_tanh12"] - cases[i]["arms"][arm]["score_common_tanh12"]
                                             for i, j in elig_pairs]),
            )
            for arm in ARMS
        } if elig_pairs else {},
        exploratory={
            arm: dict(
                common=_rank_summary([cases[j]["arms"][arm]["score_common"] - cases[i]["arms"][arm]["score_common"]
                                      for i, j in expl_pairs]),
                own=_rank_summary([cases[j]["arms"][arm]["score_own"] - cases[i]["arms"][arm]["score_own"]
                                   for i, j in expl_pairs]),
            )
            for arm in ARMS
        } if expl_pairs else {},
    )

    gate_keys = (
        "gate_A_activation",
        "gate_B_restoration",
        "gate_B_directional",
        "gate_C_wrong_way",
        "gate_D_recognition_common",
        "gate_D_recognition_own",
        "gate_E_hb_refinement",
        "gate_E_hb_recognition_common",
        "gate_E_hb_recognition_own",
        "gate_E_site_refinement",
        "gate_E_site_recognition_common",
        "gate_E_site_recognition_own",
    )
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
        blind_alpha=blind_alpha,
        balance=balance_summary,
        targets=cells,
        pooled=pooled,
        recognition_split=recognition_split,
        shared=shared,
        counts=dict(cases=len(cases), arms=len(ARMS), trials=len(cases) * len(ARMS) * 3),
        errors=dict(errors),
    )))
