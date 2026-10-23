#!/usr/bin/env python3
"""THE SCALING STUDY, STAGE 1 (DESIGN 11.51; exploration on dev seeds 101-104, no claim). Does the organism hold up when
its memory grows? The senses and the mouth are unchanged (16 sites each); only the number of registers R grows.

ARMS   G  FEMSGF, the standing organism computed by blocks: the body's inhibition between every pair of registers (lam* 4, every
          register's power counts, however faint).
       I  FEMSGI: only LIT registers inhibit (living_substrate.RectInhSubstrate; held fixed in the EP windows).
       11.51's mean field: G lights no register at 64 or more; I lights the right one at 64-256.
SIZES  R in {16, 64, 256} registers = {64, 160, 544} oscillators.
PARTS  ladder A_n: a fresh organism learns n cues of one nested pool (A12 < A24 < A48 < A96; make_bandit_world with a
       96-cue pool), reward only, 96 presentations per cue, then a frozen evaluation (12 reps per cue);
       life: gate_life.part_life (A, delay + kill and restart, B, the revision, the chain phase), reads reported raw.
STAGE 2 (--plan stage2; run with NURSERY_WIDTH=64): the senses and the mouth widened to 64 sites each, so the
organism is 128 visible units plus 2R hidden: R in {16, 64, 448} = {160, 256, 1024} oscillators. Arm IW (only lit
registers inhibit, plus the between-item clear; chosen after the stage 1 diagnostic) throughout, arm G at R 64 for
the comparison; ladders A24 and A96, and the life at R 64 and 448.
11.52 (--plan explore; --grid): screen then race (IWS:k<screen_k>), growth by consolidation (IWSG:k<screen_k>t<tip_k>).
11.53 parts: ladder_reads = the ladder plus two matched reads of the same trained memory (the screen off: every
register races, IW's recall; the top key match alone: no race); ladder_shuffled = the ladder trained with rewards
that carry no information (p 0.25 whatever the answer; gate_life's shuffled control). --claims scores 11.53.
usage: [NURSERY_WIDTH=64] scale_study.py [--plan stage1|stage2|explore|devnulls|prereg] [--workers 8] [--quick]
       | --score | --claims
"""

from __future__ import annotations

import os
import re

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import glob  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d265_scale")
ARMS = {"G": "lv-resC-cal-L4-MV583-FEMSGF", "I": "lv-resC-cal-L4-MV583-FEMSGI", "IW": "lv-resC-cal-L4-MV583-FEMSGIW",
        "IWS": "lv-resC-cal-L4-MV583-FEMSGIWS", "IWSG": "lv-resC-cal-L4-MV583-FEMSGIWSG",
        "IWSR3": "lv-resC-cal-L4-MV583-FEMSGIWSR3", "IWSR3off": "lv-resC-cal-L4-MV583-FEMSGIWSR3off",
        "IWF": "lv-resC-cal-L4-MV583-FEMSGIWF"}      # all on FastSubstrate
SEEDS = (101, 102, 103, 104)
PLAN = [("G", 16, "ladder", 12), ("G", 16, "ladder", 24),
        ("G", 64, "ladder", 24), ("G", 64, "ladder", 48), ("G", 64, "ladder", 96), ("G", 64, "life", 0),
        ("I", 16, "ladder", 12), ("I", 16, "ladder", 24), ("I", 16, "life", 0),
        ("I", 64, "ladder", 24), ("I", 64, "ladder", 48), ("I", 64, "ladder", 96), ("I", 64, "life", 0),
        ("I", 256, "ladder", 96), ("I", 256, "life", 0)]
PLAN2 = [("IW", 16, "ladder", 24), ("IW", 16, "ladder", 96),          # after the diagnostic: IW (lit-only + the clear)
         ("G", 64, "ladder", 24), ("G", 64, "ladder", 96),
         ("IW", 64, "ladder", 24), ("IW", 64, "ladder", 96), ("IW", 64, "life", 0),
         ("IW", 448, "ladder", 24), ("IW", 448, "ladder", 96), ("IW", 448, "life", 0)]
PLAN_DIAG = [("IW", 16, "ladder", 12), ("IW", 64, "ladder", 24)]       # 11.51 diagnostic: lit-only + the clear
# 11.52 dev exploration (width 16): screen then race (IWS:k<screen_k>), growth by consolidation (IWSG:k<screen_k>t<tip_k>)
PLAN3 = [("IW", 64, "ladder", 12),                                     # the reserve alone, with the 16-register load
         ("IWS:k4", 16, "ladder", 12), ("IWS:k4", 64, "ladder", 12), ("IWSG:k4t4", 64, "ladder", 12),
         ("IWS:k2", 64, "ladder", 24), ("IWS:k4", 64, "ladder", 24),
         ("IWSG:k2t4", 64, "ladder", 24), ("IWSG:k4t2", 64, "ladder", 24), ("IWSG:k4t4", 64, "ladder", 24),
         ("IWSG:k4t8", 64, "ladder", 24)]
# 11.53 dev check (width 64, dev seeds 101-104), before the preregistration: the matched reads at the largest size
PLAN_DEVNULLS = [("IWS:k2", 448, "ladder_reads", 96), ("IWS:k2", 448, "ladder_shuffled", 96)]
# 11.53, PREREGISTERED (DESIGN 11.53): fresh seeds, width 64; claim 1's reads (A96 with its matched reads, the
# shuffled null, the life), claim 2's (A384), then the reported ones
PLAN_PREREG = [("IWS:k2", 448, "ladder_reads", 96), ("IWS:k2", 448, "ladder_shuffled", 96), ("IWS:k2", 448, "life", 0),
               ("IWS:k2", 448, "ladder", 384),
               ("IWS:k2", 448, "ladder", 24), ("IWS:k2", 64, "ladder", 24), ("IW", 64, "ladder", 24)]
PREREG_SEEDS = tuple(range(257, 265))
# the bars, set from the dev reads (d271_devnulls, d270_explore64, d272_bigworld; DESIGN 11.53)
PRE_ACC, PRE_GAP, PRE_SHUF, PRE_LIFE, PRE_SEEDS = 0.90, 0.20, 0.35, 0.90, 7   # each must hold on >= PRE_SEEDS of 8
EVAL_REPS = 12
POOL = 96


def ladder(seed, variant, n, per_cue, reads=False, shuffled=False):
    world = make_bandit_world(seed, n_ladder_max=max(POOL, n))         # 11.54: a world of n cues when n > 96
    sc = T.make(seed, variant, world, n)
    rng = np.random.default_rng([seed, 7, n])
    t0 = time.time()
    srng = np.random.default_rng([seed, 8, n]) if shuffled else None
    ts = GL.train(sc, world, world.cues(f"A{n}"), per_cue, rng, "bandit", srng)
    acc, per = T.evaluate(sc, world, f"A{n}", n)
    # acc_per_cue: through 11.52 this was "per_cue", which run_job's presentations-per-cue field overwrote, so the
    # 11.51-11.52 ladder files hold no per-cue scores
    out = {"train_success": ts, "acc": acc, "acc_per_cue": per, "carved": int(sc.carved.sum()),
           "address": sc.extra_routing(), "train_seconds": round(time.time() - t0, 1)}
    if reads:                  # the same memory, the same presentations and noise (evaluate's streams), read twice more
        k0 = sc.screen_k
        for tag, k in (("screen_off", sc.n_registers), ("top1", 1)):
            sc.screen_k = k
            out[f"acc_{tag}"], out[f"acc_per_cue_{tag}"] = T.evaluate(sc, world, f"A{n}", n)
        sc.screen_k = k0
    return out


def arm_spec(label):
    """'IWSG:k4t8' -> ('IWSG', {'screen_k': 4, 'tip_k': 8}); a bare arm name has no extras."""
    base, _, opts = label.partition(":")
    extra = {name: int(m.group(1)) for key, name in (("k", "screen_k"), ("t", "tip_k"))
             for m in [re.search(rf"{key}(\d+)", opts)] if m}
    return base, extra


def run_job(job):
    arm, R, part, n, seed, per_cue, eval_reps, out_dir = job
    base, extra = arm_spec(arm)
    T.BODY_EXTRA.clear()
    T.BODY_EXTRA.update(n_hidden=2 * R, modules=R)
    T.ARM_EXTRA.clear()
    T.ARM_EXTRA.update(extra)
    T.CFG["eval_reps"] = eval_reps
    t0 = time.time()
    if part == "life":
        res = GL.part_life(seed, ARMS[base], "bandit", per_cue)
    else:
        res = ladder(seed, ARMS[base], n, per_cue, reads=part == "ladder_reads", shuffled=part == "ladder_shuffled")
    from w1.organism_w1 import N_L, N_P
    res.update({"arm": arm, "R": R, "oscillators": N_P + N_L + 2 * R, "width": N_P, "part": part, "n": n, "seed": seed,
                "per_cue": per_cue, "eval_reps": eval_reps, "seconds": round(time.time() - t0, 1),
                "kernel": os.environ.get("NURSERY_KERNEL", "0") == "1"})
    name = f"{arm.replace(':', '-')}_R{R}_{part}{n if part != 'life' else ''}_{seed}.json"
    json.dump(res, open(os.path.join(out_dir, name), "w"), indent=1, default=lambda o: str(o))
    return name, res["seconds"]


def score(out_dir):
    rows = [json.load(open(f)) for f in glob.glob(os.path.join(out_dir, "*.json"))]
    m = lambda xs: f"{np.mean(xs):.2f} [{min(xs):.2f}-{max(xs):.2f}]"
    print("LADDERS (accuracy after learning n cues, chance 0.25; train success; registers carved)")
    tags = {"ladder": "", "ladder_reads": " +reads", "ladder_shuffled": " SHUFFLED"}
    for arm in sorted({x["arm"] for x in rows}):
        for part, tag in tags.items():
            for R in (16, 64, 256, 448):
                for n in (12, 24, 48, 96, 192, 384, 768):
                    r = [x for x in rows if x["arm"] == arm and x["R"] == R and x["part"] == part and x["n"] == n]
                    if r:
                        more = (f"  screen off {m([x['acc_screen_off'] for x in r])}  top 1 {m([x['acc_top1'] for x in r])}"
                                if part == "ladder_reads" else "")
                        print(f"  {arm} R{R:<4d} A{n:<3d}{tag}: acc {m([x['acc'] for x in r])}  "
                              f"train {m([x['train_success'] for x in r])}  carved {m([x['carved'] for x in r])}{more}  "
                              f"({len(r)} seeds)")
    print("LIVES (raw reads)")
    for arm in sorted({x["arm"] for x in rows}):
        for R in (16, 64, 256, 448):
            r = [x for x in rows if x["arm"] == arm and x["R"] == R and x["part"] == "life"]
            if r:
                print(f"  {arm} R{R:<4d}: A {m([x['A_after_A'] for x in r])}  after restart {m([x['A_after_restart'] for x in r])}  "
                      f"B {m([x['B_after_B'] for x in r])}  A after B {m([x['A_after_B'] for x in r])}  "
                      f"revise new {m([x['revision']['new_rule'] for x in r])}  chain {m([x['chain_in_life'] for x in r])}  ({len(r)} seeds)")


def claims(out_dir):
    """DESIGN 11.53's preregistered claim, seed by seed (a missing seed fails every criterion)."""
    rows = [json.load(open(f)) for f in glob.glob(os.path.join(out_dir, "*.json"))]
    pick = lambda part: {x["seed"]: x for x in rows if x["arm"] == "IWS:k2" and x["R"] == 448 and x["part"] == part
                         and x["n"] == 96}
    reads, shuf = pick("ladder_reads"), pick("ladder_shuffled")
    lives = {x["seed"]: x for x in rows if x["arm"] == "IWS:k2" and x["R"] == 448 and x["part"] == "life"}
    nan = float("nan")
    p1, p2, p3, p4 = [], [], [], []
    print("seed   accuracy  screen off  gap     top 1  carved  shuffled  | life: A after restart  A after B")
    for s in PREREG_SEEDS:
        r, sh, lf = reads.get(s), shuf.get(s), lives.get(s)
        acc, off = (r["acc"], r["acc_screen_off"]) if r else (nan, nan)
        sha = sh["acc"] if sh else nan
        ar, ab = (lf["A_after_restart"], lf["A_after_B"]) if lf else (nan, nan)
        p1.append(bool(r) and acc >= PRE_ACC)
        p2.append(bool(r) and acc - off >= PRE_GAP)
        p3.append(bool(sh) and sha <= PRE_SHUF)
        p4.append(bool(lf) and ar >= PRE_LIFE and ab >= PRE_LIFE)
        print(f"{s}    {acc:.3f}     {off:.3f}       {acc - off:+.3f}  {r['acc_top1'] if r else nan:.3f}  "
              f"{r['carved'] if r else '-':>6}  {sha:.3f}     |       {ar:.3f}            {ab:.3f}")
    n = len(PREREG_SEEDS)
    ok = [sum(p) >= PRE_SEEDS for p in (p1, p2, p3, p4)]
    print(f"P1 accuracy >= {PRE_ACC}: {sum(p1)}/{n} -> {'holds' if ok[0] else 'FAILS'}")
    print(f"P2 accuracy - screen off >= {PRE_GAP}: {sum(p2)}/{n} -> {'holds' if ok[1] else 'FAILS'}")
    print(f"P3 shuffled reward <= {PRE_SHUF}: {sum(p3)}/{n} -> {'holds' if ok[2] else 'FAILS'}")
    print(f"P4 life: A after restart and A after B >= {PRE_LIFE}: {sum(p4)}/{n} -> {'holds' if ok[3] else 'FAILS'}")
    print("CLAIM 1 SUPPORTED" if all(ok) else "CLAIM 1 NOT SUPPORTED")
    big = {x["seed"]: x for x in rows if x["arm"] == "IWS:k2" and x["R"] == 448 and x["part"] == "ladder"
           and x["n"] == 384}
    p5 = [s in big and big[s]["acc"] >= PRE_ACC for s in PREREG_SEEDS]
    print("A384 at 448 registers: " + "  ".join(f"{s} {big[s]['acc']:.3f} ({big[s]['carved']})" if s in big else
                                               f"{s} -" for s in PREREG_SEEDS))
    print(f"P5 A384 accuracy >= {PRE_ACC}: {sum(p5)}/{n} -> "
          f"{'CLAIM 2 SUPPORTED' if sum(p5) >= PRE_SEEDS else 'CLAIM 2 NOT SUPPORTED'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--plan", default="stage1")
    ap.add_argument("--quick", action="store_true", help="code smoke: per_cue 3, eval reps 2 (no result)")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--claims", action="store_true", help="DESIGN 11.53's preregistered claim")
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--seeds", type=int, default=len(SEEDS), help="the first n dev seeds")
    ap.add_argument("--seed-list", default="", help="explicit seeds, e.g. 102,103,104")
    ap.add_argument("--grid", default="", help="explicit jobs: 'arm,R,part,n;...' (arm specs as IWS:k2)")
    a = ap.parse_args()
    if a.score:
        return score(a.out)
    if a.claims:
        return claims(a.out)
    out_dir = a.out + ("_quick" if a.quick else "")
    os.makedirs(out_dir, exist_ok=True)
    per_cue, reps = (3, 2) if a.quick else (96, EVAL_REPS)
    if a.grid:                                                          # "arm,R,part,n;arm,R,part,n;..."
        plan = [(x[0], int(x[1]), x[2], int(x[3])) for x in (e.split(",") for e in a.grid.split(";") if e)]
    else:
        plan = {"stage1": PLAN, "stage2": PLAN2, "diag": PLAN_DIAG, "explore": PLAN3, "devnulls": PLAN_DEVNULLS,
                "prereg": PLAN_PREREG}[a.plan]
    if a.seed_list:
        seeds = [int(x) for x in a.seed_list.split(",")]
    else:
        seeds = list(PREREG_SEEDS) if a.plan == "prereg" else SEEDS[:a.seeds]
    jobs = [(arm, R, part, n, s, per_cue, reps, out_dir) for (arm, R, part, n) in plan for s in seeds]
    cost = lambda j: (128 + 2 * j[1]) * (j[3] if j[2] != "life" else 14)
    jobs.sort(key=cost, reverse=True)                                    # the longest jobs first
    print("code:", T.code_version(), flush=True)
    with mp.get_context("spawn").Pool(min(a.workers, 8), maxtasksperchild=1) as pool:
        for name, secs in pool.imap_unordered(run_job, jobs):
            print(f"done {name} ({secs}s)", flush=True)


if __name__ == "__main__":
    main()
