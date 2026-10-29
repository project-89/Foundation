"""d362 screen judge (DESIGN 11.134; development, no claim). Each arm against the baseline FS4RX_CBP (d361's traces, the
same world, seeds and harness; a trace reproduces sequence_world.py's run exactly).
An arm IMPROVES if, on at least 3 of 4 seeds, its new targets' errors (targets 1-5, 192 trials each) are at most 0.8 of
the baseline's AND target 0's final accuracy is no more than 0.05 below the baseline's.
Also reported: first-block accuracy (targets 2-5, after one trial per context), targets reaching 0.9 within 12 blocks,
final accuracies, the failure classes (as read_seq.py) and the sibling search's outcomes.
usage: python3 judge_d362.py TRACE_DIR BASE_TRACE_DIR"""
import json
import os
import sys
from collections import Counter, defaultdict

import numpy as np

tdir, bdir = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
arms = [line.split("|", 1)[0] for line in open(os.path.join(here, "arms.txt")) if line.strip()]
SEEDS = (105, 106, 107, 108)


def summary(path):
    d = json.load(open(path))
    errors = sum(t["errors"] for t in d["targets"])
    first = float(np.mean([t["curve"][1] for t in d["targets"] if t["target"] >= 2]))
    reached = sum(1 for t in d["targets"] if t["blocks_to_0.9"] is not None)
    fin = d["final"]
    cat, ev = Counter(), Counter()
    regs = []
    for t in d["targets"]:
        j = t["target"]
        hist = defaultdict(list)
        mine = [r for r in d["rows"] if r["learning"] == j and r["new"]]
        regs.append(len({r["m"] for r in mine}))
        for r in mine:
            m, k = r["m"], r["cls"]
            if r["ok"]:
                hist[m].append(k)
                continue
            if not r["accepted"]:
                c = "none"
            elif not hist[m]:
                c = "search"
            elif hist[m][-1] == k:
                c = "lost"
            elif k in hist[m]:
                c = "overwritten"
            else:
                c = "carried"
            cat[c] += 1
            for e in ("sibling_new", "sibling_existing", "sibling_none", "phys_gate_opened"):
                ev[e] += int(bool(r["ev"].get(e)))
    n = max(sum(cat.values()), 1)
    return {"errors": errors, "first": first, "reached": reached, "t0": fin["0"],
            "later": float(np.mean([fin[str(j)] for j in range(1, d["T"])])),
            "classes": {c: cat[c] / n for c in ("search", "carried", "overwritten", "lost", "none")},
            "sib": (ev["sibling_new"], ev["sibling_existing"], ev["sibling_none"]), "gates": ev["phys_gate_opened"],
            "regs": float(np.mean(regs)), "in_use": d["in_use"]}


base = {s: summary(os.path.join(bdir, f"FS4RX_CBP_{s}.json")) for s in SEEDS}


def show(name, S):
    print(f"== {name}")
    print("  errors " + " ".join(f"{S[s]['errors']:4d}" for s in SEEDS) + "; first block (t2-5) "
          + " ".join(f"{S[s]['first']:.2f}" for s in SEEDS) + "; reached 0.9 " + " ".join(str(S[s]['reached']) for s in SEEDS))
    print("  final t0 " + " ".join(f"{S[s]['t0']:.2f}" for s in SEEDS) + "; final t1-5 mean "
          + " ".join(f"{S[s]['later']:.2f}" for s in SEEDS) + "; registers per new target "
          + " ".join(f"{S[s]['regs']:.1f}" for s in SEEDS) + "; in use " + " ".join(str(S[s]['in_use']) for s in SEEDS))
    cl = {c: np.mean([S[s]["classes"][c] for s in SEEDS]) for c in ("search", "carried", "overwritten", "lost", "none")}
    print("  failures (mean share) " + ", ".join(f"{c} {v:.0%}" for c, v in cl.items()) + "; sibling new/existing/none "
          + " ".join("/".join(map(str, S[s]["sib"])) for s in SEEDS) + "; gates " + " ".join(str(S[s]["gates"]) for s in SEEDS))


print("== the rule (DESIGN 11.134): errors <= 0.8 x baseline AND final t0 >= baseline - 0.05, on >= 3 of 4 seeds")
show("FS4RX_CBP (baseline, d361)", base)
improving = []
for arm in arms:
    S = {s: summary(os.path.join(tdir, f"{arm}_{s}.json")) for s in SEEDS}
    show(arm, S)
    ok = [S[s]["errors"] <= 0.8 * base[s]["errors"] and S[s]["t0"] >= base[s]["t0"] - 0.05 for s in SEEDS]
    ratio = " ".join(f"{S[s]['errors'] / base[s]['errors']:.2f}" for s in SEEDS)
    print(f"    errors / baseline {ratio}; seeds meeting both {sum(ok)}/4: {'IMPROVES' if sum(ok) >= 3 else 'does not improve'}")
    if sum(ok) >= 3:
        improving.append(arm)
print(f"improving arms: {improving if improving else 'none'}")
json.dump({"improving": improving}, open(os.path.join(tdir, "improving.json"), "w"))
