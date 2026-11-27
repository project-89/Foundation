"""
Dev-only diagnostic #2 (STRICTLY dev seeds 101-105):
Verifies exact d405 ctx defaults (ctx_baseline=0.90, ctx_min=0.45, ctx_max=1.45),
wc_clear_rate=0.033, pre-pi drift buffer (+2.6 tu), and roll_steps=1100 (11.0 tu)
on W1 (delayed distractor + extended silent delay) and W2 (causal mid-delay ablation + delay sweep).
"""

from __future__ import annotations

import os
import time

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np
from seq_organism_v2_4 import DT, SeqConfigV24, SeqOrganismV24, make_cues_and_actions


def check_wc_ode(wc_well=0.25, wc_theta=0.40, wc_clear_rate=0.033):
    w = 1.0
    t_th, t_01 = None, None
    vals = {}
    for step in range(1, 15001):
        t = step * DT
        dw = wc_well * w * (1.0 - w) * (w - wc_theta) - wc_clear_rate * w
        w = max(0.0, min(1.0, w + DT * dw))
        for mark in (15, 25, 35, 50, 80, 100):
            if abs(t - mark) < 1e-6:
                vals[mark] = round(w, 4)
        if t_th is None and w < wc_theta:
            t_th = round(t, 2)
        if t_01 is None and w < 0.01:
            t_01 = round(t, 2)
    print(f"[WC 1D ODE] clear={wc_clear_rate} | {vals} | t(<theta)={t_th}tu, t(<0.01)={t_01}tu", flush=True)


def run_dev_w12(seeds=(101, 102, 103, 104, 105)):
    for arm_name, wc_mode in [("Passive_slow_bell", 0), ("Active_WC_latch", 1)]:
        t0 = time.time()
        acc_dist, acc_silent, acc_abl, exit_dist, exit_abl = [], [], [], [], []
        probe_g_max, max_wc_iti, wc_at_rel_ok = [], [], []
        sweep = {5: [], 15: [], 30: [], 50: []}
        for seed in seeds:
            cfg = SeqConfigV24(refrac_mode=6, wc_mode=wc_mode)
            cues, actions = make_cues_and_actions(seed + 500, n_cues=7, n_actions=7, width=cfg.width)
            org = SeqOrganismV24(actions, seed=seed, cfg=cfg)
            ord_rng = np.random.default_rng(seed + 90500)

            for _ in range(4):
                for d_idx in (5, 6):
                    org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
                    org.present_cue(cues[d_idx], learn_keys=True, learn_seq=False, learn_ctx=False, target_action=d_idx, run_ep=True, continuous_clock=True)

            for _ in range(16):
                branches = [(0, 2, 3), (1, 2, 4)]
                if ord_rng.random() < 0.5:
                    branches = branches[::-1]
                for br in branches:
                    info = org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
                    max_wc_iti.append(info["max_wc_after"])
                    for idx in br:
                        org.present_cue(cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True, continuous_clock=True)

            cl_p = org.clone()
            cl_p.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
            prng, ppm = np.random.default_rng(seed + 91000), np.random.default_rng(seed + 191000)
            homes = [cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm)["winner"] for i in range(7)]
            mP, mQ, mA, mB, mC, mX1, mX2 = homes

            # 1) Primary W1: Distractors X1, X2 + 25-tu obs-OFF delay (6 trials/branch = 12 trials)
            cl_e = org.clone()
            erng, pmr = np.random.default_rng(seed + 95000), np.random.default_rng(seed + 195000)
            hits, exits = [], []
            for _ in range(6):
                for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                    o = cl_e.delayed_distractor_probe(
                        cues[ci], cues[2], distractor_cues=[cues[5], cues[6]],
                        pre_distractor_tu=1.5, post_distractor_tu=25.0, between_distractors_tu=2.0,
                        roll_steps=1100, ablate_wc_mid_delay=False, rng=erng, pm_rng=pmr,
                    )
                    sp = o["sequence"]
                    hits.append((sp == [mA, tgt_reg]) and (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act]))
                    exits.append(len(sp) >= 2 and sp[0] == mA and sp[1] in (mB, mC))
                    probe_g_max.append(o["probe_max_gate"])
                    wc_at_rel_ok.append(float(o["wc_at_release"][homes[ci]]))
            acc_dist.append(float(np.mean(hits)))
            exit_dist.append(float(np.mean(exits)))

            # 2) Pure silent obs-OFF delay (NO distractors, 35-tu obs-OFF!)
            cl_s = org.clone()
            srng, spmr = np.random.default_rng(seed + 95500), np.random.default_rng(seed + 195500)
            shits = []
            for _ in range(4):
                for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                    o = cl_s.delayed_distractor_probe(
                        cues[ci], cues[2], distractor_cues=[],
                        pre_distractor_tu=0.0, post_distractor_tu=35.0,
                        roll_steps=1100, ablate_wc_mid_delay=False, rng=srng, pm_rng=spmr,
                    )
                    sp = o["sequence"]
                    shits.append((sp == [mA, tgt_reg]) and (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act]))
            acc_silent.append(float(np.mean(shits)))

            # 3) W2: Causal mid-delay ablation on identical distractor+delay task
            cl_ab = org.clone()
            arng, apmr = np.random.default_rng(seed + 95000), np.random.default_rng(seed + 195000)
            ahits, aexits = [], []
            for _ in range(6):
                for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                    o = cl_ab.delayed_distractor_probe(
                        cues[ci], cues[2], distractor_cues=[cues[5], cues[6]],
                        pre_distractor_tu=1.5, post_distractor_tu=25.0, between_distractors_tu=2.0,
                        roll_steps=1100, ablate_wc_mid_delay=True, rng=arng, pm_rng=apmr,
                    )
                    sp = o["sequence"]
                    ahits.append((sp == [mA, tgt_reg]) and (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act]))
                    aexits.append(len(sp) >= 2 and sp[0] == mA and sp[1] in (mB, mC))
            acc_abl.append(float(np.mean(ahits)))
            exit_abl.append(float(np.mean(aexits)))

            # 4) Delay sweep: X1 + post_distractor_tu in {5, 15, 30, 50}
            for d_tu in (5, 15, 30, 50):
                cl_sw = org.clone()
                drng, dpmr = np.random.default_rng(seed + 96000 + d_tu), np.random.default_rng(seed + 196000 + d_tu)
                dh = []
                for _ in range(3):
                    for ci, tgt_reg, tgt_act in [(0, mB, 3), (1, mC, 4)]:
                        o = cl_sw.delayed_distractor_probe(
                            cues[ci], cues[2], distractor_cues=[cues[5]],
                            pre_distractor_tu=1.5, post_distractor_tu=float(d_tu),
                            roll_steps=1100, ablate_wc_mid_delay=False, rng=drng, pm_rng=dpmr,
                        )
                        sp = o["sequence"]
                        dh.append((sp == [mA, tgt_reg]) and (o["mouth_sequence"] == [2, tgt_act]) and (o["dwell_spoken_actions"] == [2, tgt_act]))
                sweep[d_tu].append(float(np.mean(dh)))

            print(
                f"  [{arm_name:17s} s={seed}] dist={acc_dist[-1]:.2f} (ex={exit_dist[-1]:.2f}) "
                f"sil35={acc_silent[-1]:.2f} abl={acc_abl[-1]:.2f} (ex={exit_abl[-1]:.2f}) | "
                f"sw={sweep[5][-1]:.2f}/{sweep[15][-1]:.2f}/{sweep[30][-1]:.2f}/{sweep[50][-1]:.2f}",
                flush=True,
            )

        print(
            f"SUMMARY {arm_name:17s} ({time.time()-t0:.1f}s) | "
            f"dist={np.mean(acc_dist):.3f} (ex={np.mean(exit_dist):.3f}) sil35={np.mean(acc_silent):.3f} "
            f"abl={np.mean(acc_abl):.3f} (ex={np.mean(exit_abl):.3f}) | "
            f"sw={ {k: round(float(np.mean(v)), 3) for k, v in sweep.items()} } | "
            f"max_probe_g={max(probe_g_max):.3f} max_wc_iti={max(max_wc_iti):.4f} mean_wc_rel={np.mean(wc_at_rel_ok):.3f}\n",
            flush=True,
        )


if __name__ == "__main__":
    check_wc_ode(0.25, 0.40, 0.033)
    run_dev_w12((101, 102, 103, 104, 105))
