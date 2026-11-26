#!/usr/bin/env python3
"""
Fast dev-only (seeds 101-105) check of:
1. Router selectivity (`half_bar` x `min_overlap` x `min_partner_count`) on G2 test vs S9 256-cue uncapped stream.
2. Exact distribution of v1's local holistic key match `k_v1` on G2 train, G2 test, and trained Set A (seed 101).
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

from lm_core.organism import gate, keys as v1_keys
from lm_core.organism.organism import Organism
from lm_core.organism.worlds import make_bandit_world
from operator_organ import (
    OperatorBondOrgan,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
)


def fast_match_half(z_half, m_half, keys_mat, n_active, min_ov):
    """Vectorized _match_half with minimum masked overlap `min_ov`."""
    if n_active == 0 or not np.any(m_half):
        return -1, 0.0, 0
    K = keys_mat[:n_active]
    both = m_half[None, :] & (np.abs(K) > 1e-6)
    ovs = both.sum(axis=1)
    valid = ovs >= min_ov
    if not np.any(valid):
        return -1, 0.0, 0
    Kv = np.where(both[valid], K[valid], 0.0)
    Zv = np.where(both[valid], z_half[None, :], 0.0)
    dots = np.abs(np.sum(np.conj(Kv) * Zv, axis=1))
    denoms = np.linalg.norm(Kv, axis=1) * np.linalg.norm(Zv, axis=1)
    scs = np.where(denoms > 1e-12, dots / np.maximum(denoms, 1e-12), 0.0)
    idx_local = int(np.argmax(scs))
    valid_idxs = np.flatnonzero(valid)
    best = int(valid_idxs[idx_local])
    return best, float(scs[idx_local]), int(ovs[best])


def sweep_router_selectivity():
    print("=== ROUTER SELECTIVITY SWEEP (G2 test vs S9 256-cue uncapped, dev 101-105) ===", flush=True)
    combos = [
        (0.52, 4, 3),   # d393 baseline
        (0.65, 8, 3),
        (0.68, 10, 3),
        (0.70, 12, 3),
        (0.72, 12, 3),
        (0.72, 12, 5),
        (0.75, 12, 3),
        (0.75, 12, 5),
    ]
    for half_bar, min_ov, min_pc in combos:
        g2_rates = []
        g2_slots = []
        s9_trigs = []
        s9_g2_trigs = []
        for s in range(101, 106):
            w_g2 = make_canonical_factor_rule_world(s, rule_kind="G2", width=64)
            op = OperatorBondOrgan(
                w_g2.action_codes, width=64,
                rng=np.random.default_rng([s, 7777, 60]),
                max_slots=300, half_bar=half_bar, min_partner_count=min_pc,
            )

            def sense(cue, mask, learn):
                m = mask.astype(bool)
                m1, m2 = m[:32], m[32:]
                z1 = np.where(m1, np.exp(1j * cue[:32]), 0.0)
                z2 = np.where(m2, np.exp(1j * cue[32:]), 0.0)
                out = []
                for z, mm, km, cnt, attr in [
                    (z1, m1, op.keys1, op.counts1, "n_slots1"),
                    (z2, m2, op.keys2, op.counts2, "n_slots2"),
                ]:
                    ns = getattr(op, attr)
                    sl, sc, ov = fast_match_half(z, mm, km, ns, min_ov)
                    if learn:
                        if sl >= 0 and sc >= half_bar:
                            both = mm & (np.abs(km[sl]) > 1e-6)
                            ip = np.vdot(km[sl, both], z[both]) if np.any(both) else 1.0
                            align = np.exp(-1j * np.angle(ip)) if abs(ip) > 1e-12 else 1.0
                            cnt[sl] += 1
                            eta = max(op.key_rate, 1.0 / float(cnt[sl]))
                            k_cur = km[sl].copy()
                            unpop = mm & (np.abs(k_cur) < 1e-6)
                            pop = mm & (~unpop)
                            k_cur[unpop] = align * z[unpop]
                            k_cur[pop] = (1.0 - eta) * k_cur[pop] + eta * (align * z[pop])
                            nz = np.abs(k_cur) > 1e-9
                            k_cur[nz] /= np.abs(k_cur[nz])
                            km[sl] = k_cur
                        elif ns < op.max_slots:
                            sl = ns
                            setattr(op, attr, ns + 1)
                            km[sl] = z
                            cnt[sl] = 1
                            sc = 1.0
                        else:
                            sl = -1
                    elif sc < half_bar:
                        sl = -1
                    out.append((sl, sc, ov))
                (s1, sc1, ov1), (s2, sc2, ov2) = out
                if learn and s1 >= 0 and s2 >= 0:
                    op.cooccur[s1, s2] += 1
                return s1, s2

            # G2 train
            rng = np.random.default_rng([s, 7, 60])
            order = [c for c in w_g2.cues("train") for _ in range(96)]
            rng.shuffle(order)
            for c in order:
                noisy, mask = w_g2.present(c, rng, 1)
                sense(noisy[0], mask[0], True)
            n1_g2, n2_g2 = op.n_slots1, op.n_slots2
            g2_slots.append((n1_g2, n2_g2))

            # G2 test factored rate
            ev_rng = np.random.default_rng([s, 111])
            ok, tot = 0, 0
            for c in w_g2.cues("test"):
                noisy, mask = w_g2.present(c, ev_rng, 24)
                for k in range(24):
                    s1, s2 = sense(noisy[k], mask[k], False)
                    ok += int(op.is_factored(s1, s2))
                    tot += 1
            g2_rates.append(ok / tot)

            # S9 256-cue uncapped stream
            wb = replace(make_bandit_world(s, n_ladder_max=256, width=64), action_codes=w_g2.action_codes)
            rng2 = np.random.default_rng([s, 7, 256])
            order2 = [c for c in range(256) for _ in range(16)]
            rng2.shuffle(order2)
            trigs, trigs_g2 = 0, 0
            for c in order2:
                noisy, mask = wb.present(c, rng2, 1)
                s1, s2 = sense(noisy[0], mask[0], True)
                if op.is_factored(s1, s2):
                    trigs += 1
                    if s1 < n1_g2 and s2 < n2_g2:
                        trigs_g2 += 1
            s9_trigs.append(trigs)
            s9_g2_trigs.append(trigs_g2)

        print(
            f"  bar={half_bar:.2f} ov={min_ov:2d} pc={min_pc} | G2_slots={g2_slots} | "
            f"G2_test_fact={np.mean(g2_rates):.4f} (min={min(g2_rates):.4f}) | "
            f"S9_trigs={sum(s9_trigs):3d} ({sum(s9_trigs)/(5*4096)*100:.4f}%, g2={sum(s9_g2_trigs)}) per_seed={s9_trigs}",
            flush=True,
        )


def probe_v1_holistic_key_match():
    print("\n=== V1 HOLISTIC KEY MATCH k_v1 DISTRIBUTION (seed 101: G2 train, G2 test, Set A, random) ===", flush=True)
    cfg = load_fcxp0ksl_gate_config()
    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org = Organism(w.action_codes, seed=101, tag=60, **cfg)
    gate.train(org, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))

    def max_in_use_key_match(o, cue, mask):
        if not np.any(o.filing.in_use):
            return 0.0
        pat = v1_keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool))
        ks = v1_keys.all_key_matches(o.body.C, o.body, pat)
        return float(np.max(ks[o.filing.in_use]))

    for split_name, cues in [("G2_train", w.cues("train")), ("G2_test", w.cues("test"))]:
        rng = np.random.default_rng([101, 555])
        vals = []
        per_c = {}
        for c in cues:
            noisy, mask = w.present(c, rng, 24)
            cv = [max_in_use_key_match(org, noisy[k], mask[k]) for k in range(24)]
            vals.extend(cv)
            per_c[c] = round(float(np.mean(cv)), 3)
        a = np.array(vals)
        print(
            f"  {split_name:10s}: mean={a.mean():.3f}±{a.std():.3f} min={a.min():.3f} "
            f"p5={np.percentile(a,5):.3f} p50={np.percentile(a,50):.3f} p95={np.percentile(a,95):.3f} max={a.max():.3f} | per_cue={per_c}",
            flush=True,
        )

    # Also train Set A on top of G2 and check Set A & random cues
    wb = replace(make_bandit_world(101, n_ladder_max=96, width=cfg["width"]), action_codes=w.action_codes)
    gate.train(org, wb, wb.cues("A"), 96, np.random.default_rng([101, 7, 1]))
    for split_name, cues in [("Set_A", wb.cues("A")), ("Rand_20", list(range(20, 40)))]:
        rng = np.random.default_rng([101, 556])
        vals = []
        for c in cues:
            noisy, mask = wb.present(c, rng, 16)
            vals.extend([max_in_use_key_match(org, noisy[k], mask[k]) for k in range(16)])
        a = np.array(vals)
        print(
            f"  {split_name:10s}: mean={a.mean():.3f}±{a.std():.3f} min={a.min():.3f} "
            f"p5={np.percentile(a,5):.3f} p50={np.percentile(a,50):.3f} p95={np.percentile(a,95):.3f} max={a.max():.3f}",
            flush=True,
        )


if __name__ == "__main__":
    t0 = time.time()
    sweep_router_selectivity()
    probe_v1_holistic_key_match()
    print(f"\nDone in {time.time()-t0:.1f}s", flush=True)
