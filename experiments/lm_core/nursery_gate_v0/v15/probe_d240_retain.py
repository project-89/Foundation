#!/usr/bin/env python3
"""d240 probe (a diagnosis, no criterion): where does memory A go when B is learned? (DESIGN 11.22)

d237/d238: every physical-filing arm memorizes A6 but none keeps it through B6 (retain <= 1/8), while hard keeps it on
6/8. Writes are masked to the routed register in every arm, so A can be lost in three ways only:
  COLLISION  B presentations are filed into A's registers (accepted there): their writes and key updates overwrite A
  MISROUTE   at evaluation A's cue is routed to a register that is not its home (the register it read from after A)
  CROSSTALK  A's cue is routed home and A's couplings are intact, but other registers' drive on L corrupts the read
The probe replays suite_retain_revise up to A_after_B (same streams: its baseline must equal the recorded A_after_B) and
records, per presentation, the routed register. After B it evaluates four counterfactuals on copies of the organism:
  restoreA   A's registers' couplings (rows and columns of their units) returned to their post-A values
  removeB    the registers first used during B returned to their birth couplings (as if B had carved nothing)
  oracle     each A cue presented on its home register with every other register quenched (the soft scaffold's read;
             for the competition-only arms this replaces their own isolation): is A still in A's couplings?
  both       restoreA and oracle together
usage: probe_d240_retain.py [--seeds 101,...] [--variants hard,...] [--workers 2] [--out DIR]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from test_minimal_scaffold import EVAL_SEED, make, make_bandit_world, train  # noqa: E402

OUT_DEFAULT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d240_retain_probe")


def units_of(sc, regs):
    allr = sc._registers()
    return np.concatenate([allr[r] for r in sorted(regs)]) if regs else np.zeros(0, dtype=int)


def a_registers(sc):
    """Registers that hold memories now: carved (physical addressing) or named by a prototype (table)."""
    if hasattr(sc, "carved"):
        return {int(r) for r in np.where(sc.carved)[0]}
    return {int(p.register) for p in sc.protos}


def eval_routes(sc, world, which, key, home=None):
    """test_minimal_scaffold.evaluate with the same streams, recording each presentation's register. home: present every
    cue on home[cue] with the others quenched instead of routing (the oracle)."""
    if home is not None and hasattr(sc, "isolation"):
        sc.isolation = "quench"
    reps = T.CFG["eval_reps"]
    rng, dyn = np.random.default_rng([EVAL_SEED, key]), np.random.default_rng([EVAL_SEED, 2, key])
    rows = []
    for c in world.cues(which):
        noisy, mask = world.present(c, rng, reps)
        for k in range(reps):
            reg = None if home is None else home[int(c)]
            _, a, r = sc.present(noisy[k], mask[k], register=reg, learn=False, rng=dyn)
            rows.append((int(c), int(r), int(a == world.rule[c])))
    return rows


def score(rows):
    per = Counter()
    n = Counter()
    for c, _, ok in rows:
        per[c] += ok
        n[c] += 1
    return float(np.mean([per[c] / n[c] for c in n]))


def restore(sc, C_snap, regs):
    u = units_of(sc, regs)
    if len(u):
        C = sc.organism.C.copy()
        C[u, :] = C_snap[u, :]
        C[:, u] = C_snap[:, u]
        sc.organism.C = C


def job(args):
    seed, variant = args
    t0 = time.time()
    world = make_bandit_world(seed)
    sc = make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    out = {"seed": seed, "variant": variant}
    out["A_pre"] = T.evaluate(sc, world, "A", 0)[0]
    log = []
    orig = sc.find_or_assign_register

    def logged(cue, mask, learn=True, rng=None):
        r = orig(cue, mask, learn, rng)
        if learn:
            log.append((int(r), bool(getattr(sc, "_accepted", True))))
        return r

    sc.find_or_assign_register = logged
    out["train_success_A"] = train(sc, world, world.cues("A"), T.CFG["per_cue"], rng)
    del sc.find_or_assign_register
    rows_A = eval_routes(sc, world, "A", 0)
    out["A_after_A"] = score(rows_A)
    regsA = a_registers(sc)
    C_A = sc.organism.C.copy()
    home = {}
    for c in world.cues("A"):
        home[int(c)] = Counter(r for cc, r, _ in rows_A if cc == int(c)).most_common(1)[0][0]
    out["home"] = home
    out["home_share_after_A"] = float(np.mean([r == home[c] for c, r, _ in rows_A]))
    out["registers_A"] = sorted(regsA)
    out["B_pre"] = T.evaluate(sc, world, "B", 1)[0]
    nA = len(log)
    sc.find_or_assign_register = logged
    out["train_success_B"] = train(sc, world, world.cues("B"), T.CFG["per_cue"], rng)
    del sc.find_or_assign_register
    logB = log[nA:]
    out["B_after_B"] = T.evaluate(sc, world, "B", 1)[0]
    regs_after = a_registers(sc)
    out["registers_B_new"] = sorted(regs_after - regsA)
    acc = [r for r, ok in logB if ok]
    out["B_trials"] = len(logB)
    out["B_accepted"] = len(acc)
    out["B_into_A_registers"] = int(sum(r in regsA for r in acc))
    out["B_into_A_by_register"] = {int(k): int(v) for k, v in Counter(r for r in acc if r in regsA).items()}
    home_regs = set(home.values())
    out["B_into_home_registers"] = int(sum(r in home_regs for r in acc))
    # counterfactuals on copies (the living substrate's trajectory is copied with the organism)
    rows = eval_routes(copy.deepcopy(sc), world, "A", 0)
    out["A_after_B"] = score(rows)
    out["home_share_after_B"] = float(np.mean([r == home[c] for c, r, _ in rows]))
    hr = [ok for c, r, ok in rows if r == home[c]]
    mr = [ok for c, r, ok in rows if r != home[c]]
    out["acc_routed_home"] = float(np.mean(hr)) if hr else None
    out["acc_misrouted"] = float(np.mean(mr)) if mr else None
    out["misrouted_to_B_register"] = float(np.mean([r in (regs_after - regsA) for c, r, _ in rows if r != home[c]])) \
        if mr else None
    hrA = [ok for c, r, ok in rows_A if r == home[c]]
    out["acc_routed_home_after_A"] = float(np.mean(hrA)) if hrA else None
    s = copy.deepcopy(sc)
    restore(s, C_A, regsA)
    rows_r = eval_routes(s, world, "A", 0)
    out["A_restoreA"] = score(rows_r)
    out["home_share_restoreA"] = float(np.mean([r == home[c] for c, r, _ in rows_r]))
    s = copy.deepcopy(sc)
    restore(s, s.C0, regs_after - regsA)
    rows_b = eval_routes(s, world, "A", 0)
    out["A_removeB"] = score(rows_b)
    out["home_share_removeB"] = float(np.mean([r == home[c] for c, r, _ in rows_b]))
    out["A_oracle"] = score(eval_routes(copy.deepcopy(sc), world, "A", 0, home=home))
    s = copy.deepcopy(sc)
    restore(s, C_A, regsA)
    out["A_both"] = score(eval_routes(s, world, "A", 0, home=home))
    out["seconds"] = round(time.time() - t0, 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102,103,104,105,106,107,108")
    ap.add_argument("--variants", default="hard,soft,lv-resQ-cal,sr-resC-cal-L4,lv-resC-cal-L4")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    jobs = [(int(s), v) for v in a.variants.split(",") for s in a.seeds.split(",")]
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for r in pool.imap_unordered(job, jobs):
            with open(os.path.join(a.out, f"retain_probe_{r['variant']}_{r['seed']}.json"), "w") as f:
                json.dump(r, f, indent=1)
            print(f"{r['variant']:16s} {r['seed']} A|A {r['A_after_A']:.3f} A|B {r['A_after_B']:.3f} "
                  f"restoreA {r['A_restoreA']:.3f} removeB {r['A_removeB']:.3f} oracle {r['A_oracle']:.3f} "
                  f"both {r['A_both']:.3f} "
                  f"home {r['home_share_after_A']:.2f}->{r['home_share_after_B']:.2f} "
                  f"B->A regs {r['B_into_A_registers']}/{r['B_accepted']} ({r['seconds']}s)", flush=True)


if __name__ == "__main__":
    main()
