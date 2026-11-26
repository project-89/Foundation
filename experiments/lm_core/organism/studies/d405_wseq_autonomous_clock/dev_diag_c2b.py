"""
Phase 1 Diagnostic 1 (DEV seeds 101-105 ONLY):
Dissect the exact physics of d399 C2b's -23 pp post-gate deficit on the 200-tu continuous clock.
Isolates:
  1. Training vs Evaluation (2x2 cross-eval of C0 vs C2b)
  2. Rollout failure-mode anatomy (reg_exact, reg_prefix4, mouth_exact, dmouth_exact, first_gate_open_tu,
     gate flicker count, A-extinction during closed-gate wait, late post-D hops)
  3. Factorial ablation of (pm_half_cycle_steps, pm_gate_thresh, pm_gate_width, pm_noise, prompt_release)
  4. Within-register eigenvalues & resting power during unforced ITI (setup for intrinsic refractory clearing)
"""
from __future__ import annotations

import math
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np

# Read-only import of d399 seq_organism_v2_2 for pure diagnostics
_D399_DIR = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d399_wseq_v22_falsifiers"
if _D399_DIR not in sys.path:
    sys.path.insert(0, _D399_DIR)

from seq_organism_v2_2 import (
    DT,
    LIT_THRESHOLD,
    SeqConfigV22,
    SeqOrganismV22,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
MOUTH_COH_THRESH = 0.68


def score_slice(out, homes, targets, max_samples):
    ms_c = min(max_samples, len(out["power_traj"]))
    p = out["power_traj"][:ms_c]
    ma = out["mouth_actions"][:ms_c]
    ms = out["mouth_scores"][:ms_c]
    rseq, rdwells, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    re = (rseq == homes)
    me = (mseq == targets)
    dme = (dm == targets)
    p4 = (len(rseq) >= 4 and rseq[:4] == homes)
    return {
        "reg_exact": re, "reg_p4": p4, "mouth_exact": me, "dmouth_exact": dme,
        "joint_exact": (re and me and dme), "rseq": rseq, "mseq": mseq, "dm": dm, "rdwells": rdwells,
    }


def eval_rollouts(org, cue0, homes, targets, *, cclock, clear_state, n_rollouts=10, roll_steps=1600, seed=101):
    cl = org.clone()
    erng = np.random.default_rng(seed + 85000)
    pmr = np.random.default_rng(seed + 185000)
    j75, j12, jpg, r12, rp4_12, m12, jpg_r, jpg_p4, jpg_m, jpg_dm = [], [], [], [], [], [], [], [], [], []
    open_tus, ramp_tus, flickers, cue_gs = [], [], [], []
    fail_examples = []
    for r_i in range(n_rollouts):
        o = cl.free_roll(
            cue0, cue_steps=180, roll_steps=roll_steps, seq_scale=org.cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=org.cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=clear_state, continuous_clock=cclock, rng=erng, pm_rng=pmr,
        )
        s75 = score_slice(o, homes, targets, 376)
        s12 = score_slice(o, homes, targets, 601)
        fgs = o["first_gate_open_sample"]
        pg_s = (fgs + 375) if fgs >= 0 else 376
        spg = score_slice(o, homes, targets, pg_s)

        j75.append(s75["joint_exact"])
        j12.append(s12["joint_exact"])
        jpg.append(spg["joint_exact"])
        r12.append(s12["reg_exact"])
        rp4_12.append(s12["reg_p4"])
        m12.append(s12["mouth_exact"])
        jpg_r.append(spg["reg_exact"])
        jpg_p4.append(spg["reg_p4"])
        jpg_m.append(spg["mouth_exact"])
        jpg_dm.append(spg["dmouth_exact"])
        cue_gs.append(o["cue_max_gate"])

        g = o["gate_traj"][:, 0]
        if o["first_gate_open_tu"] >= 0:
            open_tus.append(o["first_gate_open_tu"])
        idx_gt0 = np.where(g > 0.0)[0]
        idx_eq1 = np.where(g >= 0.999)[0]
        if len(idx_gt0) and len(idx_eq1):
            ramp_tus.append(float((idx_eq1[0] - idx_gt0[0]) * 0.02))
        # Count gate crossings of 0.5 (flickers)
        above = (g >= 0.5).astype(np.int32)
        fl = int(np.sum(np.abs(np.diff(above))))
        flickers.append(fl)

        if not spg["joint_exact"] and len(fail_examples) < 3:
            fail_examples.append((
                seed, r_i, round(o["first_gate_open_tu"], 2), fl,
                spg["rseq"], homes, spg["mseq"], spg["dm"],
                [round(d, 2) for d in spg["rdwells"]],
            ))
    return {
        "j75": float(np.mean(j75)), "j12": float(np.mean(j12)), "jpg": float(np.mean(jpg)),
        "r12": float(np.mean(r12)), "rp4_12": float(np.mean(rp4_12)), "m12": float(np.mean(m12)),
        "jpg_r": float(np.mean(jpg_r)), "jpg_p4": float(np.mean(jpg_p4)),
        "jpg_m": float(np.mean(jpg_m)), "jpg_dm": float(np.mean(jpg_dm)),
        "open_tu_mean": float(np.mean(open_tus)) if open_tus else -1.0,
        "open_tu_sd": float(np.std(open_tus)) if open_tus else 0.0,
        "open_tu_max": float(np.max(open_tus)) if open_tus else -1.0,
        "ramp_tu": float(np.mean(ramp_tus)) if ramp_tus else -1.0,
        "flickers": float(np.mean(flickers)),
        "max_cue_g": float(max(cue_gs)),
        "fails": fail_examples,
    }


def train_t2(seed, cfg, iti_mode, cclock, enc_lo=0.0, enc_hi=0.12):
    cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
    targets = [0, 1, 2, 3]
    org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
    org_z = SeqOrganismV22(acts, seed=seed, cfg=cfg)
    mg = 0.0
    for _ in range(16):
        if iti_mode == "analytic":
            org.run_iti(); org_z.run_iti()
        else:
            sup = (iti_mode == "cont_sup")
            org.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi)
            org_z.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi)
        for i in range(4):
            r = org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=cclock)
            org_z.present_cue(cues[i], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=cclock)
            mg = max(mg, r["max_gate_during_encode_ep"])
    dC = float(np.max(np.abs(org.body.C - org_z.body.C)))
    cl_p = org.clone()
    prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
    homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
    return org, cues, homes, targets, mg, dC


def main():
    t0 = time.time()
    print("=== 1. 2x2 CROSS-EVALUATION: C0 vs C2b (DEV 101-105) ===")
    cfg_c0 = SeqConfigV22()
    cfg_c2b = SeqConfigV22(pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.03)
    cross = {k: [] for k in ("C0_tr_C0_ev", "C0_tr_C2b_ev", "C2b_tr_C0_ev", "C2b_tr_C2b_ev")}
    c2b_fails = []
    for seed in DEV_SEEDS:
        org0, cues, h0, targets, mg0, dC0 = train_t2(seed, cfg_c0, "analytic", False)
        org2, _, h2, _, mg2, dC2 = train_t2(seed, cfg_c2b, "cont_sup", True, 0.0, 0.12)
        cross["C0_tr_C0_ev"].append(eval_rollouts(org0, cues[0], h0, targets, cclock=False, clear_state=True, seed=seed))
        cross["C2b_tr_C2b_ev"].append(eval_rollouts(org2, cues[0], h2, targets, cclock=True, clear_state=False, seed=seed))
        # Cross: swap pacemaker/gate config on clone
        cl0_as_2 = org0.clone()
        cl0_as_2.cfg = cfg_c2b
        cl0_as_2.pacemaker = org2.pacemaker
        cross["C0_tr_C2b_ev"].append(eval_rollouts(cl0_as_2, cues[0], h0, targets, cclock=True, clear_state=False, seed=seed))
        cl2_as_0 = org2.clone()
        cl2_as_0.cfg = cfg_c0
        cl2_as_0.pacemaker = org0.pacemaker
        cross["C2b_tr_C0_ev"].append(eval_rollouts(cl2_as_0, cues[0], h2, targets, cclock=False, clear_state=True, seed=seed))
        c2b_fails.extend(cross["C2b_tr_C2b_ev"][-1]["fails"])

    for k, rows in cross.items():
        print(
            f"  {k:15s} | J7.5={np.mean([r['j75'] for r in rows]):.3f} J12={np.mean([r['j12'] for r in rows]):.3f} "
            f"Jpg7.5={np.mean([r['jpg'] for r in rows]):.3f} (pg_R={np.mean([r['jpg_r'] for r in rows]):.3f} "
            f"pg_p4={np.mean([r['jpg_p4'] for r in rows]):.3f} pg_M={np.mean([r['jpg_m'] for r in rows]):.3f} "
            f"pg_dM={np.mean([r['jpg_dm'] for r in rows]):.3f}) | open={np.mean([r['open_tu_mean'] for r in rows]):.2f}±{np.mean([r['open_tu_sd'] for r in rows]):.2f} "
            f"(max={max([r['open_tu_max'] for r in rows]):.2f}) ramp={np.mean([r['ramp_tu'] for r in rows]):.2f} flk={np.mean([r['flickers'] for r in rows]):.2f}"
        )
    print("\n  Sample C2b Jpg7.5 failures (seed, roll_i, open_tu, flickers, rseq, homes, mseq, dm, rdwells):")
    for ex in c2b_fails[:8]:
        print("   ", ex)

    print("\n=== 2. FACTORIAL ABLATION OF 200-tu GATE PARAMS (DEV 101-105) ===")
    ablations = [
        # (label, half_cycle, thresh, width, pm_noise, enc_lo, enc_hi)
        ("40tu_ref(t=.16,w=.14,n=T)",       2000,  0.16,  0.14,  True,  0.00, 0.20),
        ("200tu_d399(t=.16,w=.03,n=T)",    10000,  0.16,  0.03,  True,  0.00, 0.12),
        ("200tu_d399_nonoise(t=.16,w=.03)",10000,  0.16,  0.03,  False, 0.00, 0.12),
        ("200tu_wide(t=.16,w=.14,n=T)",    10000,  0.16,  0.14,  True,  0.00, 0.12),
        ("200tu_scaled(t=.032,w=.028,n=T)",10000,  0.032, 0.028, True,  0.25, 0.40),
        ("200tu_scaled_nonoise(.032,.028)",10000,  0.032, 0.028, False, 0.25, 0.40),
        ("200tu_lowt_midw(t=.032,w=.06)",  10000,  0.032, 0.06,  True,  0.25, 0.40),
        ("200tu_lowt_wide(t=.032,w=.14)",  10000,  0.032, 0.14,  True,  0.25, 0.40),
        ("200tu_midt(t=.06,w=.03,n=T)",    10000,  0.06,  0.03,  True,  0.25, 0.40),
        ("200tu_midt_midw(t=.06,w=.06)",   10000,  0.06,  0.06,  True,  0.25, 0.40),
        ("200tu_t0_w03(t=.00,w=.03,n=T)",  10000,  0.00,  0.03,  True,  0.25, 0.40),
        ("200tu_t0_w06(t=.00,w=.06,n=T)",  10000,  0.00,  0.06,  True,  0.25, 0.40),
    ]
    for label, hc, th, wd, pmn, elo, ehi in ablations:
        cfg = SeqConfigV22(pm_half_cycle_steps=hc, pm_gate_thresh=th, pm_gate_width=wd, pm_noise=pmn)
        cclock = (hc >= 10000)
        iti_m = "cont_sup" if cclock else "analytic"
        clr = not cclock
        rows, mgs, dCs = [], [], []
        for seed in DEV_SEEDS:
            org, cues, homes, targets, mg, dC = train_t2(seed, cfg, iti_m, cclock, elo, ehi)
            mgs.append(mg); dCs.append(dC)
            rows.append(eval_rollouts(org, cues[0], homes, targets, cclock=cclock, clear_state=clr, seed=seed))
        print(
            f"  {label:32s} | max_g={max(mgs):.3f} dC={max(dCs):.5f} cue_g={max(r['max_cue_g'] for r in rows):.3f} "
            f"| J7.5={np.mean([r['j75'] for r in rows]):.3f} J12={np.mean([r['j12'] for r in rows]):.3f} "
            f"Jpg={np.mean([r['jpg'] for r in rows]):.3f} (R12={np.mean([r['r12'] for r in rows]):.3f} "
            f"M12={np.mean([r['m12'] for r in rows]):.3f}) | open={np.mean([r['open_tu_mean'] for r in rows]):.2f}±{np.mean([r['open_tu_sd'] for r in rows]):.2f} "
            f"flk={np.mean([r['flickers'] for r in rows]):.2f}"
        )

    print("\n=== 3. RESTING WITHIN-REGISTER EIGENVALUES & UNFORCED ITI POWER (DEV 101-105) ===")
    for seed in DEV_SEEDS:
        org0, cues, h0, _, _, _ = train_t2(seed, cfg_c0, "analytic", False)
        eigs = []
        for m in h0:
            u = org0.body.register_units(m)
            W_in = org0.body.C[np.ix_(u, u)]
            ev = np.linalg.eigvalsh(W_in)
            eigs.append(round(float(ev[-1]), 4))
        # Check resting power of D over 20 tu unforced after last cue
        cl = org0.clone()
        w = cl.run_window(2000, sensory_hidden_scale=0.0, sensory_feedback_scale=0.0, mouth_from_hidden_scale=0.0, hidden_from_mouth_scale=0.0, power_every=100)
        end_p = float(np.max(w["power"][-1]))
        print(f"  seed {seed} | homes={h0} | within_reg max_eig={eigs} | unforced 20tu end_max_pow={end_p:.3f}")

    print(f"\nDone in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
