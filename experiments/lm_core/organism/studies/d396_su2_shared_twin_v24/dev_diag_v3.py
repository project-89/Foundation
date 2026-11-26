"""
Dev-Only Rescue Verification v3 (`seeds 101-105` ONLY)
Checks `sym_self_margin` in {0.10, 0.11} and `sym_repel_lr` in {0.28, 0.35} with `sym_ep_damp=1.0` (g OFF).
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

import datetime
import json
import sys
import time
import numpy as np

BASE_DIR = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision"
sys.path.insert(0, BASE_DIR)

import dev_diag as dd

V23 = dd.V23_DG_CFG

CAND3 = {
    "v24_r035_m10": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.35,
        "sym_theta_margin": 0.05,
        "sym_self_margin": 0.10,
        "sym_ep_damp": 1.0,
        "ema_envelope_start_trace": 6.0,
    },
    "v24_r028_m10": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.28,
        "sym_theta_margin": 0.05,
        "sym_self_margin": 0.10,
        "sym_ep_damp": 1.0,
        "ema_envelope_start_trace": 6.0,
    },
    "v24_r030_m11": {
        **V23,
        "key_quench_trace": 12.0,
        "enable_sym_twin_split": True,
        "shared_spread_thresh": 0.07,
        "sym_repel_lr": 0.30,
        "sym_theta_margin": 0.05,
        "sym_self_margin": 0.11,
        "sym_ep_damp": 1.0,
        "ema_envelope_start_trace": 6.0,
    },
}

dd.DEV_ARMS.update(CAND3)


def main():
    t0 = time.time()
    seeds = dd.DEV_SEEDS
    print(f"[DEV DIAG V3] Testing 3 refined v2.4-sym configs on dev seeds {seeds}...", flush=True)
    o4_raw = dd._run_2proc(dd._worker_dev_open4, [(a, s) for a in CAND3 for s in seeds])
    by_arm = {a: [] for a in CAND3}
    for r in o4_raw:
        by_arm[r["arm"]].append(r)

    out_o4 = {}
    for arm in CAND3:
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
        ind_stay = sum(r["indep_rev"]["stayed_in_place"] for r in sh)
        print(
            f"  {arm:16s} | sel={sel:+.2f} | A-old: {a_c}C/{a_h}H/{a_o}O (pd={a_pd:.3f}, rev={a_rn:.3f}) "
            f"| B-rec: {b_c}C/{b_h}H/{b_o}O (pd={b_pd:.3f}, rev={b_rn:.3f}) | ind_stay={ind_stay}/{len(sh)}",
            flush=True,
        )
        for r in recs:
            a = r["rev_A_old"]; b = r["rev_B_rec"]
            print(f"    s{r['seed']} {r['pair']}: A={a['outcome']:11s} p={a['partner_after']:.2f} r={a['rev_new']:.2f} th={a['reg_theta_after']:.3f} mp={a['clean_match_p_after']:.3f} | B={b['outcome']:11s} p={b['partner_after']:.2f} r={b['rev_new']:.2f} th={b['reg_theta_after']:.3f} mp={b['clean_match_p_after']:.3f}", flush=True)
        out_o4[arm] = {
            "sel_idx": round(sel, 4),
            "A_old": {"clean": a_c, "harmful": a_h, "overwrite": a_o, "partner_drop": round(a_pd, 4), "rev_new": round(a_rn, 4)},
            "B_rec": {"clean": b_c, "harmful": b_h, "overwrite": b_o, "partner_drop": round(b_pd, 4), "rev_new": round(b_rn, 4)},
            "indep_stayed_in_place": f"{ind_stay}/{len(sh)}",
            "per_seed": recs,
        }

    p = os.path.join(BASE_DIR, "dev_diag_v3.json")
    with open(p, "w") as f:
        json.dump({"created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "dev_seeds": seeds, "wall_s": round(time.time() - t0, 2), "open4": out_o4}, f, indent=2)
    print(f"[DEV DIAG V3 DONE] Wrote {p} in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
