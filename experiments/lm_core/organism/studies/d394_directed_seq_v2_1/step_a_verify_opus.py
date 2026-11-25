"""
Step A (Dev Seeds 101-105): Verify Opus 5.5's Sharpest Falsifier Negative Prediction.
Runs exact v2 decay constants (fast_decay=0.75, slow_decay=0.14, iti_tu=35.0, ctx_plasticity=0.35)
with M2 fixed and bell_hold=False EVERYWHERE (unfrozen clock).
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
OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1")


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
    t0 = time.time()
    # Exact v2 parameters, EXCEPT bell_hold=False everywhere + M2 fixed
    cfg = SeqConfigV21(
        bell_hold=False,
        fast_decay=0.75,
        slow_decay=0.14,
        iti_tu=35.0,
        ctx_plasticity=0.35,
    )

    t2_seeds = []
    t3_seeds = []
    t4_seeds = []

    for seed in DEV_SEEDS:
        # --- Test 2 (4-step chain) ---
        cues2, acts2 = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
        org2 = SeqOrganismV21(acts2, seed=seed, cfg=cfg)
        for ep in range(16):
            org2.run_iti()
            for idx in range(4):
                org2.present_cue(
                    cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True,
                )
        prng = np.random.default_rng(seed + 80000)
        homes2 = [
            org2.present_cue(cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng)["winner"]
            for i in range(4)
        ]
        fwd2 = [float(np.linalg.norm(org2.W_seq_c[b, :, a, :])) for a, b in zip(homes2[:-1], homes2[1:])]
        erng = np.random.default_rng(seed + 85000)
        pm_rng = np.random.default_rng(seed + 185000)
        reg_ex2, mouth_ex2, joint_ex2 = [], [], []
        for _ in range(10):
            out = org2.free_roll(
                cues2[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng, pm_rng=pm_rng,
            )
            re = (out["sequence"] == homes2)
            me = (out["mouth_sequence"] == [0, 1, 2, 3])
            dme = (out["dwell_spoken_actions"] == [0, 1, 2, 3])
            reg_ex2.append(re)
            mouth_ex2.append(me)
            joint_ex2.append(re and me and dme)
        t2_seeds.append({
            "seed": seed,
            "homes": homes2,
            "w_seq_c_frob": float(np.linalg.norm(org2.W_seq_c)),
            "fwd_block_norms": fwd2,
            "reg_exact_rate": float(np.mean(reg_ex2)),
            "mouth_exact_rate": float(np.mean(mouth_ex2)),
            "joint_exact_rate": float(np.mean(joint_ex2)),
            "carving_stats": dict(org2.carving_stats),
        })

        # --- Test 3 (context branch) ---
        cues3, acts3 = make_cues_and_actions(seed + 500, n_cues=5, n_actions=5, width=cfg.width)
        org3 = SeqOrganismV21(acts3, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for ep in range(16):
            branches = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                branches = branches[::-1]
            for br in branches:
                org3.run_iti()
                for idx in br:
                    org3.present_cue(
                        cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                        target_action=idx, run_ep=True,
                    )
        prng3 = np.random.default_rng(seed + 91000)
        homes3 = [
            org3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng3)["winner"]
            for i in range(5)
        ]
        rP, rQ, rA, rB, rC = homes3
        erng3 = np.random.default_rng(seed + 95000)
        pm_rng3 = np.random.default_rng(seed + 195000)
        reg_ex3, mouth_ex3, joint_ex3, hub_exit = [], [], [], []
        for _ in range(10):
            op = org3.free_roll(
                cues3[0], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng3, pm_rng=pm_rng3,
            )
            re = (op["sequence"] == [rP, rA, rB])
            me = (op["mouth_sequence"] == [0, 2, 3])
            dme = (op["dwell_spoken_actions"] == [0, 2, 3])
            reg_ex3.append(re)
            mouth_ex3.append(me)
            joint_ex3.append(re and me and dme)
            if rA in op["sequence"]:
                ai = op["sequence"].index(rA)
                if ai + 1 < len(op["sequence"]):
                    hub_exit.append(op["sequence"][ai + 1] == rB)

            oq = org3.free_roll(
                cues3[1], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng3, pm_rng=pm_rng3,
            )
            re = (oq["sequence"] == [rQ, rA, rC])
            me = (oq["mouth_sequence"] == [1, 2, 4])
            dme = (oq["dwell_spoken_actions"] == [1, 2, 4])
            reg_ex3.append(re)
            mouth_ex3.append(me)
            joint_ex3.append(re and me and dme)
            if rA in oq["sequence"]:
                ai = oq["sequence"].index(rA)
                if ai + 1 < len(oq["sequence"]):
                    hub_exit.append(oq["sequence"][ai + 1] == rC)

        t3_seeds.append({
            "seed": seed,
            "homes": homes3,
            "w_seq_c_frob": float(np.linalg.norm(org3.W_seq_c)),
            "w_ctx_frob": float(np.linalg.norm(org3.W_ctx)),
            "ctx_weights": {
                "P->B": float(org3.W_ctx[rB, rP]),
                "Q->B": float(org3.W_ctx[rB, rQ]),
                "Q->C": float(org3.W_ctx[rC, rQ]),
                "P->C": float(org3.W_ctx[rC, rP]),
            },
            "reg_exact_both": float(np.mean(reg_ex3)),
            "mouth_exact_both": float(np.mean(mouth_ex3)),
            "joint_exact_both": float(np.mean(joint_ex3)),
            "hub_exit_correct_rate": float(np.mean(hub_exit)) if hub_exit else 0.0,
            "n_hub_exits": len(hub_exit),
        })

        # --- Test 4 (cyclic 3-loop) ---
        cues4, acts4 = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
        org4 = SeqOrganismV21(acts4, seed=seed, cfg=cfg)
        for ep in range(18):
            org4.run_iti()
            start = ep % 3
            for idx in [(start + k) % 3 for k in range(4)]:
                org4.present_cue(
                    cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True,
                )
        prng4 = np.random.default_rng(seed + 98000)
        homes4 = [
            org4.present_cue(cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng4)["winner"]
            for i in range(3)
        ]
        erng4 = np.random.default_rng(seed + 99000)
        pm_rng4 = np.random.default_rng(seed + 199000)
        rh4, mh4 = [], []
        for _ in range(10):
            out = org4.free_roll(
                cues4[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng4, pm_rng=pm_rng4,
            )
            rh4.append(count_cyclic_prefix_hops(out["sequence"], homes4))
            mh4.append(count_cyclic_prefix_hops(out["mouth_sequence"], [0, 1, 2]))
        t4_seeds.append({
            "seed": seed,
            "homes": homes4,
            "w_seq_c_frob": float(np.linalg.norm(org4.W_seq_c)),
            "mean_reg_hops": float(np.mean(rh4)),
            "reg_ge_2rev_rate": float(np.mean([h >= 6 for h in rh4])),
            "mean_mouth_hops": float(np.mean(mh4)),
            "mouth_ge_2rev_rate": float(np.mean([h >= 6 for h in mh4])),
        })

    out = {
        "description": "Step A: Verify Opus 5.5 negative prediction (v2 decays gamma_f=0.75, gamma_s=0.14 with bell_hold=False everywhere)",
        "seeds": DEV_SEEDS,
        "runtime_seconds": round(time.time() - t0, 3),
        "test2": {
            "mean_w_seq_c_frob": float(np.mean([r["w_seq_c_frob"] for r in t2_seeds])),
            "mean_reg_exact": float(np.mean([r["reg_exact_rate"] for r in t2_seeds])),
            "mean_mouth_exact": float(np.mean([r["mouth_exact_rate"] for r in t2_seeds])),
            "mean_joint_exact": float(np.mean([r["joint_exact_rate"] for r in t2_seeds])),
            "per_seed": t2_seeds,
        },
        "test3": {
            "mean_w_seq_c_frob": float(np.mean([r["w_seq_c_frob"] for r in t3_seeds])),
            "mean_w_ctx_frob": float(np.mean([r["w_ctx_frob"] for r in t3_seeds])),
            "mean_ctx_P_to_B": float(np.mean([r["ctx_weights"]["P->B"] for r in t3_seeds])),
            "mean_ctx_Q_to_C": float(np.mean([r["ctx_weights"]["Q->C"] for r in t3_seeds])),
            "mean_reg_exact_both": float(np.mean([r["reg_exact_both"] for r in t3_seeds])),
            "mean_joint_exact_both": float(np.mean([r["joint_exact_both"] for r in t3_seeds])),
            "per_seed": t3_seeds,
        },
        "test4": {
            "mean_w_seq_c_frob": float(np.mean([r["w_seq_c_frob"] for r in t4_seeds])),
            "mean_reg_hops": float(np.mean([r["mean_reg_hops"] for r in t4_seeds])),
            "mean_reg_ge_2rev": float(np.mean([r["reg_ge_2rev_rate"] for r in t4_seeds])),
            "mean_mouth_ge_2rev": float(np.mean([r["mouth_ge_2rev_rate"] for r in t4_seeds])),
            "per_seed": t4_seeds,
        },
    }
    (OUT_DIR / "step_a_verify_opus.json").write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items() if k != "description"}, indent=2)[:3500])
    print(f"\nStep A completed in {out['runtime_seconds']}s.")


if __name__ == "__main__":
    main()
