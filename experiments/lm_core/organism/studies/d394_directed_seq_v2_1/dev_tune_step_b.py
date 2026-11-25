"""
Step B (Dev Seeds 101-105 ONLY): Tune physical-time decay constants inside Opus 5.5's
derived band (gamma_f in (0.070, 0.147), gamma_s < 0.097) with bell_hold=False EVERYWHERE.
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


def eval_config_on_dev(cfg: SeqConfigV21, label: str, n_roll: int = 10) -> dict:
    t0 = time.time()
    t2_reg, t2_mouth, t2_joint, t2_skip, t2_fwd = [], [], [], [], []
    t3_reg, t3_mouth, t3_joint, t3_hub_exit, t3_ctx_pb, t3_ctx_qb, t3_ctx_ab = [], [], [], [], [], [], []
    t4_reg2, t4_mouth2, t4_joint2, t4_hops = [], [], [], []

    for seed in DEV_SEEDS:
        # Test 2 (1200 steps horizon!)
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
        rA, rB, rC, rD = homes2
        t2_fwd.append(float(np.mean([np.linalg.norm(org2.W_seq_c[b, :, a, :]) for a, b in zip(homes2[:-1], homes2[1:])])))
        t2_skip.append(float(np.mean([
            np.linalg.norm(org2.W_seq_c[rC, :, rA, :]),
            np.linalg.norm(org2.W_seq_c[rD, :, rB, :]),
            np.linalg.norm(org2.W_seq_c[rD, :, rA, :]),
        ])))
        erng = np.random.default_rng(seed + 85000)
        pm_rng = np.random.default_rng(seed + 185000)
        re2, me2, je2 = [], [], []
        for _ in range(n_roll):
            out = org2.free_roll(
                cues2[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng, pm_rng=pm_rng,
            )
            re = (out["sequence"] == homes2)
            me = (out["mouth_sequence"] == [0, 1, 2, 3])
            dme = (out["dwell_spoken_actions"] == [0, 1, 2, 3])
            re2.append(re)
            me2.append(me)
            je2.append(re and me and dme)
        t2_reg.append(float(np.mean(re2)))
        t2_mouth.append(float(np.mean(me2)))
        t2_joint.append(float(np.mean(je2)))

        # Test 3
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
        rP, rQ, rA3, rB3, rC3 = homes3
        t3_ctx_pb.append(0.5 * (float(org3.W_ctx[rB3, rP]) + float(org3.W_ctx[rC3, rQ])))
        t3_ctx_qb.append(0.5 * (float(org3.W_ctx[rB3, rQ]) + float(org3.W_ctx[rC3, rP])))
        t3_ctx_ab.append(0.5 * (float(org3.W_ctx[rB3, rA3]) + float(org3.W_ctx[rC3, rA3])))
        erng3 = np.random.default_rng(seed + 95000)
        pm_rng3 = np.random.default_rng(seed + 195000)
        re3, me3, je3, he3 = [], [], [], []
        for _ in range(n_roll):
            op = org3.free_roll(
                cues3[0], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng3, pm_rng=pm_rng3,
            )
            re = (op["sequence"] == [rP, rA3, rB3])
            me = (op["mouth_sequence"] == [0, 2, 3])
            dme = (op["dwell_spoken_actions"] == [0, 2, 3])
            re3.append(re)
            me3.append(me)
            je3.append(re and me and dme)
            if rA3 in op["sequence"]:
                ai = op["sequence"].index(rA3)
                if ai + 1 < len(op["sequence"]):
                    he3.append(op["sequence"][ai + 1] == rB3)

            oq = org3.free_roll(
                cues3[1], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng3, pm_rng=pm_rng3,
            )
            re = (oq["sequence"] == [rQ, rA3, rC3])
            me = (oq["mouth_sequence"] == [1, 2, 4])
            dme = (oq["dwell_spoken_actions"] == [1, 2, 4])
            re3.append(re)
            me3.append(me)
            je3.append(re and me and dme)
            if rA3 in oq["sequence"]:
                ai = oq["sequence"].index(rA3)
                if ai + 1 < len(oq["sequence"]):
                    he3.append(oq["sequence"][ai + 1] == rC3)
        t3_reg.append(float(np.mean(re3)))
        t3_mouth.append(float(np.mean(me3)))
        t3_joint.append(float(np.mean(je3)))
        t3_hub_exit.append(float(np.mean(he3)) if he3 else 0.0)

        # Test 4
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
        rh4, mh4, j4 = [], [], []
        for _ in range(n_roll):
            out = org4.free_roll(
                cues4[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=0.68,
                rng=erng4, pm_rng=pm_rng4,
            )
            rh = count_cyclic_prefix_hops(out["sequence"], homes4)
            mh = count_cyclic_prefix_hops(out["mouth_sequence"], [0, 1, 2])
            dmh = count_cyclic_prefix_hops(out["dwell_spoken_actions"], [0, 1, 2])
            rh4.append(rh)
            mh4.append(mh)
            j4.append((rh >= 6) and (mh >= 6) and (dmh >= 6))
        t4_hops.append(float(np.mean(rh4)))
        t4_reg2.append(float(np.mean([h >= 6 for h in rh4])))
        t4_mouth2.append(float(np.mean([h >= 6 for h in mh4])))
        t4_joint2.append(float(np.mean(j4)))

    res = {
        "label": label,
        "fast_decay": cfg.fast_decay,
        "slow_decay": cfg.slow_decay,
        "iti_tu": cfg.iti_tu,
        "ctx_plasticity": cfg.ctx_plasticity,
        "ctx_gain": cfg.ctx_gain,
        "ctx_baseline": cfg.ctx_baseline,
        "runtime_s": round(time.time() - t0, 2),
        "t2_fwd": round(float(np.mean(t2_fwd)), 4),
        "t2_skip": round(float(np.mean(t2_skip)), 4),
        "t2_reg": round(float(np.mean(t2_reg)), 4),
        "t2_mouth": round(float(np.mean(t2_mouth)), 4),
        "t2_joint": round(float(np.mean(t2_joint)), 4),
        "t3_ctx_same": round(float(np.mean(t3_ctx_pb)), 4),
        "t3_ctx_cross": round(float(np.mean(t3_ctx_qb)), 4),
        "t3_ctx_hub": round(float(np.mean(t3_ctx_ab)), 4),
        "t3_reg": round(float(np.mean(t3_reg)), 4),
        "t3_mouth": round(float(np.mean(t3_mouth)), 4),
        "t3_joint": round(float(np.mean(t3_joint)), 4),
        "t3_hub_exit": round(float(np.mean(t3_hub_exit)), 4),
        "t4_hops": round(float(np.mean(t4_hops)), 2),
        "t4_reg2": round(float(np.mean(t4_reg2)), 4),
        "t4_mouth2": round(float(np.mean(t4_mouth2)), 4),
        "t4_joint2": round(float(np.mean(t4_joint2)), 4),
    }
    print(json.dumps(res))
    return res


def main():
    candidates = [
        ("gf0.12_gs0.06_iti60", SeqConfigV21(bell_hold=False, fast_decay=0.12, slow_decay=0.06, iti_tu=60.0, ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90)),
        ("gf0.13_gs0.06_iti60", SeqConfigV21(bell_hold=False, fast_decay=0.13, slow_decay=0.06, iti_tu=60.0, ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90)),
        ("gf0.14_gs0.06_iti60", SeqConfigV21(bell_hold=False, fast_decay=0.14, slow_decay=0.06, iti_tu=60.0, ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90)),
        ("gf0.14_gs0.075_iti55", SeqConfigV21(bell_hold=False, fast_decay=0.14, slow_decay=0.075, iti_tu=55.0, ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90)),
        ("gf0.13_gs0.075_iti55", SeqConfigV21(bell_hold=False, fast_decay=0.13, slow_decay=0.075, iti_tu=55.0, ctx_plasticity=0.45, ctx_gain=0.90, ctx_baseline=0.90)),
    ]
    results = []
    for label, cfg in candidates:
        results.append(eval_config_on_dev(cfg, label, n_roll=10))
    (OUT_DIR / "step_b_dev_tune.json").write_text(json.dumps(results, indent=2))
    print("\nSaved step_b_dev_tune.json")


if __name__ == "__main__":
    main()
