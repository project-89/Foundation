"""
Quick dev-seed check (101-105 ONLY): compare fat_inh=0.00 vs 0.15 at seq_scale=26.0,
fast_decay=0.13, slow_decay=0.075, iti_tu=55.0 (bell_hold=False everywhere),
checking T2 at 7.5tu AND 12.0tu, T2 sym_edge, T3 sym_both_edge, and T4 sym_edge.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np

from seq_organism_v2_1 import (
    SeqConfigV21,
    SeqOrganismV21,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    hermitian_symmetrize_blocks,
    make_cues_and_actions,
    symmetrize_ctx,
)

DEV_SEEDS = [101, 102, 103, 104, 105]


def count_cyclic_prefix_hops(seq, cycle):
    n = 0
    L = len(cycle)
    for k, v in enumerate(seq):
        if v == cycle[k % L]:
            n += 1
        else:
            break
    return max(0, n - 1)


def score_prefix_horizon(out, homes, targets, max_samples=376):
    # 750 steps / power_every=2 -> 375 samples + 1 init = 376
    p = out["power_traj"][:max_samples]
    ma = out["mouth_actions"][:max_samples]
    ms = out["mouth_scores"][:max_samples]
    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=0.68, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    re = (rseq == homes)
    me = (mseq == targets)
    dme = (dm == targets)
    return re, me, (re and me and dme)


def main():
    base_cfg = SeqConfigV21(
        bell_hold=False, fast_decay=0.13, slow_decay=0.075, iti_tu=55.0,
        ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90, seq_scale=26.0,
    )
    for fat_inh in [0.00, 0.15]:
        t2_75_j, t2_12_j, t2_12_p4, t2_sym_j, t2_zero_stall75, t2_zero_stall12 = [], [], [], [], [], []
        t3_dir_j, t3_symboth_j, t3_ctxoff_j = [], [], []
        t4_dir_j2, t4_sym_j2 = [], []
        for seed in DEV_SEEDS:
            # T2
            cues2, acts2 = make_cues_and_actions(seed, 4, 4, base_cfg.width)
            org2 = SeqOrganismV21(acts2, seed=seed, cfg=base_cfg)
            for _ in range(16):
                org2.run_iti()
                for idx in range(4):
                    org2.present_cue(cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
            prng = np.random.default_rng(seed + 80000)
            h2 = [org2.present_cue(cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng)["winner"] for i in range(4)]
            W_sym_e = hermitian_symmetrize_blocks(org2.W_seq_c, mode="edge")
            for cname, Wmat, ss in [("dir", org2.W_seq_c, 26.0), ("sym_e", W_sym_e, 26.0), ("zero", np.zeros_like(org2.W_seq_c), 0.0)]:
                erng = np.random.default_rng(seed + 85000)
                pm_rng = np.random.default_rng(seed + 185000)
                for _ in range(10):
                    out = org2.free_roll(
                        cues2[0], cue_steps=180, roll_steps=1200, seq_scale=ss, ctx_gain=0.0,
                        fat_inh=fat_inh, mouth_from_hidden_scale=2.4, W_seq_c_override=Wmat,
                        mouth_coherence_thresh=0.68, rng=erng, pm_rng=pm_rng,
                    )
                    re75, me75, j75 = score_prefix_horizon(out, h2, [0, 1, 2, 3], 376)
                    re12 = (out["sequence"] == h2)
                    me12 = (out["mouth_sequence"] == [0, 1, 2, 3])
                    dme12 = (out["dwell_spoken_actions"] == [0, 1, 2, 3])
                    j12 = re12 and me12 and dme12
                    p4_12 = (len(out["sequence"]) >= 4 and out["sequence"][:4] == h2)
                    if cname == "dir":
                        t2_75_j.append(j75)
                        t2_12_j.append(j12)
                        t2_12_p4.append(p4_12)
                    elif cname == "sym_e":
                        t2_sym_j.append(j12)
                    else:
                        rseq75, _, _ = extract_lit_sequence_with_spans(out["power_traj"][:376], min_dwell_samples=3, dt_per_sample=0.02)
                        t2_zero_stall75.append(rseq75 == [h2[0]])
                        t2_zero_stall12.append(out["sequence"] == [h2[0]])

            # T3
            cues3, acts3 = make_cues_and_actions(seed + 500, 5, 5, base_cfg.width)
            org3 = SeqOrganismV21(acts3, seed=seed, cfg=base_cfg)
            ord_rng = np.random.default_rng(seed + 90500)
            for _ in range(16):
                branches = [(0, 2, 3), (1, 2, 4)]
                if ord_rng.random() < 0.5:
                    branches = branches[::-1]
                for br in branches:
                    org3.run_iti()
                    for idx in br:
                        org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
            prng3 = np.random.default_rng(seed + 91000)
            h3 = [org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng3)["winner"] for i in range(5)]
            rP, rQ, rA, rB, rC = h3
            W3_se = hermitian_symmetrize_blocks(org3.W_seq_c, mode="edge")
            Wc3_se = symmetrize_ctx(org3.W_ctx, mode="edge")
            for cname, Ws, Wc, cg in [("dir", org3.W_seq_c, org3.W_ctx, 0.90), ("symboth_e", W3_se, Wc3_se, 0.90), ("ctxoff", org3.W_seq_c, org3.W_ctx, 0.0)]:
                erng3 = np.random.default_rng(seed + 95000)
                pm_rng3 = np.random.default_rng(seed + 195000)
                for _ in range(10):
                    for cue_i, th, ta in [(0, [rP, rA, rB], [0, 2, 3]), (1, [rQ, rA, rC], [1, 2, 4])]:
                        o = org3.free_roll(
                            cues3[cue_i], cue_steps=180, roll_steps=650, seq_scale=26.0, ctx_gain=cg,
                            fat_inh=fat_inh, mouth_from_hidden_scale=2.4, W_seq_c_override=Ws, W_ctx_override=Wc,
                            mouth_coherence_thresh=0.68, rng=erng3, pm_rng=pm_rng3,
                        )
                        j = (o["sequence"] == th) and (o["mouth_sequence"] == ta) and (o["dwell_spoken_actions"] == ta)
                        if cname == "dir":
                            t3_dir_j.append(j)
                        elif cname == "symboth_e":
                            t3_symboth_j.append(j)
                        else:
                            t3_ctxoff_j.append(j)

            # T4
            cues4, acts4 = make_cues_and_actions(seed + 700, 3, 3, base_cfg.width)
            org4 = SeqOrganismV21(acts4, seed=seed, cfg=base_cfg)
            for ep in range(18):
                org4.run_iti()
                st = ep % 3
                for idx in [(st + k) % 3 for k in range(4)]:
                    org4.present_cue(cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
            prng4 = np.random.default_rng(seed + 98000)
            h4 = [org4.present_cue(cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng4)["winner"] for i in range(3)]
            W4_se = hermitian_symmetrize_blocks(org4.W_seq_c, mode="edge")
            for cname, Ws in [("dir", org4.W_seq_c), ("sym_e", W4_se)]:
                erng4 = np.random.default_rng(seed + 99000)
                pm_rng4 = np.random.default_rng(seed + 199000)
                for _ in range(10):
                    o = org4.free_roll(
                        cues4[0], cue_steps=180, roll_steps=1650, seq_scale=26.0, ctx_gain=0.0,
                        fat_inh=fat_inh, mouth_from_hidden_scale=2.4, W_seq_c_override=Ws,
                        mouth_coherence_thresh=0.68, rng=erng4, pm_rng=pm_rng4,
                    )
                    rh = count_cyclic_prefix_hops(o["sequence"], h4)
                    mh = count_cyclic_prefix_hops(o["mouth_sequence"], [0, 1, 2])
                    dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], [0, 1, 2])
                    j2 = (rh >= 6) and (mh >= 6) and (dmh >= 6)
                    if cname == "dir":
                        t4_dir_j2.append(j2)
                    else:
                        t4_sym_j2.append(j2)

        print(
            f"fat_inh={fat_inh:.2f} | "
            f"T2: J(7.5tu)={np.mean(t2_75_j):.2f} J(12tu)={np.mean(t2_12_j):.2f} p4(12tu)={np.mean(t2_12_p4):.2f} sym_e_J={np.mean(t2_sym_j):.2f} zero_hold(7.5/12)={np.mean(t2_zero_stall75):.2f}/{np.mean(t2_zero_stall12):.2f} | "
            f"T3: dir_J={np.mean(t3_dir_j):.2f} ctxoff_J={np.mean(t3_ctxoff_j):.2f} symboth_e_J={np.mean(t3_symboth_j):.2f} | "
            f"T4: dir_J2={np.mean(t4_dir_j2):.2f} sym_e_J2={np.mean(t4_sym_j2):.2f}"
        )


if __name__ == "__main__":
    main()
