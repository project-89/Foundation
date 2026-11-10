"""Slots in use and searches without an accepted winner on the soft ladder, by depth and checkpoint, from the saved
.law.json files (cumulative counters in each checkpoint's stats). Development, no line. Single thread.
usage: python3 slots_noaccept.py RUNS_DIR"""
import glob
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np

PS = (24, 48, 96, 160, 256)
DS = (16, 24, 32)


def main(argv):
    rows = {}
    for f in sorted(glob.glob(os.path.join(argv[0], "L*_*_t*.json.law.json"))):
        p = os.path.basename(f).split(".")[0].split("_")
        D, s, t = int(p[0][1:]), int(p[1]), int(p[2][1:])
        for ck in json.load(open(f))["checkpoints"]:
            st = ck["stats"]
            rows[(D, s, t, int(ck["P"]))] = dict(searches=st["searches"], no_accept=st["no_accept"],
                                                  in_use=ck["in_use"], resets=st.get("resets", 0))
    runs = sorted({k[:3] for k in rows})
    print(f"{len(runs)} runs")

    print("1. SEARCHES WITHOUT AN ACCEPTED WINNER (cumulative; mean over the 6 runs)")
    for D in DS:
        print(f"  D{D}: " + "; ".join(
            f"P{P} {np.mean([rows[(D, s, t, P)]['no_accept'] for (d, s, t) in runs if d == D]):.0f} of "
            f"{np.mean([rows[(D, s, t, P)]['searches'] for (d, s, t) in runs if d == D]):.0f}" for P in PS))
    print("2. THE SAME AS A RATE INSIDE EACH STRETCH OF TRAINING (new no-accepts / new searches; mean over runs)")
    for D in DS:
        line = []
        for a, b in zip((0,) + PS[:-1], PS):
            r = []
            for (d, s, t) in runs:
                if d != D:
                    continue
                n0 = rows[(D, s, t, a)]["no_accept"] if a else 0
                s0 = rows[(D, s, t, a)]["searches"] if a else 0
                r.append((rows[(D, s, t, b)]["no_accept"] - n0) / (rows[(D, s, t, b)]["searches"] - s0))
            line.append(f"P{a}-{b} {np.mean(r):.4f} (runs {min(r):.4f}-{max(r):.4f})")
        print(f"  D{D}: " + "; ".join(line))
    for s_ in (105, 106):
        print(f"  seed {s_}, P160-256: " + "; ".join(
            f"D{D} " + f"{np.mean([(rows[(D, s, t, 256)]['no_accept'] - rows[(D, s, t, 160)]['no_accept']) / (rows[(D, s, t, 256)]['searches'] - rows[(D, s, t, 160)]['searches']) for (d, s, t) in runs if d == D and s == s_]):.4f}"
            for D in DS))
    print(f"  resets: {sum(v['resets'] for v in rows.values())} in all runs and checkpoints")

    print("3. SLOTS IN USE (128 registers; the validity line is 120; the world itself needs 26 homes)")
    for P in PS:
        m = [np.mean([rows[(D, s, t, P)]["in_use"] for (d, s, t) in runs if d == D]) for D in DS]
        mx = [max(rows[(D, s, t, P)]["in_use"] for (d, s, t) in runs if d == D) for D in DS]
        sl, ic = np.polyfit(np.log2(DS), m, 1)
        ext = {D: ic + sl * math.log2(D) for D in (64, 128, 256, 512)}
        print(f"  P{P}: mean {m[0]:.1f}, {m[1]:.1f}, {m[2]:.1f} (largest run {mx[0]}, {mx[1]}, {mx[2]}); "
              f"+{sl:.1f} per doubling; a straight line in log2 D gives "
              + ", ".join(f"{v:.0f} at {D}" for D, v in ext.items())
              + f"; it meets 120 at {2 ** ((120 - ic) / sl):.0f} back")
    c = defaultdict(list)
    for (D, s, t) in runs:
        c[D].append(rows[(D, s, t, 256)]["in_use"] - 26)
    cm = [np.mean(c[D]) for D in DS]
    print(f"  slots beyond the world's 26 homes at P256: {cm[0]:.1f}, {cm[1]:.1f}, {cm[2]:.1f} "
          f"(exponent 16 to 32 back {math.log2(cm[2] / cm[0]):+.2f}; of all slots {math.log2((cm[2] + 26) / (cm[0] + 26)):+.2f})")


if __name__ == "__main__":
    main(sys.argv[1:])
