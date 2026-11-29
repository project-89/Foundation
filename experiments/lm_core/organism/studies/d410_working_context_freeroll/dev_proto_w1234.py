"""
Dev-only prototype (STRICTLY dev seeds 101-105) for Wave 6 Track 6B (d410_working_context_freeroll).
Tests:
  0. Exact 1D ODE passage time of bistable working-context latch under FHN DOWN state.
  1. W1 & W2: Delayed distractor-interleaved context branching (active WC latch vs passive slow_bell,
     plus causal mid-delay ablation and delay sweep Delta = 5, 15, 30, 50 tu).
  2. W3: Flux-gated FHN homeostat (refrac_mode=6) vs static-timeout FHN (refrac_mode=5) vs C3b
     on 80-tu T4 cyclic free-roll AND T2 unforced ITI D->A clearing.
  3. W4: Zero EP perturbation (max_refrac_inh_during_ep == 0.0, max_ep_grad_rel_err == 0.0, e2e_dC).
"""

from __future__ import annotations

import os
import sys
import time

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np
from seq_organism_v2_4 import (
    DT,
    LIT_THRESHOLD,
    SeqConfigV24,
    SeqOrganismV24,
    make_cues_and_actions,
)


def check_wc_ode_timescales(wc_well=0.25, wc_theta=0.40, wc_clear_rate=0.028):
    w = 1.0
    t_half = None
    t_zero = None
    w_at_25 = None
    w_at_50 = None
    w_at_100 = None
    for step in range(1, 15001):
        t = step * DT
        dw = wc_well * w * (1.0 - w) * (w - wc_theta) - wc_clear_rate * w
        w = max(0.0, min(1.0, w + DT * dw))
        if abs(t - 25.0) < 1e-6:
            w_at_25 = w
        if abs(t - 50.0) < 1e-6:
            w_at_50 = w
        if abs(t - 100.0) < 1e-6:
            w_at_100 = w
        if t_half is None and w < wc_theta:
            t_half = t
        if t_zero is None and w < 0.01:
            t_zero = t
    print(
        f"[WC 1D ODE] well={wc_well} theta={wc_theta} clear={wc_clear_rate} | "
        f"w(25tu)={w_at_25:.3f} w(50tu)={w_at_50:.3f} w(100tu)={w_at_100:.4f} | "
        f"t(<theta)={t_half} tu, t(<0.01)={t_zero} tu",
        flush=True,
    )


def count_cyclic_prefix_hops(seq: list[int], cycle: list[int]) -> int:
    n = 0
    L = len(cycle)
    for k, val in enumerate(seq):
        if val == cycle[k % L]:
            n += 1
        else:
            break
    return max(0, n - 1)


def test_w3_t2_and_t4(seeds=(101, 102, 103)):
    print("\n=== DEV TEST W3: Flux-Gated FHN (mode=6) vs Static FHN (mode=5) vs C3b (mode=0) ===", flush=True)
    for mode_name, rmode, flux_gain, flux_thresh in [
        ("C3b_unforced", 0, 0.0, 2.0),
        ("M5_d405_fhn", 5, 0.0, 2.0),
        ("M6_flux_fhn", 6, 0.45, 2.0),
    ]:
        t0 = time.time()
        t2_da, t2_lit, t2_lastlit, t2_flux_iti, t2_ep_err, t2_r_ep = [], [], [], [], [], []
        t4_lastlit80, t4_hops80, t4_mhops80, t4_flux80, t4_r_roll80, t4_lit_iti = [], [], [], [], [], []
        for seed in seeds:
            cfg = SeqConfigV24(
                refrac_mode=rmode,
                refrac_flux_gain=flux_gain,
                refrac_flux_thresh=flux_thresh,
                wc_mode=0,
            )
            # --- T2 ---
            cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
            org = SeqOrganismV24(actions, seed=seed, cfg=cfg)
            lits, llits, fls = [], [], []
            for _ in range(16):
                info = org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
                lits.append(info["lit_frac"])
                llits.append(info["last_lit_tu"])
                fls.append(info["mean_flux"])
                for idx in range(4):
                    org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=True)
            # EP grad error check
            cl_a, cl_f = org.clone(), org.clone()
            reg3 = int(np.argmax(cl_a.register_powers()))
            mask = np.ones(cfg.width, dtype=bool)
            ga, _, _ = cl_a.ep_measure(cues[3], mask, actions[3], reg3, refrac_freeze_override=False, rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000))
            gf, _, _ = cl_f.ep_measure(cues[3], mask, actions[3], reg3, refrac_freeze_override=True, rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000))
            ep_err = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))
            # Homes
            cl_p = org.clone()
            cl_p.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
            prng, ppm = np.random.default_rng(seed + 80000), np.random.default_rng(seed + 180000)
            homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
            da = float(np.linalg.norm(org.W_seq_c[homes[0], :, homes[3], :]))
            t2_da.append(da)
            t2_lit.append(float(np.mean(lits)))
            t2_lastlit.append(float(np.mean(llits)))
            t2_flux_iti.append(float(np.mean(fls)))
            t2_ep_err.append(ep_err)
            t2_r_ep.append(float(org.carving_stats["max_refrac_inh_during_ep"]))

            # --- T4 + 80-tu free-roll ---
            cues4, actions4 = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
            org4 = SeqOrganismV24(actions4, seed=seed, cfg=cfg)
            lits4 = []
            for ep in range(18):
                info4 = org4.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
                lits4.append(info4["lit_frac"])
                st = ep % 3
                for idx in [(st + k) % 3 for k in range(4)]:
                    org4.present_cue(cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True, continuous_clock=True)
            cl_p4 = org4.clone()
            cl_p4.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
            prng4, ppm4 = np.random.default_rng(seed + 98000), np.random.default_rng(seed + 198000)
            homes4 = [cl_p4.present_cue(cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, continuous_clock=False, rng=prng4, pm_rng=ppm4)["winner"] for i in range(3)]

            # 3 x 80-tu free-roll trials
            ll80_s, rh80_s, mh80_s, fl80_s, ri80_s = [], [], [], [], []
            cl_l = org4.clone()
            lrng, lpm = np.random.default_rng(seed + 99500), np.random.default_rng(seed + 199500)
            for _ in range(3):
                ol = cl_l.free_roll(
                    cues4[0], cue_steps=180, roll_steps=8000, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                    mouth_from_hidden_scale=cfg.mouth_free_gain, clear_state=False, continuous_clock=True,
                    rng=lrng, pm_rng=lpm,
                )
                ll80_s.append(ol["last_lit_tu"])
                rh80_s.append(count_cyclic_prefix_hops(ol["sequence"], homes4))
                mh80_s.append(count_cyclic_prefix_hops(ol["mouth_sequence"], [0, 1, 2]))
                fl80_s.append(ol["roll_mean_flux"])
                ri80_s.append(ol["roll_max_refrac_inh"])
            t4_lastlit80.append(float(np.mean(ll80_s)))
            t4_hops80.append(float(np.mean(rh80_s)))
            t4_mhops80.append(float(np.mean(mh80_s)))
            t4_flux80.append(float(np.mean(fl80_s)))
            t4_r_roll80.append(float(max(ri80_s)))
            t4_lit_iti.append(float(np.mean(lits4)))

        print(
            f"  {mode_name:14s} ({time.time()-t0:.1f}s) | "
            f"T2: D->A={np.mean(t2_da):.4f} (max={np.max(t2_da):.4f}), lit={np.mean(t2_lit):.3f}, last_lit={np.mean(t2_lastlit):.1f}tu, "
            f"iti_flux={np.mean(t2_flux_iti):.2f}, ep_err={np.max(t2_ep_err):.2e}, rEP={np.max(t2_r_ep):.2e} | "
            f"T4 80tu: last_lit={np.mean(t4_lastlit80):.1f}tu, reg_hops={np.mean(t4_hops80):.1f}, mouth_hops={np.mean(t4_mhops80):.1f}, "
            f"roll_flux={np.mean(t4_flux80):.2f}, max_rRoll={np.max(t4_r_roll80):.2f}, t4_iti_lit={np.mean(t4_lit_iti):.3f}",
            flush=True,
        )


def test_w1_w2_working_context(seeds=(101, 102, 103)):
    print("\n=== DEV TEST W1 & W2: Delayed Distractor Working-Context Latch vs Passive Carry ===", flush=True)
    for arm_name, wc_mode in [("Passive_slow_bell", 0), ("Active_WC_latch", 1)]:
        t0 = time.time()
        acc_dist, acc_abl, exit_dist, exit_abl = [], [], [], []
        sweep_accs = {5: [], 15: [], 30: [], 50: []}
        wc_ep_errs, max_wc_after_iti = [], []
        for seed in seeds:
            cfg = SeqConfigV24(refrac_mode=6, wc_mode=wc_mode)
            # 7 cues/actions: 0=P, 1=Q, 2=A, 3=B, 4=C, 5=X1, 6=X2
            cues, actions = make_cues_and_actions(seed + 500, n_cues=7, n_actions=7, width=cfg.width)
            org = SeqOrganismV24(actions, seed=seed, cfg=cfg)
            ord_rng = np.random.default_rng(seed + 90500)

            # Familiarize distractor cues X1 (5) and X2 (6) as real sensory cues (4 episodes each)
            for _ in range(4):
                for d_idx in (5, 6):
                    org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
                    org.present_cue(cues[d_idx], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=d_idx, run_ep=True, continuous_clock=True)

            # Train branching P->A->B and Q->A->C (16 alternating blocks)
            for _ in range(16):
                branches = [(0, 2, 3), (1, 2, 4)]
                if ord_rng.random() < 0.5:
                    branches = branches[::-1]
                for br in branches:
                    info = org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
                    max_wc_after_iti.append(info["max_wc_after"])
                    for idx in br:
                        org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True, continuous_clock=True)

            # EP grad error (active refrac+wc vs frozen refrac+wc)
            cl_a, cl_f = org.clone(), org.clone()
            reg_cur = int(np.argmax(cl_a.register_powers()))
            mask = np.ones(cfg.width, dtype=bool)
            ga, _, _ = cl_a.ep_measure(cues[3], mask, actions[3], reg_cur, refrac_freeze_override=False, wc_freeze_override=False, rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100))
            gf, _, _ = cl_f.ep_measure(cues[3], mask, actions[3], reg_cur, refrac_freeze_override=True, wc_freeze_override=True, rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100))
            wc_ep_errs.append(float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12)))

            # Probe homes
            cl_p = org.clone()
            cl_p.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
            prng, ppm = np.random.default_rng(seed + 91000), np.random.default_rng(seed + 191000)
            homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm)["winner"] for i in range(7)]
            mP, mQ, mA, mB, mC, mX1, mX2 = homes
            distinct = (len(set(homes)) == 7)

            # Primary W1 test: Commit (P or Q) -> 1.5tu -> Distractor X1 -> 2.0tu -> Distractor X2 -> 25tu obs-OFF -> Probe A -> Readout (B or C)
            cl_e = org.clone()
            erng, pmr = np.random.default_rng(seed + 95000), np.random.default_rng(seed + 195000)
            hits, exits, dist_ok = [], [], []
            for _ in range(4):
                for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                    o = cl_e.delayed_distractor_probe(
                        cues[ci], cues[2],
                        distractor_cues=[cues[5], cues[6]],
                        pre_distractor_tu=1.5, post_distractor_tu=25.0, between_distractors_tu=2.0,
                        ablate_wc_mid_delay=False, rng=erng, pm_rng=pmr,
                    )
                    sp = o["sequence"]
                    ok_reg = (sp == [mA, tgt_reg])
                    ok_m = (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act])
                    hits.append(ok_reg and ok_m)
                    exits.append(len(sp) >= 2 and sp[0] == mA and sp[1] in (mB, mC))
                    dist_ok.append(o["distractor_winners"] == [mX1, mX2])
            acc_dist.append(float(np.mean(hits)))
            exit_dist.append(float(np.mean(exits)))

            # W2 Causal mid-delay ablation (only meaningful for Active_WC_latch, run on both for comparison)
            cl_ab = org.clone()
            arng, apmr = np.random.default_rng(seed + 95000), np.random.default_rng(seed + 195000)
            hits_ab, exits_ab = [], []
            for _ in range(4):
                for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                    o = cl_ab.delayed_distractor_probe(
                        cues[ci], cues[2],
                        distractor_cues=[cues[5], cues[6]],
                        pre_distractor_tu=1.5, post_distractor_tu=25.0, between_distractors_tu=2.0,
                        ablate_wc_mid_delay=True, rng=arng, pm_rng=apmr,
                    )
                    sp = o["sequence"]
                    ok_reg = (sp == [mA, tgt_reg])
                    ok_m = (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act])
                    hits_ab.append(ok_reg and ok_m)
                    exits_ab.append(len(sp) >= 2 and sp[0] == mA and sp[1] in (mB, mC))
            acc_abl.append(float(np.mean(hits_ab)))
            exit_abl.append(float(np.mean(exits_ab)))

            # Delay sweep: X1 + post_distractor_tu in {5, 15, 30, 50}
            for d_tu in (5, 15, 30, 50):
                cl_sw = org.clone()
                srng, spmr = np.random.default_rng(seed + 96000 + d_tu), np.random.default_rng(seed + 196000 + d_tu)
                sh = []
                for _ in range(2):
                    for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                        o = cl_sw.delayed_distractor_probe(
                            cues[ci], cues[2],
                            distractor_cues=[cues[5]],
                            pre_distractor_tu=1.5, post_distractor_tu=float(d_tu),
                            ablate_wc_mid_delay=False, rng=srng, pm_rng=spmr,
                        )
                        sp = o["sequence"]
                        sh.append((sp == [mA, tgt_reg]) and (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act]))
                sweep_accs[d_tu].append(float(np.mean(sh)))

            print(
                f"    [seed {seed}] distinct7={distinct} dist_ok={np.mean(dist_ok):.2f} | "
                f"W_ctx[B,P]={org.W_ctx[mB,mP]:.2f} W_ctx[C,Q]={org.W_ctx[mC,mQ]:.2f} "
                f"W_ctx[B,Q]={org.W_ctx[mB,mQ]:.2f} W_ctx[C,P]={org.W_ctx[mC,mP]:.2f} | "
                f"intact={acc_dist[-1]:.2f} (exit={exit_dist[-1]:.2f}) abl={acc_abl[-1]:.2f} (exit={exit_abl[-1]:.2f}) | "
                f"sweep(5/15/30/50)={sweep_accs[5][-1]:.2f}/{sweep_accs[15][-1]:.2f}/{sweep_accs[30][-1]:.2f}/{sweep_accs[50][-1]:.2f}",
                flush=True,
            )

        print(
            f"  SUMMARY {arm_name:18s} ({time.time()-t0:.1f}s) | "
            f"intact={np.mean(acc_dist):.3f} abl={np.mean(acc_abl):.3f} | "
            f"sweep={ {k: round(float(np.mean(v)), 3) for k, v in sweep_accs.items()} } | "
            f"max_ep_err={np.max(wc_ep_errs):.2e} max_wc_after_iti={np.max(max_wc_after_iti):.4f}",
            flush=True,
        )


if __name__ == "__main__":
    check_wc_ode_timescales(0.25, 0.40, 0.028)
    check_wc_ode_timescales(0.25, 0.40, 0.026)
    test_w3_t2_and_t4((101, 102, 103))
    test_w1_w2_working_context((101, 102, 103))
