"""
Fast Phase 1 Diagnostic 4 (DEV seeds 101-105 ONLY):
Compare genuinely intrinsic hidden-substrate homeostatic clearing mechanisms on unforced ITIs:
  - M1: Simple 1-ODE continuous global E-I homeostat (refrac_mode=3, thresh=0.0):
        dI/dt = alpha * tot_ind * (1 - I) - beta * (1 - tot_ind) * I, exc -= k * I
        (Zero cycle-period tuning! Completely ITI-duration invariant!)
  - M2: Thresholded 1-ODE global E-I homeostat (refrac_mode=3, thresh > 0)
  - M3: Smooth 2-ODE FHN bistable homeostat (refrac_mode=4) with T_charge > 65 tu & T_quiet = 125 tu
        (check BOTH fixed 200-tu cycle AND variable ITI robustness!)
  - M4: Mild tonic inhibitory bias (k=0.6..1.2) during unforced activity — measure exact EP gradient error
        active vs frozen AND T2/T3/T4 performance!
"""
from __future__ import annotations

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

from seq_organism_v2_3 import (
    SeqConfigV23,
    SeqOrganismV23,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
MOUTH_COH_THRESH = 0.68


def score_t2_slice(out, homes, targets, max_samples):
    ms_c = min(max_samples, len(out["power_traj"]))
    p = out["power_traj"][:ms_c]
    ma = out["mouth_actions"][:ms_c]
    ms = out["mouth_scores"][:ms_c]
    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    return (rseq == homes) and (mseq == targets) and (dm == targets)


def eval_t2_fast(label, cfg, *, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18, n_rollouts=10):
    j75s, j12s, jpgs, das, fwds, dcs, ep_rel_errs, litfs, r_eps, r_rolls = [], [], [], [], [], [], [], [], [], []
    distinct = 0
    for seed in DEV_SEEDS:
        cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
        targets = [0, 1, 2, 3]
        org = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        org_z = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        lf = []
        for _ in range(16):
            inf = org.run_iti_continuous(
                iti_tu=55.0, suppressed=False, wait_encode_window=True,
                encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale,
            )
            org_z.run_iti_continuous(
                iti_tu=55.0, suppressed=False, wait_encode_window=True,
                encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0,
            )
            lf.append(inf["lit_frac"])
            for i in range(4):
                org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=True)
                org_z.present_cue(cues[i], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=True)
        dcs.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
        r_eps.append(org.carving_stats["max_refrac_inh_during_ep"])
        litfs.append(float(np.mean(lf)))

        # Measure exact EP gradient relative Frobenius error: active vs frozen during EP right after cue 3
        cl_act = org.clone(); cl_frz = org.clone()
        mask = np.ones(cfg.width, dtype=bool)
        reg3 = int(np.argmax(cl_act.register_powers()))
        g_act, _, _ = cl_act.ep_measure(cues[3], mask, acts[3], reg3, refrac_freeze_override=False, rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000))
        g_frz, _, _ = cl_frz.ep_measure(cues[3], mask, acts[3], reg3, refrac_freeze_override=True, rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000))
        ep_rel_errs.append(float(np.linalg.norm(g_act - g_frz) / (np.linalg.norm(g_frz) + 1e-12)))

        cl_p = org.clone(); cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
        prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
        homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
        if len(set(homes)) == 4:
            distinct += 1
        W = org.W_seq_c
        fwds.append(float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])])))
        das.append(float(np.linalg.norm(W[homes[0], :, homes[3], :])))

        cl_e = org.clone()
        erng = np.random.default_rng(seed + 85000); pmr = np.random.default_rng(seed + 185000)
        s75, s12, spg, rrs = [], [], [], []
        for _ in range(n_rollouts):
            o = cl_e.free_roll(
                cues[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=False, continuous_clock=True, rng=erng, pm_rng=pmr,
            )
            s75.append(score_t2_slice(o, homes, targets, 376))
            s12.append(score_t2_slice(o, homes, targets, 601))
            fgs = o["first_gate_open_sample"]
            spg.append(score_t2_slice(o, homes, targets, (fgs + 375) if fgs >= 0 else 376))
            rrs.append(o["roll_max_refrac_inh"])
        j75s.append(float(np.mean(s75))); j12s.append(float(np.mean(s12))); jpgs.append(float(np.mean(spg)))
        r_rolls.append(max(rrs))

    print(
        f"  {label:32s} | dist={distinct}/5 dC={max(dcs):.5f} rEP={max(r_eps):.2f} epRel={np.mean(ep_rel_errs):.3f} rRoll={max(r_rolls):.2f} "
        f"| lit={np.mean(litfs):.3f} D->A={np.mean(das):.4f} fwd={np.mean(fwds):.3f} "
        f"| J7.5={np.mean(j75s):.3f} J12={np.mean(j12s):.3f} Jpg={np.mean(jpgs):.3f}"
    )


def main():
    t0 = time.time()
    print("=== M1: SIMPLE 1-ODE GLOBAL E-I HOMEOSTAT (refrac_mode=3, ZERO period tuning!) ===")
    for chg, dec, strn, thr in [
        # Continuous (thresh=0.0): slow global E-I pool
        (0.04, 0.04, 1.2, 0.00),
        (0.05, 0.03, 1.5, 0.00),
        (0.08, 0.02, 1.5, 0.00),
        # Thresholded 1-ODE (thresh > 0): zero inhibition during short rollouts, mild/strong during long ITI
        (0.04, 0.02, 2.0, 0.50),
        (0.04, 0.015, 2.5, 0.55),
        (0.03, 0.015, 3.0, 0.60),
        (0.05, 0.012, 2.0, 0.65),
        # Check freeze_in_ep=True vs False on one strong global E-I homeostat
    ]:
        lbl = f"G1(a{chg:.2f},b{dec:.3f},k{strn:.1f},th{thr:.2f})"
        cfg = SeqConfigV23(
            pm_mu=25.0, pm_half_cycle_steps=10000,
            refrac_mode=3, refrac_charge=chg, refrac_decay=dec,
            refrac_strength=strn, refrac_thresh=thr,
        )
        eval_t2_fast(lbl, cfg)

    print("\n=== M2: FHN BISTABLE GLOBAL HOMEOSTAT (refrac_mode=4) WITH LONGER CHARGE & QUIET ===")
    for au, bu, uon, uoff, kv in [
        (0.016, 0.012, 0.78, 0.15, 3.0),   # T_on(from .15)=84tu (>60!), T_quiet=137tu
        (0.018, 0.013, 0.80, 0.14, 3.0),   # T_on(from .14)=81tu, T_quiet=134tu
        (0.020, 0.014, 0.82, 0.14, 2.0),   # T_on(from .14)=78tu, T_quiet=126tu
    ]:
        lbl = f"FHN(a{au:.3f},b{bu:.3f},on{uon:.2f},k{kv:.0f})"
        cfg = SeqConfigV23(
            pm_mu=25.0, pm_half_cycle_steps=10000,
            refrac_mode=4, refrac_charge=au, refrac_decay=bu,
            refrac_strength=kv, refrac_thresh=uon, refrac_off_thresh=uoff, refrac_tau_v=0.10,
        )
        eval_t2_fast(lbl, cfg)

    print(f"\nDone in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
