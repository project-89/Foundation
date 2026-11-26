"""
Dev-only exploration for Track E v2.2 on DEV SEEDS 101-105 ONLY.
(Plus one read-only reproduction of the already-published d394 seed-208 rerace_match_retry bug.)
NEVER touches fresh seeds 301-320!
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
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np

from seq_organism_v2_2 import (
    LIT_THRESHOLD,
    SeqConfigV22,
    SeqOrganismV22,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock")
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


def score_chain(out, homes, targets, max_samples=None):
    if max_samples is None:
        rseq = out["sequence"]
        mseq = out["mouth_sequence"]
        dm = out["dwell_spoken_actions"]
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
    return {
        "reg_exact": re,
        "reg_p4": (len(rseq) >= 4 and rseq[:4] == homes),
        "mouth_exact": me,
        "dmouth_exact": dme,
        "joint_exact": (re and me and dme),
    }


def check_f1_scalar_dev():
    print("\n=== FALSIFIER 1 (DEV 101-105): directed_complex vs scalar_phase_preserving vs scalar_real_naive ===")
    cfg = SeqConfigV22()
    arms = [("directed_complex", 0), ("scalar_phase_preserving", 2), ("scalar_real_naive", 1)]
    t2_res = {a: {"j75": [], "j12": [], "r12": [], "m12": [], "gated_pk": []} for a, _ in arms}
    t3_res = {a: {"j": [], "r": [], "m": []} for a, _ in arms}
    t4_res = {a: {"j2r": [], "r2r": [], "m2r": [], "hops": []} for a, _ in arms}
    gain_vals = [1.0, 1.6, 2.4, 3.2, 4.0]
    t2_gain = {a: {g: [] for g in gain_vals} for a, _ in arms}
    pv_cos_list = []

    for seed in DEV_SEEDS:
        # T2
        cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
        org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
        for _ in range(16):
            org.run_iti()
            for i in range(4):
                org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True)
        prng = np.random.default_rng(seed + 80000)
        ppm = np.random.default_rng(seed + 180000)
        homes = [org.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]

        # Check alignment between post_vec[j] and left singular vector of W_seq_c[j,:,i,:]
        for a_h, b_h in zip(homes[:-1], homes[1:]):
            blk = org.W_seq_c[b_h, :, a_h, :]
            U, S, _ = np.linalg.svd(blk)
            u0 = U[:, 0]
            pv = org.post_vec[b_h]
            if np.linalg.norm(pv) > 1e-12:
                pv_cos_list.append(float(abs(np.vdot(u0, pv)) / np.linalg.norm(pv)))

        for aname, smode in arms:
            cl = org.clone()
            erng = np.random.default_rng(seed + 85000)
            pmr = np.random.default_rng(seed + 185000)
            s75s, s12s, gpks = [], [], []
            for _ in range(10):
                out = cl.free_roll(
                    cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                    seq_mode=smode, mouth_from_hidden_scale=cfg.mouth_free_gain,
                    mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
                )
                s12s.append(score_chain(out, homes, [0, 1, 2, 3]))
                s75s.append(score_chain(out, homes, [0, 1, 2, 3], max_samples=376))
                gpks.append(out["gated_peak_unit_amp"])
            t2_res[aname]["j75"].append(np.mean([x["joint_exact"] for x in s75s]))
            t2_res[aname]["j12"].append(np.mean([x["joint_exact"] for x in s12s]))
            t2_res[aname]["r12"].append(np.mean([x["reg_exact"] for x in s12s]))
            t2_res[aname]["m12"].append(np.mean([x["mouth_exact"] for x in s12s]))
            t2_res[aname]["gated_pk"].append(max(gpks))

            for g in gain_vals:
                clg = org.clone()
                erng = np.random.default_rng(seed + 88000)
                pmr = np.random.default_rng(seed + 188000)
                j75s = []
                for _ in range(5):
                    out = clg.free_roll(
                        cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                        seq_mode=smode, mouth_from_hidden_scale=g,
                        mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
                    )
                    j75s.append(score_chain(out, homes, [0, 1, 2, 3], max_samples=376)["joint_exact"])
                t2_gain[aname][g].append(float(np.mean(j75s)))

        # T3
        cues3, acts3 = make_cues_and_actions(seed + 500, 5, 5, cfg.width)
        org3 = SeqOrganismV22(acts3, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for _ in range(16):
            brs = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                brs = brs[::-1]
            for br in brs:
                org3.run_iti()
                for idx in br:
                    org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        prng = np.random.default_rng(seed + 91000)
        ppm = np.random.default_rng(seed + 191000)
        h3 = [org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
        for aname, smode in arms:
            cl = org3.clone()
            erng = np.random.default_rng(seed + 95000)
            pmr = np.random.default_rng(seed + 195000)
            js, rs, ms = [], [], []
            for _ in range(10):
                for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                    o = cl.free_roll(
                        cues3[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                        seq_mode=smode, mouth_from_hidden_scale=cfg.mouth_free_gain,
                        mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
                    )
                    re = (o["sequence"] == th)
                    me = (o["mouth_sequence"] == ta)
                    dme = (o["dwell_spoken_actions"] == ta)
                    rs.append(re)
                    ms.append(me)
                    js.append(re and me and dme)
            t3_res[aname]["j"].append(float(np.mean(js)))
            t3_res[aname]["r"].append(float(np.mean(rs)))
            t3_res[aname]["m"].append(float(np.mean(ms)))

        # T4
        cues4, acts4 = make_cues_and_actions(seed + 700, 3, 3, cfg.width)
        org4 = SeqOrganismV22(acts4, seed=seed, cfg=cfg)
        for ep in range(18):
            org4.run_iti()
            st = ep % 3
            for idx in [(st + k) % 3 for k in range(4)]:
                org4.present_cue(cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        prng = np.random.default_rng(seed + 98000)
        ppm = np.random.default_rng(seed + 198000)
        h4 = [org4.present_cue(cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(3)]
        for aname, smode in arms:
            cl = org4.clone()
            erng = np.random.default_rng(seed + 99000)
            pmr = np.random.default_rng(seed + 199000)
            j2, r2, m2, hps = [], [], [], []
            for _ in range(10):
                o = cl.free_roll(
                    cues4[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                    seq_mode=smode, mouth_from_hidden_scale=cfg.mouth_free_gain,
                    mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
                )
                rh = count_cyclic_prefix_hops(o["sequence"], h4)
                mh = count_cyclic_prefix_hops(o["mouth_sequence"], [0, 1, 2])
                dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], [0, 1, 2])
                r2.append(rh >= 6)
                m2.append(mh >= 6)
                j2.append(rh >= 6 and mh >= 6 and dmh >= 6)
                hps.append(rh)
            t4_res[aname]["j2r"].append(float(np.mean(j2)))
            t4_res[aname]["r2r"].append(float(np.mean(r2)))
            t4_res[aname]["m2r"].append(float(np.mean(m2)))
            t4_res[aname]["hops"].append(float(np.mean(hps)))

    print(f"post_vec vs W_seq_c left singular vector |cos|: mean={np.mean(pv_cos_list):.6f}, min={np.min(pv_cos_list):.6f}")
    for a, _ in arms:
        print(
            f"  {a:24s} | T2 J7.5={np.mean(t2_res[a]['j75']):.3f} J12={np.mean(t2_res[a]['j12']):.3f} (R12={np.mean(t2_res[a]['r12']):.3f} M12={np.mean(t2_res[a]['m12']):.3f} gpk={max(t2_res[a]['gated_pk']):.3f})"
            f" | T3 J={np.mean(t3_res[a]['j']):.3f} (M={np.mean(t3_res[a]['m']):.3f})"
            f" | T4 J2r={np.mean(t4_res[a]['j2r']):.3f} (R2r={np.mean(t4_res[a]['r2r']):.3f} M2r={np.mean(t4_res[a]['m2r']):.3f})"
        )
        gstr = " ".join(f"g{g}={np.mean(t2_gain[a][g]):.2f}" for g in gain_vals)
        print(f"     T2 mouth gain sweep (J7.5): {gstr}")


def check_f2_gamma_and_nofat_dev():
    print("\n=== FALSIFIER 2 (DEV 101-105): gamma_f band-cliff & T3 nofat matched drive ===")
    for gf in [0.10, 0.11, 0.13, 0.30, 0.50, 0.75]:
        cfg = SeqConfigV22(fast_decay=gf)
        fwds, skips_ac, revs, j75s, j12s = [], [], [], [], []
        for seed in DEV_SEEDS:
            cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
            org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
            for _ in range(16):
                org.run_iti()
                for i in range(4):
                    org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True)
            prng = np.random.default_rng(seed + 80000)
            ppm = np.random.default_rng(seed + 180000)
            h = [org.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
            W = org.W_seq_c
            fwds.append(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(h[:-1], h[1:])]))
            skips_ac.append(float(np.linalg.norm(W[h[2], :, h[0], :])))
            revs.append(np.mean([np.linalg.norm(W[a, :, b, :]) for a, b in zip(h[:-1], h[1:])]))
            erng = np.random.default_rng(seed + 85000)
            pmr = np.random.default_rng(seed + 185000)
            s75, s12 = [], []
            for _ in range(10):
                out = org.free_roll(cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                s12.append(score_chain(out, h, [0, 1, 2, 3])["joint_exact"])
                s75.append(score_chain(out, h, [0, 1, 2, 3], 376)["joint_exact"])
            j75s.append(float(np.mean(s75)))
            j12s.append(float(np.mean(s12)))
        print(f"  gf={gf:.2f} | fwd={np.mean(fwds):.4f} skip(A->C)={np.mean(skips_ac):.4f} rev={np.mean(revs):.4f} | J7.5={np.mean(j75s):.3f} J12={np.mean(j12s):.3f}")

    # T3 nofat matched drive sweep
    cfg = SeqConfigV22()
    nofat_scales = [6.0, 8.0, 10.0, 14.0, 26.0]
    t3_dir, t3_dir_rel = [], []
    t3_nf = {ss: {"j": [], "r": [], "m": [], "dwell": []} for ss in nofat_scales}
    for seed in DEV_SEEDS:
        cues3, acts3 = make_cues_and_actions(seed + 500, 5, 5, cfg.width)
        org3 = SeqOrganismV22(acts3, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for _ in range(16):
            brs = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                brs = brs[::-1]
            for br in brs:
                org3.run_iti()
                for idx in br:
                    org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        prng = np.random.default_rng(seed + 91000)
        ppm = np.random.default_rng(seed + 191000)
        h3 = [org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]

        cl = org3.clone()
        erng = np.random.default_rng(seed + 95000)
        pmr = np.random.default_rng(seed + 195000)
        js, rels = [], []
        for _ in range(10):
            for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                o = cl.free_roll(cues3[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                js.append(o["sequence"] == th and o["mouth_sequence"] == ta and o["dwell_spoken_actions"] == ta)
                for hl in o["hop_logs"][:2]:
                    rels.append(hl["prev_rel_gate_at_hop"])
        t3_dir.append(float(np.mean(js)))
        t3_dir_rel.append(float(np.mean(rels)))

        for ss in nofat_scales:
            cl = org3.clone()
            erng = np.random.default_rng(seed + 95000)
            pmr = np.random.default_rng(seed + 195000)
            js, rs, ms, dw = [], [], [], []
            for _ in range(10):
                for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                    o = cl.free_roll(
                        cues3[ci], cue_steps=180, roll_steps=650, seq_scale=ss, ctx_gain=cfg.ctx_gain,
                        fat_charge=0.0, fat_inh=0.0, fat_rel_thresh=0.0,
                        mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr,
                    )
                    re = (o["sequence"] == th)
                    me = (o["mouth_sequence"] == ta)
                    dme = (o["dwell_spoken_actions"] == ta)
                    rs.append(re); ms.append(me); js.append(re and me and dme)
                    if h3[2] in o["sequence"]:
                        dw.append(o["dwells_tu"][o["sequence"].index(h3[2])])
            t3_nf[ss]["j"].append(float(np.mean(js)))
            t3_nf[ss]["r"].append(float(np.mean(rs)))
            t3_nf[ss]["m"].append(float(np.mean(ms)))
            t3_nf[ss]["dwell"].append(float(np.mean(dw)) if dw else 0.0)

    eff_drive = 26.0 * float(np.mean(t3_dir_rel))
    print(f"  T3 directed_ctx (ss=26): J={np.mean(t3_dir):.3f}, mean_rel_at_hop={np.mean(t3_dir_rel):.3f} => eff_drive={eff_drive:.2f}")
    for ss in nofat_scales:
        print(f"  T3 nofat ss={ss:4.1f}: J={np.mean(t3_nf[ss]['j']):.3f} R={np.mean(t3_nf[ss]['r']):.3f} M={np.mean(t3_nf[ss]['m']):.3f} hub_dwell={np.mean(t3_nf[ss]['dwell']):.2f}tu")


def check_f3_continuous_clock_dev():
    print("\n=== FALSIFIER 3 (DEV 101-105): Continuous-Clock C0, C1, C2, C3 & C4 intrinsic reset exploration ===")
    # First inspect within_register eigenvalues on trained dev seeds to understand why unforced ITI re-ignites!
    cfg0 = SeqConfigV22()
    cues, acts = make_cues_and_actions(101, 4, 4, cfg0.width)
    org_diag = SeqOrganismV22(acts, seed=101, cfg=cfg0)
    for _ in range(16):
        org_diag.run_iti()
        for i in range(4):
            org_diag.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True)
    eigs = []
    for m in range(cfg0.registers):
        u = org_diag.body.register_units(m)
        W_in = org_diag.body.C[np.ix_(u, u)]
        ev = np.linalg.eigvalsh(W_in)
        if org_diag.in_use[m]:
            eigs.append((m, round(float(ev[-1]), 4)))
    print(f"  [DIAG seed 101] Trained in_use within_register max eigenvalues (vs -EXCITABILITY_HIDDEN=+0.20): {eigs}")

    def eval_t2_condition(label, cfg, *, iti_mode="analytic", continuous_clock=False, clear_free_roll=True, iti_between_rollouts=False, iti_seq_scale=0.0):
        max_gates, teleports, d_to_a, fwd_n, j75s, j12s, lit_fracs = [], [], [], [], [], [], []
        for seed in DEV_SEEDS:
            cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
            org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
            mg = 0.0
            lfracs = []
            for ep in range(16):
                if iti_mode == "analytic":
                    org.run_iti()
                elif iti_mode == "cont_suppressed":
                    info = org.run_iti_continuous(suppressed=True, wait_encode_window=True, seq_scale=iti_seq_scale)
                    lfracs.append(info["lit_frac"])
                elif iti_mode == "cont_unforced":
                    info = org.run_iti_continuous(suppressed=False, wait_encode_window=True, seq_scale=iti_seq_scale)
                    lfracs.append(info["lit_frac"])
                for i in range(4):
                    r = org.present_cue(
                        cues[i], learn_keys=True, learn_seq=True, learn_ctx=False,
                        target_action=i, run_ep=True, continuous_clock=continuous_clock,
                    )
                    mg = max(mg, r["max_gate_during_encode_ep"])
            max_gates.append(mg)
            teleports.append(org.carving_stats["phase_teleports"])
            lit_fracs.append(float(np.mean(lfracs)) if lfracs else 0.0)

            cl_p = org.clone()
            prng = np.random.default_rng(seed + 80000)
            ppm = np.random.default_rng(seed + 180000)
            homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
            W = org.W_seq_c
            fwd_n.append(float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])])))
            d_to_a.append(float(np.linalg.norm(W[homes[0], :, homes[3], :])))

            cl_e = org.clone()
            erng = np.random.default_rng(seed + 85000)
            pmr = np.random.default_rng(seed + 185000)
            s75, s12 = [], []
            for _ in range(10):
                if iti_between_rollouts:
                    cl_e.run_iti_continuous(suppressed=(iti_mode != "cont_unforced"), wait_encode_window=False, seq_scale=0.0, rng=erng, pm_rng=pmr)
                out = cl_e.free_roll(
                    cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                    mouth_from_hidden_scale=cfg.mouth_free_gain,
                    clear_state=clear_free_roll, continuous_clock=continuous_clock,
                    rng=erng, pm_rng=pmr,
                )
                s12.append(score_chain(out, homes, [0, 1, 2, 3])["joint_exact"])
                s75.append(score_chain(out, homes, [0, 1, 2, 3], 376)["joint_exact"])
            j75s.append(float(np.mean(s75)))
            j12s.append(float(np.mean(s12)))

        print(
            f"  {label:30s} | tele={int(np.mean(teleports)):3d} max_g={max(max_gates):.3f} iti_lit={np.mean(lit_fracs):.3f} "
            f"| fwd={np.mean(fwd_n):.3f} D->A={np.mean(d_to_a):.3f} | J7.5={np.mean(j75s):.3f} J12={np.mean(j12s):.3f}"
        )

    eval_t2_condition("C0_d394_scaffold", SeqConfigV22(), iti_mode="analytic", continuous_clock=False, clear_free_roll=True)
    eval_t2_condition("C1_no_free_roll_clear", SeqConfigV22(), iti_mode="analytic", continuous_clock=False, clear_free_roll=False)
    eval_t2_condition("C2a_cont_sup_40tu_pm", SeqConfigV22(pm_half_cycle_steps=2000), iti_mode="cont_suppressed", continuous_clock=True, clear_free_roll=False)
    eval_t2_condition("C2b_cont_sup_140tu_ep_pm", SeqConfigV22(pm_half_cycle_steps=7000), iti_mode="cont_suppressed", continuous_clock=True, clear_free_roll=False)
    eval_t2_condition("C3a_cont_unforced_40tu", SeqConfigV22(pm_half_cycle_steps=2000), iti_mode="cont_unforced", continuous_clock=True, clear_free_roll=False)
    eval_t2_condition("C3b_cont_unforced_140tu", SeqConfigV22(pm_half_cycle_steps=7000), iti_mode="cont_unforced", continuous_clock=True, clear_free_roll=False)
    # C4a: Pacemaker-gated intrinsic quiet-window inhibition during rest trough [4.4, 6.2] of 140tu cycle (ZERO external -8 ITI!)
    # Note: in 140tu cycle (half=70tu): [0, pi] = 70tu encode, [pi, 4.4] = 28tu free-roll, [4.4, 6.2] = 40tu intrinsic PM rest trough!
    eval_t2_condition(
        "C4a_pm_rest_trough_140tu",
        SeqConfigV22(pm_half_cycle_steps=7000, pm_quiet_inh_strength=4.0, pm_quiet_phase_lo=4.3, pm_quiet_phase_hi=6.2),
        iti_mode="cont_unforced", continuous_clock=True, clear_free_roll=False,
    )
    # C4b: Local slow homeostatic adaptation (unforced ITI, no external -8!)
    eval_t2_condition(
        "C4b_local_adapt_140tu",
        SeqConfigV22(pm_half_cycle_steps=7000, adapt_charge=0.12, adapt_decay=0.04, adapt_strength=4.0, adapt_thresh=0.55),
        iti_mode="cont_unforced", continuous_clock=True, clear_free_roll=False,
    )


def check_f4_s2_and_s10_dev():
    print("\n=== FALSIFIER 4 (DEV 101-105 + d394 seed 208 bug check): S2 mouth-in-gap & S10 rerace_match_retry ===")
    for clear_m in [False, True]:
        cfg = SeqConfigV22(clear_mouth_in_gap=clear_m)
        t2_j75, t2_j12, t2_rev, t2_skip, t3_j, t4_j = [], [], [], [], [], []
        for seed in DEV_SEEDS:
            # T2
            cues, acts = make_cues_and_actions(seed, 4, 4, cfg.width)
            org = SeqOrganismV22(acts, seed=seed, cfg=cfg)
            for _ in range(16):
                org.run_iti()
                for i in range(4):
                    org.present_cue(cues[i], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=i, run_ep=True)
            prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
            h = [org.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
            W = org.W_seq_c
            t2_rev.append(float(np.max([np.linalg.norm(W[a, :, b, :]) for a, b in zip(h[:-1], h[1:])])))
            t2_skip.append(float(np.linalg.norm(W[h[2], :, h[0], :])))
            erng = np.random.default_rng(seed + 85000); pmr = np.random.default_rng(seed + 185000)
            s75, s12 = [], []
            for _ in range(10):
                o = org.free_roll(cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                s12.append(score_chain(o, h, [0, 1, 2, 3])["joint_exact"])
                s75.append(score_chain(o, h, [0, 1, 2, 3], 376)["joint_exact"])
            t2_j75.append(float(np.mean(s75))); t2_j12.append(float(np.mean(s12)))

            # T3
            cues3, acts3 = make_cues_and_actions(seed + 500, 5, 5, cfg.width)
            org3 = SeqOrganismV22(acts3, seed=seed, cfg=cfg)
            ord_rng = np.random.default_rng(seed + 90500)
            for _ in range(16):
                brs = [(0, 2, 3), (1, 2, 4)]
                if ord_rng.random() < 0.5:
                    brs = brs[::-1]
                for br in brs:
                    org3.run_iti()
                    for idx in br:
                        org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
            prng = np.random.default_rng(seed + 91000); ppm = np.random.default_rng(seed + 191000)
            h3 = [org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
            erng = np.random.default_rng(seed + 95000); pmr = np.random.default_rng(seed + 195000)
            js = []
            for _ in range(10):
                for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                    o = org3.free_roll(cues3[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                    js.append(o["sequence"] == th and o["mouth_sequence"] == ta and o["dwell_spoken_actions"] == ta)
            t3_j.append(float(np.mean(js)))

            # T4
            cues4, acts4 = make_cues_and_actions(seed + 700, 3, 3, cfg.width)
            org4 = SeqOrganismV22(acts4, seed=seed, cfg=cfg)
            for ep in range(18):
                org4.run_iti()
                st = ep % 3
                for idx in [(st + k) % 3 for k in range(4)]:
                    org4.present_cue(cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
            prng = np.random.default_rng(seed + 98000); ppm = np.random.default_rng(seed + 198000)
            h4 = [org4.present_cue(cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(3)]
            erng = np.random.default_rng(seed + 99000); pmr = np.random.default_rng(seed + 199000)
            j2 = []
            for _ in range(10):
                o = org4.free_roll(cues4[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                rh = count_cyclic_prefix_hops(o["sequence"], h4)
                mh = count_cyclic_prefix_hops(o["mouth_sequence"], [0, 1, 2])
                dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], [0, 1, 2])
                j2.append(rh >= 6 and mh >= 6 and dmh >= 6)
            t4_j.append(float(np.mean(j2)))

        print(f"  clear_mouth_in_gap={str(clear_m):5s} | T2 J7.5={np.mean(t2_j75):.3f} J12={np.mean(t2_j12):.3f} max_rev={max(t2_rev):.4f} mean_skip={np.mean(t2_skip):.4f} | T3 J={np.mean(t3_j):.3f} | T4 J2r={np.mean(t4_j):.3f}")

    # Check S10 rerace_match_retry on already-published d394 seed 208 (T3) AND dev seeds 101-105
    for fix_flag, abar in [(False, 0.50), (True, 0.50), (True, 0.65)]:
        cfg = SeqConfigV22(fix_rerace_match_retry=fix_flag, accept_bar=abar)
        cues3, acts3 = make_cues_and_actions(208 + 500, 5, 5, cfg.width)
        org3 = SeqOrganismV22(acts3, seed=208, cfg=cfg)
        ord_rng = np.random.default_rng(208 + 90500)
        for _ in range(16):
            brs = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                brs = brs[::-1]
            for br in brs:
                org3.run_iti()
                for idx in br:
                    org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        prng = np.random.default_rng(208 + 91000); ppm = np.random.default_rng(208 + 191000)
        h3 = [org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
        print(f"  [S10 diag d394 seed 208 T3] fix={str(fix_flag):5s} accept_bar={abar:.2f} | homes={h3} distinct={len(set(h3))==5} stats={org3.carving_stats}")


if __name__ == "__main__":
    t0 = time.time()
    check_f1_scalar_dev()
    check_f2_gamma_and_nofat_dev()
    check_f3_continuous_clock_dev()
    check_f4_s2_and_s10_dev()
    print(f"\nDev exploration finished in {time.time() - t0:.1f}s")
