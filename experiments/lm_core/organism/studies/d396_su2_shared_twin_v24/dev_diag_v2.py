"""
Dev-Only Rescue Calibration v2 (`seeds 101-105` ONLY)
Tests mature key quench + smooth EMA-envelope shared-basin splitting on Open #4 (both A-old & B-rec)
AND Q2-Stress (ov=0.80 & 0.90). NEVER touches fresh confirmatory seeds 241-250.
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

from concurrent.futures import ProcessPoolExecutor
import datetime
import json
import sys
import time
import numpy as np

BASE_DIR = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision"
sys.path.insert(0, BASE_DIR)

import dev_diag as dd

V23 = dd.V23_DG_CFG

CAND_ARMS = {
    "quench12_r035_t07_nog": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.35,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 1.0,
        "ema_envelope_start_trace": 6.0,
    },
    "quench12_r035_t07_ep005": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.35,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 0.05,
        "ema_envelope_start_trace": 6.0,
    },
    "quench12_r050_t07_nog": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.50,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 1.0,
        "ema_envelope_start_trace": 6.0,
    },
    "quench12_r050_t07_ep005": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.50,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 0.05,
        "ema_envelope_start_trace": 6.0,
    },
    "quench10_r040_t06_ep005": {
        **V23,
        "key_quench_trace": 10.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.06,
        "sym_repel_lr": 0.40,
        "sym_theta_margin": 0.05,
        "sym_ep_damp": 0.05,
        "ema_envelope_start_trace": 6.0,
    },
}

dd.DEV_ARMS.update(CAND_ARMS)


def _worker_o4(task):
    return dd._worker_dev_open4(task)


def _worker_st(task):
    return dd._worker_dev_stress(task)


def main():
    t0 = time.time()
    seeds = dd.DEV_SEEDS
    print(f"[DEV DIAG V2] Testing {len(CAND_ARMS)} EMA-envelope + mature-quench candidates on dev seeds {seeds}...", flush=True)
    o4_tasks = [(a, s) for a in CAND_ARMS for s in seeds]
    o4_raw = dd._run_2proc(_worker_o4, o4_tasks)

    by_arm = {a: [] for a in CAND_ARMS}
    for r in o4_raw:
        by_arm[r["arm"]].append(r)

    o4_summary = {}
    for arm in CAND_ARMS:
        recs = sorted(by_arm[arm], key=lambda x: x["seed"])
        sh = [r for r in recs if r["has_shared"]]
        a_c = sum(r["rev_A_old"]["outcome"] == "clean_split" for r in sh)
        a_h = sum(r["rev_A_old"]["outcome"] == "harmful_split" for r in sh)
        a_o = sum(r["rev_A_old"]["outcome"] == "overwrite" for r in sh)
        b_c = sum(r["rev_B_rec"]["outcome"] == "clean_split" for r in sh)
        b_h = sum(r["rev_B_rec"]["outcome"] == "harmful_split" for r in sh)
        b_o = sum(r["rev_B_rec"]["outcome"] == "overwrite" for r in sh)
        a_pd = float(np.mean([r["rev_A_old"]["partner_drop"] for r in sh]))
        b_pd = float(np.mean([r["rev_B_rec"]["partner_drop"] for r in sh]))
        a_rn = float(np.mean([r["rev_A_old"]["rev_new"] for r in sh]))
        b_rn = float(np.mean([r["rev_B_rec"]["rev_new"] for r in sh]))
        sel = float(np.mean([r["sel_idx"] for r in recs]))
        max1 = max(r["max_single_spread"] for r in recs)
        min2 = min(r["min_shared_spread"] for r in recs if r["min_shared_spread"] is not None)
        ind_stay = sum(r["indep_rev"]["stayed_in_place"] for r in sh)
        print(
            f"  {arm:26s} | sel={sel:+.2f} | A-old: {a_c}C/{a_h}H/{a_o}O (pd={a_pd:.2f}, rev={a_rn:.2f}) "
            f"| B-rec: {b_c}C/{b_h}H/{b_o}O (pd={b_pd:.2f}, rev={b_rn:.2f}) "
            f"| ema_sp(max1={max1:.3f}, min2={min2:.3f}) | ind_stay={ind_stay}/{len(sh)}",
            flush=True,
        )
        o4_summary[arm] = {
            "sel_idx": round(sel, 4),
            "A_old": {"clean": a_c, "harmful": a_h, "overwrite": a_o, "partner_drop": round(a_pd, 4), "rev_new": round(a_rn, 4)},
            "B_rec": {"clean": b_c, "harmful": b_h, "overwrite": b_o, "partner_drop": round(b_pd, 4), "rev_new": round(b_rn, 4)},
            "max_single_spread": max1,
            "min_shared_spread": min2,
            "indep_stayed_in_place": f"{ind_stay}/{len(sh)}",
            "per_seed": recs,
        }

    print(f"\n[DEV DIAG V2] Checking Q2-Stress ov=0.80 & 0.90...", flush=True)
    st_tasks = [(a, s, ov) for ov in (0.80, 0.90) for a in CAND_ARMS for s in seeds]
    st_raw = dd._run_2proc(_worker_st, st_tasks)
    st_summary = {}
    for ov in (0.80, 0.90):
        ovk = f"{ov:.2f}"
        st_summary[ovk] = {}
        for arm in CAND_ARMS:
            recs = sorted([r for r in st_raw if r["arm"] == arm and abs(r["overlap"] - ov) < 1e-6], key=lambda x: x["seed"])
            a2 = float(np.mean([r["A2"] for r in recs]))
            b2 = float(np.mean([r["B2"] for r in recs]))
            nc = float(np.mean([r["ndCol"] for r in recs]))
            se = float(np.mean([r["sym_split_ev"] for r in recs]))
            print(f"  [Stress ov={ovk}] {arm:26s} | A2={a2:.4f} B2={b2:.4f} ndCol={nc:.2f}/8 sym_ev={se:.2f}", flush=True)
            st_summary[ovk][arm] = {"A2": round(a2, 4), "B2": round(b2, 4), "ndCol": round(nc, 2), "sym_ev": round(se, 2), "per_seed": recs}

    out = {
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dev_seeds": seeds,
        "wall_s": round(time.time() - t0, 2),
        "open4_candidates": o4_summary,
        "q2_stress_candidates": st_summary,
    }
    p = os.path.join(BASE_DIR, "dev_diag_v2.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\n[DEV DIAG V2 DONE] Wrote {p} in {out['wall_s']}s", flush=True)


if __name__ == "__main__":
    main()
