"""
Phase 1 Diagnostic 2 (DEV seeds 101-105 ONLY):
1. Verify tangential-velocity invariance (v_perp = r * omega = const) on the 200-tu continuous clock:
   - Compare d399 C2b (mu=1, N=64, t=0.16, w=0.03), scaled (mu=1, N=64, t=0.032, w=0.028),
     scaled+hyst, N=256 (mu=1), and exact v_perp-matched (mu=25, N=64, t=0.16, w=0.14)!
2. Derive & test intrinsic local refractory homeostasis (refrac_mode=1) on unforced 55-tu ITIs:
   - Sweep (refrac_charge, refrac_decay, refrac_strength, refrac_thresh) on T2 (with ZERO external -8 ITI clamp,
     both iti_seq_scale=0 and live iti_seq_scale=26.0!), verifying:
     * D->A = 0.000
     * max_refrac_inh_during_ep = 0.0 (bit-exact EP isolation!)
     * Exact EP gradient error active vs frozen
3. Test winning autonomous continuous-clock + intrinsic-clearing organism on T3 (accept_bar=0.65) and T4!
4. Stress-test Family A4 (removing ALL external -8 clamps: ITI + free_roll + pre-cue gap)!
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


def eval_t2(label, cfg, *, iti_mode, cclock, clr_fr, iti_seq_scale=0.0, enc_lo=0.0, enc_hi=0.12, n_rollouts=10):
    j75s, j12s, jpgs, das, fwds, dcs, mgs, litfs, q_tus, opens, open_sds, flks, cue_gs, r_inh_eps = (
        [], [], [], [], [], [], [], [], [], [], [], [], [], []
    )
    clamps = {"iti": 0, "precue": 0, "rerace": 0, "freeroll": 0, "filing": 0}
    distinct = 0
    for seed in DEV_SEEDS:
        cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
        targets = [0, 1, 2, 3]
        org = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        org_z = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        mg = 0.0
        lf_ep, q_ep = [], []
        for _ in range(16):
            if iti_mode == "analytic":
                org.run_iti(); org_z.run_iti()
            else:
                sup = (iti_mode == "cont_sup")
                inf = org.run_iti_continuous(
                    iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                    encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale,
                )
                org_z.run_iti_continuous(
                    iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                    encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0,
                )
                lf_ep.append(inf["lit_frac"])
                if inf["quench_tu"] >= 0:
                    q_ep.append(inf["quench_tu"])
            for i in range(4):
                r = org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=cclock)
                org_z.present_cue(cues[i], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=i, run_ep=True, continuous_clock=cclock)
                mg = max(mg, r["max_gate_during_encode_ep"])
        dcs.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
        mgs.append(mg)
        r_inh_eps.append(org.carving_stats["max_refrac_inh_during_ep"])
        litfs.append(float(np.mean(lf_ep)) if lf_ep else 0.0)
        q_tus.append(float(np.mean(q_ep)) if q_ep else -1.0)

        cl_p = org.clone()
        prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
        # Probe with clean suppressed gap so home IDs are unbiased
        cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
        homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
        if len(set(homes)) == 4:
            distinct += 1
        W = org.W_seq_c
        fwds.append(float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])])))
        das.append(float(np.linalg.norm(W[homes[0], :, homes[3], :])))

        cl_e = org.clone()
        erng = np.random.default_rng(seed + 85000); pmr = np.random.default_rng(seed + 185000)
        s75, s12, spg, ot, fl, cg = [], [], [], [], [], []
        for _ in range(n_rollouts):
            o = cl_e.free_roll(
                cues[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
            )
            s75.append(score_t2_slice(o, homes, targets, 376))
            s12.append(score_t2_slice(o, homes, targets, 601))
            fgs = o["first_gate_open_sample"]
            pg_s = (fgs + 375) if fgs >= 0 else 376
            spg.append(score_t2_slice(o, homes, targets, pg_s))
            if o["first_gate_open_tu"] >= 0:
                ot.append(o["first_gate_open_tu"])
            fl.append(o["gate_crossings"])
            cg.append(o["cue_max_gate"])
        j75s.append(float(np.mean(s75)))
        j12s.append(float(np.mean(s12)))
        jpgs.append(float(np.mean(spg)))
        opens.append(float(np.mean(ot)) if ot else -1.0)
        open_sds.append(float(np.std(ot)) if ot else 0.0)
        flks.append(float(np.mean(fl)))
        cue_gs.append(max(cg))
        clamps["iti"] += cl_e.clamp_stats["ext_clamp_steps_iti"]
        clamps["precue"] += cl_e.clamp_stats["ext_clamp_steps_precue"]
        clamps["rerace"] += cl_e.clamp_stats["ext_clamp_steps_rerace"]
        clamps["freeroll"] += cl_e.clamp_stats["ext_clamp_steps_freeroll"]
        clamps["filing"] += cl_e.clamp_stats["ext_filing_suppress_steps"]

    print(
        f"  {label:30s} | dist={distinct}/5 dC={max(dcs):.5f} rEP={max(r_inh_eps):.3f} cue_g={max(cue_gs):.2f} "
        f"| lit={np.mean(litfs):.3f} q={np.mean(q_tus):4.1f} D->A={np.mean(das):.4f} fwd={np.mean(fwds):.3f} "
        f"| J7.5={np.mean(j75s):.3f} J12={np.mean(j12s):.3f} Jpg={np.mean(jpgs):.3f} "
        f"| open={np.mean(opens):.2f}±{np.mean(open_sds):.2f} flk={np.mean(flks):.2f} "
        f"| clmp(i/p/r/f)={clamps['iti']//5}/{clamps['precue']//5}/{clamps['rerace']//5}/{clamps['freeroll']//5}"
    )


def eval_t3_t4(label, cfg, *, iti_mode, cclock, clr_fr, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18):
    # T3
    t3_j, t3_r, t3_m, t3_dw, t3_dc, t3_lit, t3_da = [], [], [], [], [], [], []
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
                if iti_mode == "analytic":
                    org.run_iti(); org_z.run_iti()
                else:
                    sup = (iti_mode == "cont_sup")
                    inf = org.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale)
                    org_z.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0)
                    lf.append(inf["lit_frac"])
                for idx in br:
                    org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True, continuous_clock=cclock)
                    org_z.present_cue(cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=cclock)
        t3_dc.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
        t3_lit.append(float(np.mean(lf)) if lf else 0.0)
        cl_p = org.clone(); cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
        prng = np.random.default_rng(seed + 91000); ppm = np.random.default_rng(seed + 191000)
        h = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
        if len(set(h)) == 5:
            t3_dist += 1
        W = org.W_seq_c
        # Cross-episode B->Q and C->P leakage
        t3_da.append(float(0.5 * (np.linalg.norm(W[h[1], :, h[3], :]) + np.linalg.norm(W[h[0], :, h[4], :]))))
        cl_e = org.clone()
        erng = np.random.default_rng(seed + 95000); pmr = np.random.default_rng(seed + 195000)
        js, rs, ms, dws = [], [], [], []
        for _ in range(10):
            for ci, th, ta in [(0, [h[0], h[2], h[3]], [0, 2, 3]), (1, [h[1], h[2], h[4]], [1, 2, 4])]:
                o = cl_e.free_roll(
                    cues[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                    mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                    clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
                )
                re = (o["sequence"] == th); me = (o["mouth_sequence"] == ta); dme = (o["dwell_spoken_actions"] == ta)
                rs.append(re); ms.append(me); js.append(re and me and dme)
                if h[2] in o["sequence"]:
                    dws.append(o["dwells_tu"][o["sequence"].index(h[2])])
        t3_j.append(float(np.mean(js))); t3_r.append(float(np.mean(rs))); t3_m.append(float(np.mean(ms)))
        t3_dw.append(float(np.mean(dws)) if dws else 0.0)

    # T4
    t4_j, t4_r, t4_m, t4_h, t4_dc = [], [], [], [], []
    t4_dist = 0
    for seed in DEV_SEEDS:
        cues, acts = make_cues_and_actions(seed + 700, 3, 3, cfg.width)
        org = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        org_z = SeqOrganismV23(acts, seed=seed, cfg=cfg)
        for ep in range(18):
            if iti_mode == "analytic":
                org.run_iti(); org_z.run_iti()
            else:
                sup = (iti_mode == "cont_sup")
                org.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale)
                org_z.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0)
            st = ep % 3
            for idx in [(st + k) % 3 for k in range(4)]:
                org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=cclock)
                org_z.present_cue(cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=cclock)
        t4_dc.append(float(np.max(np.abs(org.body.C - org_z.body.C))))
        cl_p = org.clone(); cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
        prng = np.random.default_rng(seed + 98000); ppm = np.random.default_rng(seed + 198000)
        h = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(3)]
        if len(set(h)) == 3:
            t4_dist += 1
        cl_e = org.clone()
        erng = np.random.default_rng(seed + 99000); pmr = np.random.default_rng(seed + 199000)
        j2, r2, m2, hps = [], [], [], []
        for _ in range(10):
            o = cl_e.free_roll(
                cues[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
            )
            rh = count_cyclic_prefix_hops(o["sequence"], h)
            mh = count_cyclic_prefix_hops(o["mouth_sequence"], [0, 1, 2])
            dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], [0, 1, 2])
            r2.append(rh >= 6); m2.append(mh >= 6); j2.append(rh >= 6 and mh >= 6 and dmh >= 6); hps.append(rh)
        t4_j.append(float(np.mean(j2))); t4_r.append(float(np.mean(r2))); t4_m.append(float(np.mean(m2))); t4_h.append(float(np.mean(hps)))

    print(
        f"  {label:28s} | T3: dist={t3_dist}/5 dC={max(t3_dc):.5f} lit={np.mean(t3_lit):.3f} xEp={np.mean(t3_da):.4f} "
        f"J={np.mean(t3_j):.3f} (R={np.mean(t3_r):.3f} M={np.mean(t3_m):.3f} hub={np.mean(t3_dw):.2f}tu) "
        f"| T4: dist={t4_dist}/5 dC={max(t4_dc):.5f} J2r={np.mean(t4_j):.3f} (R2r={np.mean(t4_r):.3f} M2r={np.mean(t4_m):.3f} hops={np.mean(t4_h):.1f})"
    )


def main():
    t0 = time.time()
    print("=== PART 1: 200-tu CLOCK v_perp = r * omega INVARIANCE (DEV 101-105) ===")
    eval_t2("C0_40tu_scaffold", SeqConfigV23(), iti_mode="analytic", cclock=False, clr_fr=True)
    eval_t2("C2b_200tu_d399(mu1,t.16,w.03)", SeqConfigV23(pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.03), iti_mode="cont_sup", cclock=True, clr_fr=False)
    eval_t2("C2b_scaled_hyst(mu1,.032,.028)", SeqConfigV23(pm_half_cycle_steps=10000, pm_gate_thresh=0.032, pm_gate_width=0.028, pm_gate_hyst=0.04), iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.25, enc_hi=0.40)
    eval_t2("C2b_N256_scaled(mu1,.032,.028)", SeqConfigV23(pm_units=256, pm_half_cycle_steps=10000, pm_gate_thresh=0.032, pm_gate_width=0.028), iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.15, enc_hi=0.30)
    eval_t2("C2c_vperp_match(mu25,N64)", SeqConfigV23(pm_mu=25.0, pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.14), iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    eval_t2("C2c_vperp_match(mu9,N178)", SeqConfigV23(pm_mu=9.0, pm_units=178, pm_half_cycle_steps=10000, pm_gate_thresh=0.096, pm_gate_width=0.084), iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)

    print("\n=== PART 2: INTRINSIC LOCAL REFRACTORY CLEARING ON UNFORCED 55-tu ITI (DEV 101-105) ===")
    # Reference C3b (unforced, no clearing) and C4 (d399 external phase-gated -8 clamp) on v_perp-matched 200-tu clock
    eval_t2("C3b_unforced_200tu_vperp", SeqConfigV23(pm_mu=25.0, pm_half_cycle_steps=10000), iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    eval_t2("C4_d399_trough_200tu_vperp", SeqConfigV23(pm_mu=25.0, pm_half_cycle_steps=10000, pm_quiet_inh_strength=8.0, pm_quiet_phase_lo=4.20, pm_quiet_phase_hi=6.26), iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    # Local refractory clearing (refrac_mode=1: depletion while lit, recovery while silent)
    for chg, dec, strn, thr in [
        (0.06, 0.10, 4.0, 0.62),
        (0.06, 0.10, 4.0, 0.60),
        (0.08, 0.12, 4.0, 0.72),
        (0.06, 0.12, 4.0, 0.65),
    ]:
        lbl = f"C5_loc(a{chg:.2f},b{dec:.2f},k{strn:.0f},th{thr:.2f})"
        cfg = SeqConfigV23(
            pm_mu=25.0, pm_half_cycle_steps=10000,
            refrac_mode=1, refrac_charge=chg, refrac_decay=dec, refrac_strength=strn, refrac_thresh=thr,
        )
        eval_t2(lbl, cfg, iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    # Also test live seq_scale=26.0 during ITI (ZERO protocol switching of seq_scale during ITI!)
    cfg_c5 = SeqConfigV23(
        pm_mu=25.0, pm_half_cycle_steps=10000,
        refrac_mode=1, refrac_charge=0.06, refrac_decay=0.10, refrac_strength=4.0, refrac_thresh=0.62,
    )
    eval_t2("C5_loc_liveITI_seq26", cfg_c5, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, enc_lo=0.05, enc_hi=0.18)

    print("\n=== PART 3: T3 & T4 GENERALIZATION OF C5_loc (DEV 101-105) ===")
    eval_t3_t4("C0_40tu_bar65", SeqConfigV23(accept_bar=0.65), iti_mode="analytic", cclock=False, clr_fr=True)
    eval_t3_t4("C5_loc_200tu_vperp", cfg_c5, iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    eval_t3_t4("C5_loc_200tu_liveITI", cfg_c5, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, enc_lo=0.05, enc_hi=0.18)

    print("\n=== PART 4: FAMILY A4 — REMOVING ALL EXTERNAL -8 CLAMPS (DEV 101-105) ===")
    # A4a: Remove -8 from ITI AND free_roll (keep 0.6 tu pre-cue -8 gap)
    cfg_a4a = SeqConfigV23(
        pm_mu=25.0, pm_half_cycle_steps=10000,
        refrac_mode=1, refrac_charge=0.06, refrac_decay=0.10, refrac_strength=4.0, refrac_thresh=0.62,
        freeroll_suppressed=False,
    )
    eval_t2("A4a_noITI_noFR_clamp", cfg_a4a, iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    # A4b: Remove ALL -8 clamps (ITI + free_roll + pre-cue + re-race), keeping gap_steps=60 (0.6 tu)
    cfg_a4b = SeqConfigV23(
        pm_mu=25.0, pm_half_cycle_steps=10000,
        refrac_mode=1, refrac_charge=0.06, refrac_decay=0.10, refrac_strength=4.0, refrac_thresh=0.62,
        precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False,
    )
    eval_t2("A4b_ZERO_ext8_gap0.6tu", cfg_a4b, iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)
    # A4c: Remove ALL -8 clamps with unforced inter-cue refractory pause (gap_steps=500 -> 5.0 tu, or 700 -> 7.0 tu!)
    for gsteps in [500, 700]:
        cfg_a4c = SeqConfigV23(
            pm_mu=25.0, pm_half_cycle_steps=10000, gap_steps=gsteps,
            refrac_mode=1, refrac_charge=0.06, refrac_decay=0.10, refrac_strength=4.0, refrac_thresh=0.62,
            precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False,
        )
        eval_t2(f"A4c_ZERO_ext8_gap{gsteps*0.01:.1f}tu", cfg_a4c, iti_mode="cont_unforced", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18)

    print(f"\nDone in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
