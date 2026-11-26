#!/usr/bin/env python3
"""
Fast (<15s) physics dissection on dev seeds 101-105 ONLY:
1. S9 masked overlap counts & partner/slot counts: genuine G2 vs 256-cue random stream.
2. Pure-operator (fast, no v1 ODE) test of why ~70% of learned S^1 Boltzmann runs trap:
   (a) With all 10/10 cues rewarded cleanly (is S^1 Boltzmann itself trapping, or is it v1's noise/shouting?)
   (b) With 9/10 cues rewarded (simulating 1 missing v1 cue).
3. Measures v1 holistic key_match `k_v1` on train vs held-out test vs trained Set A on seed 101.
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

sys.path.insert(0, "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1")
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments")

from lm_core.organism.worlds import make_bandit_world
from operator_organ import (
    OperatorBondOrgan,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
)


def probe_pure_op_trap():
    print("=== DISSECTION 1: Pure Operator Organ (No v1) on Canonical 10/6 Splits (dev 101-105) ===", flush=True)
    # Test if S^1 Boltzmann traps even when receiving clean teacher actions (reward=1) vs bandit exploration!
    configs = [
        ("d393_circle_g07_lrc50_ns33", dict(n_ch=1, readout_mode="circle", readout_loss="boltzmann", boltz_gamma=0.7, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=1/3)),
        ("circle_g15_lrc50_ns33",      dict(n_ch=1, readout_mode="circle", readout_loss="boltzmann", boltz_gamma=1.5, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=1/3)),
        ("circle_g07_lrc50_ns00",      dict(n_ch=1, readout_mode="circle", readout_loss="boltzmann", boltz_gamma=0.7, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=0.0)),
        ("cdisk_g20_lrc30_wdc08_ic05", dict(n_ch=1, readout_mode="complex_disk", readout_loss="boltzmann", boltz_gamma=2.0, lr_c=0.30, wd_c=0.08, init_c_scale=0.05, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=1/3)),
        ("cdisk_g25_lrc25_wdc05_ic05", dict(n_ch=1, readout_mode="complex_disk", readout_loss="boltzmann", boltz_gamma=2.5, lr_c=0.25, wd_c=0.05, init_c_scale=0.05, lr_op=0.40, lr_W=0.08, wd_W=0.05, neg_scale=1/3)),
    ]
    for mode in ("clean_teacher_10of10", "self_bandit_eps20", "clean_teacher_9of10"):
        print(f"\n  --- Mode: {mode} ---", flush=True)
        for name, kw in configs:
            accs = []
            exacts = 0
            for rk in ("G2", "G2_perm"):
                for s in range(101, 106):
                    w = make_canonical_factor_rule_world(s, rule_kind=rk, width=64)
                    op = OperatorBondOrgan(
                        w.action_codes, width=64,
                        rng=np.random.default_rng([s, 7777, 60]),
                        learn_readout_phases=True, **kw,
                    )
                    # Pre-register exact 4+4 slots cleanly
                    op.n_slots1 = 4
                    op.n_slots2 = 4
                    op.cooccur[:4, :4] = 10
                    rng = np.random.default_rng([s, 7, 60])
                    cues = list(w.cues("train"))
                    drop_c = cues[-1] if mode == "clean_teacher_9of10" else -1
                    order = [c for c in cues for _ in range(96)]
                    rng.shuffle(order)
                    for step_i, c in enumerate(order):
                        s1, s2 = c // 4, c % 4
                        x2, o, _, _ = op.relax(s1, s2)
                        true_y = int(w.rule[c])
                        if mode == "clean_teacher_10of10":
                            # Like v1: first 15% random exploration, then 90% correct
                            if step_i < 150 or rng.random() < 0.12:
                                act = int(rng.integers(0, 4))
                            else:
                                act = true_y
                        elif mode == "clean_teacher_9of10":
                            if c == drop_c:
                                act = (true_y + 1) % 4  # v1 stuck on wrong neighbor
                            elif step_i < 150 or rng.random() < 0.12:
                                act = int(rng.integers(0, 4))
                            else:
                                act = true_y
                        else:  # self_bandit_eps20 (op shouts its own action like J=1.6!)
                            if rng.random() < 0.20:
                                act = int(rng.integers(0, 4))
                            else:
                                coeffs = np.real(op.mode_targets.conj() @ o)
                                act = int(np.argmax(coeffs))
                        rew = int(act == true_y)
                        op.ep_update(s1, s2, (x2, o), act, rew)
                    # Eval held-out
                    hits = 0
                    for c in w.cues("test"):
                        s1, s2 = c // 4, c % 4
                        _, o, _, _ = op.relax(s1, s2)
                        coeffs = np.real(op.mode_targets.conj() @ o)
                        hits += int(int(np.argmax(coeffs)) == int(w.rule[c]))
                    accs.append(hits / 6.0)
                    exacts += int(hits == 6)
            print(f"    {name:30s}: mean={np.mean(accs):.3f} exact={exacts:2d}/10", flush=True)


def probe_s9_overlaps():
    print("\n=== DISSECTION 2: S9 Masked Overlap Counts (G2 vs 256-cue Random Stream, dev 101-105) ===", flush=True)
    for min_ov in (4, 8, 12, 16):
        g2_fact_rates = []
        s9_trigs = []
        for s in range(101, 106):
            w_g2 = make_canonical_factor_rule_world(s, rule_kind="G2", width=64)
            op = OperatorBondOrgan(w_g2.action_codes, width=64, rng=np.random.default_rng([s, 7777, 60]), max_slots=300)
            # Patch _match_half threshold inline via helper
            def match_ov(z_half, m_half, keys, n_active):
                if n_active == 0 or not np.any(m_half):
                    return -1, 0.0, 0
                best, best_sc, best_ov = -1, 0.0, 0
                for sl in range(n_active):
                    both = m_half & (np.abs(keys[sl]) > 1e-6)
                    ov = int(np.sum(both))
                    if ov < min_ov:
                        continue
                    kv = keys[sl, both]
                    zv = z_half[both]
                    denom = float(np.linalg.norm(kv) * np.linalg.norm(zv))
                    sc = float(abs(np.vdot(kv, zv))) / denom if denom > 1e-12 else 0.0
                    if sc > best_sc:
                        best_sc, best, best_ov = sc, sl, ov
                return best, best_sc, best_ov

            def step_sense(cue, mask, learn=True):
                m = mask.astype(bool)
                m1, m2 = m[:32], m[32:]
                z1 = np.where(m1, np.exp(1j * cue[:32]), 0.0)
                z2 = np.where(m2, np.exp(1j * cue[32:]), 0.0)
                res = []
                for z, mm, keys, counts, n_attr in [
                    (z1, m1, op.keys1, op.counts1, "n_slots1"),
                    (z2, m2, op.keys2, op.counts2, "n_slots2"),
                ]:
                    n_sl = getattr(op, n_attr)
                    sl, sc, ov = match_ov(z, mm, keys, n_sl)
                    if learn:
                        if sl >= 0 and sc >= op.half_bar:
                            both = mm & (np.abs(keys[sl]) > 1e-6)
                            ip = np.vdot(keys[sl, both], z[both]) if np.any(both) else 1.0
                            align = np.exp(-1j * np.angle(ip)) if abs(ip) > 1e-12 else 1.0
                            counts[sl] += 1
                            eta = max(op.key_rate, 1.0 / float(counts[sl]))
                            k_cur = keys[sl].copy()
                            unpop = mm & (np.abs(k_cur) < 1e-6)
                            pop = mm & (~unpop)
                            k_cur[unpop] = align * z[unpop]
                            k_cur[pop] = (1.0 - eta) * k_cur[pop] + eta * (align * z[pop])
                            nz = np.abs(k_cur) > 1e-9
                            k_cur[nz] /= np.abs(k_cur[nz])
                            keys[sl] = k_cur
                        elif n_sl < op.max_slots:
                            sl = n_sl
                            setattr(op, n_attr, n_sl + 1)
                            keys[sl] = z
                            counts[sl] = 1
                            sc = 1.0
                        else:
                            sl = -1
                    elif sc < op.half_bar:
                        sl = -1
                    res.append((sl, sc, ov))
                (s1, sc1, ov1), (s2, sc2, ov2) = res
                if learn and s1 >= 0 and s2 >= 0:
                    op.cooccur[s1, s2] += 1
                return s1, s2, sc1, sc2, ov1, ov2

            # G2 train
            rng = np.random.default_rng([s, 7, 60])
            order = [c for c in w_g2.cues("train") for _ in range(96)]
            rng.shuffle(order)
            for c in order:
                noisy, mask = w_g2.present(c, rng, 1)
                step_sense(noisy[0], mask[0], True)
            # Check G2 test factored rate
            ev_rng = np.random.default_rng([s, 111])
            g2_ok = 0
            g2_tot = 0
            for c in w_g2.cues("test"):
                noisy, mask = w_g2.present(c, ev_rng, 24)
                for k in range(24):
                    s1, s2, *_ = step_sense(noisy[k], mask[k], False)
                    g2_ok += int(op.is_factored(s1, s2))
                    g2_tot += 1
            g2_fact_rates.append(g2_ok / g2_tot)

            # S9 256-cue uncapped random stream
            wb = replace(make_bandit_world(s, n_ladder_max=256, width=64), action_codes=w_g2.action_codes)
            rng2 = np.random.default_rng([s, 7, 256])
            order2 = [c for c in range(256) for _ in range(16)]
            rng2.shuffle(order2)
            trigs = 0
            for c in order2:
                noisy, mask = wb.present(c, rng2, 1)
                s1, s2, *_ = step_sense(noisy[0], mask[0], True)
                if op.is_factored(s1, s2):
                    trigs += 1
            s9_trigs.append(trigs)
        print(
            f"  min_ov={min_ov:2d} | G2_test_factored={np.mean(g2_fact_rates):.4f} (min={min(g2_fact_rates):.4f}) | "
            f"S9_256_uncapped_trigs={sum(s9_trigs):4d} ({sum(s9_trigs)/(5*4096)*100:.4f}%) per_seed={s9_trigs}",
            flush=True,
        )


if __name__ == "__main__":
    t0 = time.time()
    probe_s9_overlaps()
    probe_pure_op_trap()
    print(f"\nDone in {time.time()-t0:.1f}s", flush=True)
