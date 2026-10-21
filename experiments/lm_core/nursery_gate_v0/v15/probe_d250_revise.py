#!/usr/bin/env python3
"""Why evidence-gated revision misses rule changes (a diagnosis logged AFTER d250 was scored; DESIGN 11.32; no criterion).

d250 (lv-resC-cal-L4-MV583-FEMSG): retain 8/8 dev and 8/8 fresh, but revise 4/8 (the revised cue's new-rule score 0.0
on 102 and 104). This replays suite_retain_revise with the suite's streams and logs each of the 10 revision episodes:
the register the search routed the cue to (the cue's old home after A, or another), whether the read succeeded, what
the gate did (refiled / held / opened, from the counters), the old home's evidence S, and the register the
correction was written to. After revision it records where evaluation routes the revised cue, with the key overlap and
answers of every register holding it.
--variant picks the arm (default lv-resC-cal-L4-MV583-FEMSG); the output name carries it.
usage: probe_d250_revise.py [--seeds 102,104,107] [--workers 3] [--variant V]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from physical_filing import bond_answer, key_overlap  # noqa: E402
from probe_d240_retain import eval_routes  # noqa: E402

VARIANT = "lv-resC-cal-L4-MV583-FEMSG"
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d250_evidence_gate", "probe_revise.json")


def job(args):
    seed, VARIANT = args
    world = T.make_bandit_world(seed)
    sc = T.make(seed, VARIANT, world)
    rng = np.random.default_rng([seed, 7])
    T.evaluate(sc, world, "A", 0)
    T.train(sc, world, world.cues("A"), T.CFG["per_cue"], rng)
    rows_A = eval_routes(sc, world, "A", 0)
    home = {c: Counter(r for cc, r, _ in rows_A if cc == c).most_common(1)[0][0] for c in {cc for cc, _, _ in rows_A}}
    T.evaluate(sc, world, "B", 1)
    T.train(sc, world, world.cues("B"), T.CFG["per_cue"], rng)
    T.evaluate(sc, world, "B", 1)
    T.evaluate(sc, world, "A", 0)
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    old = home[c_star]
    log = []
    keys = ("eg_refiled", "eg_held", "eg_opened", "eg_refile_none")
    orig_after = sc.after_trial

    def after(reg, cue, mask, success):
        before = {k: sc.addr_stats.get(k, 0) for k in keys}
        out = orig_after(reg, cue, mask, success)
        did = [k[3:] for k in keys if sc.addr_stats.get(k, 0) > before[k]]
        log.append({"routed": int(reg), "routed_is_old": int(reg) == old, "success": bool(success), "gate": did,
                    "written_to": int(out) if sc._accepted else None,
                    "S_old": round(sc._eg_state.get(old, {}).get("S", 0.0), 2) if hasattr(sc, "_eg_state") else None})
        return out
    sc.after_trial = after
    for _ in range(T.REVISE_EPISODES):
        noisy, mask = w2.present(c_star, rng, 1)
        T.episode(sc, noisy[0], mask[0], lambda a: (float(a == new_a), sc.codes[new_a]))
    del sc.after_trial
    rows = eval_routes(sc, w2, "A", 0)
    routed = Counter(r for c, r, _ in rows if c == c_star)
    score = float(np.mean([ok for c, _, ok in rows if c == c_star]))
    regs, C = sc._registers(), sc.organism.C
    holders = {int(m): {"overlap_with_old": round(key_overlap(C, regs[m], regs[old]), 3),
                        "answer": bond_answer(C, regs[m], sc.codes), "n_acc": int(sc.n_acc[m])}
               for m in routed}
    return {"seed": seed, "cue": c_star, "old_home": int(old), "old_action": int(world.rule[c_star]), "new_action": new_a,
            "episodes": log, "eval_routes": {int(k): v for k, v in routed.items()}, "new_rule_score": score,
            "routed_registers": holders}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="102,104,107")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--variant", default=VARIANT)
    a = ap.parse_args()
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = sorted(pool.imap_unordered(job, [(int(s), a.variant) for s in a.seeds.split(",")]), key=lambda r: r["seed"])
    for r in res:
        print(f"seed {r['seed']}: cue {r['cue']} old home {r['old_home']} (action {r['old_action']} -> {r['new_action']}); "
              f"new-rule score {r['new_rule_score']:.2f}; evaluation routes {r['eval_routes']}; {r['routed_registers']}")
        for i, e in enumerate(r["episodes"]):
            print(f"   ep {i + 1}: routed {e['routed']}{' (old)' if e['routed_is_old'] else ''} success {e['success']} "
                  f"gate {e['gate']} written to {e['written_to']} S_old {e['S_old']}")
    json.dump(res, open(OUT.replace(".json", f"_{a.variant.split('-')[-1]}_{a.seeds.replace(',', '_')}.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
