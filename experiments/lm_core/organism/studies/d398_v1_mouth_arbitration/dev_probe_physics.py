#!/usr/bin/env python3
"""
Dev-only (seeds 101-105) physics probe for Experiment 2 (`v1_mouth_arbitration`):
1. Tests the Student-Regime hypothesis on learned S^1 Boltzmann readout (`J_train in {0.0, 0.4, 1.6}`):
   does training as v1's student break the ~70% local-minimum trap on order-free G2 & G2_perm?
2. Measures local physical v1 mouth signals at recall entry (`I_v1_pre` RMS/margin,
   `last_search_accepted`, `mouth_temperature_scale`) across train, held-out test, and Set A.
3. Measures exact masked overlap counts `n_overlap` on genuine G2 cues vs S9 random-stream triggers.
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
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np

# Import read-only from v1_operator_g2_n1 for baseline comparison ONLY
sys.path.insert(0, "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1")
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments")

from lm_core.organism import gate
from lm_core.organism.worlds import make_bandit_world
from operator_organ import (
    OperatorOrganism,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
)

LEARNED_BASE = {
    "op_n_ch": 1,
    "op_n_out": 1,
    "op_max_slots": 32,
    "op_half_bar": 0.52,
    "op_min_partner_count": 3,
    "op_lr_op": 0.35,
    "op_lr_W": 0.06,
    "op_wd_W": 0.08,
    "op_neg_scale": 1.0 / 3.0,
    "op_beta": 0.05,
    "op_key_rate": 0.02,
    "op_dt": 0.11,
    "op_relax_steps": 250,
    "op_ep_steps": 250,
    "op_relax_tol": 1e-6,
    "op_J_damp": 0.0,
    "op_learn_readout_phases": True,
    "op_readout_mode": "circle",
    "op_readout_loss": "boltzmann",
    "op_boltz_gamma": 0.7,
    "op_lr_c": 0.50,
    "op_wd_c": 0.0,
    "op_init_c_scale": 1.0,
    "op_c_cap": 1.2,
}


class SignalProbeOrganism(OperatorOrganism):
    """Logs exact local physical v1 mouth signals at recall window entry."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._probe_logs = []

    def _clamped_window(self, cue, mask, target=None, nudge=0.0, rng=None):
        if target is None and getattr(self, "_window_clock", None) == "recall":
            st = self.substrate.state[0]
            I_v1_pre = self.body.C[self.body.mouth, self.body.first_hidden:] @ st[self.body.first_hidden:]
            rms = float(np.sqrt(np.mean(np.abs(I_v1_pre) ** 2)))
            # Action code alignment of v1's pre-recall synaptic current
            proj = np.real(self.op_organ.action_phasors.conj() @ I_v1_pre) / float(self.body.width)
            s_proj = np.sort(proj)
            margin = float(s_proj[-1] - s_proj[-2])
            top1 = float(s_proj[-1])
            self._probe_logs.append({
                "rms": rms,
                "top1": top1,
                "margin": margin,
                "accepted": bool(self.last_search_accepted),
                "temp_scale": float(self.substrate.mouth_temperature_scale),
                "has_avoid": self.substrate.mouth_coupling is not None,
            })
        return super()._clamped_window(cue, mask, target=target, nudge=nudge, rng=rng)


def main():
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    dev_seeds = [101, 102, 103, 104, 105]

    print("=== PROBE 1: Student-Regime Test on Learned S^1 Boltzmann (dev 101-105) ===", flush=True)
    for J_tr in (0.0, 0.4, 1.6):
        for rk in ("G2", "G2_perm"):
            op_test_accs = []
            exact_cnt = 0
            rrs = []
            v1_tr_accs = []
            for s in dev_seeds:
                w = make_canonical_factor_rule_world(s, rule_kind=rk, width=cfg["width"])
                org = SignalProbeOrganism(
                    w.action_codes, seed=s, tag=60, operator_organ=True,
                    op_J_mouth=J_tr, **LEARNED_BASE, **cfg,
                )
                rr = gate.train(org, w, w.cues("train"), 96, np.random.default_rng([s, 7, 60]))
                lt = org.op_organ.inspect_learned_tables(w)
                gc = lt["grid_classification"]
                op_te = gc["test_hits_int"] / 6.0 if gc["valid"] else 0.0
                op_test_accs.append(op_te)
                exact_cnt += int(gc.get("exact_rule_match", False))
                rrs.append(rr)
                if J_tr == 0.0 and rk == "G2" and s == 101:
                    # Also probe v1 signals on train, test, and Set A
                    tr_logs = list(org._probe_logs)
                    org._probe_logs = []
                    tr_acc, _ = gate.evaluate(org, w, "train", 0, 24)
                    ev_tr_logs = list(org._probe_logs)
                    org._probe_logs = []
                    te_acc, _ = gate.evaluate(org, w, "test", 1, 24)
                    ev_te_logs = list(org._probe_logs)
                    print(f"\n  [V1 SIGNAL PROBE s=101 G2 J=0.0] tr_acc={tr_acc:.3f} te_acc={te_acc:.3f}")
                    for lbl, logs in [
                        ("train_early(0:100)", tr_logs[:100]),
                        ("train_late(-100:)", tr_logs[-100:]),
                        ("eval_train(240)", ev_tr_logs),
                        ("eval_test(144)", ev_te_logs),
                    ]:
                        rms = np.array([x["rms"] for x in logs])
                        top1 = np.array([x["top1"] for x in logs])
                        mar = np.array([x["margin"] for x in logs])
                        accp = np.mean([x["accepted"] for x in logs])
                        ts = np.mean([x["temp_scale"] for x in logs])
                        av = np.mean([x["has_avoid"] for x in logs])
                        print(
                            f"    {lbl:18s}: rms={rms.mean():.3f}±{rms.std():.3f} (p10={np.percentile(rms,10):.3f},p90={np.percentile(rms,90):.3f}) | "
                            f"top1={top1.mean():.3f} | margin={mar.mean():.3f} (p10={np.percentile(mar,10):.3f},p90={np.percentile(mar,90):.3f}) | "
                            f"accepted={accp:.3f} temp={ts:.2f} avoid={av:.3f}",
                            flush=True,
                        )
            print(
                f"  J_train={J_tr:3.1f} rk={rk:7s} | rr={np.mean(rrs):.3f} | "
                f"op_only_test={np.mean(op_test_accs):.3f} per_seed={[round(x,3) for x in op_test_accs]} | "
                f"exact_16/16={exact_cnt}/5",
                flush=True,
            )

    print("\n=== PROBE 2: S9 Masked Overlap Counts (G2 vs 256-cue Random Stream, s=101,102) ===", flush=True)
    for s in (101, 102):
        w_g2 = make_canonical_factor_rule_world(s, rule_kind="G2", width=cfg["width"])
        org = OperatorOrganism(
            w_g2.action_codes, seed=s, tag=60, operator_organ=True,
            op_J_mouth=0.0, **LEARNED_BASE, **cfg,
        )
        # Measure overlaps during G2 train (on factored reads)
        op = org.op_organ
        rng = np.random.default_rng([s, 7, 60])
        order = [c for c in w_g2.cues("train") for _ in range(96)]
        rng.shuffle(order)
        g2_ov = []
        g2_sc = []
        for c in order:
            noisy, mask = w_g2.present(c, rng, 1)
            m = mask[0].astype(bool)
            m1, m2 = m[:32], m[32:]
            z1 = np.where(m1, np.exp(1j * noisy[0, :32]), 0.0)
            z2 = np.where(m2, np.exp(1j * noisy[0, 32:]), 0.0)
            s1, sc1, op.n_slots1 = op._update_half_bank(z1, m1, op.keys1, op.counts1, op.n_slots1, True)
            s2, sc2, op.n_slots2 = op._update_half_bank(z2, m2, op.keys2, op.counts2, op.n_slots2, True)
            if s1 >= 0 and s2 >= 0:
                op.cooccur[s1, s2] += 1
            if op.is_factored(s1, s2):
                ov1 = int(np.sum(m1 & (np.abs(op.keys1[s1]) > 1e-6)))
                ov2 = int(np.sum(m2 & (np.abs(op.keys2[s2]) > 1e-6)))
                g2_ov.append(min(ov1, ov2))
                g2_sc.append(min(sc1, sc2))

        # Expand to uncapped and stream 256 random bandit cues
        cap_val = 256 + 32
        old_m = op.max_slots
        op.max_slots = cap_val
        for attr, shape_tail, dt_ in [
            ("keys1", (op.half,), np.complex128),
            ("keys2", (op.half,), np.complex128),
            ("counts1", (), np.int64),
            ("counts2", (), np.int64),
        ]:
            arr = np.zeros((cap_val,) + shape_tail, dtype=dt_)
            arr[:old_m] = getattr(op, attr)
            setattr(op, attr, arr)
        co = np.zeros((cap_val, cap_val), dtype=np.int64)
        co[:old_m, :old_m] = op.cooccur
        op.cooccur = co

        wb = replace(make_bandit_world(s, n_ladder_max=256, width=cfg["width"]), action_codes=w_g2.action_codes)
        rng2 = np.random.default_rng([s, 7, 256])
        order2 = [c for c in range(256) for _ in range(16)]
        rng2.shuffle(order2)
        s9_ov = []
        s9_sc = []
        s9_d = []
        s9_cnt = []
        for c in order2:
            noisy, mask = wb.present(c, rng2, 1)
            m = mask[0].astype(bool)
            m1, m2 = m[:32], m[32:]
            z1 = np.where(m1, np.exp(1j * noisy[0, :32]), 0.0)
            z2 = np.where(m2, np.exp(1j * noisy[0, 32:]), 0.0)
            # Check match overlap BEFORE updating key
            b1, sc1_pre = op._match_half(z1, m1, op.keys1, op.n_slots1)
            ov1_pre = int(np.sum(m1 & (np.abs(op.keys1[b1]) > 1e-6))) if b1 >= 0 else 0
            b2, sc2_pre = op._match_half(z2, m2, op.keys2, op.n_slots2)
            ov2_pre = int(np.sum(m2 & (np.abs(op.keys2[b2]) > 1e-6))) if b2 >= 0 else 0
            s1, sc1, op.n_slots1 = op._update_half_bank(z1, m1, op.keys1, op.counts1, op.n_slots1, True)
            s2, sc2, op.n_slots2 = op._update_half_bank(z2, m2, op.keys2, op.counts2, op.n_slots2, True)
            if s1 >= 0 and s2 >= 0:
                op.cooccur[s1, s2] += 1
            if op.is_factored(s1, s2):
                s9_ov.append(min(ov1_pre, ov2_pre))
                s9_sc.append(min(sc1, sc2))
                d1 = int(np.sum(op.cooccur[s1, :op.n_slots2] >= op.min_partner_count))
                d2 = int(np.sum(op.cooccur[:op.n_slots1, s2] >= op.min_partner_count))
                s9_d.append(min(d1, d2))
                s9_cnt.append(min(int(op.counts1[s1]), int(op.counts2[s2])))
        print(
            f"  s={s} G2 factored ({len(g2_ov)}): min_ov=[min={min(g2_ov)}, p5={np.percentile(g2_ov,5):.1f}, med={np.median(g2_ov):.1f}] "
            f"min_sc=[min={min(g2_sc):.3f}, p5={np.percentile(g2_sc,5):.3f}]",
            flush=True,
        )
        if s9_ov:
            print(
                f"  s={s} S9 triggers ({len(s9_ov)}): min_ov_pre=[min={min(s9_ov)}, med={np.median(s9_ov):.1f}, max={max(s9_ov)}] "
                f"min_sc=[min={min(s9_sc):.3f}, med={np.median(s9_sc):.3f}, max={max(s9_sc):.3f}] "
                f"min_d=[min={min(s9_d)}, max={max(s9_d)}] min_cnt=[min={min(s9_cnt)}, max={max(s9_cnt)}]",
                flush=True,
            )
        else:
            print(f"  s={s} S9 triggers: 0", flush=True)

    print(f"\nDone in {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
