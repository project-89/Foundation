#!/usr/bin/env python3
"""Why evidence-gated revision misses rule changes (a diagnosis logged AFTER d250 was scored; DESIGN 11.32; no criterion).

d250 (lv-resC-cal-L4-MV583-FEMSG): retain 8/8 dev and 8/8 fresh, but revise 4/8 (the revised cue's new-rule score 0.0
on 102 and 104). This replays suite_retain_revise with the suite's streams and logs each of the 10 revision episodes:
the register the search routed the cue to (the cue's old home after A, or another), whether the read succeeded, what
the gate did (refiled / held / opened, from the counters), the old home's evidence S, and the register the
correction was written to. After revision it records where evaluation routes the revised cue, with the key overlap and
answers of every register holding it.
--variant picks the arm (default lv-resC-cal-L4-MV583-FEMSG); the output name carries it.
d251 (11.34) adds, still logged after the score: the other cue the revision hurt most (its routes before and after, and
whether it now routes to a register the revision wrote), and every B cue evaluation fails (its routes, with each
register's answer and presentations). --out-dir picks where the JSON goes.
usage: probe_d250_revise.py [--seeds 102,104,107] [--workers 3] [--variant V] [--out-dir DIR]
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
    stats_A = {k: float(v) for k, v in sc.addr_stats.items() if isinstance(v, (int, float, np.integer, np.floating))}
    T.evaluate(sc, world, "B", 1)
    T.train(sc, world, world.cues("B"), T.CFG["per_cue"], rng)
    rows_B = eval_routes(sc, world, "B", 1)                  # the suite's evaluate calls, with the same streams
    rows_A2 = eval_routes(sc, world, "A", 0)
    regs0, C0 = sc._registers(), sc.organism.C.copy()
    b_fail = {}
    for c in world.cues("B"):
        mine = [(r, ok) for cc, r, ok in rows_B if cc == int(c)]
        if np.mean([ok for _, ok in mine]) < 0.5:
            b_fail[int(c)] = {"rule": int(world.rule[c]), "routes": {
                int(r): {"n": n, "answer": bond_answer(C0, regs0[r], sc.codes), "n_acc": int(sc.n_acc[r]),
                         "A_cues_homed": {int(a): int(world.rule[a]) for a in home if home[a] == r}}
                for r, n in Counter(r for r, _ in mine).items()}}
    stats_B = {k: float(v) for k, v in sc.addr_stats.items() if isinstance(v, (int, float, np.integer, np.floating))}
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    old = home[c_star]
    eg_old = {k: float(v) for k, v in getattr(sc, "_eg_state", {}).get(old, {}).items()}   # its evidence state before
    log = []
    keys = ("eg_refiled", "eg_held", "eg_opened", "eg_refile_none", "eg_read_errors")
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
    rows_B2 = eval_routes(sc, w2, "B", 1)
    routed = Counter(r for c, r, _ in rows if c == c_star)
    score = float(np.mean([ok for c, _, ok in rows if c == c_star]))
    regs, C = sc._registers(), sc.organism.C
    holders = {int(m): {"overlap_with_old": round(key_overlap(C, regs[m], regs[old]), 3),
                        "answer": bond_answer(C, regs[m], sc.codes), "n_acc": int(sc.n_acc[m])}
               for m in routed}

    def per_cue(rs):
        return {c: float(np.mean([ok for cc, _, ok in rs if cc == c])) for c in {cc for cc, _, _ in rs}}

    before, after = {**per_cue(rows_A2), **per_cue(rows_B)}, {**per_cue(rows), **per_cue(rows_B2)}
    drops = {c: before[c] - after[c] for c in before if c != c_star}
    worst = max(drops, key=drops.get)
    written = {e["written_to"] for e in log if e["written_to"] is not None}
    r_before = Counter(r for c, r, _ in rows_A2 + rows_B if c == worst)
    r_after = Counter(r for c, r, _ in rows + rows_B2 if c == worst)
    collateral = {"cue": int(worst), "drop": round(drops[worst], 3), "before": round(before[worst], 3),
                  "after": round(after[worst], 3), "routes_before": {int(k): v for k, v in r_before.items()},
                  "routes_after": {int(k): v for k, v in r_after.items()},
                  "after_routes_written_in_revision": sorted(int(m) for m in r_after if m in written),
                  "after_answers": {int(m): bond_answer(C, regs[m], sc.codes) for m in r_after},
                  "rule": int(w2.rule[worst])}
    return {"seed": seed, "cue": c_star, "old_home": int(old), "old_action": int(world.rule[c_star]), "new_action": new_a,
            "episodes": log, "eval_routes": {int(k): v for k, v in routed.items()}, "new_rule_score": score,
            "routed_registers": holders, "collateral": collateral, "b_fail": b_fail, "eg_old_before": eg_old,
            "addr_B_phase": {k: v - stats_A.get(k, 0.0) for k, v in stats_B.items()}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="102,104,107")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--variant", default=VARIANT)
    ap.add_argument("--out-dir", default=os.path.dirname(OUT))
    a = ap.parse_args()
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = sorted(pool.imap_unordered(job, [(int(s), a.variant) for s in a.seeds.split(",")]), key=lambda r: r["seed"])
    for r in res:
        print(f"seed {r['seed']}: cue {r['cue']} old home {r['old_home']} (action {r['old_action']} -> {r['new_action']}); "
              f"new-rule score {r['new_rule_score']:.2f}; evaluation routes {r['eval_routes']}; {r['routed_registers']}")
        for i, e in enumerate(r["episodes"]):
            print(f"   ep {i + 1}: routed {e['routed']}{' (old)' if e['routed_is_old'] else ''} success {e['success']} "
                  f"gate {e['gate']} written to {e['written_to']} S_old {e['S_old']}")
        print(f"   old home's evidence state before revision: {r['eg_old_before']}")
        print(f"   collateral: {r['collateral']}")
        print(f"   B cues failing evaluation: {r['b_fail']}")
        print(f"   gate counters during B training: { {k: v for k, v in r['addr_B_phase'].items() if k.startswith('eg_')} }")
    name = os.path.basename(OUT).replace(".json", f"_{a.variant.split('-')[-1]}_{a.seeds.replace(',', '_')}.json")
    json.dump(res, open(os.path.join(a.out_dir, name), "w"), indent=1)


if __name__ == "__main__":
    main()
