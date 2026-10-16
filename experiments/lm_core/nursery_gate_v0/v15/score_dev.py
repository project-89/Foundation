#!/usr/bin/env python3
"""Score v0.15 dev runs (run_v014_dev.py outputs) side by side: capacity A24, similar14 retention, bandit R5.

argv: TAG:CLASS [TAG:CLASS ...]   e.g. d115_v015:NurseryV015 d116_v015r:NurseryV015R
R5 (PREREG_V011): pooled new rule >= 0.70; unchanged cues' mean |change| < 0.10 and every drop < 0.25; restored new
>= 0.70. R5_SLEEP: after two sleeps new >= 0.70, old <= 0.30, every unchanged drop < 0.25.
similar14 'A kept' = (A after S - A pre) / (A after A - A pre)."""
import json, os, sys  # noqa: E401
import numpy as np
DEV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09", "artifacts", "v014_dev")
SEEDS = tuple(int(x) for x in os.environ.get("SCORE_SEEDS", "101,102,103,104").split(","))


def load(tag, cls, suite, seed):
    p = os.path.join(DEV, tag, f"{cls}_{suite}_{seed}.json")
    return json.load(open(p))["result"] if os.path.exists(p) else None


def r5(d):
    rv, rp, ps = d["revision"], d["revision_pooled"], d.get("post_sleep_pooled") or {}
    ok = rp["new"] >= 0.70 and rp["others_mean_abs_change"] < 0.10 and rp["worst_drop"] < 0.25 and rp["restored_new"] >= 0.70
    ok_s = bool(ps) and ps["new"] >= 0.70 and ps["old"] <= 0.30 and ps["worst_drop"] < 0.25
    curve = rv["train_success_curve"]
    first = next((i + 1 for i, x in enumerate(curve) if x), None)
    return ok, ok_s, rp["new"], ps.get("new"), ps.get("old"), first


def main():
    arms = [a.split(":") for a in sys.argv[1:]]
    for tag, cls in arms:
        print(f"\n## {cls} ({tag})")
        cap = [load(tag, cls, "capacity", s) for s in SEEDS]
        if any(cap):
            a = [c["A_after"] if c else np.nan for c in cap]
            so = [c["slow_store_only"] if c else np.nan for c in cap]
            print("capacity A24     ", " ".join(f"{x:.3f}" for x in a), f"| mean {np.nanmean(a):.3f} worst {np.nanmin(a):.3f}")
            print("  slow store only", " ".join(f"{x:.3f}" for x in so), f"| mean {np.nanmean(so):.3f}")
        sim = [load(tag, cls, "similar14", s) for s in SEEDS]
        if any(sim):
            kept = []
            for d in sim:
                if d is None:
                    kept.append(np.nan)
                    continue
                g = d["A_after_A"] - d["A_pre"]
                kept.append((d["A_after_S"] - d["A_pre"]) / g if g > 0 else np.nan)
            wd = [d["A_cue_worst_drop"] if d else np.nan for d in sim]
            ss = [d["S_after_S"] if d else np.nan for d in sim]
            sp = [f"{d['splits_made']}/{d['split_routes']}" if d else "-" for d in sim]
            print("similar14 A kept ", " ".join(f"{x:.3f}" for x in kept), f"| mean {np.nanmean(kept):.3f}")
            print("  worst A drop   ", " ".join(f"{x:.3f}" for x in wd))
            print("  S after S      ", " ".join(f"{x:.3f}" for x in ss), f"| mean {np.nanmean(ss):.3f}")
            print("  splits/routes  ", " ".join(sp))
        com = [load(tag, cls, "composed", s) for s in SEEDS]
        if any(com):
            f = lambda d, k: d[k] if d and d.get(k) is not None else np.nan  # noqa: E731
            for k in ("A_restart_kept", "A_after_B_kept", "A_final_kept", "B_final_kept", "A_final_cue_worst_drop"):
                v = [f(d, k) for d in com]
                print(f"composed {k:22s}", " ".join(f"{x:.3f}" for x in v), f"| mean {np.nanmean(v):.3f}")
            print("  fresh processes ", [d.get("fresh_processes") if d else None for d in com])
        pre = [load(tag, cls, "pressure", s) for s in SEEDS]
        if any(pre):
            for k in ("maint_A_kept", "nomaint_A_kept", "maint_B", "nomaint_B", "A_restart_prelearning_kept", "A_memory_reset_kept"):
                v = [d.get(k) if d and d.get(k) is not None else np.nan for d in pre]
                print(f"pressure {k:26s}", " ".join(f"{x:.3f}" for x in v), f"| mean {np.nanmean(v):.3f}")
        ban = [load(tag, cls, "bandit", s) for s in SEEDS]
        if any(ban):
            n_ok = n_ok_s = 0
            for s, d in zip(SEEDS, ban):
                if d is None:
                    print(f"bandit {s}: missing")
                    continue
                ok, ok_s, new, snew, sold, first = r5(d)
                n_ok += ok
                n_ok_s += ok_s
                lc = d.get("learner_counters", {})
                keep = {k: v for k, v in lc.items() if v and k in ("reengaged", "reengage_refused", "reconsolidated", "cons_near",
                                                                   "splits_made", "split_inherits", "split_reads", "released",
                                                                   "consol_hits", "cusum_reopens", "superseded")}
                print(f"bandit {s}: R5 {'PASS' if ok else 'fail'} new {new:.3f} first success ep {first} | "
                      f"R5_SLEEP {'PASS' if ok_s else 'fail'} new {snew:.3f} old {sold:.3f} | "
                      f"A {d['A_after_B_pooled']:.3f} B {d['B_after_B_pooled']:.3f} | {keep}")
                if d.get("cons_checks"):
                    print(f"   cons_checks {d['cons_checks'][-6:]}")
                if d.get("sep_checks"):
                    print(f"   sep_checks {d['sep_checks'][-6:]}")
            print(f"R5 {n_ok}/4, R5_SLEEP {n_ok_s}/4")


if __name__ == "__main__":
    main()
