"""Unblind after choices.json.gz seal, verify independently, and grade all Astra gates."""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from math import fsum
from pathlib import Path
from statistics import fmean, median
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from capacity_verify import TOL, analyze_moves, ca_radius, shape_metrics, verify_trial
from capacity_worker import ARMS, WEIGHT
from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from fit_model import SLOTS, start_choices
from test_capacity_model import build_capacity_lib, eval_shell, scipy_vmin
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


def _site_role_breakdown(aa, sites, b_end, r_end, I_end):
    """Break down 1.60 * V_min(c, r) by backbone vs sidechain and charged residues."""
    c = np.minimum(b_end, I_end)
    v = WEIGHT * scipy_vmin(c, r_end)
    # Charged residue indices in bend_model / tip_pair: D,E,K,R -> check via residue letter
    # Standard alphabet order in Foundation: A C D E F G H I K L M N P Q R S T V W Y
    charged_ids = {2, 3, 8, 14}  # D=2, E=3, K=8, R=14
    bb_val = sc_un_val = sc_ch_val = 0.0
    for idx_s, (res_i, slot, *_) in enumerate(sites):
        if slot in (3, 4):  # OXY=3, HYD=4 -> backbone
            bb_val += float(v[idx_s])
        elif int(aa[int(res_i)]) in charged_ids:
            sc_ch_val += float(v[idx_s])
        else:
            sc_un_val += float(v[idx_s])
    return dict(backbone=bb_val, sidechain_neutral=sc_un_val, sidechain_charged=sc_ch_val,
                total=bb_val + sc_un_val + sc_ch_val)


def _partner_turnover(sites, init_hits, end_hits, pers_mask):
    """Measure contact multiplicity M, partner turnover, and persistent coupling under swap.

    Partner identity compares pre-packing `init_hits` (before sweep 0) against endpoint `hits`.
    `pers_mask` is the exact Gate A persistence mask (c*r > 4 at both slot 0 and endpoint).
    """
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

    _, init_best = top_partners(init_hits)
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
    )


def _activation_stats(t, trial, law):
    """Chronological per-site activation, recruitment, recovery eligibility, and r=2 zero checks."""
    sh = trial["shell"]
    b_pre = np.vstack([np.array([z[2] for z in t["sites"]], float), np.asarray(sh["exposure"], float)[:-1]])
    b_post = np.asarray(sh["exposure"], float)
    r_geom_pre = np.vstack([np.asarray(t["r_eff"], float), np.asarray(sh["r_eff"], float)[:-1]])
    r_geom_post = np.asarray(sh["r_eff"], float)
    r_pre = np.full_like(r_geom_pre, 6.0) if law in (0, 1) else r_geom_pre
    r_post = np.full_like(r_geom_post, 6.0) if law in (0, 1) else r_geom_post
    I_pair = np.asarray(sh["I"], float)
    K_pair = np.asarray(sh["K"], float)

    # Final opportunity post-step (slot 3, side 1) and endpoint
    c_slot0 = np.minimum(b_pre[0], I_pair[0, 0])
    c_slot3 = np.minimum(b_post[3], I_pair[3, 1])
    r0_eff = r_pre[0]
    r3_eff = r_post[3]
    k_end = np.asarray(trial["K"], float)
    c_end = np.minimum(b_post[3], np.asarray(trial["I"], float))

    cr0 = c_slot0 * r0_eff
    cr3 = c_slot3 * r3_eff
    cr_end = c_end * r3_eff

    sup_slot3 = cr3 > 4.0
    sup_end = cr_end > 4.0
    fast_end = cr_end > 8.0
    disc_end = (r3_eff > 2.0) & (c_end * r3_eff * (r3_eff - 2.0) > 8.0 * (r3_eff - 1.0))

    persistent_mask = (cr0 > 4.0) & sup_end
    recruited_mask = (cr0 <= 4.0) & sup_end
    r_lt4 = r_geom_post[3] < 4.0
    r_eq2_zero = (r_geom_post[3] <= 2.0 + 1e-12) & (k_end == 0.0)

    return dict(
        n_sites=int(len(k_end)),
        sup_slot3=int(sup_slot3.sum()),
        sup_end=int(sup_end.sum()),
        fast_end=int(fast_end.sum()),
        disc_end=int(disc_end.sum()),
        persistent_n=int(persistent_mask.sum()),
        persistent_k_sum=float(k_end[persistent_mask].sum()),
        persistent_pos=int((k_end[persistent_mask] > 0.0).sum()),
        recruited_n=int(recruited_mask.sum()),
        recruited_k_sum=float(k_end[recruited_mask].sum()),
        recruited_pos=int((k_end[recruited_mask] > 0.0).sum()),
        r_lt4_n=int(r_lt4.sum()),
        r_eq2_zero_n=int(r_eq2_zero.sum()),
        k_all_sum=float(k_end.sum()),
        k_end_vec=k_end.tolist(),
        sup_mask_end=sup_end.tolist(),
        pers_mask=persistent_mask.tolist(),
    )


def check_case(item, label, row, ref, springs, lib, blind_alpha, errors):
    def record(**vals):
        for k, v in vals.items():
            require(np.isfinite(v) and abs(v) < 1e-6, f"check_case {k}={v}")
            errors[k] = max(errors[k], float(abs(v)))

    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    t = row["initial"]
    require(item["bb"] == t["bb"] and set(row["arms"]) == set(ARMS)
            and row["starts"] == start_choices(row["arms"]), "case schema & starts")
    before, before_ds, before_rg, before_rerr = shape_metrics(t["bb"], ref)
    record(input_rmsd=before - label["rmsd"], input_rg=before_rg - label["rg"])

    neutral = row["neutral"]
    require(neutral["state"] == label["state"] and neutral["bb"] == item["bb"], "neutral match")
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])

    # Rebuild shell independently on selected endpoints using capacity_shell
    cached = {}

    def rebuild_shell(frame):
        key = frame.tobytes()
        if key not in cached:
            xyz = np.ascontiguousarray(pose(aa, dict(t, bb=frame.tolist())))
            b_f, _, r_f, off_f = eval_shell(lib, aa, data, xyz)
            cached[key] = (b_f[idx], r_f[idx], off_f - np.array([t["terms"]["burial"], t["terms"]["shielded"]]))
        return cached[key]

    entries = {}
    for arm, cfg in ARMS.items():
        _, law, _, _ = cfg
        trials = row["arms"][arm]
        pick = row["starts"][arm]
        for k, tr in enumerate(trials):
            errs, _ = verify_trial(t, tr, cfg, blind_alpha)
            record(**errs)
            for slot in (range(4) if k == pick else (3,)):
                frame = np.asarray(tr["moves"][slot][16:], float).reshape(n, 4, 3)
                b_rb, r_rb, off_rb = rebuild_shell(frame)
                record(
                    rebuild_b=float(np.max(np.abs(b_rb - np.asarray(tr["shell"]["exposure"][slot], float)))),
                    rebuild_r=float(np.max(np.abs(r_rb - np.asarray(tr["shell"]["r_eff"][slot], float)))),
                    rebuild_off=float(np.max(np.abs(off_rb - np.asarray(tr["shell"]["offsets"][slot], float)))),
                )

        # Shared prefix check between live_warm and fixed_warm on identical restarts
        if arm.endswith("_live_warm"):
            fx_name = arm.replace("_live_warm", "_fixed_warm")
            if fx_name in row["arms"]:
                for k in range(3):
                    require(
                        row["arms"][arm][k]["trace"][:3] == row["arms"][fx_name][k]["trace"][:3],
                        f"warm shared start {arm}",
                    )

        tr = trials[pick]
        path = analyze_moves(t, tr, cfg, ref, blind_alpha)
        end_metrics = [shape_metrics(v["bb"], ref) for v in trials]
        end_rmsd, end_ds, end_rg, end_rerr = end_metrics[pick]
        record(end_rmsd_match=path[-1]["after"] - end_rmsd)

        b_end = np.asarray(tr["shell"]["exposure"][-1], float)
        r_end = np.asarray(tr["shell"]["r_eff"][-1], float)
        I_end = np.asarray(tr["I"], float)
        K_end = np.asarray(tr["K"], float)

        # Cross-scoring energies on this exact endpoint geometry
        v_clr_end = float(WEIGHT * np.sum(scipy_vmin(np.minimum(b_end, I_end), r_end)))
        v_blind_end = float(WEIGHT * blind_alpha * np.sum(scipy_vmin(b_end, r_end)))
        base_decomp = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide", "hb", "directional"))
        polar_full_end = float(WEIGHT * np.sum(b_end - np.minimum(b_end, I_end)))
        common_eq = base_decomp + tr["clash"] + polar_full_end + tr["solvent"] + tr["internal"]
        if law in (0, 2):
            record(cross_r6_self=common_eq - tr["score_decomp"])
        elif law in (3, 4):
            record(cross_clr_self=(common_eq + v_clr_end) - tr["score_decomp"])
        elif law == 5:
            record(cross_blind_self=(common_eq + v_blind_end) - tr["score_decomp"])

        act = _activation_stats(t, tr, law)
        entries[arm] = dict(
            start=pick,
            score=tr["score"],
            score_decomp=tr["score_decomp"],
            score_no_opp=tr["score_no_opp"],
            cross_decomp_r6=float(common_eq),
            cross_decomp_clr=float(common_eq + v_clr_end),
            cross_decomp_blind=float(common_eq + v_blind_end),
            delta=float(end_rmsd - before),
            d_shape=float(end_ds - before_ds),
            d_rg=float(end_rg - before_rg),
            d_rerr=float(end_rerr - before_rerr),
            travel=float(align(tr["bb"], t["bb"])),
            all_delta=[float(m[0] - before) for m in end_metrics],
            all_d_shape=[float(m[1] - before_ds) for m in end_metrics],
            moves=path,
            activation=act,
            role_veq=_site_role_breakdown(aa, t["sites"], b_end, r_end, I_end),
            turnover=_partner_turnover(t["sites"], tr["init_hits"], tr["hits"], act["pers_mask"]),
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
        neutral={k: neutral[k] for k in ("score", "score_decomp", "score_clr",
                                         "score_clr_decomp", "score_blind_decomp", "rg")},
    )


def _shard_worker(args):
    folder, j, binary, blind_alpha = args
    inputs = read(folder / "inputs.json.gz")
    labels = read(folder / "labels.json.gz")["cases"]
    lib = build_capacity_lib(Path(binary).parent) if False else None
    # Load precompiled shared library directly
    import ctypes as ct
    lib = ct.CDLL(str(binary))
    i, d, p = ct.c_int, ct.c_double, ct.c_void_p
    lib.funnel_offset.argtypes = [i] + [p] * 6
    lib.funnel_offset.restype = i
    lib.capacity_shell.argtypes = [i] + [p] * 7
    lib.capacity_shell.restype = i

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
    term_keys = ("d_clash", "d_polar", "d_internal", "d_lag", "d_veq", "d_burial",
                 "d_shielded", "d_align", "d_coord", "d_gross", "d_credit")

    def bucket(ms):
        return dict(
            n=len(ms),
            terms={k: fsum(m["terms"][k] for m in ms) for k in term_keys},
        )

    by_rmsd = {d: bucket([m for m in acc if m["direction"] == d]) for d in ("inward", "outward", "tie")}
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
        audit=by_rmsd,
    )


def _wrong_way_beats(m_new, m_ref):
    return (
        m_new["outward"] < m_ref["outward"]
        and m_new["inward"] >= m_ref["inward"]
        and m_new["outward"] * m_ref["accepted"] < m_ref["outward"] * m_new["accepted"]
    )


def _paired_living_beats(rows_live, rows_cmp):
    d_rmsd = _dist_summary([u["delta"] - v["delta"] for u, v in zip(rows_live, rows_cmp, strict=True)])
    d_shape = _dist_summary([u["d_shape"] - v["d_shape"] for u, v in zip(rows_live, rows_cmp, strict=True)])
    avg_rmsd = _dist_summary([
        fmean(u["all_delta"]) - fmean(v["all_delta"])
        for u, v in zip(rows_live, rows_cmp, strict=True)
    ])
    avg_shape = _dist_summary([
        fmean(u["all_d_shape"]) - fmean(v["all_d_shape"])
        for u, v in zip(rows_live, rows_cmp, strict=True)
    ])
    same_start = sum(u["start"] == v["start"] for u, v in zip(rows_live, rows_cmp, strict=True))
    passed_sel = _directional(d_rmsd) and _directional(d_shape)
    passed_avg = _directional(avg_rmsd) and _directional(avg_shape)
    return dict(
        selected_rmsd=d_rmsd,
        selected_shape=d_shape,
        restart_avg_rmsd=avg_rmsd,
        restart_avg_shape=avg_shape,
        same_start=same_start,
        passed_selected=passed_sel,
        passed_restart_avg=passed_avg,
        passed=passed_sel and passed_avg,
    )


def summarize_cell(pairs, cases, stratum, eligible_recog):
    """Summarize one (target, stratum) or pooled cell across all 14 arms and all 5 Astra gates."""
    near_cases = [cases[i] for i, _ in pairs]
    arms_out = {}
    for arm in ARMS:
        rows = [c["arms"][arm] for c in near_cases]
        rmsd_s = _dist_summary([r["delta"] for r in rows])
        shape_s = _dist_summary([r["d_shape"] for r in rows])
        rg_s = _dist_summary([r["d_rg"] for r in rows])
        rerr_s = _dist_summary([r["d_rerr"] for r in rows])
        mv = _move_summary(rows)

        # Recognition under all three readouts + cross-scoring
        rec_decomp = _rank_summary([cases[j]["arms"][arm]["score_decomp"] - cases[i]["arms"][arm]["score_decomp"]
                                    for i, j in pairs])
        rec_inh = _rank_summary([cases[j]["arms"][arm]["score"] - cases[i]["arms"][arm]["score"]
                                 for i, j in pairs])
        rec_nopp = _rank_summary([cases[j]["arms"][arm]["score_no_opp"] - cases[i]["arms"][arm]["score_no_opp"]
                                  for i, j in pairs])
        cross_r6 = _rank_summary([cases[j]["arms"][arm]["cross_decomp_r6"] - cases[i]["arms"][arm]["cross_decomp_r6"]
                                  for i, j in pairs])
        cross_clr = _rank_summary([cases[j]["arms"][arm]["cross_decomp_clr"] - cases[i]["arms"][arm]["cross_decomp_clr"]
                                   for i, j in pairs])

        # Activation aggregation
        n_sites = sum(r["activation"]["n_sites"] for r in rows)
        sup_slot3 = sum(r["activation"]["sup_slot3"] for r in rows)
        sup_end = sum(r["activation"]["sup_end"] for r in rows)
        fast_end = sum(r["activation"]["fast_end"] for r in rows)
        disc_end = sum(r["activation"]["disc_end"] for r in rows)
        pers_n = sum(r["activation"]["persistent_n"] for r in rows)
        pers_k = fsum(r["activation"]["persistent_k_sum"] for r in rows)
        pers_pos = sum(r["activation"]["persistent_pos"] for r in rows)
        rec_n = sum(r["activation"]["recruited_n"] for r in rows)
        rec_k = fsum(r["activation"]["recruited_k_sum"] for r in rows)
        rec_pos = sum(r["activation"]["recruited_pos"] for r in rows)
        r_lt4_n = sum(r["activation"]["r_lt4_n"] for r in rows)
        r_eq2_z = sum(r["activation"]["r_eq2_zero_n"] for r in rows)
        k_all = fsum(r["activation"]["k_all_sum"] for r in rows)

        # Role & partner turnover aggregates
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

        # Gate B restoration check (for this arm)
        rg_dir_ok = (rg_s["median"] > 0.0) if stratum == "compact" else (
            (rg_s["median"] < 0.0) if stratum == "extended" else None
        )
        rest_directional = _directional(rmsd_s) and _directional(shape_s) and (rerr_s["mean"] < 0.0) and (rg_dir_ok is not False)
        rest_strict = rest_directional and (rmsd_s["mean"] <= -0.10) and (shape_s["mean"] <= -0.03)

        arms_out[arm] = dict(
            rmsd=rmsd_s,
            shape=shape_s,
            rg=rg_s,
            rerr=rerr_s,
            travel=fmean(r["travel"] for r in rows),
            moves=mv,
            rank_decomp=rec_decomp,
            rank_inherited=rec_inh,
            rank_no_opp=rec_nopp,
            cross_decomp_r6=cross_r6,
            cross_decomp_clr=cross_clr,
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
                persistent_pos=pers_pos,
                persistent_mean_k=pers_k / pers_n if pers_n else 0.0,
                recruited_n=rec_n,
                recruited_pos=rec_pos,
                recruited_mean_k=rec_k / rec_n if rec_n else 0.0,
                r_lt4_n=r_lt4_n,
                r_eq2_zero_n=r_eq2_z,
                mean_k=k_all / n_sites if n_sites else 0.0,
            ),
            role_veq_mean=role_sum,
            turnover=turn_agg,
            restoration_directional=rest_directional,
            restoration_strict=rest_strict,
        )

    # Neutral and radius-only baselines
    neutral_rank = {
        k: _rank_summary([cases[j]["neutral"][k] - cases[i]["neutral"][k] for i, j in pairs])
        for k in ("score", "score_decomp", "score_clr", "score_clr_decomp", "score_blind_decomp")
    }
    rg_baseline = dict(
        prefer_compact=_rank_summary([cases[j]["neutral"]["rg"] - cases[i]["neutral"]["rg"] for i, j in pairs]),
        prefer_extended=_rank_summary([cases[i]["neutral"]["rg"] - cases[j]["neutral"]["rg"] for i, j in pairs]),
    )

    # Evaluate the 5 preregistered Astra gates on primary arm `single_reff_clr_live_warm`
    # (and also track `single_reff_clr_live_high` and `block_reff_clr_live_warm`).
    def eval_gates(prefix, live_arm, r6_arm, fixed_arm, eq_arm, blind_arm):
        a_live = arms_out[live_arm]
        a_r6 = arms_out[r6_arm]
        a_fix = arms_out[fixed_arm]
        a_eq = arms_out[eq_arm]
        a_bl = arms_out[blind_arm]

        # Compare retained K on exact persistent supercritical site indices of live_arm vs r6_arm
        pers_live_k, pers_r6_k = [], []
        for c in near_cases:
            act_l = c["arms"][live_arm]["activation"]
            act_r = c["arms"][r6_arm]["activation"]
            for s_i, is_pers in enumerate(act_l["pers_mask"]):
                if is_pers:
                    pers_live_k.append(act_l["k_end_vec"][s_i])
                    pers_r6_k.append(act_r["k_end_vec"][s_i])
        mean_k_sup_live = fmean(pers_live_k) if pers_live_k else 0.0
        mean_k_sup_r6 = fmean(pers_r6_k) if pers_r6_k else 0.0

        gate_A = (
            a_live["activation"]["frac_sup_slot3"] >= 0.05
            and a_live["activation"]["persistent_n"] > 0
            and a_live["activation"]["persistent_pos"] == a_live["activation"]["persistent_n"]
            and mean_k_sup_live > 0.50
            and mean_k_sup_live > 2.0 * mean_k_sup_r6
        )
        gate_B = a_live["restoration_strict"]
        gate_C_vs_r6 = _wrong_way_beats(a_live["moves"], a_r6["moves"])
        gate_C_vs_blind = _wrong_way_beats(a_live["moves"], a_bl["moves"])
        gate_C = gate_C_vs_r6 and gate_C_vs_blind

        acc_l = a_live["rank_decomp"]["accuracy"]
        gate_D = (
            eligible_recog
            and acc_l > 0.50
            and acc_l > a_r6["rank_decomp"]["accuracy"]
            and acc_l > a_bl["rank_decomp"]["accuracy"]
        )

        rows_l = [c["arms"][live_arm] for c in near_cases]
        rows_f = [c["arms"][fixed_arm] for c in near_cases]
        rows_e = [c["arms"][eq_arm] for c in near_cases]
        rows_r6 = [c["arms"][r6_arm] for c in near_cases]
        rows_bl = [c["arms"][blind_arm] for c in near_cases]
        vs_fix = _paired_living_beats(rows_l, rows_f)
        vs_eq = _paired_living_beats(rows_l, rows_e)
        vs_r6 = _paired_living_beats(rows_l, rows_r6)
        vs_bl = _paired_living_beats(rows_l, rows_bl)

        gate_E_refine = vs_fix["passed"] and vs_eq["passed"]
        gate_E_recog = (
            eligible_recog
            and acc_l > a_fix["rank_decomp"]["accuracy"]
            and acc_l > a_eq["rank_decomp"]["accuracy"]
        )
        gate_E_combined = gate_E_refine and gate_E_recog

        return dict(
            arm=live_arm,
            mean_k_sup_live=mean_k_sup_live,
            mean_k_sup_r6=mean_k_sup_r6,
            gate_A_activation=gate_A,
            gate_B_restoration=gate_B,
            gate_B_directional=a_live["restoration_directional"],
            gate_C_wrong_way=gate_C,
            gate_C_vs_r6=gate_C_vs_r6,
            gate_C_vs_blind=gate_C_vs_blind,
            gate_D_recognition=gate_D,
            gate_E_living_refinement=gate_E_refine,
            gate_E_living_recognition=gate_E_recog,
            gate_E_living_combined=gate_E_combined,
            contrasts=dict(vs_fixed=vs_fix, vs_eq=vs_eq, vs_r6=vs_r6, vs_blind=vs_bl),
        )

    gates = dict(
        primary_single_warm=eval_gates(
            "single_warm",
            "single_reff_clr_live_warm",
            "single_r6_lag_live_high",
            "single_reff_clr_fixed_warm",
            "single_reff_clr_eq",
            "single_blind_comp_live_warm",
        ),
        sensitivity_single_high=eval_gates(
            "single_high",
            "single_reff_clr_live_high",
            "single_r6_lag_live_high",
            "single_reff_clr_fixed_high",
            "single_reff_clr_eq",
            "single_blind_comp_live_warm",
        ),
        secondary_block_warm=eval_gates(
            "block_warm",
            "block_reff_clr_live_warm",
            "block_r6_lag_live_high",
            "block_reff_clr_fixed_warm",
            "block_reff_clr_eq",
            "block_blind_comp_live_warm",
        ),
    )

    # Strip per-site vectors from arms_out before serializing summary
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
    """Recognition eligibility requires BOTH within-stratum AND target pooled balance."""
    pooled_ok = all(balance["pooled"]["gates"].values())
    if stratum == "all":
        return bool(balance["ok"]) and pooled_ok
    return bool(balance["strata"][stratum]["ok"]) and pooled_ok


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

    # Organize pairs by (pid, stratum)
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
        binary = build_capacity_lib(Path(scratch))._name
        work = [(folder, j, binary, blind_alpha) for j in range(4)]
        with ProcessPoolExecutor(4) as pool:
            for recs, errs in pool.map(_shard_worker, work):
                rows_map.update(recs)
                for k, v in errs.items():
                    errors[k] = max(errors[k], v)

    cases = [rows_map[i] for i in range(len(inputs["items"]))]

    # Verify EVERY sealed choice array matches exact graded scores!
    for mode, key in (("decomp", "score_decomp"), ("inherited", "score"), ("no_opp", "score_no_opp")):
        for arm in ARMS:
            expected = [min(pair, key=lambda i, a=arm, k=key: cases[i]["arms"][a][k])
                        for pair in inputs["fixtures"]]
            require(seal["choices"][mode][arm] == expected, f"sealed choice mismatch {mode}/{arm}")
    for nk in ("score", "score_decomp", "score_clr", "score_clr_decomp", "score_blind_decomp"):
        expected = [min(pair, key=lambda i, f=nk: cases[i]["neutral"][f]) for pair in inputs["fixtures"]]
        require(seal["choices"]["neutral"][nk] == expected, f"sealed neutral choice {nk}")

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

    # Pooled across all 3 targets (descriptive summary)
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

    # Shared verdicts across all 6 (target x stratum) cells!
    gate_keys = (
        "gate_A_activation",
        "gate_B_restoration",
        "gate_B_directional",
        "gate_C_wrong_way",
        "gate_D_recognition",
        "gate_E_living_refinement",
        "gate_E_living_recognition",
        "gate_E_living_combined",
    )
    shared = {}
    for suite in ("primary_single_warm", "sensitivity_single_high", "secondary_block_warm"):
        shared[suite] = {
            gk: all(cells[pid][st]["gates"][suite][gk]
                    for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended"))
            for gk in gate_keys
        }
        shared[suite]["pass_counts_of_6"] = {
            gk: sum(bool(cells[pid][st]["gates"][suite][gk])
                    for pid in ("1vii", "1crn", "1pgb") for st in ("compact", "extended"))
            for gk in gate_keys
        }

    balance_summary = {
        pid: dict(
            ok=provenance[pid]["balance"]["ok"],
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
        shared=shared,
        counts=dict(cases=len(cases), arms=len(ARMS), trials=len(cases) * len(ARMS) * 3),
        errors=dict(errors),
    )))
