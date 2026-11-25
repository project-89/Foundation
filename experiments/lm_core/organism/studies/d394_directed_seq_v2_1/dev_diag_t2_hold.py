"""
Dev-seed diagnostic (seeds 101-105 ONLY):
1. Inspect why Test 2 at 1200 steps had reg_exact=0.68 vs mouth_exact=0.94.
2. Test fat_inh in {0.0, 0.10, 0.20, 0.30, 0.40} at seq_scale in {22.0, 26.0} on Tests 2, 3, 4
   with bell_hold=False, fast_decay=0.13, slow_decay=0.075, iti_tu=55.0.
"""
from __future__ import annotations

import json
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

from seq_organism_v2_1 import SeqConfigV21, SeqOrganismV21, make_cues_and_actions

DEV_SEEDS = [101, 102, 103, 104, 105]


def count_cyclic_prefix_hops(seq: list[int], cycle: list[int]) -> int:
    n = 0
    L = len(cycle)
    for k, val in enumerate(seq):
        if val == cycle[k % L]:
            n += 1
        else:
            break
    return max(0, n - 1)


def main():
    # First inspect failure sequences at fat_inh=0.40, seq_scale=22.0 on seed 101-105
    base_cfg = SeqConfigV21(
        bell_hold=False, fast_decay=0.13, slow_decay=0.075, iti_tu=55.0,
        ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90,
    )
    print("=== Inspecting Test 2 (1200 steps) non-exact sequences at fat_inh=0.40, seq_scale=22.0 ===")
    orgs2, homes2_all, cues2_all = {}, {}, {}
    orgs3, homes3_all, cues3_all = {}, {}, {}
    orgs4, homes4_all, cues4_all = {}, {}, {}

    for seed in DEV_SEEDS:
        cues2, acts2 = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=base_cfg.width)
        org2 = SeqOrganismV21(acts2, seed=seed, cfg=base_cfg)
        for ep in range(16):
            org2.run_iti()
            for idx in range(4):
                org2.present_cue(cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        prng = np.random.default_rng(seed + 80000)
        h2 = [org2.present_cue(cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng)["winner"] for i in range(4)]
        orgs2[seed], homes2_all[seed], cues2_all[seed] = org2, h2, cues2

        # Print failures at fat_inh=0.40
        lmap = {h: lbl for h, lbl in zip(h2, ["A", "B", "C", "D"])}
        erng = np.random.default_rng(seed + 85000)
        pm_rng = np.random.default_rng(seed + 185000)
        fails = []
        for r in range(10):
            out = org2.free_roll(
                cues2[0], cue_steps=180, roll_steps=1200, seq_scale=22.0, ctx_gain=0.0,
                mouth_from_hidden_scale=base_cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng, pm_rng=pm_rng,
            )
            if out["sequence"] != h2:
                fails.append(([lmap.get(x, f"r{x}") for x in out["sequence"]], [round(d, 2) for d in out["dwells_tu"]], out["mouth_sequence"]))
        print(f"  seed {seed} fails ({len(fails)}/10): {fails[:3]}")

        # Also train Test 3 and Test 4 once (weights don't depend on fat_inh or seq_scale because g_roll==0 in train!)
        cues3, acts3 = make_cues_and_actions(seed + 500, n_cues=5, n_actions=5, width=base_cfg.width)
        org3 = SeqOrganismV21(acts3, seed=seed, cfg=base_cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for ep in range(16):
            branches = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                branches = branches[::-1]
            for br in branches:
                org3.run_iti()
                for idx in br:
                    org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        prng3 = np.random.default_rng(seed + 91000)
        h3 = [org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng3)["winner"] for i in range(5)]
        orgs3[seed], homes3_all[seed], cues3_all[seed] = org3, h3, cues3

        cues4, acts4 = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=base_cfg.width)
        org4 = SeqOrganismV21(acts4, seed=seed, cfg=base_cfg)
        for ep in range(18):
            org4.run_iti()
            start = ep % 3
            for idx in [(start + k) % 3 for k in range(4)]:
                org4.present_cue(cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        prng4 = np.random.default_rng(seed + 98000)
        h4 = [org4.present_cue(cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng4)["winner"] for i in range(3)]
        orgs4[seed], homes4_all[seed], cues4_all[seed] = org4, h4, cues4

    print("\n=== Sweeping (fat_inh, seq_scale) on dev seeds 101-105 across Tests 2 (1200 steps), 3, 4 ===")
    for fat_inh in [0.0, 0.10, 0.15, 0.20, 0.30, 0.40]:
        for ss in [22.0, 26.0]:
            t2_re, t2_me, t2_je, t2_d_dwell = [], [], [], []
            t3_re, t3_je, t3_he = [], [], []
            t4_hops, t4_j2 = [], []
            for seed in DEV_SEEDS:
                # T2
                erng = np.random.default_rng(seed + 85000)
                pm_rng = np.random.default_rng(seed + 185000)
                h2 = homes2_all[seed]
                for _ in range(10):
                    out = orgs2[seed].free_roll(
                        cues2_all[seed][0], cue_steps=180, roll_steps=1200, seq_scale=ss, ctx_gain=0.0,
                        fat_inh=fat_inh, mouth_from_hidden_scale=base_cfg.mouth_free_gain,
                        mouth_coherence_thresh=0.68, rng=erng, pm_rng=pm_rng,
                    )
                    re = (out["sequence"] == h2)
                    me = (out["mouth_sequence"] == [0, 1, 2, 3])
                    dme = (out["dwell_spoken_actions"] == [0, 1, 2, 3])
                    t2_re.append(re)
                    t2_me.append(me)
                    t2_je.append(re and me and dme)
                    if re:
                        t2_d_dwell.append(out["dwells_tu"][-1])
                # T3
                erng3 = np.random.default_rng(seed + 95000)
                pm_rng3 = np.random.default_rng(seed + 195000)
                rP, rQ, rA3, rB3, rC3 = homes3_all[seed]
                for _ in range(10):
                    op = orgs3[seed].free_roll(
                        cues3_all[seed][0], cue_steps=180, roll_steps=650, seq_scale=ss, ctx_gain=base_cfg.ctx_gain,
                        fat_inh=fat_inh, mouth_from_hidden_scale=base_cfg.mouth_free_gain,
                        mouth_coherence_thresh=0.68, rng=erng3, pm_rng=pm_rng3,
                    )
                    re = (op["sequence"] == [rP, rA3, rB3])
                    me = (op["mouth_sequence"] == [0, 2, 3])
                    dme = (op["dwell_spoken_actions"] == [0, 2, 3])
                    t3_re.append(re)
                    t3_je.append(re and me and dme)
                    if rA3 in op["sequence"]:
                        ai = op["sequence"].index(rA3)
                        if ai + 1 < len(op["sequence"]):
                            t3_he.append(op["sequence"][ai + 1] == rB3)
                    oq = orgs3[seed].free_roll(
                        cues3_all[seed][1], cue_steps=180, roll_steps=650, seq_scale=ss, ctx_gain=base_cfg.ctx_gain,
                        fat_inh=fat_inh, mouth_from_hidden_scale=base_cfg.mouth_free_gain,
                        mouth_coherence_thresh=0.68, rng=erng3, pm_rng=pm_rng3,
                    )
                    re = (oq["sequence"] == [rQ, rA3, rC3])
                    me = (oq["mouth_sequence"] == [1, 2, 4])
                    dme = (oq["dwell_spoken_actions"] == [1, 2, 4])
                    t3_re.append(re)
                    t3_je.append(re and me and dme)
                    if rA3 in oq["sequence"]:
                        ai = oq["sequence"].index(rA3)
                        if ai + 1 < len(oq["sequence"]):
                            t3_he.append(oq["sequence"][ai + 1] == rC3)
                # T4
                erng4 = np.random.default_rng(seed + 99000)
                pm_rng4 = np.random.default_rng(seed + 199000)
                h4 = homes4_all[seed]
                for _ in range(10):
                    out = orgs4[seed].free_roll(
                        cues4_all[seed][0], cue_steps=180, roll_steps=1650, seq_scale=ss, ctx_gain=0.0,
                        fat_inh=fat_inh, mouth_from_hidden_scale=base_cfg.mouth_free_gain,
                        mouth_coherence_thresh=0.68, rng=erng4, pm_rng=pm_rng4,
                    )
                    rh = count_cyclic_prefix_hops(out["sequence"], h4)
                    mh = count_cyclic_prefix_hops(out["mouth_sequence"], [0, 1, 2])
                    dmh = count_cyclic_prefix_hops(out["dwell_spoken_actions"], [0, 1, 2])
                    t4_hops.append(rh)
                    t4_j2.append((rh >= 6) and (mh >= 6) and (dmh >= 6))

            print(
                f"fat_inh={fat_inh:.2f} ss={ss:4.1f} | "
                f"T2(12tu): reg={np.mean(t2_re):.2f} mouth={np.mean(t2_me):.2f} JOINT={np.mean(t2_je):.2f} D_dwell={np.mean(t2_d_dwell) if t2_d_dwell else 0:.2f}tu | "
                f"T3: reg={np.mean(t3_re):.2f} JOINT={np.mean(t3_je):.2f} exit={np.mean(t3_he) if t3_he else 0:.3f} | "
                f"T4: hops={np.mean(t4_hops):.2f} JOINT2={np.mean(t4_j2):.2f}"
            )


if __name__ == "__main__":
    main()
