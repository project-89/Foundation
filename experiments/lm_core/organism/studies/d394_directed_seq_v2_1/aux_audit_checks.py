"""
Read-only auxiliary audit checks requested by Opus 5.5's v2.1 re-audit:
  1. N4: Simulate full 5,500-step (55.0 tu) physical ITI BOTH unforced (offset=0) AND
         suppressed (offset=-clear_depth, matching run_gap) to test spontaneous ignition
         and compare against the analytic exp(-gamma*55) jump.
  2. S1: Measure cosine |<w_hat_A(end of tune), f_hat_A(start of B tune)>| to quantify the
         target->trace channel opened by unfreezing bells during EP.
  3. S4: Diagnose fresh seed 208's leaky_0.01 end-to-end max|Delta C| = 0.073 divergence in Test 1.
  4. S11: Check actual terminal D register power (> LIT_THRESHOLD) at t = 12.0 tu in Test 2
          (and A power in zero control) so "held" is distinguished from "went dark".
  5. S12: Break down Test 3 directed_ctx low-push hops (< 0.05) on fresh seeds 201-210 by hop index.

Strictly read-only with respect to locked scripts, results.json, and all git repos.
Writes ONLY aux_audit_checks.json inside directed_seq_v2_1/.
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np

from seq_organism_v2_1 import (
    LIT_THRESHOLD,
    SeqConfigV21,
    SeqOrganismV21,
    make_cues_and_actions,
)

OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1")


def check_n4_full_iti(cfg: SeqConfigV21) -> dict:
    """Simulate a full 5,500-step (55.0 tu) quiet ITI (both unforced and suppressed) on dev seeds 101-105."""
    rows = []
    for seed in [101, 102, 103, 104, 105]:
        cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
        org = SeqOrganismV21(acts, seed=seed, cfg=cfg)
        for _ in range(4):
            org.run_iti()
            for idx in range(4):
                org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)

        org.set_pacemaker_phase(0.05)
        org.run_gap(steps=80, pm_active=False)
        org_sup = org.clone()

        f_before = org.fast_vec.copy()
        s_before = org.slow_bell.copy()

        # Case A: Unforced 5,500 steps (excitability_offset = 0)
        w = org.run_window(
            5500,
            cue=None,
            sensory_hidden_scale=0.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=0.0,
            seq_scale=0.0,
            pm_active=False,
            pm_gate_mode=1,
            bell_hold=False,
            power_every=10,
        )
        unforced_max_pow = float(w["max_reg_l2_norm"]) ** 2
        unforced_ign_samples = int(np.sum(w["power"] > LIT_THRESHOLD))

        # Case B: Suppressed 5,500 steps (excitability_offset = -clear_depth, matching run_gap)
        off_sup = np.zeros(org_sup.body.n_units, dtype=np.float64)
        off_sup[: org_sup.body.width] = -cfg.clear_depth
        off_sup[org_sup.body.first_hidden :] = -cfg.clear_depth
        w_sup = org_sup.run_window(
            5500,
            excitability_offset=off_sup,
            sensory_hidden_scale=0.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=0.0,
            seq_scale=0.0,
            pm_active=False,
            pm_gate_mode=1,
            bell_hold=False,
            power_every=10,
        )
        sup_max_pow = float(w_sup["max_reg_l2_norm"]) ** 2
        sup_ign_samples = int(np.sum(w_sup["power"] > LIT_THRESHOLD))

        f_analytic = f_before * math.exp(-cfg.fast_decay * 55.0)
        s_analytic = s_before * math.exp(-cfg.slow_decay * 55.0)

        rows.append({
            "seed": seed,
            "lit_threshold": round(LIT_THRESHOLD, 6),
            "unforced_max_reg_power": round(unforced_max_pow, 6),
            "unforced_any_ignition": bool(unforced_max_pow > LIT_THRESHOLD),
            "unforced_ignition_samples_of_550": unforced_ign_samples,
            "unforced_max_fast_after_55tu": round(float(np.max(np.abs(org.fast_vec))), 6),
            "unforced_max_slow_after_55tu": round(float(np.max(np.abs(org.slow_bell))), 6),
            "suppressed_max_reg_power": round(sup_max_pow, 6),
            "suppressed_any_ignition": bool(sup_max_pow > LIT_THRESHOLD),
            "suppressed_ignition_samples_of_550": sup_ign_samples,
            "suppressed_max_abs_diff_fast_vs_analytic": round(float(np.max(np.abs(org_sup.fast_vec - f_analytic))), 8),
            "suppressed_max_abs_diff_slow_vs_analytic": round(float(np.max(np.abs(org_sup.slow_bell - s_analytic))), 8),
        })
    return {
        "steps_simulated": 5500,
        "duration_tu": 55.0,
        "seeds": [101, 102, 103, 104, 105],
        "unforced_any_ignition_any_seed": any(r["unforced_any_ignition"] for r in rows),
        "unforced_max_reg_power_across_seeds": max(r["unforced_max_reg_power"] for r in rows),
        "suppressed_any_ignition_any_seed": any(r["suppressed_any_ignition"] for r in rows),
        "suppressed_max_reg_power_across_seeds": max(r["suppressed_max_reg_power"] for r in rows),
        "suppressed_max_abs_diff_fast_vs_analytic": max(r["suppressed_max_abs_diff_fast_vs_analytic"] for r in rows),
        "suppressed_max_abs_diff_slow_vs_analytic": max(r["suppressed_max_abs_diff_slow_vs_analytic"] for r in rows),
        "per_seed": rows,
    }


def check_s1_target_to_trace_cosine(cfg: SeqConfigV21) -> dict:
    """Measure |<w_hat_A(end of tune), f_hat_A(start of B tune)>| on dev seeds 101-105 (episode 16)."""
    cos_btune, cos_rec, per_seed = [], [], []
    for seed in [101, 102, 103, 104, 105]:
        cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
        org = SeqOrganismV21(acts, seed=seed, cfg=cfg)
        for _ in range(15):
            org.run_iti()
            for idx in range(4):
                org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)

        org.run_iti()
        mask = np.ones(cfg.width, dtype=bool)
        org.set_pacemaker_phase(0.05)
        org.run_gap(pm_active=True)
        org.run_window(
            cfg.race_steps, cue=cues[0], cue_mask=mask,
            sensory_hidden_scale=1.0, sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0, hidden_from_mouth_scale=0.0,
            feedforward_gain=cfg.feedforward_gain, seq_scale=cfg.seq_scale,
            pm_active=True, pm_gate_mode=1, bell_hold=False,
        )
        winner = int(np.argmax(org.register_powers()))
        org.run_window(
            cfg.tune_steps, cue=cues[0], cue_mask=mask,
            sensory_hidden_scale=1.0, sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0, hidden_from_mouth_scale=0.0,
            feedforward_gain=cfg.feedforward_gain, key_plasticity=cfg.key_plasticity,
            seq_scale=cfg.seq_scale, seq_plasticity=cfg.seq_plasticity,
            pm_active=True, pm_gate_mode=1, bell_hold=False,
        )
        u_idx = org.body.register_units(winner)
        w_tune = org.state[u_idx].copy()
        w_tune_hat = w_tune / (np.linalg.norm(w_tune) + 1e-18)
        f_tune = org.fast_vec[winner].copy()
        f_tune_hat = f_tune / (np.linalg.norm(f_tune) + 1e-18)

        org.run_window(
            cfg.recall_steps, cue=cues[0], cue_mask=mask,
            sensory_hidden_scale=1.0, sensory_feedback_scale=1.0,
            mouth_from_hidden_scale=1.0, hidden_from_mouth_scale=1.0,
            feedforward_gain=cfg.feedforward_gain, seq_scale=cfg.seq_scale,
            pm_active=True, pm_gate_mode=1, bell_hold=False,
        )
        f_rec = org.fast_vec[winner].copy()
        f_rec_hat = f_rec / (np.linalg.norm(f_rec) + 1e-18)

        org.ep_measure_and_write(cues[0], mask, acts[0], winner, seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=1)
        f_ep = org.fast_vec[winner].copy()
        f_ep_hat = f_ep / (np.linalg.norm(f_ep) + 1e-18)

        org.run_gap(pm_active=True)
        org.run_window(
            cfg.race_steps, cue=cues[1], cue_mask=mask,
            sensory_hidden_scale=1.0, sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0, hidden_from_mouth_scale=0.0,
            feedforward_gain=cfg.feedforward_gain, seq_scale=cfg.seq_scale,
            pm_active=True, pm_gate_mode=1, bell_hold=False,
        )
        f_bt = org.fast_vec[winner].copy()
        f_bt_norm = float(np.linalg.norm(f_bt))
        f_bt_hat = f_bt / (f_bt_norm + 1e-18)

        c_r = float(abs(np.vdot(w_tune_hat, f_rec_hat)))
        c_e = float(abs(np.vdot(w_tune_hat, f_ep_hat)))
        c_b = float(abs(np.vdot(w_tune_hat, f_bt_hat)))
        c_fb = float(abs(np.vdot(f_tune_hat, f_bt_hat)))
        cos_rec.append(c_r)
        cos_btune.append(c_b)
        per_seed.append({
            "seed": seed,
            "winner_A": winner,
            "abs_cos_w_tune_vs_f_recall": round(c_r, 6),
            "abs_cos_w_tune_vs_f_end_ep_minus": round(c_e, 6),
            "abs_cos_w_tune_vs_f_at_B_tune": round(c_b, 6),
            "abs_cos_f_tune_vs_f_at_B_tune": round(c_fb, 6),
            "f_norm_at_B_tune": round(f_bt_norm, 6),
        })
    return {
        "seeds": [101, 102, 103, 104, 105],
        "mean_abs_cos_w_tune_vs_f_at_B_tune": round(float(np.mean(cos_btune)), 6),
        "min_abs_cos_w_tune_vs_f_at_B_tune": round(float(np.min(cos_btune)), 6),
        "mean_abs_cos_w_tune_vs_f_recall": round(float(np.mean(cos_rec)), 6),
        "per_seed": per_seed,
    }


def check_s4_seed208_leaky01(cfg: SeqConfigV21) -> dict:
    """Diagnose why fresh seed 208 had leaky_0.01 end-to-end max|Delta C| = 0.073 in Test 1."""
    seed = 208
    cues, actions = make_cues_and_actions(seed, 4, 4, cfg.width)
    org_zero = SeqOrganismV21(actions, seed=seed, cfg=cfg)
    org_l01 = SeqOrganismV21(actions, seed=seed, cfg=cfg)
    diffs = []
    first_winner_mismatch = None
    for ep in range(18):
        org_zero.run_iti()
        org_l01.run_iti()
        for idx in range(4):
            rz = org_zero.present_cue(
                cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=idx, run_ep=True, seq_scale_broadcast=cfg.seq_scale,
                pm_gate_mode=1, pm_gate_floor=0.0,
            )
            rl = org_l01.present_cue(
                cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                target_action=idx, run_ep=True, seq_scale_broadcast=cfg.seq_scale,
                pm_gate_mode=1, pm_gate_floor=0.01,
            )
            c_diff = float(np.max(np.abs(org_l01.body.C - org_zero.body.C)))
            if rz["winner"] != rl["winner"] and first_winner_mismatch is None:
                first_winner_mismatch = {
                    "episode": ep,
                    "cue_idx": idx,
                    "winner_zero": rz["winner"],
                    "winner_leaky_0.01": rl["winner"],
                }
            diffs.append((ep, idx, rz["winner"], rl["winner"], round(c_diff, 6)))
    # Also compute U(1)-phase-invariant magnitude difference |C_l01| - |C_zero|
    mag_diff = float(np.max(np.abs(np.abs(org_l01.body.C) - np.abs(org_zero.body.C))))
    return {
        "seed": seed,
        "final_max_abs_C_diff": round(float(np.max(np.abs(org_l01.body.C - org_zero.body.C))), 6),
        "final_max_abs_C_magnitude_diff": round(mag_diff, 6),
        "first_winner_mismatch": first_winner_mismatch,
        "total_winner_mismatches": sum(1 for _, _, wz, wl, _ in diffs if wz != wl),
        "peak_ep_c_diff": max(d for _, _, _, _, d in diffs),
        "carving_stats_zero": dict(org_zero.carving_stats),
        "carving_stats_leaky_0.01": dict(org_l01.carving_stats),
    }


def check_s11_and_s12_fresh(cfg: SeqConfigV21) -> dict:
    """S11 (terminal power lit vs dark at 12 tu in T2) + S12 (T3 directed_ctx low-push hop position breakdown)."""
    dir_p4, dir_no_trans, dir_lit, dir_dark = 0, 0, 0, 0
    z_tot, z_no_trans, z_lit, z_dark = 0, 0, 0, 0

    t3_hop_pos_total = {"hop1": 0, "hop2": 0, "hop3_plus": 0}
    t3_hop_pos_low = {"hop1": 0, "hop2": 0, "hop3_plus": 0}

    for seed in range(201, 211):
        # T2 S11
        cues, actions = make_cues_and_actions(seed, 4, 4, cfg.width)
        org = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        for _ in range(16):
            org.run_iti()
            for idx in range(4):
                org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        prng = np.random.default_rng(seed + 80000)
        ppm = np.random.default_rng(seed + 180000)
        homes = [
            org.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
            for i in range(4)
        ]
        erng = np.random.default_rng(seed + 85000)
        pmr = np.random.default_rng(seed + 185000)
        for _ in range(10):
            out = org.free_roll(
                cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68, rng=erng, pm_rng=pmr,
            )
            if len(out["sequence"]) >= 4 and out["sequence"][:4] == homes:
                dir_p4 += 1
                if len(out["sequence"]) == 4:
                    dir_no_trans += 1
                    if float(out["power_traj"][-1, homes[3]]) > LIT_THRESHOLD:
                        dir_lit += 1
                    else:
                        dir_dark += 1

        erng_z = np.random.default_rng(seed + 85000)
        pmr_z = np.random.default_rng(seed + 185000)
        W_zero = np.zeros_like(org.W_seq_c)
        for _ in range(10):
            out = org.free_roll(
                cues[0], cue_steps=180, roll_steps=1200, seq_scale=0.0, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, W_seq_c_override=W_zero,
                mouth_coherence_thresh=0.68, rng=erng_z, pm_rng=pmr_z,
            )
            z_tot += 1
            if out["sequence"] == [homes[0]]:
                z_no_trans += 1
                if float(out["power_traj"][-1, homes[0]]) > LIT_THRESHOLD:
                    z_lit += 1
                else:
                    z_dark += 1

        # T3 S12
        cues3, acts3 = make_cues_and_actions(seed + 500, 5, 5, cfg.width)
        org3 = SeqOrganismV21(acts3, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for _ in range(16):
            branches = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                branches = branches[::-1]
            for br in branches:
                org3.run_iti()
                for idx in br:
                    org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        erng3 = np.random.default_rng(seed + 95000)
        pmr3 = np.random.default_rng(seed + 195000)
        for _ in range(10):
            for cue_i in (0, 1):
                o = org3.free_roll(
                    cues3[cue_i], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                    mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68, rng=erng3, pm_rng=pmr3,
                )
                for h_i, hl in enumerate(o["hop_logs"]):
                    key = "hop1" if h_i == 0 else ("hop2" if h_i == 1 else "hop3_plus")
                    t3_hop_pos_total[key] += 1
                    if hl["int_seq_push_to"] < 0.05:
                        t3_hop_pos_low[key] += 1

    return {
        "s11_terminal_power_lit_vs_dark_at_12tu": {
            "seeds": list(range(201, 211)),
            "directed_p4_rollouts": dir_p4,
            "directed_no_further_transition": dir_no_trans,
            "directed_still_lit_at_12tu": dir_lit,
            "directed_went_dark_at_12tu": dir_dark,
            "directed_still_lit_frac_given_p4": round(dir_lit / dir_p4, 4) if dir_p4 else 0.0,
            "zero_total_rollouts": z_tot,
            "zero_no_further_transition": z_no_trans,
            "zero_still_lit_at_12tu": z_lit,
            "zero_went_dark_at_12tu": z_dark,
            "zero_still_lit_frac": round(z_lit / z_tot, 4) if z_tot else 0.0,
        },
        "s12_t3_directed_ctx_low_push_hop_breakdown": {
            "seeds": list(range(201, 211)),
            "total_hops_by_position": t3_hop_pos_total,
            "low_push_lt_0_05_by_position": t3_hop_pos_low,
            "low_push_frac_by_position": {
                k: round(t3_hop_pos_low[k] / t3_hop_pos_total[k], 4) if t3_hop_pos_total[k] else 0.0
                for k in t3_hop_pos_total
            },
        },
    }


def main():
    t0 = time.time()
    cfg = SeqConfigV21()
    s11_s12 = check_s11_and_s12_fresh(cfg)
    out = {
        "description": "Read-only auxiliary audit checks for Opus 5.5 v2.1 review (N4, S1, S4, S11, S12). Does not modify locked code or results.json.",
        "n4_full_5500_step_iti_check": check_n4_full_iti(cfg),
        "s1_target_to_trace_cosine_check": check_s1_target_to_trace_cosine(cfg),
        "s4_seed208_leaky01_diagnosis": check_s4_seed208_leaky01(cfg),
        **s11_s12,
        "runtime_seconds": round(time.time() - t0, 3),
    }
    p = OUT_DIR / "aux_audit_checks.json"
    p.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
