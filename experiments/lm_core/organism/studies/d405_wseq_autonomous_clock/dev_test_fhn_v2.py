"""
Phase 1 Diagnostic 5 (DEV seeds 101-105 ONLY):
Test the non-latching smooth 2-ODE FHN global inhibitory homeostat (refrac_mode=4)
with exact analytically derived parameters (a_u=0.016, u_on=0.70, u_off=0.10, b_u in {0.017, 0.018, 0.019}):
  1. T2 unforced ITI (both seq_scale=0 and live seq_scale=26.0!)
  2. T3 (accept_bar=0.65) and T4 generalization
  3. Family A4: ZERO external -8 clamps ANYWHERE (A4a noITI+noFR; A4b ZERO ext -8 on T2/T3/T4)
  4. Honest robustness check: variable/mismatched clock periods (180 tu, 200 tu, 220 tu, 240 tu)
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


def count_cyclic_prefix_hops(seq, cycle):
    n = 0
    L = len(cycle)
    for k, val in enumerate(seq):
        if val == cycle[k % L]:
            n += 1
        else:
            break
    return max(0, n - 1)


def score_t2_slice(out, homes, targets, max_samples):
    ms_c = min(max_samples, len(out["power_traj"]))
    p = out["power_traj"][:ms_c]
    ma = out["mouth_actions"][:ms_c]
    ms = out["mouth_scores"][:ms_c]
    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    return (rseq == homes) and (mseq == targets) and (dm == targets)


def run_t2(label, cfg, *, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18, n_rollouts=10):
    j75s, j12s, jpgs, das, fwds, dcs, ep_errs, litfs, r_eps, r_rolls = [], [], [], [], [], [], [], [], [], []
    clamps = {"iti": 0, "precue": 0, "rerace": 0, "freeroll": 0}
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

        cl_act = org.clone(); cl_frz = org.clone()
        mask = np.ones(cfg.width, dtype=bool)
        reg3 = int(np.argmax(cl_act.register_powers()))
        g_act, _, _ = cl_act.ep_measure(cues[3], mask, acts[3], reg3, refrac_freeze_override=False, rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000))
        g_frz, _, _ = cl_frz.ep_measure(cues[3], mask, acts[3], reg3, refrac_freeze_override=True, rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000))
        ep_errs.append(float(np.linalg.norm(g_act - g_frz) / (np.linalg.norm(g_frz) + 1e-12)))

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
        clamps["iti"] += cl_e.clamp_stats["ext_clamp_steps_iti"]
        clamps["precue"] += cl_e.clamp_stats["ext_clamp_steps_precue"]
        clamps["rerace"] += cl_e.clamp_stats["ext_clamp_steps_rerace"]
        clamps["freeroll"] += cl_e.clamp_stats["ext_clamp_steps_freeroll"]

    print(
        f"  {label:30s} | dist={distinct}/5 dC={max(dcs):.5f} rEP={max(r_eps):.3f} epRel={max(ep_errs):.5f} rRoll={max(r_rolls):.2f} "
        f"| lit={np.mean(litfs):.3f} D->A={np.mean(das):.4f} fwd={np.mean(fwds):.3f} "
        f"| J7.5={np.mean(j75s):.3f} J12={np.mean(j12s):.3f} Jpg={np.mean(jpgs):.3f} "
        f"| clmp={clamps['iti']//5}/{clamps['precue']//5}/{clamps['rerace']//5}/{clamps['freeroll']//5}"
    )


def run_t3_t4(label, cfg, *, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18):
    t3_j, t3_dw, t3_dc, t3_lit, t3_xep, t3_rep, t3_rr = [], [], [], [], [], [], []
    t3_dist = 0
    for seed in DEV_SEEDS:
        cues, acts = make_cues_and_actions(seed + 500, 5, 5, cfg.width)
        org = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        org_z = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        lf = []
        for _ in range(16):
            brs = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                brs = brs[::-1]
            for br in brs:
                inf = org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale)
                org_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0)
                lf.append(inf["lit_frac"])
                for idx in br:
                    org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True, continuous_clock=True)
                    org_z.present_cue(cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=True)
        t3_dc.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
        t3_rep.append(org.carving_stats["max_refrac_inh_during_ep"])
        t3_lit.append(float(np.mean(lf)))
        cl_p = org.clone(); cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
        prng = np.random.default_rng(seed + 91000); ppm = np.random.default_rng(seed + 191000)
        h = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
        if len(set(h)) == 5:
            t3_dist += 1
        W = org.W_seq_c
        t3_xep.append(float(0.5 * (np.linalg.norm(W[h[1], :, h[3], :]) + np.linalg.norm(W[h[0], :, h[4], :]))))
        cl_e = org.clone()
        erng = np.random.default_rng(seed + 95000); pmr = np.random.default_rng(seed + 195000)
        js, dws, rrs = [], [], []
        for _ in range(10):
            for ci, th, ta in [(0, [h[0], h[2], h[3]], [0, 2, 3]), (1, [h[1], h[2], h[4]], [1, 2, 4])]:
                o = cl_e.free_roll(
                    cues[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                    mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                    clear_state=False, continuous_clock=True, rng=erng, pm_rng=pmr,
                )
                js.append(o["sequence"] == th and o["mouth_sequence"] == ta and o["dwell_spoken_actions"] == ta)
                rrs.append(o["roll_max_refrac_inh"])
                if h[2] in o["sequence"]:
                    dws.append(o["dwells_tu"][o["sequence"].index(h[2])])
        t3_j.append(float(np.mean(js))); t3_dw.append(float(np.mean(dws)) if dws else 0.0); t3_rr.append(max(rrs))

    t4_j, t4_h, t4_dc, t4_lit, t4_rep, t4_rr = [], [], [], [], [], []
    t4_dist = 0
    for seed in DEV_SEEDS:
        cues, acts = make_cues_and_actions(seed + 700, 3, 3, cfg.width)
        org = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        org_z = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        lf = []
        for ep in range(18):
            inf = org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale)
            org_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0)
            lf.append(inf["lit_frac"])
            st = ep % 3
            for idx in [(st + k) % 3 for k in range(4)]:
                org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=True)
                org_z.present_cue(cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=True)
        t4_dc.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
        t4_rep.append(org.carving_stats["max_refrac_inh_during_ep"])
        t4_lit.append(float(np.mean(lf)))
        cl_p = org.clone(); cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
        prng = np.random.default_rng(seed + 98000); ppm = np.random.default_rng(seed + 198000)
        h = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(3)]
        if len(set(h)) == 3:
            t4_dist += 1
        cl_e = org.clone()
        erng = np.random.default_rng(seed + 99000); pmr = np.random.default_rng(seed + 199000)
        j2, hps, rrs = [], [], []
        for _ in range(10):
            o = cl_e.free_roll(
                cues[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=False, continuous_clock=True, rng=erng, pm_rng=pmr,
            )
            rh = count_cyclic_prefix_hops(o["sequence"], h)
            mh = count_cyclic_prefix_hops(o["mouth_sequence"], [0, 1, 2])
            dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], [0, 1, 2])
            j2.append(rh >= 6 and mh >= 6 and dmh >= 6); hps.append(rh); rrs.append(o["roll_max_refrac_inh"])
        t4_j.append(float(np.mean(j2))); t4_h.append(float(np.mean(hps))); t4_rr.append(max(rrs))

    print(
        f"  {label:28s} | T3: dist={t3_dist}/5 dC={max(t3_dc):.5f} rEP={max(t3_rep):.2f} rR={max(t3_rr):.2f} lit={np.mean(t3_lit):.3f} xEp={np.mean(t3_xep):.4f} "
        f"J={np.mean(t3_j):.3f} (hub={np.mean(t3_dw):.2f}tu) "
        f"| T4: dist={t4_dist}/5 dC={max(t4_dc):.5f} rEP={max(t4_rep):.2f} rR={max(t4_rr):.2f} lit={np.mean(t4_lit):.3f} J2r={np.mean(t4_j):.3f} (hops={np.mean(t4_h):.1f})"
    )


def main():
    t0 = time.time()
    print("=== 1. NON-LATCHING FHN HOMEOSTAT ON T2 (DEV 101-105) ===")
    for au, bu, uon, uoff, kv in [
        (0.016, 0.017, 0.70, 0.10, 4.0),
        (0.016, 0.018, 0.70, 0.10, 4.0),
        (0.016, 0.019, 0.70, 0.10, 4.0),
        (0.015, 0.017, 0.68, 0.10, 4.0),
    ]:
        cfg = SeqConfigV23(
            pm_mu=25.0, pm_half_cycle_steps=10000,
            refrac_mode=4, refrac_charge=au, refrac_decay=bu,
            refrac_strength=kv, refrac_thresh=uon, refrac_off_thresh=uoff, refrac_tau_v=0.10,
        )
        run_t2(f"FHN2(a{au:.3f},b{bu:.3f},on{uon:.2f})", cfg)

    cfg_win = SeqConfigV23(
        pm_mu=25.0, pm_half_cycle_steps=10000,
        refrac_mode=4, refrac_charge=0.016, refrac_decay=0.018,
        refrac_strength=4.0, refrac_thresh=0.70, refrac_off_thresh=0.10, refrac_tau_v=0.10,
    )
    run_t2("FHN2_liveITI_seq26", cfg_win, iti_seq_scale=26.0)

    print("\n=== 2. T3 & T4 GENERALIZATION (DEV 101-105) ===")
    run_t3_t4("FHN2_200tu_vperp", cfg_win, iti_seq_scale=0.0)
    run_t3_t4("FHN2_200tu_liveITI", cfg_win, iti_seq_scale=26.0)

    print("\n=== 3. FAMILY A4: REMOVING ALL EXTERNAL -8 CLAMPS (DEV 101-105) ===")
    cfg_a4a = SeqConfigV23(
        pm_mu=25.0, pm_half_cycle_steps=10000,
        refrac_mode=4, refrac_charge=0.016, refrac_decay=0.018,
        refrac_strength=4.0, refrac_thresh=0.70, refrac_off_thresh=0.10, refrac_tau_v=0.10,
        freeroll_suppressed=False,
    )
    run_t2("A4a_FHN2_noITI_noFR", cfg_a4a)

    cfg_a4b = SeqConfigV23(
        pm_mu=25.0, pm_half_cycle_steps=10000,
        refrac_mode=4, refrac_charge=0.016, refrac_decay=0.018,
        refrac_strength=4.0, refrac_thresh=0.70, refrac_off_thresh=0.10, refrac_tau_v=0.10,
        precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False,
    )
    run_t2("A4b_FHN2_ZERO_ext8_T2", cfg_a4b)
    run_t3_t4("A4b_FHN2_ZERO_ext8_T3T4", cfg_a4b)

    print("\n=== 4. PERIOD-MISMATCH ROBUSTNESS (ARNOLD TONGUE CHECK, DEV 101-105) ===")
    for period_tu in [180, 200, 220, 240]:
        hc = int(round(period_tu * 50))
        # Conserve v_perp = r * omega => r = period_tu / 40 => mu = (period_tu / 40)^2
        mu_v = (period_tu / 40.0) ** 2
        cfg_p = SeqConfigV23(
            pm_mu=mu_v, pm_half_cycle_steps=hc,
            refrac_mode=4, refrac_charge=0.016, refrac_decay=0.018,
            refrac_strength=4.0, refrac_thresh=0.70, refrac_off_thresh=0.10, refrac_tau_v=0.10,
        )
        run_t2(f"FHN2_period_{period_tu}tu", cfg_p)

    print(f"\nDone in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
