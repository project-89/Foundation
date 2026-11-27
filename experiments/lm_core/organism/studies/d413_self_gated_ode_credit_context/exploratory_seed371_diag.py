"""
Exploratory Post-Hoc Diagnostic Script (d413_self_gated_ode_credit_context)
===========================================================================
Read-only diagnostic — does NOT modify any locked files or alter the preregistered
`PARTIAL (SG4 FAIL)` verdict. Computes and archives:
  1. Seed 371 end-of-training SG23 EP probe decomposition (all_active vs onset_frozen vs refrac_frozen vs all_frozen).
  2. Deterministic list of seeds in 361-380 whose Phase-1b final training block ended on pair (2, 4)
     (cues[4] = C), causing a cue mismatch with the hardcoded cues[3] (B) end-of-training EP probe (M7).
  3. Per-seed ShuffledOutcome context-agreement count A_s out of 24 episodes (deterministic from seed+92000)
     and correlation with ShuffledOutcome held-out accuracy (M1).
  4. Peak onset pulse magnitude (`max_onset_pulse_during_race`), worst-case fast power at outcome vs LIT_THRESHOLD,
     and exact MidDelay_WC_Reset == NoElig seed match count from results_fresh.json (M2, M6).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np
from scipy.stats import spearmanr

D = Path("/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/studies/d413_self_gated_ode_credit_context")
sys.path.insert(0, str(D))

from run_d413 import _sg23_cfg
from seq_organism_v2_5 import LIT_THRESHOLD, SeqOrganismV25, make_cues_and_actions


def main() -> None:
    fresh = json.loads((D / "results_fresh.json").read_text())
    per_seed = sorted(fresh["results"]["per_seed"], key=lambda r: r["seed"])

    # 1. Deterministic Phase-1b last-pair mismatch scan across 361-380 (M7)
    p1_last_pairs = {}
    mismatched_seeds = []
    for s in range(361, 381):
        ord_rng = np.random.default_rng(s + 90500)
        last_pair = None
        for _ in range(14):
            pairs = [(2, 3), (2, 4)]
            if ord_rng.random() < 0.5:
                pairs = pairs[::-1]
            last_pair = pairs[-1]
        p1_last_pairs[str(s)] = list(last_pair)
        if last_pair == (2, 4):
            mismatched_seeds.append(s)

    # 2. Deterministic ShuffledOutcome agreement count A_s across 361-380 (M1)
    shuf_rows = []
    for r in per_seed:
        s = r["seed"]
        ep_rng = np.random.default_rng(s + 92000)
        ep_ctx = [0, 1] * 12
        ep_rng.shuffle(ep_ctx)
        sh_ctx = list(ep_ctx)
        ep_rng.shuffle(sh_ctx)
        agree = int(sum(1 for a, b in zip(ep_ctx, sh_ctx) if a == b))
        net_credit = 2 * agree - 24
        sh_acc = float(r["sg23"]["ShuffledOutcome_ODE_Elig"]["eval"]["joint_acc"])
        sg_acc = float(r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"])
        shuf_rows.append({
            "seed": s,
            "agree_count_of_24": agree,
            "agree_frac": round(agree / 24.0, 6),
            "net_aligned_episodes": net_credit,
            "shuffled_joint_acc": sh_acc,
            "selfgated_joint_acc": sg_acc,
        })
    ag_arr = np.array([x["agree_count_of_24"] for x in shuf_rows], dtype=np.float64)
    sh_arr = np.array([x["shuffled_joint_acc"] for x in shuf_rows], dtype=np.float64)
    pearson_r = float(np.corrcoef(ag_arr, sh_arr)[0, 1])
    sp = spearmanr(ag_arr, sh_arr)

    # 3. Exact MidDelay_WC_Reset == NoElig count + onset peak stats from results_fresh.json
    mid_eq_noe_seeds = [
        r["seed"] for r in per_seed
        if abs(
            r["sg23"]["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["joint_acc"]
            - r["sg23"]["NoElig_Passive"]["eval"]["joint_acc"]
        ) <= 1e-12
    ]
    onset_race_t2 = [r["sg1"]["SG1_OnsetON_T2"]["max_onset_pulse_during_race"] for r in per_seed]
    onset_race_sg23 = [r["sg23"]["phase1"]["max_onset_pulse_during_race"] for r in per_seed]
    max_fast_pow_sg = max(r["sg23"]["SelfGated_ODE_Elig"]["train"]["max_fast_pow_at_outcome"] for r in per_seed)
    max_fast_pow_no = max(r["sg23"]["NoElig_Passive"]["train"]["max_fast_pow_at_outcome"] for r in per_seed)

    # 4. Seed 371 exact read-only EP probe decomposition (replays locked Phase 1 for seed 371)
    seed = 371
    cfg = _sg23_cfg(1)
    cues, actions = make_cues_and_actions(seed + 500, n_cues=7, n_actions=7, width=cfg.width)
    org = SeqOrganismV25(actions, seed=seed, cfg=cfg)
    ord_rng = np.random.default_rng(seed + 90500)
    for _ in range(4):
        for c_idx in (0, 1, 5, 6):
            org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            org.present_cue(
                cues[c_idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=c_idx, run_ep=True, continuous_clock=True,
            )
    last_pair = None
    for _ in range(14):
        pairs = [(2, 3), (2, 4)]
        if ord_rng.random() < 0.5:
            pairs = pairs[::-1]
        for pair in pairs:
            last_pair = pair
            org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
            for idx in pair:
                org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )

    reg_ep = int(np.argmax(org.register_powers()))
    mask = np.ones(cfg.width, dtype=bool)
    probe_decomp = {}
    grads = {}
    for label, rfz, ofz, wfz in [
        ("all_active", False, False, False),
        ("onset_frozen_only", False, True, False),
        ("refrac_frozen_only", True, False, False),
        ("all_frozen", True, True, True),
    ]:
        cl = org.clone()
        g, mg, mr, mo = cl.ep_measure(
            cues[3], mask, actions[3], reg_ep,
            refrac_freeze_override=rfz, onset_freeze_override=ofz, wc_freeze_override=wfz,
            rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
        )
        grads[label] = g
        probe_decomp[label] = {
            "max_gate": float(mg),
            "max_refrac_inh": float(mr),
            "max_onset_inh": float(mo),
            "grad_l2_norm": float(np.linalg.norm(g)),
        }
    rel_all_vs_frozen = float(np.linalg.norm(grads["all_active"] - grads["all_frozen"]) / (np.linalg.norm(grads["all_frozen"]) + 1e-12))
    rel_onset_frozen_vs_all_frozen = float(np.linalg.norm(grads["onset_frozen_only"] - grads["all_frozen"]) / (np.linalg.norm(grads["all_frozen"]) + 1e-12))

    # Also test matched-cue probe (cues[4] = actual last presented cue on seed 371)
    cl_m_a, cl_m_f = org.clone(), org.clone()
    gm_a, mg_m, mr_m, mo_m = cl_m_a.ep_measure(
        cues[4], mask, actions[4], reg_ep,
        refrac_freeze_override=False, onset_freeze_override=False, wc_freeze_override=False,
        rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
    )
    gm_f, _, _, _ = cl_m_f.ep_measure(
        cues[4], mask, actions[4], reg_ep,
        refrac_freeze_override=True, onset_freeze_override=True, wc_freeze_override=True,
        rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
    )
    rel_matched_cue = float(np.linalg.norm(gm_a - gm_f) / (np.linalg.norm(gm_f) + 1e-12))

    out = {
        "note": "Post-hoc exploratory diagnostic ONLY; does not alter preregistered PARTIAL (SG4 FAIL) verdict.",
        "seed371_ep_probe_diagnosis": {
            "seed": seed,
            "last_phase1_pair": list(last_pair),
            "probed_cue_index_in_locked_runner": 3,
            "onset_state_before_probe": [float(org.onset_state[0]), float(org.onset_state[1])],
            "refrac_before_probe": [float(org.refrac[0]), float(org.refrac[1])],
            "training_ep_max_onset_inh": float(org.carving_stats["max_onset_pulse_during_ep"]),
            "training_ep_max_refrac_inh": float(org.carving_stats["max_refrac_inh_during_ep"]),
            "mismatched_cue3_decomposition": probe_decomp,
            "rel_err_all_active_vs_all_frozen": rel_all_vs_frozen,
            "rel_err_onset_frozen_vs_all_frozen": rel_onset_frozen_vs_all_frozen,
            "matched_cue4_max_onset_inh": float(mo_m),
            "matched_cue4_rel_err_active_vs_frozen": rel_matched_cue,
        },
        "m7_phase1_probe_mismatch_scan": {
            "n_seeds_total": 20,
            "n_mismatched_last_pair_2_4": len(mismatched_seeds),
            "mismatched_seeds": mismatched_seeds,
            "n_mismatched_that_failed_ep_zero": 1,
            "failing_seeds": [371],
            "per_seed_last_pair": p1_last_pairs,
        },
        "m1_shuffled_agreement_exploratory": {
            "mean_agree_count": float(np.mean(ag_arr)),
            "mean_agree_frac": float(np.mean(ag_arr) / 24.0),
            "pearson_r_agree_vs_shuf_acc": round(pearson_r, 6),
            "spearman_rho_agree_vs_shuf_acc": round(float(sp.statistic), 6),
            "spearman_p_two_sided": round(float(sp.pvalue), 6),
            "per_seed": shuf_rows,
        },
        "m2_m6_extra_diagnostics": {
            "lit_threshold": float(LIT_THRESHOLD),
            "onset_race_peak_t2_mean": round(float(np.mean(onset_race_t2)), 4),
            "onset_race_peak_t2_max": round(float(np.max(onset_race_t2)), 4),
            "onset_race_peak_sg23_mean": round(float(np.mean(onset_race_sg23)), 4),
            "onset_race_peak_sg23_max": round(float(np.max(onset_race_sg23)), 4),
            "max_fast_pow_at_outcome_sg": round(float(max_fast_pow_sg), 4),
            "max_fast_pow_at_outcome_noelig": round(float(max_fast_pow_no), 4),
            "mid_wc_reset_eq_noelig_count": len(mid_eq_noe_seeds),
            "mid_wc_reset_eq_noelig_seeds": mid_eq_noe_seeds,
        },
    }
    out_p = D / "exploratory_seed371_diag.json"
    out_p.write_text(json.dumps(out, indent=2) + "\n")
    print(f"Wrote {out_p}")
    print("  M7 mismatched seeds:", len(mismatched_seeds), mismatched_seeds)
    print("  Seed 371 matched cue4 max_o / rel_err:", mo_m, rel_matched_cue)
    print("  Seed 371 onset_frozen vs all_frozen rel_err:", rel_onset_frozen_vs_all_frozen)
    print("  M1 Pearson r / Spearman rho:", round(pearson_r, 4), round(float(sp.statistic), 4), "p=", round(float(sp.pvalue), 4))
    print("  M2 onset race peak T2/SG23 max:", round(float(np.max(onset_race_t2)), 2), round(float(np.max(onset_race_sg23)), 2))
    print("  M6 MidReset==NoElig count:", len(mid_eq_noe_seeds))


if __name__ == "__main__":
    main()
