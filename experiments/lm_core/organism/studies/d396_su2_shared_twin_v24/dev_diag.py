"""
Dev-Only Mechanistic Ablation & Bidirectional Symmetry Diagnosis (`seeds 101-105` ONLY)
=======================================================================================
Strictly NEVER touches fresh confirmatory seeds `241-250`.
Saves full diagnostic output to `dev_diag.json`.
"""

from __future__ import annotations

import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision/.numba_cache"

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import copy
import datetime
import json
import pickle
import sys
import time

import numpy as np

BASE_DIR = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision"
sys.path.insert(0, BASE_DIR)

from su2_organism_v24 import (
    BinaryRewardOracle,
    SENSORY_MU_DAMPED,
    SU2OrganismV24,
    make_sep_vs_gen_world,
    make_stress_world,
)

DEV_SEEDS = [101, 102, 103, 104, 105]

COMMON_HP = {
    "width": 16,
    "lateral_strength": 18.0,
    "maturation_barrier": 2.4,
    "key_trace_rate": 2.0,
    "ep_lr": 0.14,
    "ep_beta": 0.05,
    "neg_scale": 1.0 / 3.0,
    "mouth_temp": 0.18,
    "beat_threshold": 0.62,
    "dt": 0.04,
    "gap_steps": 45,
    "comp_steps": 75,
    "bell_gamma": 1.5,
    "bell_kappa": 3.5,
    "bell_carve_thresh_sq": 0.16,
    "bell_write_thresh_sq": 0.09,
    "per_cue": 36,
    "revise_trials": 28,
    "eval_reps": 12,
}

V23_DG_CFG = {
    "enable_pattern_sep": True,
    "sensory_mu": SENSORY_MU_DAMPED,
    "ff_gain": 16.0,
    "ff_floor": 0.55,
    "use_driven_match": True,
    "use_local_amp_mask": False,
    "local_amp_thresh": 1.15,
    "local_amp_rel_frac": 0.0,
    "local_amp_rel_floor": 0.50,
    "use_explicit_true_mask": False,
    "ff_exclude_self": True,
    "carve_only_uncommitted": False,  # d OFF
    "commit_thresh": 3.0,
    "selectivity_slope": 400.0,
    "adapt_theta": True,
    "mismatch_gap": 0.045,
    "self_margin": 0.065,
    "theta_step_margin": 0.065,
    "repel_lr": 0.08,                 # f ON
    "pos_key_lr": 0.22,
    "mismatch_ep_scale": 1.0,         # g OFF
    "pos_match_ema_alpha": 0.25,
    "fixed_committed_theta": None,
    "fixed_commit_kw_mult": 220.0,
    "key_inertia_rate": 0.0,
    "freeze_ema_after_commit": False,
    "enable_sym_twin_split": False,
}

DEV_ARMS = {
    "v2_3_dg": V23_DG_CFG,
    "ablate_pos_key_lr0": {**V23_DG_CFG, "pos_key_lr": 0.0},
    "ablate_slow_ema_002": {**V23_DG_CFG, "pos_match_ema_alpha": 0.02},
    "ablate_freeze_ema": {**V23_DG_CFG, "freeze_ema_after_commit": True},
    "ablate_both_lr0_freeze_ema": {**V23_DG_CFG, "pos_key_lr": 0.0, "freeze_ema_after_commit": True},
    "inertia_only": {**V23_DG_CFG, "key_inertia_rate": 0.22},
    "sym_r045_t10_nog": {
        **V23_DG_CFG,
        "key_inertia_rate": 0.22,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.10,
        "sym_repel_lr": 0.45,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 1.0,
    },
    "sym_r065_t10_nog": {
        **V23_DG_CFG,
        "key_inertia_rate": 0.22,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.10,
        "sym_repel_lr": 0.65,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 1.0,
    },
    "sym_r065_t12_nog": {
        **V23_DG_CFG,
        "key_inertia_rate": 0.22,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.12,
        "sym_repel_lr": 0.65,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 1.0,
    },
    "sym_r065_t12_ep005": {
        **V23_DG_CFG,
        "key_inertia_rate": 0.22,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.12,
        "sym_repel_lr": 0.65,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 0.05,
    },
}


def _make_org(action_codes, seed, arm_cfg, n_registers=24):
    hp = COMMON_HP
    return SU2OrganismV24(
        action_codes=action_codes,
        width=hp["width"],
        n_registers=n_registers,
        seed=seed,
        struct_tag=1,
        lateral_strength=hp["lateral_strength"],
        maturation_barrier=hp["maturation_barrier"],
        key_trace_rate=hp["key_trace_rate"],
        ep_lr=hp["ep_lr"],
        ep_beta=hp["ep_beta"],
        neg_scale=hp["neg_scale"],
        mouth_temp=hp["mouth_temp"],
        enable_beat=False,
        beat_threshold=hp["beat_threshold"],
        dt=hp["dt"],
        gap_steps=hp["gap_steps"],
        comp_steps=hp["comp_steps"],
        bell_gamma=hp["bell_gamma"],
        bell_kappa=hp["bell_kappa"],
        bell_carve_thresh_sq=hp["bell_carve_thresh_sq"],
        bell_write_thresh_sq=hp["bell_write_thresh_sq"],
        **arm_cfg,
    )


def _eval_set(org, world, which, seed, eval_key, eval_reps=12):
    rng = np.random.default_rng([424242, seed, eval_key])
    dyn_rng = np.random.default_rng([424242, 2, seed, eval_key])
    cids = world.cues(which)
    probes = []
    for cid in cids:
        noisy, mask = world.present(cid, rng, eval_reps)
        for rep in range(eval_reps):
            probes.append((int(cid), noisy[rep], mask[rep]))
    order = rng.permutation(len(probes))
    per_cue_hits = {int(c): 0 for c in cids}
    per_cue_winners = {int(c): [] for c in cids}
    for idx in order:
        cid, noisy_k, mask_k = probes[int(idx)]
        resp = org.respond(noisy_k, mask_k, allow_beat=False, rng=dyn_rng)
        per_cue_hits[cid] += int(resp.action == world.rule[cid])
        per_cue_winners[cid].append(int(resp.winner))
    per_cue = {c: per_cue_hits[c] / eval_reps for c in cids}
    modal_reg = {c: int(Counter(per_cue_winners[c]).most_common(1)[0][0]) for c in cids}
    return {"acc": float(sum(per_cue_hits.values()) / len(probes)), "per_cue": per_cue, "modal_reg": modal_reg}


def _train_cues(org, world, cue_ids, oracle, per_cue, rng):
    order = [c for c in cue_ids for _ in range(per_cue)]
    rng.shuffle(order)
    for cid in order:
        noisy, mask = world.present(cid, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=cid: oracle.query(c, a))


def _run_rev_branch(org_snap, rng_snap, world, all_acc, c_star, partner_id, shared_reg, new_act, seed, eval_reps):
    org = pickle.loads(org_snap)
    rng = copy.deepcopy(rng_snap)
    rev_world = world.revise(c_star, new_act)
    oracle_rev = BinaryRewardOracle(rev_world.rule)

    theta_before = org.theta_tighten_events
    repel_before = org.repel_events
    sym_before = org.sym_split_events
    reg_theta_before = float(org.reg_theta[shared_reg])
    reg_pos_match_before = float(org.reg_pos_match[shared_reg])
    spread_before = float(org.reg_match_peak[shared_reg] - org.reg_match_floor[shared_reg])
    clean_match_c = float(org.key_matches(world.cue_codes[c_star])[shared_reg])
    clean_match_p = float(org.key_matches(world.cue_codes[partner_id])[shared_reg])

    neg_gaps = []
    neg_matches = []
    winners = []
    for _ in range(COMMON_HP["revise_trials"]):
        noisy, mask = rev_world.present(c_star, rng, 1)
        _, r_rev, w_rev = org.learn_from_reward(noisy[0], mask[0], lambda a: oracle_rev.query(c_star, a))
        winners.append(int(w_rev))
        info = org.last_trial_info
        if r_rev == 0:
            if info.get("gap") is not None:
                neg_gaps.append(float(info["gap"]))
            if info.get("match") is not None:
                neg_matches.append(float(info["match"]))

    ev_a = _eval_set(org, rev_world, "A", seed, 304, eval_reps)
    ev_b = _eval_set(org, rev_world, "B", seed, 305, eval_reps)
    after_all = {**ev_a["per_cue"], **ev_b["per_cue"]}
    modal_after = {**ev_a["modal_reg"], **ev_b["modal_reg"]}

    c_after = int(modal_after[c_star])
    p_after = int(modal_after[partner_id])
    p_before = float(all_acc[partner_id])
    p_after_acc = float(after_all[partner_id])
    p_drop = float(p_before - p_after_acc)
    others_excl = [c for c in all_acc if c != c_star and c != partner_id]
    worst_excl = float(max(all_acc[c] - after_all[c] for c in others_excl))

    split = bool(c_after != p_after)
    if split and p_after_acc >= 0.90:
        outcome = "clean_split"
    elif split:
        outcome = "harmful_split"
    else:
        outcome = "overwrite"

    return {
        "c_star": int(c_star),
        "partner_id": int(partner_id),
        "shared_reg": int(shared_reg),
        "c_after_reg": c_after,
        "p_after_reg": p_after,
        "outcome": outcome,
        "clean_match_c_before": round(clean_match_c, 4),
        "clean_match_p_before": round(clean_match_p, 4),
        "clean_match_c_after": round(float(org.key_matches(world.cue_codes[c_star])[shared_reg]), 4),
        "clean_match_p_after": round(float(org.key_matches(world.cue_codes[partner_id])[shared_reg]), 4),
        "reg_pos_match_before": round(reg_pos_match_before, 4),
        "spread_before": round(spread_before, 4),
        "reg_theta_before": round(reg_theta_before, 4),
        "reg_theta_after": round(float(org.reg_theta[shared_reg]), 4),
        "theta_tighten_ev": int(org.theta_tighten_events - theta_before),
        "repel_ev": int(org.repel_events - repel_before),
        "sym_split_ev": int(org.sym_split_events - sym_before),
        "mean_neg_gap": round(float(np.mean(neg_gaps)), 4) if neg_gaps else None,
        "rev_new": round(float(after_all[c_star]), 4),
        "partner_after": round(p_after_acc, 4),
        "partner_drop": round(p_drop, 4),
        "worst_excl": round(worst_excl, 4),
    }


def _worker_dev_open4(task):
    arm_name, seed = task
    arm_cfg = DEV_ARMS[arm_name]
    world = make_sep_vs_gen_world(seed, width=16, overlap=0.80)
    org = _make_org(world.action_codes, seed, arm_cfg, n_registers=24)
    rng = np.random.default_rng([seed, 777])

    oracle_a = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues("A"), oracle_a, COMMON_HP["per_cue"], rng)
    oracle_b = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues("B"), oracle_b, COMMON_HP["per_cue"], rng)

    ev_b = _eval_set(org, world, "B", seed, 302, COMMON_HP["eval_reps"])
    ev_a = _eval_set(org, world, "A", seed, 303, COMMON_HP["eval_reps"])
    modal_all = {**ev_a["modal_reg"], **ev_b["modal_reg"]}
    all_acc = {**ev_a["per_cue"], **ev_b["per_cue"]}

    diff_sh = sum(int(modal_all[u] == modal_all[v]) for u, v in world.diff_action_pairs)
    same_sh = sum(int(modal_all[u] == modal_all[v]) for u, v in world.same_action_pairs)
    sel_idx = (same_sh - diff_sh) / 4.0

    # Measure spreads of single-cue vs shared registers
    reg_to_cues = {}
    for c, r in modal_all.items():
        reg_to_cues.setdefault(r, []).append(c)
    single_spreads = [float(org.reg_match_peak[r] - org.reg_match_floor[r]) for r, cs in reg_to_cues.items() if len(cs) == 1]
    shared_spreads = [float(org.reg_match_peak[r] - org.reg_match_floor[r]) for r, cs in reg_to_cues.items() if len(cs) >= 2]

    cross_shared = [(u, v) for (u, v) in world.same_action_pairs[:2] if modal_all[u] == modal_all[v]]
    any_shared = [(u, v) for (u, v) in world.same_action_pairs if modal_all[u] == modal_all[v]]
    pool = cross_shared if cross_shared else any_shared

    res = {
        "arm": arm_name,
        "seed": seed,
        "A2": round(ev_a["acc"], 4),
        "B2": round(ev_b["acc"], 4),
        "sel_idx": round(sel_idx, 4),
        "max_single_spread": round(max(single_spreads), 4) if single_spreads else None,
        "min_shared_spread": round(min(shared_spreads), 4) if shared_spreads else None,
        "has_shared": len(pool) > 0,
    }

    if len(pool) > 0:
        crng = np.random.default_rng([seed, 9092])
        u, v = pool[int(crng.integers(len(pool)))]
        shared_reg = int(modal_all[u])
        old_act = int(world.rule[u])
        valid_new = [a for a in range(4) if a != old_act]
        new_act = int(crng.choice(valid_new))

        org_snap = pickle.dumps(org)
        rng_snap = copy.deepcopy(rng)
        res["pair"] = [int(u), int(v)]
        res["rev_A_old"] = _run_rev_branch(org_snap, rng_snap, world, all_acc, u, v, shared_reg, new_act, seed, COMMON_HP["eval_reps"])
        res["rev_B_rec"] = _run_rev_branch(org_snap, rng_snap, world, all_acc, v, u, shared_reg, new_act, seed, COMMON_HP["eval_reps"])

        # Also test revising a single-cue independent register (cue 8) to check false split rate
        c_indep = 8
        ind_reg = int(modal_all[c_indep])
        ind_old = int(world.rule[c_indep])
        ind_new = (ind_old + 1) % 4
        org_ind = pickle.loads(org_snap)
        rng_ind = copy.deepcopy(rng_snap)
        w_ind = world.revise(c_indep, ind_new)
        o_ind = BinaryRewardOracle(w_ind.rule)
        sym_b = org_ind.sym_split_events
        for _ in range(COMMON_HP["revise_trials"]):
            noisy, mask = w_ind.present(c_indep, rng_ind, 1)
            org_ind.learn_from_reward(noisy[0], mask[0], lambda a: o_ind.query(c_indep, a))
        ev_ai = _eval_set(org_ind, w_ind, "A", seed, 306, COMMON_HP["eval_reps"])
        res["indep_rev"] = {
            "cue": c_indep,
            "reg_before": ind_reg,
            "reg_after": int(ev_ai["modal_reg"][c_indep]),
            "stayed_in_place": bool(ev_ai["modal_reg"][c_indep] == ind_reg),
            "sym_split_ev": int(org_ind.sym_split_events - sym_b),
            "rev_new": round(float(ev_ai["per_cue"][c_indep]), 4),
        }
    return res


def _worker_dev_stress(task):
    arm_name, seed, overlap = task
    arm_cfg = DEV_ARMS[arm_name]
    world = make_stress_world(seed, width=16, overlap=overlap)
    org = _make_org(world.action_codes, seed, arm_cfg, n_registers=24)
    rng = np.random.default_rng([seed, 777])

    oracle_a = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues("A"), oracle_a, COMMON_HP["per_cue"], rng)
    oracle_b = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues("B"), oracle_b, COMMON_HP["per_cue"], rng)

    ev_b = _eval_set(org, world, "B", seed, 202, COMMON_HP["eval_reps"])
    ev_a = _eval_set(org, world, "A", seed, 203, COMMON_HP["eval_reps"])
    modal_all = {**ev_a["modal_reg"], **ev_b["modal_reg"]}
    nd_col = sum(int(modal_all[u] == modal_all[v]) for u, v in world.near_dup_pairs)
    return {
        "arm": arm_name,
        "seed": seed,
        "overlap": overlap,
        "A2": round(ev_a["acc"], 4),
        "B2": round(ev_b["acc"], 4),
        "ndCol": nd_col,
        "sym_split_ev": int(org.sym_split_events),
    }


def _run_2proc(fn, tasks):
    n = len(tasks)
    out = [None] * n
    with ProcessPoolExecutor(max_workers=1) as pool:
        futs = {i: pool.submit(fn, tasks[i]) for i in range(1, n, 2)}
        for i in range(0, n, 2):
            out[i] = fn(tasks[i])
        for i, fut in futs.items():
            out[i] = fut.result()
    return out


def main():
    t0 = time.time()
    print(f"[DEV DIAG] Running Open #4 bidirectional revision ablations on dev seeds {DEV_SEEDS}...", flush=True)
    open4_tasks = [(arm, s) for arm in DEV_ARMS for s in DEV_SEEDS]
    open4_raw = _run_2proc(_worker_dev_open4, open4_tasks)

    by_arm = {a: [] for a in DEV_ARMS}
    for r in open4_raw:
        by_arm[r["arm"]].append(r)

    summary_open4 = {}
    for arm in DEV_ARMS:
        recs = sorted(by_arm[arm], key=lambda x: x["seed"])
        sh = [r for r in recs if r["has_shared"]]
        a_clean = sum(r["rev_A_old"]["outcome"] == "clean_split" for r in sh)
        a_harm = sum(r["rev_A_old"]["outcome"] == "harmful_split" for r in sh)
        a_over = sum(r["rev_A_old"]["outcome"] == "overwrite" for r in sh)
        b_clean = sum(r["rev_B_rec"]["outcome"] == "clean_split" for r in sh)
        b_harm = sum(r["rev_B_rec"]["outcome"] == "harmful_split" for r in sh)
        b_over = sum(r["rev_B_rec"]["outcome"] == "overwrite" for r in sh)
        a_pdrop = float(np.mean([r["rev_A_old"]["partner_drop"] for r in sh]))
        b_pdrop = float(np.mean([r["rev_B_rec"]["partner_drop"] for r in sh]))
        a_rev = float(np.mean([r["rev_A_old"]["rev_new"] for r in sh]))
        b_rev = float(np.mean([r["rev_B_rec"]["rev_new"] for r in sh]))
        sel = float(np.mean([r["sel_idx"] for r in recs]))
        max_sp = max(r["max_single_spread"] for r in recs)
        min_sh = min(r["min_shared_spread"] for r in recs if r["min_shared_spread"] is not None)
        ind_stay = sum(r["indep_rev"]["stayed_in_place"] for r in sh)
        print(
            f"  {arm:28s} | sel={sel:+.2f} | A-old: {a_clean}C/{a_harm}H/{a_over}O (pdrop={a_pdrop:.2f}, rev={a_rev:.2f}) "
            f"| B-rec: {b_clean}C/{b_harm}H/{b_over}O (pdrop={b_pdrop:.2f}, rev={b_rev:.2f}) "
            f"| sp(max1={max_sp:.3f}, min2={min_sh:.3f}) | ind_stay={ind_stay}/{len(sh)}",
            flush=True,
        )
        summary_open4[arm] = {
            "sel_idx": round(sel, 4),
            "A_old": {"clean": a_clean, "harmful": a_harm, "overwrite": a_over, "partner_drop": round(a_pdrop, 4), "rev_new": round(a_rev, 4)},
            "B_rec": {"clean": b_clean, "harmful": b_harm, "overwrite": b_over, "partner_drop": round(b_pdrop, 4), "rev_new": round(b_rev, 4)},
            "max_single_spread": max_sp,
            "min_shared_spread": min_sh,
            "indep_stayed_in_place": f"{ind_stay}/{len(sh)}",
            "per_seed": recs,
        }

    # Q2-Stress check on dev seeds 101-105
    stress_arms = ["v2_3_dg", "inertia_only", "sym_r045_t10_nog", "sym_r065_t10_nog", "sym_r065_t12_nog", "sym_r065_t12_ep005"]
    print(f"\n[DEV DIAG] Running Q2-Stress ov=0.80 & 0.90 check on dev seeds {DEV_SEEDS}...", flush=True)
    st_tasks = [(arm, s, ov) for ov in (0.80, 0.90) for arm in stress_arms for s in DEV_SEEDS]
    st_raw = _run_2proc(_worker_dev_stress, st_tasks)
    summary_stress = {}
    for ov in (0.80, 0.90):
        ovk = f"{ov:.2f}"
        summary_stress[ovk] = {}
        for arm in stress_arms:
            recs = sorted([r for r in st_raw if r["arm"] == arm and abs(r["overlap"] - ov) < 1e-6], key=lambda x: x["seed"])
            a2 = float(np.mean([r["A2"] for r in recs]))
            b2 = float(np.mean([r["B2"] for r in recs]))
            nc = float(np.mean([r["ndCol"] for r in recs]))
            se = float(np.mean([r["sym_split_ev"] for r in recs]))
            print(f"  [Stress ov={ovk}] {arm:22s} | A2={a2:.4f} B2={b2:.4f} ndCol={nc:.2f}/8 sym_ev={se:.1f}", flush=True)
            summary_stress[ovk][arm] = {"A2": round(a2, 4), "B2": round(b2, 4), "ndCol": round(nc, 2), "sym_ev": round(se, 2), "per_seed": recs}

    payload = {
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dev_seeds": DEV_SEEDS,
        "wall_s": round(time.time() - t0, 2),
        "open4_bidirectional_ablation": summary_open4,
        "q2_stress_dev_check": summary_stress,
    }
    out_path = os.path.join(BASE_DIR, "dev_diag.json")
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"\n[DEV DIAG DONE] Wrote {out_path} in {payload['wall_s']}s", flush=True)


if __name__ == "__main__":
    main()
