#!/usr/bin/env python3
"""Score the d158 read probes (probe_d158_capture_reads.py) across seeds: per read, the bandit R5 / R5_SLEEP quantities
and the pressure retention, each recomputed with that read at every stage.
argv: [setN] [cls_] [SEED ...] (default 101 102 103 104); a set name scores that read set (probe_d158_<set>_*); cls_
scores the CLS arm's captures (probe_d158_<set>_cls_<suite>_<seed>)."""
import json, os, sys  # noqa: E401
import numpy as np
DEV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09", "artifacts", "dev")


def load(suite, seeds, rset=""):
    out = {}
    for s in seeds:
        p = os.path.join(DEV, f"probe_d158{'_' + rset if rset else ''}_{suite}_{s}.json")
        if os.path.exists(p):
            out[s] = json.load(open(p))["metrics"]
    return out


def fmt(v):
    return "  -  " if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v:.3f}"


def main():
    args = sys.argv[1:]
    rset = args.pop(0) if args and args[0].startswith("set") else ""
    pfx = args.pop(0) if args and args[0] in ("cls_", "lean_") else ""
    seeds = [int(x) for x in args] or [101, 102, 103, 104]
    ban, pre = load(pfx + "bandit", seeds, rset), load(pfx + "pressure", seeds, rset)
    cap, sim = load(pfx + "capacity", seeds, rset), load(pfx + "similar14", seeds, rset)
    reads = list(dict.fromkeys([r for m in list(ban.values()) + list(pre.values()) + list(cap.values()) + list(sim.values())
                                for r in m]))
    if ban:
        print(f"## bandit (seeds {sorted(ban)}): R5 = new >= 0.70, others' mean |change| < 0.10, worst drop < 0.25;"
              " R5_SLEEP = new >= 0.70, old <= 0.30, worst drop < 0.25")
        print(f"{'read':22s} {'R5':>4s} {'new (per seed)':>30s} {'oth':>6s} {'worst':>6s} | {'R5S':>4s} {'new':>6s} {'old':>6s}"
              f" {'worst':>6s} | {'A':>6s} {'B':>6s}")
        for r in reads:
            ms = [m[r] for m in ban.values() if r in m]
            if not ms:
                continue
            g = lambda k: [x.get(k) for x in ms]  # noqa: E731
            mean = lambda k: float(np.mean([v for v in g(k) if v is not None])) if any(v is not None for v in g(k)) else None  # noqa: E731
            print(f"{r:22s} {sum(bool(x.get('R5')) for x in ms):>2d}/{len(ms)} "
                  f"{' '.join(fmt(v) for v in g('new')):>30s} {fmt(mean('others_mean_abs_change')):>6s} "
                  f"{fmt(max(g('worst_drop'))):>6s} | {sum(bool(x.get('R5_SLEEP')) for x in ms):>2d}/{len(ms)} "
                  f"{fmt(mean('sleep_new')):>6s} {fmt(mean('sleep_old')):>6s} "
                  f"{fmt(max([v for v in g('sleep_worst_drop') if v is not None] or [np.nan])):>6s} | "
                  f"{fmt(mean('A_after_B')):>6s} {fmt(mean('B_after_B')):>6s}")
    if pre:
        print(f"\n## pressure (seeds {sorted(pre)}): A kept = (A - A_pre) / (A_after_A - A_pre), same read throughout")
        print(f"{'read':22s} {'maint A kept (per seed)':>30s} {'mean':>6s} | {'nomaint':>6s} | {'maint B':>7s} {'A_aa':>6s}")
        for r in reads:
            ms = [m[r] for m in pre.values() if r in m]
            if not ms:
                continue
            mk = [x.get("maint_A_kept") for x in ms]
            print(f"{r:22s} {' '.join(fmt(v) for v in mk):>30s} {fmt(np.mean([v for v in mk if v is not None])):>6s} | "
                  f"{fmt(np.mean([x.get('nomaint_A_kept') or 0 for x in ms])):>6s} | "
                  f"{fmt(np.mean([x['maint_B'] for x in ms])):>7s} {fmt(np.mean([x['A_after_A'] for x in ms])):>6s}")

    if cap:
        print(f"\n## capacity (seeds {sorted(cap)}): A24 = accuracy after training on 24 cues")
        for r in reads:
            ms = [m[r] for m in cap.values() if r in m]
            if ms:
                v = [x["A_after"] for x in ms]
                print(f"{r:30s} {' '.join(fmt(x) for x in v):>30s} {fmt(np.mean(v)):>6s} worst {fmt(min(v))}")
    if sim:
        print(f"\n## similar14 (seeds {sorted(sim)}): A kept = (A_after_S - A_pre) / (A_after_A - A_pre); S after S")
        for r in reads:
            ms = [m[r] for m in sim.values() if r in m]
            if ms:
                kept = [x.get("A_kept") for x in ms]
                print(f"{r:30s} A kept {' '.join(fmt(x) for x in kept):>30s} {fmt(np.mean([k for k in kept if k is not None])):>6s} | "
                      f"S {fmt(np.mean([x['S_after_S'] for x in ms])):>6s} | worst A drop {fmt(max(x['A_cue_worst_drop'] for x in ms))}")


if __name__ == "__main__":
    main()
