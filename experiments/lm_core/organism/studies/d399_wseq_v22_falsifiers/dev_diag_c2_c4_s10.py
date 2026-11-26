"""
Focused dev diagnostic (101-105 ONLY) for:
  1. C2a (40 tu PM, zero teleports) vs C2b (170 tu episode-scale PM, zero teleports) on T1 EP + T2/T3/T4
  2. C3 (unforced ITI) & C4 (intrinsic PM rest-trough vs local homeostatic adaptation, zero external -8 ITI)
  3. S10 accept_bar=0.65 familiar-cue key_match verification on dev 101-105
  4. Origin of the 0.029 reverse edge in T2 (S2 check)
"""
from __future__ import annotations

import math
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np
from seq_organism_v2_2 import (
    DT,
    LIT_THRESHOLD,
    SeqConfigV22,
    SeqOrganismV22,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
    org_keys,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
MOUTH_COH_THRESH = 0.68


def score_chain(out, homes, targets, max_samples=None):
    if max_samples is None:
        rseq, mseq, dm = out["sequence"], out["mouth_sequence"], out["dwell_spoken_actions"]
    else:
        p = out["power_traj"][:max_samples]
        ma = out["mouth_actions"][:max_samples]
        ms = out["mouth_scores"][:max_samples]
        rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
        mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02)
        dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    re = (rseq == homes)
    me = (mseq == targets)
    dme = (dm == targets)
    return {"reg_exact": re, "mouth_exact": me, "joint_exact": (re and me and dme)}


def free_roll_prompt_release(org, cue, *, cue_steps=180, roll_steps=1200, seq_scale=None, ctx_gain=0.0,
                             mouth_from_hidden_scale=2.4, clear_state=False, continuous_clock=True,
                             rng=None, pm_rng=None):
    """Same as org.free_roll, except when continuous_clock=True waits for gate-opening angle pi + asin(thresh) - cue_steps*turn."""
    cfg = org.cfg
    seq_scale = cfg.seq_scale if seq_scale is None else seq_scale
    turn = 2.0 * math.pi / org.pacemaker.cycle_steps
    gate_open_angle = math.pi + math.asin(cfg.pm_gate_thresh)
    start_angle = gate_open_angle - (cue_steps + 10) * turn
    org.run_gap(steps=100, rng=rng, pm_rng=pm_rng, pm_active=True)
    org.wait_for_pacemaker_window(
        max(0.0, start_angle - 0.03),
        start_angle + 0.05,
        suppressed=True,
        seq_scale=0.0,
        chunk_steps=5,
        rng=rng,
        pm_rng=pm_rng,
    )
    mask = np.ones(cfg.width, dtype=bool)
    w_cue = org.run_window(
        cue_steps, cue=cue, cue_mask=mask,
        sensory_hidden_scale=1.0, sensory_feedback_scale=0.0,
        mouth_from_hidden_scale=mouth_from_hidden_scale, hidden_from_mouth_scale=0.0,
        feedforward_gain=cfg.feedforward_gain, seq_scale=seq_scale, ctx_gain=ctx_gain,
        fat_charge=0.0, fat_decay=cfg.fat_decay, fat_inh=0.0, fat_rel_thresh=0.0,
        pm_active=True, pm_gate_mode=1, bell_hold=cfg.bell_hold, power_every=2, rng=rng, pm_rng=pm_rng,
    )
    init_powers = org.register_powers()
    init_mouth = org.state[org.body.mouth].copy()
    w_roll = org.run_window(
        roll_steps, cue=None,
        sensory_hidden_scale=0.0, sensory_feedback_scale=0.0,
        mouth_from_hidden_scale=mouth_from_hidden_scale, hidden_from_mouth_scale=0.0,
        feedforward_gain=0.0, seq_scale=seq_scale, ctx_gain=ctx_gain,
        pm_active=True, pm_gate_mode=1, bell_hold=cfg.bell_hold, power_every=2, rng=rng, pm_rng=pm_rng,
    )
    full_pow = np.vstack([init_powers[None, :], w_roll["power"]])
    full_mouth = np.vstack([init_mouth[None, :], w_roll["mouth"]])
    rseq, rdwells, rspans = extract_lit_sequence_with_spans(full_pow, min_dwell_samples=3, dt_per_sample=0.02)
    ma, ms = np.angle(full_mouth), None
    from seq_organism_v2_2 import score_mouth_trajectory
    ma, ms = score_mouth_trajectory(full_mouth, org.action_codes)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    return {
        "power_traj": full_pow, "mouth_actions": ma, "mouth_scores": ms,
        "sequence": rseq, "mouth_sequence": mseq, "dwell_spoken_actions": dm,
        "cue_max_gate": w_cue["max_gate"], "roll_max_gate": w_roll["max_gate"],
    }


def check_c2_c4_and_ep():
    print("=== 1. Continuous-Clock T1 EP + T2 Check (DEV 101-105) ===")
    configs = [
        ("C0_scaffold", SeqConfigV22(), "analytic", False, True, False),
        ("C2a_cont_sup_40tu", SeqConfigV22(pm_half_cycle_steps=2000), "cont_sup", True, False, True),
        ("C2b_cont_sup_170tu", SeqConfigV22(pm_half_cycle_steps=8500), "cont_sup", True, False, True),
        ("C3a_cont_unforced_40tu", SeqConfigV22(pm_half_cycle_steps=2000), "cont_unforced", True, False, True),
        ("C3b_cont_unforced_170tu", SeqConfigV22(pm_half_cycle_steps=8500), "cont_unforced", True, False, True),
        # C4a: Pacemaker-gated intrinsic rest trough [4.4, 6.22] of 170 tu cycle (g_roll free roll runs [3.3, 4.4] = 29.7 tu!)
        # Wait: 4.4 to 6.22 is 1.82 rad = 49.2 tu of intrinsic pacemaker quiet trough (ZERO external -8 ITI!)
        ("C4a_pm_trough_170tu", SeqConfigV22(pm_half_cycle_steps=8500, pm_quiet_inh_strength=8.0, pm_quiet_phase_lo=4.35, pm_quiet_phase_hi=6.22), "cont_unforced", True, False, True),
        # C4b: Faster local adaptation with higher threshold so 12tu free roll is safe, but 55tu ITI quenches!
        ("C4b_local_adapt_170tu", SeqConfigV22(pm_half_cycle_steps=8500, adapt_charge=0.22, adapt_decay=0.05, adapt_strength=4.5, adapt_thresh=0.72), "cont_unforced", True, False, True),
    ]
    for label, cfg, iti_mode, cclock, clr, prompt_rel in configs:
        max_g_all, ep_dC_all, cue_g_all, fwd_all, da_all, j75_all, j12_all, lit_all, tele_all = [], [], [], [], [], [], [], [], []
        for seed in DEV_SEEDS:
            cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
            org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
            org_z = SeqOrganismV22(acts, seed=seed, cfg=cfg)
            mg = 0.0
            lfracs = []
            for ep in range(16):
                if iti_mode == "analytic":
                    org.run_iti()
                    org_z.run_iti()
                else:
                    sup = (iti_mode == "cont_sup")
                    info = org.run_iti_continuous(suppressed=sup, wait_encode_window=True, seq_scale=0.0)
                    org_z.run_iti_continuous(suppressed=sup, wait_encode_window=True, seq_scale=0.0)
                    lfracs.append(info["lit_frac"])
                for i in range(4):
                    r = org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=cclock)
                    org_z.present_cue(cues[i], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=cclock)
                    mg = max(mg, r["max_gate_during_encode_ep"])
            max_g_all.append(mg)
            ep_dC_all.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
            tele_all.append(org.carving_stats["phase_teleports"])
            lit_all.append(float(np.mean(lfracs)) if lfracs else 0.0)

            cl_p = org.clone()
            prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
            homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
            W = org.W_seq_c
            fwd_all.append(float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])])))
            da_all.append(float(np.linalg.norm(W[homes[0], :, homes[3], :])))

            cl_e = org.clone()
            erng = np.random.default_rng(seed + 85000); pmr = np.random.default_rng(seed + 185000)
            s75, s12, cg = [], [], []
            for _ in range(10):
                if prompt_rel:
                    o = free_roll_prompt_release(cl_e, cues[0], rng=erng, pm_rng=pmr)
                else:
                    o = cl_e.free_roll(cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                                       mouth_from_hidden_scale=cfg.mouth_free_gain, clear_state=clr, continuous_clock=cclock,
                                       rng=erng, pm_rng=pmr)
                s12.append(score_chain(o, homes, [0, 1, 2, 3])["joint_exact"])
                s75.append(score_chain(o, homes, [0, 1, 2, 3], 376)["joint_exact"])
                cg.append(o["cue_max_gate"])
            j75_all.append(float(np.mean(s75)))
            j12_all.append(float(np.mean(s12)))
            cue_g_all.append(max(cg))
        print(
            f"  {label:25s} | tele={int(np.mean(tele_all)):3d} max_g={max(max_g_all):.3f} e2e_dC={np.mean(ep_dC_all):.4f} "
            f"cue_g={max(cue_g_all):.3f} iti_lit={np.mean(lit_all):.3f} | fwd={np.mean(fwd_all):.3f} D->A={np.mean(da_all):.3f} "
            f"| J7.5={np.mean(j75_all):.3f} J12={np.mean(j12_all):.3f}"
        )


def check_s10_and_rev_edge():
    print("\n=== 2. S10 accept_bar=0.65 familiar-cue check (DEV 101-105) ===")
    for abar in [0.50, 0.65]:
        cfg = SeqConfigV22(fix_rerace_match_retry=True, accept_bar=abar)
        min_fam_match = 1.0
        extra_carves = 0
        for seed in DEV_SEEDS:
            cues, acts = make_cues_and_actions(seed + 500, 5, 5, cfg.width)
            org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
            ord_rng = np.random.default_rng(seed + 90500)
            for ep in range(16):
                brs = [(0, 2, 3), (1, 2, 4)]
                if ord_rng.random() < 0.5:
                    brs = brs[::-1]
                for br in brs:
                    org.run_iti()
                    for idx in br:
                        r = org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
                        if ep >= 1:
                            m = org_keys.key_match(org.body.C, org.body.register_units(r["winner"]), cfg.width, cues[idx], np.ones(cfg.width, dtype=bool))
                            min_fam_match = min(min_fam_match, m)
            extra_carves += max(0, org.carving_stats["carved_new_count"] - 5)
        print(f"  accept_bar={abar:.2f} | min_familiar_key_match(ep>=1)={min_fam_match:.4f} | extra_carves_over_5={extra_carves}")

    print("\n=== 3. Origin of 0.029 reverse edge on DEV seed 101 (S2) ===")
    cfg = SeqConfigV22(clear_mouth_in_gap=True)
    cues, acts = make_cues_and_actions(101, 4, 4, cfg.width)
    org = SeqOrganismV22(acts, seed=101, cfg=cfg)
    for ep in range(16):
        org.run_iti()
        winners = []
        for i in range(4):
            r = org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True)
            winners.append(r["winner"])
        if ep in (0, 1, 2, 5, 15):
            W = org.W_seq_c
            revs = [round(float(np.linalg.norm(W[a, :, b, :])), 4) for a, b in zip(winners[:-1], winners[1:])]
            print(f"  ep={ep:2d} winners={winners} rev_norms={revs}")


if __name__ == "__main__":
    t0 = time.time()
    check_c2_c4_and_ep()
    check_s10_and_rev_edge()
    print(f"\nDone in {time.time() - t0:.1f}s")
