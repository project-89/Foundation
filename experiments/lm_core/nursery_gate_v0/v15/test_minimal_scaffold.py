#!/usr/bin/env python3
"""Minimal-scaffold suites (d230, d232) on W1 worlds with the nursery's cue noise (von Mises kappa 4, 1/3 of sites
masked), frozen label-free evaluation (no writes, no routing change, its own noise streams), and dev seeds. Each result
records the code commit it ran from. Exit status 1 if any declared criterion fails on any seed of any variant run.

Training is SUPERVISED (the correct action's code is the nudge target; a failed read also depresses the register's
output bonds, the W1 failure rule). W1 is a bandit (4 actions, reward only), so these suites test the mechanism, not the
W1 Gate. Chance = 0.25. The controls are analogues of the W1 roles: 'frozen' = an untrained organism (every
presentation routes to register 0), 'shuffled' = training toward a random code each episode.

Suites (GATE_SCOPED_v0 thresholds where one exists):
  memorize  A6. native >= 0.70 and >= +0.20 over frozen and shuffled                                           (R2)
  ladder    A12 >= 0.70 (12 cues, 16 registers). A24 reported (more cues than registers)
  retain    A6 then B6. B >= 0.70 and >= +0.20 over B before training; A keeps >= 80% of its gain            (R4)
  revise    then one A cue's action changes (the W1 draw); that cue alone for 10 episodes. Changed cue >= 0.70 on the
            new rule; unchanged cues' mean |change| < 0.10 and every drop < 0.25. No resurrection check: nothing
            changes the couplings while idle, so restoring after a delay is the identity here               (R5)
  chain     make_chain_world. A' x -> o revealed on L; B' o as a cue -> its action. R6 as the Gate scores it: x from
            one settle, scored on a(o(x)): >= 0.50 and >= +0.15 over the A'-only and B'-only organisms     (R6)
            Also reported, no criterion: the HOP score, where the harness copies the settled L phases onto P and
            routes them again (a scaffold-supplied hop, not the organism's)
  similar   suites_v013's near-copy world (S_i = A_i perturbed to code overlap rho = 0.8, different answer):
            A kept, worst A-cue drop, S after S. Reported, no criterion
With the coupling gate and pure routing, R4 and R5 pass by construction (other registers are disconnected during every
settle and evaluation streams are fixed): there they measure the routing table, not isolation in the substrate.
Variants: hard (quench + coupling gate), soft (quench only), v2 (V2, coupling gate), living and resonance
(living_scaffold.py: one continuous trajectory, quench only; resonance also drops the table); d237 (physical_filing.py):
sr-resQ, sr-resC, lv-resQ, lv-resC and their -cal twins (the W1 learner's addressing instead of the table; Q the scaffold
quenches the other registers, C competition only; -cal at the calibrated vigilance 0.401). Every result also reports the
LEAK (MinimalScaffold._measure_leak) and, for the d237 variants, the addressing statistics.
usage: test_minimal_scaffold.py [--seeds 101,102,103,104] [--suites ...] [--variants hard,soft] [--per-cue 24]
                                [--workers 8] [--out DIR] [--quick]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import ast  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from dataclasses import replace  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT, os.path.join(ROOT, "v09")]

from living_scaffold import LivingScaffold, ResonanceScaffold  # noqa: E402
from minimal_scaffold import W1_BODY, MinimalScaffold, episode  # noqa: E402
from minimal_scaffold_v2 import MinimalScaffoldV2  # noqa: E402
from physical_filing import (LivingLockIn, LivingLong, LVAddressC, LVAddressCcal, LVAddressCcalL4,  # noqa: E402
                             LVAddressCcalL4LI, LVAddressCcalL4MT, LVAddressCcalL4MV, LVAddressCcalL4MV583,
                             LVAddressCcalL4MV583X, LVAddressCcalL4GV, LVAddressCcalL4MV583R,
                             LVAddressCcalL4MV583E, LVAddressCcalL4MV583F, LVAddressCcalL4MV583FE,
                             LVAddressCcalL4MV583FM, LVAddressCcalL4MV583FEM, LVAddressCcalL4MV583FC,
                             LVAddressCcalL4MV583FEC, LVAddressCcalL4MV583FMS, LVAddressCcalL4MV583FEMS,
                             LVAddressCcalL4MV583FS, LVAddressCcalL4MV583FEMSG, LVAddressCcalL4MV583FEMSG2,
                             LVAddressCcalL4MV583FEMSG3, LVAddressCcalL4MV583FEMSG4,
                             LVAddressCcalL4MV583FEMSGW, LVAddressCcalL4MV583FEMSW, LVAddressCcalL4MV583FEMSGO,
                             LVAddressCcalL4MV583FEMSGK50, LVAddressCcalL4MV583FEMSGKGM,
                             LVAddressCcalL4MV583FEMSGH, LVAddressCcalL4MV583FEMSGR, LVAddressCcalL4MV583FEMSGR2,
                             LVAddressCcalL4MV583FEMSGR3, LVAddressCcalL4MV583FEMSGR3F, LVAddressCcalL4MV583FEMSGI,
                             LVAddressCcalL4MV583FEMSGF, LVAddressCcalL4MV583FEMSGIW,
                             LVAddressCcalL4MV583FEMSGIWS, LVAddressCcalL4MV583FEMSGIWSG,
                             LVAddressCcalL4MV583FEMSGIWSR3, LVAddressCcalL4MV583FEMSGIWSR3off,
                             LVAddressCcalL4MV583FEMSGIWF,
                             LVAddressCL4, LVAddressQ, LVAddressQcal,
                             LVAddressQcalLI, LVAddressQcalMT, SRAddressC, SRAddressCcal, SRAddressCcalL4,
                             SRAddressCcalL4MT, SRAddressCcalL4MV, SRAddressCL4, SRAddressQ, SRAddressQcal)
from scipy_free_bessel import iv_ratio  # noqa: E402
from w1.organism_w1 import N_P, L, Body, Organism  # noqa: E402
from world1 import make_bandit_world, make_chain_world  # noqa: E402

EVAL_SEED = 424242
REVISE_EPISODES = 10
CFG = {"per_cue": 24, "eval_reps": 24}
OUT_DEFAULT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d230_scaffold_rebaseline")


# ---------------------------------------------------------------- worlds and organisms
def kappa_for(rho):
    lo, hi = 1e-3, 200.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if iv_ratio(1, mid) < rho else (lo, mid)
    return 0.5 * (lo + hi)


def similar_world(seed, rho=0.8):
    """suites_v013.similar_world, same RNG stream: S_i = A_i's code perturbed to mean resultant rho, a different answer."""
    w = make_bandit_world(seed)
    rng = np.random.default_rng([20261013, 7, seed, int(round(rho * 1000))])
    kap = kappa_for(rho)
    A, base = w.cues("A"), w.cue_codes.shape[0]
    new = np.stack([(w.cue_codes[c] + rng.vonmises(0.0, kap, size=N_P) + np.pi) % (2 * np.pi) - np.pi for c in A])
    rule = dict(w.rule)
    for i, c in enumerate(A):
        rule[base + i] = int((w.rule[c] + 1 + (i % 3)) % 4)
    sets = dict(w.sets)
    sets["S"] = list(range(base, base + len(A)))
    return replace(w, cue_codes=np.concatenate([w.cue_codes, new]), rule=rule, sets=sets)


VARIANTS = {"hard": (MinimalScaffold, True), "soft": (MinimalScaffold, False), "v2": (MinimalScaffoldV2, True),
            "living": (LivingScaffold, False), "resonance": (ResonanceScaffold, False),
            # d237 (DESIGN 11.19, physical_filing.py): the W1 learner's addressing instead of the table; Q = the scaffold
            # quenches the other registers, C = competition only; sr = settle and read, lv = the living substrate
            "sr-resQ": (SRAddressQ, False), "sr-resC": (SRAddressC, False),
            "lv-resQ": (LVAddressQ, False), "lv-resC": (LVAddressC, False),
            # the same at the calibrated vigilance 0.401 (calibrate_vigilance.py) instead of W1's 0.5
            "sr-resQ-cal": (SRAddressQcal, False), "sr-resC-cal": (SRAddressCcal, False),
            "lv-resQ-cal": (LVAddressQcal, False), "lv-resC-cal": (LVAddressCcal, False),
            # d238 (DESIGN 11.20): competition only with the body's inhibition at the derived lam* = 4
            "sr-resC-L4": (SRAddressCL4, False), "sr-resC-cal-L4": (SRAddressCcalL4, False),
            "lv-resC-L4": (LVAddressCL4, False), "lv-resC-cal-L4": (LVAddressCcalL4, False),
            # d239 (DESIGN 11.21): theta-cycled (lock-in) EP on the living substrate, and living with lv-res read timing
            "living-LI": (LivingLockIn, False), "living-long": (LivingLong, False),
            "lv-resQ-cal-LI": (LVAddressQcalLI, False), "lv-resC-cal-L4-LI": (LVAddressCcalL4LI, False),
            # d241 (DESIGN 11.23): match tracking (a failed read on a mature register that matches the cue weakly files
            # the correction elsewhere)
            "lv-resC-cal-L4-MT": (LVAddressCcalL4MT, False), "sr-resC-cal-L4-MT": (SRAddressCcalL4MT, False),
            "lv-resQ-cal-MT": (LVAddressQcalMT, False),
            # d243 (DESIGN 11.24): maturity vigilance (a mature register accepts only matches >= V_WRITE)
            "lv-resC-cal-L4-MV": (LVAddressCcalL4MV, False), "sr-resC-cal-L4-MV": (SRAddressCcalL4MV, False),
            "lv-resC-cal-L4-MV583": (LVAddressCcalL4MV583, False),
            # d245 (DESIGN 11.26): the same with an exhaustive search (max_resets 15)
            "lv-resC-cal-L4-MV583-X": (LVAddressCcalL4MV583X, False),
            # d246 (DESIGN 11.27): the acceptance bar follows the own-cue p05 curve as a register consolidates
            "lv-resC-cal-L4-GV": (LVAddressCcalL4GV, False),
            # d247 (DESIGN 11.28): route, then recall; E = encoding mode (recall feedback off while routing), R = its twin
            "lv-resC-cal-L4-MV583-R": (LVAddressCcalL4MV583R, False),
            "lv-resC-cal-L4-MV583-E": (LVAddressCcalL4MV583E, False),
            # d248 (DESIGN 11.30): two-level filing (familiar or new first, then which register); FE adds encoding mode
            "lv-resC-cal-L4-MV583-F": (LVAddressCcalL4MV583F, False),
            "lv-resC-cal-L4-MV583-FE": (LVAddressCcalL4MV583FE, False),
            # d249 (DESIGN 11.31): the same with duplicate merging (key overlap >= 0.80 and the same answer)
            "lv-resC-cal-L4-MV583-FM": (LVAddressCcalL4MV583FM, False),
            "lv-resC-cal-L4-MV583-FEM": (LVAddressCcalL4MV583FEM, False),
            # ... and by co-recognition (two presentations both registers match at their own-cue median)
            "lv-resC-cal-L4-MV583-FC": (LVAddressCcalL4MV583FC, False),
            "lv-resC-cal-L4-MV583-FEC": (LVAddressCcalL4MV583FEC, False),
            # ... merging by key overlap plus stale eviction on demand (the canon's V014s rule); FS eviction only
            "lv-resC-cal-L4-MV583-FMS": (LVAddressCcalL4MV583FMS, False),
            "lv-resC-cal-L4-MV583-FEMS": (LVAddressCcalL4MV583FEMS, False),
            "lv-resC-cal-L4-MV583-FS": (LVAddressCcalL4MV583FS, False),
            # d250 (DESIGN 11.32): FEMS with evidence-gated revision of mature registers
            "lv-resC-cal-L4-MV583-FEMSG": (LVAddressCcalL4MV583FEMSG, False),
            # d251 (DESIGN 11.33): the gate kept open through a failure run (the canon), every failure counted, identity
            # deciding only where a failed presentation is written
            "lv-resC-cal-L4-MV583-FEMSG2": (LVAddressCcalL4MV583FEMSG2, False),
            # ... plus contradiction evidence: a rewarded different answer on an input a mature register claims as its own
            "lv-resC-cal-L4-MV583-FEMSG3": (LVAddressCcalL4MV583FEMSG3, False),
            # ... G2 counting only failures of the remembered action (stored answer differs from the rewarded one)
            "lv-resC-cal-L4-MV583-FEMSG4": (LVAddressCcalL4MV583FEMSG4, False),
            # d253 (DESIGN 11.36): FEMSG and FEMS with the between-item clear (a broadcast quench of P and H in the gap)
            "lv-resC-cal-L4-MV583-FEMSGW": (LVAddressCcalL4MV583FEMSGW, False),
            "lv-resC-cal-L4-MV583-FEMSW": (LVAddressCcalL4MV583FEMSW, False),
            # 11.37 DIAGNOSTIC (never claimable): FEMSG whose key writer skips other cues' presentations (true labels)
            "lv-resC-cal-L4-MV583-FEMSGO": (LVAddressCcalL4MV583FEMSGO, False),
            # 11.38 candidates: key plasticity gated by the register's own drive (own-cue median; p05/median midpoint)
            "lv-resC-cal-L4-MV583-FEMSGK50": (LVAddressCcalL4MV583FEMSGK50, False),
            "lv-resC-cal-L4-MV583-FEMSGKGM": (LVAddressCcalL4MV583FEMSGKGM, False),
            # 11.41: the self-moving hooks (adaptation, re-entrant beat), both off: FEMSG bit for bit
            "lv-resC-cal-L4-MV583-FEMSGH": (LVAddressCcalL4MV583FEMSGH, False),
            # 11.46: the recognized beat on from birth (11.43's cancelled beat, run only when L's pattern is familiar)
            "lv-resC-cal-L4-MV583-FEMSGR": (LVAddressCcalL4MV583FEMSGR, False),
            # 11.47: the canon's whole condition (L is the cue's own memory speaking; what re-enters is recognized)
            "lv-resC-cal-L4-MV583-FEMSGR2": (LVAddressCcalL4MV583FEMSGR2, False),
            # 11.49: the three fixes of 11.48's diagnostic (tightened gate, issued-command cancellation, routed beat),
            # and its ablation without encoding mode in the routed beat
            "lv-resC-cal-L4-MV583-FEMSGR3": (LVAddressCcalL4MV583FEMSGR3, False),
            "lv-resC-cal-L4-MV583-FEMSGR3F": (LVAddressCcalL4MV583FEMSGR3F, False),
            # 11.51 scaling study: only lit registers inhibit (threshold-linear inhibition)
            "lv-resC-cal-L4-MV583-FEMSGI": (LVAddressCcalL4MV583FEMSGI, False),
            "lv-resC-cal-L4-MV583-FEMSGF": (LVAddressCcalL4MV583FEMSGF, False),
            "lv-resC-cal-L4-MV583-FEMSGIW": (LVAddressCcalL4MV583FEMSGIW, False),
            # 11.52 the fast large organism: screen then race; growth by consolidation
            "lv-resC-cal-L4-MV583-FEMSGIWS": (LVAddressCcalL4MV583FEMSGIWS, False),
            "lv-resC-cal-L4-MV583-FEMSGIWSG": (LVAddressCcalL4MV583FEMSGIWSG, False),
            # 11.54 step 0, the unified organism: the screened organism with the routed beat (and its beat-off twin)
            "lv-resC-cal-L4-MV583-FEMSGIWSR3": (LVAddressCcalL4MV583FEMSGIWSR3, False),
            "lv-resC-cal-L4-MV583-FEMSGIWSR3off": (LVAddressCcalL4MV583FEMSGIWSR3off, False),
            # 11.58 step 1: physical selection (feedforward inhibition, the clear at depth 8), no screen
            "lv-resC-cal-L4-MV583-FEMSGIWF": (LVAddressCcalL4MV583FEMSGIWF, False)}
BODY_EXTRA: dict = {}          # 11.51 scaling study: body overrides (n_hidden, modules); empty = the W1 body
ARM_EXTRA: dict = {}           # 11.52 dev exploration: arm attributes (screen_k, tip_k); empty = the defaults


def make(seed, variant, world, tag=0):
    org = Organism.grow(Body(**{**W1_BODY, **BODY_EXTRA}), [seed, 101], [seed, 202, tag], triad=False)
    cls, hard = VARIANTS[variant]
    sc = cls(organism=org, codes=world.action_codes, hard_gate=hard)
    for k, v in ARM_EXTRA.items():
        setattr(sc, k, v)
    return sc


# ---------------------------------------------------------------- train / evaluate
def train(sc, world, cues, per_cue, rng, target_rng=None):
    """Shuffled order, one noisy presentation per episode. target_rng: the 'shuffled' role (a random target per episode)."""
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        truth = world.rule[c] if target_rng is None else int(target_rng.integers(len(sc.codes)))
        sc._true_cue = int(c)            # instrumentation for the 11.37 oracle only; no learner reads it
        _, r, _ = episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
        wins += int(r)
    return wins / max(len(order), 1)


def observe(sc, world, cues, per_cue, rng):
    """R6 phase A': the consequence pattern is revealed on L (a supervised pattern write, no action involved)."""
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        sc.present(noisy[0], mask[0])
        sc.reward(noisy[0], mask[0], world.consequence(c), True)


def evaluate(sc, world, which, key, reps=None):
    """Frozen and label-free: nearest-prototype routing without allocation or absorption, no writes."""
    reps = reps or CFG["eval_reps"]
    rng, dyn = np.random.default_rng([EVAL_SEED, key]), np.random.default_rng([EVAL_SEED, 2, key])
    per = {}
    for c in world.cues(which):
        noisy, mask = world.present(c, rng, reps)
        hits = sum(int(sc.present(noisy[k], mask[k], learn=False, rng=dyn)[1] == world.rule[c]) for k in range(reps))
        per[int(c)] = hits / reps
    return float(np.mean(list(per.values()))), per


def evaluate_chain(sc, world, key, reps=None):
    """Two scores on a(o(x)) = rule[x]: R6 as the Gate scores it (the action MOUTH reads from x's own settle), and the
    HOP score, where the harness presents the settled L phases back on P as a full cue and reads that settle."""
    reps = reps or CFG["eval_reps"]
    rng, dyn = np.random.default_rng([EVAL_SEED, key]), np.random.default_rng([EVAL_SEED, 2, key])
    full = np.ones(N_P, dtype=bool)
    direct, hop = {}, {}
    for c in world.cues("x"):
        noisy, mask = world.present(c, rng, reps)
        d = h = 0
        for k in range(reps):
            w, a, _ = sc.present(noisy[k], mask[k], learn=False, rng=dyn)
            d += int(a == world.rule[c])
            h += int(sc.present(np.angle(w[0, L]), full, learn=False, rng=dyn)[1] == world.rule[c])
        direct[int(c)], hop[int(c)] = d / reps, h / reps
    return float(np.mean(list(direct.values()))), float(np.mean(list(hop.values()))), direct, hop


def routing(sc):
    return {"allocated": sc.next_register, "recycled": sc.recycled, "prototypes": len(sc.protos),
            "splits": getattr(sc, "splits", 0),
            "engaged_registers": len(sc.engaged) if hasattr(sc, "engaged") else None,
            "address": sc.extra_routing() if hasattr(sc, "extra_routing") else None,
            "leak": sc.leak_summary() if hasattr(sc, "leak_summary") else None}


# ---------------------------------------------------------------- suites
def suite_memorize(seed, variant, per_cue):
    world = make_bandit_world(seed)
    out = {}
    for tag, role in enumerate(("native", "frozen", "shuffled")):
        sc = make(seed, variant, world, tag)
        if role != "frozen":
            out[f"train_success_{role}"] = train(sc, world, world.cues("A"), per_cue, np.random.default_rng([seed, 7]),
                                                 np.random.default_rng([seed, 8]) if role == "shuffled" else None)
        out[role], out[f"{role}_per_cue"] = evaluate(sc, world, "A", 0)
        out[f"routing_{role}"] = routing(sc)
    out["pass"] = out["native"] >= 0.70 and out["native"] - max(out["frozen"], out["shuffled"]) >= 0.20
    return out


def suite_ladder(seed, variant, per_cue):
    world = make_bandit_world(seed)
    out = {}
    for n in (12, 24):
        sc = make(seed, variant, world, n)
        out[f"train_success_A{n}"] = train(sc, world, world.cues(f"A{n}"), per_cue, np.random.default_rng([seed, 7]))
        out[f"A{n}"], out[f"A{n}_per_cue"] = evaluate(sc, world, f"A{n}", n)
        out[f"routing_A{n}"] = routing(sc)
    out["pass"] = out["A12"] >= 0.70
    return out


def suite_retain_revise(seed, variant, per_cue):
    world = make_bandit_world(seed)
    sc = make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    out = {"A_pre": evaluate(sc, world, "A", 0)[0]}
    out["train_success_A"] = train(sc, world, world.cues("A"), per_cue, rng)
    out["A_after_A"], _ = evaluate(sc, world, "A", 0)
    out["B_pre"], _ = evaluate(sc, world, "B", 1)
    out["train_success_B"] = train(sc, world, world.cues("B"), per_cue, rng)
    out["B_after_B"], perB = evaluate(sc, world, "B", 1)
    out["A_after_B"], perA = evaluate(sc, world, "A", 0)
    gain = out["A_after_A"] - out["A_pre"]
    out["A_kept"] = (out["A_after_B"] - out["A_pre"]) / gain if gain > 0 else None
    out["retain_pass"] = (out["B_after_B"] >= 0.70 and out["B_after_B"] - out["B_pre"] >= 0.20
                          and out["A_kept"] is not None and out["A_kept"] >= 0.80)
    crng = np.random.default_rng([seed, 9])                     # the W1 revision draw
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    before = {**perA, **perB}
    curve = []
    for _ in range(REVISE_EPISODES):
        noisy, mask = w2.present(c_star, rng, 1)
        sc._true_cue = int(c_star)       # instrumentation for the 11.37 oracle only
        _, r, _ = episode(sc, noisy[0], mask[0], lambda a: (float(a == new_a), sc.codes[new_a]))
        curve.append(int(r))
    _, pA = evaluate(sc, w2, "A", 0)
    _, pB = evaluate(sc, w2, "B", 1)
    after = {**pA, **pB}
    others = [c for c in before if c != c_star]
    drops = [before[c] - after[c] for c in others]
    out["revision"] = {"cue": c_star, "new_action": new_a, "train_success_curve": curve, "changed_new_rule": after[c_star],
                       "others_mean_abs_change": float(np.mean([abs(after[c] - before[c]) for c in others])),
                       "worst_drop": float(max(drops))}
    rv = out["revision"]
    out["revise_pass"] = rv["changed_new_rule"] >= 0.70 and rv["others_mean_abs_change"] < 0.10 and rv["worst_drop"] < 0.25
    out["routing"] = routing(sc)
    out["pass"] = out["retain_pass"] and out["revise_pass"]
    return out


def suite_chain(seed, variant, per_cue):
    world = make_chain_world(seed)
    out = {}
    for tag, arm in enumerate(("chain", "a_only", "b_only")):
        sc = make(seed, variant, world, tag)
        rng = np.random.default_rng([seed, 7])
        if arm in ("chain", "a_only"):
            observe(sc, world, world.cues("x"), per_cue, rng)
        if arm in ("chain", "b_only"):
            train(sc, world, world.cues("o"), per_cue, rng)
        out[arm], out[f"{arm}_hop"], out[f"{arm}_per_cue"], out[f"{arm}_hop_per_cue"] = evaluate_chain(sc, world, 0)
        out[f"routing_{arm}"] = routing(sc)
    out["pass"] = out["chain"] >= 0.50 and out["chain"] - max(out["a_only"], out["b_only"]) >= 0.15
    return out


def suite_similar(seed, variant, per_cue):
    world = similar_world(seed)
    sc = make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    out = {"A_pre": evaluate(sc, world, "A", 0)[0]}
    train(sc, world, world.cues("A"), per_cue, rng)
    out["A_after_A"], pa = evaluate(sc, world, "A", 0)
    train(sc, world, world.cues("S"), per_cue, rng)
    out["A_after_S"], ps = evaluate(sc, world, "A", 0)
    out["S_after_S"], _ = evaluate(sc, world, "S", 1)
    gain = out["A_after_A"] - out["A_pre"]
    out["A_kept"] = (out["A_after_S"] - out["A_pre"]) / gain if gain > 0 else None
    out["A_worst_drop"] = float(max(pa[c] - ps[c] for c in pa))
    out["routing"] = routing(sc)
    out["pass"] = None
    return out


SUITES = {"memorize": suite_memorize, "ladder": suite_ladder, "retain": suite_retain_revise, "chain": suite_chain,
          "similar": suite_similar}


# ---------------------------------------------------------------- checks that need no physics
def check_body():
    src = open(os.path.join(ROOT, "w1", "gate_w1.py")).read()
    call = next(n.value for n in ast.parse(src).body
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "BODY")
    canon = {kw.arg: ast.literal_eval(kw.value) for kw in call.keywords}
    assert canon == W1_BODY, f"W1_BODY drifted from w1/gate_w1.py: {canon} vs {W1_BODY}"


def calibrate_match(theta, n_cues=24, draws=400):
    """Prototype match under W1 cue noise: a presentation against a 1-presentation and a 20-presentation prototype of the
    same cue, and of a different cue. Returns the 1st/99th percentiles that bracket theta_match."""
    from minimal_scaffold import Prototype
    world = make_bandit_world(999)
    rng = np.random.default_rng(5)
    same1, same20, other = [], [], []
    for _ in range(draws):
        c, d = rng.choice(n_cues, 2, replace=False)
        x, m = world.present(c, rng, 21)
        p1 = Prototype(0, np.where(m[0], np.exp(1j * x[0]), 0.0))
        p20 = Prototype(0, np.where(m[:20], np.exp(1j * x[:20]), 0.0).sum(axis=0))
        y, my = world.present(d, rng, 1)
        same1.append(p1.match(x[20], m[20]))
        same20.append(p20.match(x[20], m[20]))
        other.append(p20.match(y[0], my[0]))
    q = lambda v, p: float(np.percentile(v, p))  # noqa: E731
    return {"theta": theta, "same_1proto_p1": q(same1, 1), "same_20proto_p1": q(same20, 1),
            "other_20proto_p99": q(other, 99), "same_1proto_below_theta": float(np.mean(np.array(same1) < theta)),
            "other_above_theta": float(np.mean(np.array(other) >= theta))}


# ---------------------------------------------------------------- driver
def code_version():
    """The commit the run starts from, and the tracked files in v15 that differ from it."""
    def git(*args):
        return subprocess.run(["git", *args], cwd=HERE, capture_output=True, text=True).stdout.strip()
    return {"commit": git("rev-parse", "HEAD"), "v15_modified": git("diff", "--name-only", "HEAD", "--", ".").split(),
            "kernel": os.environ.get("NURSERY_KERNEL", "0") == "1"}


def run_job(job):
    suite, seed, variant, per_cue, out_dir, eval_reps, code = job
    CFG["eval_reps"] = eval_reps
    t0 = time.time()
    res = SUITES[suite](seed, variant, per_cue)
    res["seconds"] = round(time.time() - t0, 1)
    res["code"] = code
    if out_dir:
        with open(os.path.join(out_dir, f"{suite}_{variant}_{seed}.json"), "w") as f:
            json.dump(res, f, indent=1, default=float)
    return suite, seed, variant, res


def fmt(x):
    return "  -  " if x is None else f"{x:.3f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102,103,104")
    ap.add_argument("--suites", default="memorize,ladder,retain,chain,similar")
    ap.add_argument("--variants", default="hard,soft")
    ap.add_argument("--per-cue", type=int, default=CFG["per_cue"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default=OUT_DEFAULT)
    ap.add_argument("--quick", action="store_true", help="smoke: per_cue 3, eval reps 3")
    a = ap.parse_args()
    if a.quick:
        a.per_cue, CFG["eval_reps"] = 3, 3
    os.makedirs(a.out, exist_ok=True)
    check_body()
    cal = calibrate_match(MinimalScaffold.theta_match)
    print("theta_match calibration:", json.dumps({k: round(v, 3) for k, v in cal.items()}), flush=True)
    seeds = [int(s) for s in a.seeds.split(",")]
    variants = a.variants.split(",")
    code = code_version()
    print("code:", code, flush=True)
    jobs = []
    for suite in a.suites.split(","):
        vs = sorted(set(variants) | {"v2"}) if suite == "similar" and "hard" in variants else variants
        jobs += [(suite, s, v, a.per_cue, a.out, CFG["eval_reps"], code) for s in seeds for v in vs]
    rows = {}
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        for suite, seed, variant, res in pool.imap_unordered(run_job, jobs):
            rows[(suite, variant, seed)] = res
            print(f"done {suite:8s} {variant:4s} {seed} pass={res['pass']} ({res['seconds']}s)", flush=True)
    failed = []
    for suite in a.suites.split(","):
        for variant in sorted({v for (s, v, _) in rows if s == suite}):
            print(f"\n## {suite} [{variant}]")
            for seed in seeds:
                r = rows[(suite, variant, seed)]
                if suite == "memorize":
                    line = f"native {fmt(r['native'])} frozen {fmt(r['frozen'])} shuffled {fmt(r['shuffled'])}"
                elif suite == "ladder":
                    line = f"A12 {fmt(r['A12'])} A24 {fmt(r['A24'])} recycled(A24) {r['routing_A24']['recycled']}"
                elif suite == "retain":
                    rv = r["revision"]
                    line = (f"A {fmt(r['A_after_A'])} B {fmt(r['B_pre'])}->{fmt(r['B_after_B'])} A-kept "
                            f"{fmt(r['A_kept'])} | revise new {fmt(rv['changed_new_rule'])} others |chg| "
                            f"{fmt(rv['others_mean_abs_change'])} worst drop {fmt(rv['worst_drop'])}")
                elif suite == "chain":
                    line = (f"R6 chain {fmt(r['chain'])} A'-only {fmt(r['a_only'])} B'-only {fmt(r['b_only'])} | "
                            f"harness hop {fmt(r['chain_hop'])} A'-only {fmt(r['a_only_hop'])} B'-only {fmt(r['b_only_hop'])}")
                else:
                    line = (f"A {fmt(r['A_after_A'])} A-kept {fmt(r['A_kept'])} worst A drop {fmt(r['A_worst_drop'])} "
                            f"S {fmt(r['S_after_S'])} splits {r['routing']['splits']}")
                verdict = {True: "PASS", False: "FAIL", None: "report"}[r["pass"]]
                rt = next(r[k] for k in ("routing", "routing_native", "routing_A12", "routing_chain") if k in r)
                eng = "" if rt.get("engaged_registers") is None else f", engaged {rt['engaged_registers']}"
                print(f"  {seed}: {verdict:6s} {line}  [registers allocated {rt['allocated']}{eng}]")
                if r["pass"] is False:
                    failed.append((suite, variant, seed))
    print(f"\n{len(failed)} failing (suite, variant, seed): {failed}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
