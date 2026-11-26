#!/usr/bin/env python3
"""
Fast (<20s) dev-only (seeds 101-105) dissection of:
1. Router sweet spot (`half_bar` x `min_overlap` x `min_partner_count`): exact (4,4) G2 slots AND 0 S9 triggers!
2. Readout manifold topology (`circle` vs `complex_disk` in C with wd_c) under realistic sequential/unbalanced
   v1 teacher schedules — solving the S^1 topological phase-crossing barrier (`mg = 0.3 deg` on s=103 G2_perm)!
"""
from __future__ import annotations

import os
import sys
import time
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_mouth_arbitration"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np

sys.path.insert(0, OUT_ROOT)
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments")

from lm_core.organism.worlds import make_bandit_world
from arbitrated_organ import (
    ArbitratedOperatorOrgan,
    _softmax_probs,
    make_canonical_factor_rule_world,
)


def sweep_router_sweet_spot():
    print("=== 1. ROUTER SWEET SPOT (Exact (4,4) G2 slots vs S9 256-cue uncapped triggers, dev 101-105) ===", flush=True)
    for bar, ov, pc in [
        (0.55, 8, 3),
        (0.56, 8, 4),
        (0.58, 8, 3),
        (0.58, 8, 4),
        (0.58, 8, 5),
        (0.60, 8, 3),
        (0.60, 8, 4),
        (0.60, 8, 5),
        (0.62, 8, 4),
    ]:
        slots = []
        g2_f = []
        s9_tr = []
        for s in range(101, 106):
            w = make_canonical_factor_rule_world(s, "G2", width=64)
            op = ArbitratedOperatorOrgan(
                w.action_codes, width=64, rng=np.random.default_rng([s, 7777, 60]),
                max_slots=320, half_bar=bar, min_overlap=ov, min_partner_count=pc,
            )
            rng = np.random.default_rng([s, 7, 60])
            order = [c for c in w.cues("train") for _ in range(96)]
            rng.shuffle(order)
            for c in order:
                noisy, mask = w.present(c, rng, 1)
                op.sense_halves(noisy[0], mask[0], True)
            slots.append((op.n_slots1, op.n_slots2))
            ev_rng = np.random.default_rng([s, 111])
            ok = tot = 0
            for c in w.cues("test"):
                noisy, mask = w.present(c, ev_rng, 24)
                for k in range(24):
                    s1, s2, *_ = op.sense_halves(noisy[k], mask[k], False)
                    ok += int(op.is_factored(s1, s2))
                    tot += 1
            g2_f.append(ok / tot)

            wb = replace(make_bandit_world(s + 10000, n_ladder_max=256, width=64), action_codes=w.action_codes)
            rng2 = np.random.default_rng([s, 7, 256])
            order2 = [c for c in range(256) for _ in range(16)]
            rng2.shuffle(order2)
            tr = 0
            for c in order2:
                noisy, mask = wb.present(c, rng2, 1)
                s1, s2, *_ = op.sense_halves(noisy[0], mask[0], True)
                if op.is_factored(s1, s2):
                    tr += 1
            s9_tr.append(tr)
        exact_44 = sum(1 for a, b in slots if a == 4 and b == 4)
        print(
            f"  bar={bar:.2f} ov={ov:2d} pc={pc} | slots={slots} (4x4:{exact_44}/5) | "
            f"G2_fact={np.mean(g2_f):.4f} | S9_trigs={sum(s9_tr):3d} ({sum(s9_tr)/(5*4096)*100:.4f}%) {s9_tr}",
            flush=True,
        )


def test_readout_topology():
    print("\n=== 2. READOUT TOPOLOGY (S^1 circle vs C complex_disk) UNDER SEQUENTIAL/UNBALANCED V1 TEACHER ===", flush=True)
    # Test across 20 random splits/inits (dev seeds 101-105 x 4 independent init seeds, G2 + G2_perm)
    # Schedule: realistic sequential onset where each of the 10 cues switches from random to mastered at staggered trials [0..500]
    # and 1 cue may remain slow!
    configs = [
        ("circle_g07_lrc50_lrop35_ns00",  dict(mode="circle", gamma=0.7, lr_c=0.50, wd_c=0.0, ic=1.0, lr_op=0.35, lr_W=0.06, wd_W=0.08, ns=0.0)),
        ("circle_g15_lrc50_lrop35_ns00",  dict(mode="circle", gamma=1.5, lr_c=0.50, wd_c=0.0, ic=1.0, lr_op=0.35, lr_W=0.06, wd_W=0.08, ns=0.0)),
        ("circle_g20_lrc35_lrop35_ns00",  dict(mode="circle", gamma=2.0, lr_c=0.35, wd_c=0.0, ic=1.0, lr_op=0.35, lr_W=0.06, wd_W=0.08, ns=0.0)),
        ("cdisk_g15_lrc30_wdc08_ic10_ns0",dict(mode="cdisk",  gamma=1.5, lr_c=0.30, wd_c=0.08, ic=0.10, lr_op=0.35, lr_W=0.06, wd_W=0.08, ns=0.0)),
        ("cdisk_g20_lrc30_wdc10_ic10_ns0",dict(mode="cdisk",  gamma=2.0, lr_c=0.30, wd_c=0.10, ic=0.10, lr_op=0.35, lr_W=0.06, wd_W=0.08, ns=0.0)),
        ("cdisk_g20_lrc40_wdc12_ic10_ns0",dict(mode="cdisk",  gamma=2.0, lr_c=0.40, wd_c=0.12, ic=0.10, lr_op=0.40, lr_W=0.08, wd_W=0.08, ns=0.0)),
        ("cdisk_g25_lrc30_wdc10_ic10_ns0",dict(mode="cdisk",  gamma=2.5, lr_c=0.30, wd_c=0.10, ic=0.10, lr_op=0.40, lr_W=0.08, wd_W=0.08, ns=0.0)),
        ("cdisk_g20_lrc35_wdc08_ic05_ns0",dict(mode="cdisk",  gamma=2.0, lr_c=0.35, wd_c=0.08, ic=0.05, lr_op=0.40, lr_W=0.08, wd_W=0.08, ns=0.0)),
        ("cdisk_g30_lrc25_wdc10_ic10_ns0",dict(mode="cdisk",  gamma=3.0, lr_c=0.25, wd_c=0.10, ic=0.10, lr_op=0.40, lr_W=0.08, wd_W=0.08, ns=0.0)),
    ]

    for sched in ("staggered_10of10", "staggered_9of10_unbal"):
        print(f"\n  --- Schedule: {sched} (dev 101-105 excl non-id 102 + incl 102) ---", flush=True)
        for name, c in configs:
            accs_all, accs_id = [], []
            ex_all = ex_id = 0
            for rk in ("G2", "G2_perm"):
                for s in range(101, 106):
                    w = make_canonical_factor_rule_world(s, rk, width=64)
                    rng_init = np.random.default_rng([s, 7777, 60])
                    op = ArbitratedOperatorOrgan(
                        w.action_codes, width=64, rng=rng_init,
                        n_ch=1, n_out=1, boltz_gamma=c["gamma"],
                        lr_c=c["lr_c"], lr_op=c["lr_op"], lr_W=c["lr_W"], wd_W=c["wd_W"], neg_scale=c["ns"],
                    )
                    if c["mode"] == "cdisk":
                        op.mode_targets = (c["ic"] * np.exp(1j * op.init_mode_angles))[:, None]
                    op.n_slots1 = 4
                    op.n_slots2 = 4
                    op.cooccur[:4, :4] = 10

                    rng = np.random.default_rng([s, 7, 60])
                    cues = list(w.cues("train"))
                    # Assign staggered mastery onset trials across the 10 cues (mimicking real v1!)
                    onsets = {cue: int(idx * 55) for idx, cue in enumerate(rng.permutation(cues))}
                    drop_c = cues[-1] if sched == "staggered_9of10_unbal" else -1
                    order = [cue for cue in cues for _ in range(96)]
                    rng.shuffle(order)
                    for step_i, cue in enumerate(order):
                        s1, s2 = cue // 4, cue % 4
                        x2, o, _, _ = op.relax(s1, s2)
                        true_y = int(w.rule[cue])
                        if cue == drop_c:
                            act = (true_y + 1) % 4
                        elif step_i < onsets[cue] or rng.random() < 0.10:
                            act = int(rng.integers(0, 4))
                        else:
                            act = true_y
                        rew = int(act == true_y)
                        if rew == 1:
                            # Run EP update (supporting cdisk cleanly!)
                            x2_p, o_p, _, _ = op.relax(s1, s2, act, 1, +op.beta, (x2, o))
                            x2_m, o_m, _, _ = op.relax(s1, s2, act, 1, -op.beta, (x2, o))
                            denom = 2.0 * op.beta
                            dx2 = x2_p - x2_m
                            gW = -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
                            gR = -(op.K2 / denom) * dx2 * op.U_ops[s1].conj()
                            gU = -(op.K2 / denom) * dx2 * op.R_ops[s2].conj()
                            R = op.R_ops[s2]
                            R_new = R - op.lr_op * (gR - np.real(gR.conj() * R) * R)
                            op.R_ops[s2] = R_new / np.maximum(np.abs(R_new), 1e-12)
                            U = op.U_ops[s1]
                            U_new = U - op.lr_op * (gU - np.real(gU.conj() * U) * U)
                            op.U_ops[s1] = U_new / np.maximum(np.abs(U_new), 1e-12)
                            op.W = op.W - op.lr_W * (gW + op.wd_W * op.W)
                            c_all = op.mode_targets[:, 0]
                            pp = _softmax_probs(o_p[0], c_all, op.boltz_gamma)
                            pp[act] -= 1.0
                            pm = _softmax_probs(o_m[0], c_all, op.boltz_gamma)
                            pm[act] -= 1.0
                            g_all = 0.5 * (pp * o_p[0] + pm * o_m[0])
                            if c["mode"] == "cdisk":
                                c_new = c_all - op.lr_c * (g_all + c["wd_c"] * c_all)
                                mag = np.abs(c_new)
                                c_new = np.where(mag > 1.2, c_new * (1.2 / np.maximum(mag, 1e-12)), c_new)
                                op.mode_targets[:, 0] = c_new
                            else:
                                g_tan = g_all - np.real(g_all.conj() * c_all) * c_all
                                c_new = c_all - op.lr_c * g_tan
                                op.mode_targets[:, 0] = c_new / np.maximum(np.abs(c_new), 1e-12)

                    hits = 0
                    for cue in w.cues("test"):
                        s1, s2 = cue // 4, cue % 4
                        _, o, _, _ = op.relax(s1, s2)
                        coeffs = np.real(op.mode_targets.conj() @ o)
                        hits += int(int(np.argmax(coeffs)) == int(w.rule[cue]))
                    acc = hits / 6.0
                    accs_all.append(acc)
                    ex_all += int(hits == 6)
                    if s != 102:
                        accs_id.append(acc)
                        ex_id += int(hits == 6)
            print(
                f"    {name:32s}: all={np.mean(accs_all):.3f} ({ex_all:2d}/10) | "
                f"identifiable(ex102)={np.mean(accs_id):.3f} ({ex_id:2d}/8)",
                flush=True,
            )


if __name__ == "__main__":
    t0 = time.time()
    sweep_router_sweet_spot()
    test_readout_topology()
    print(f"\nDone in {time.time()-t0:.1f}s", flush=True)
