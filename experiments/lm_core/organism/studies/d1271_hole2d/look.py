"""11.271: a table of the hole test's runs (passive). For each run: when the separation halved, when the winding was
gone, and at the halving record: each core's travel, the dead bonds near the cores now and near their starts, the share
of the live deficit near the cores now and near their starts, the mean coupling in both places; the dead bonds at the end.
usage: look.py FOLDER"""
import glob
import json
import os
import sys

rows = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.json"))):
    j = json.load(open(f))
    h = next((r for r in j["records"] if r["step"] == j["half_at_step"]), None) if j["half_at_step"] is not None else None
    rows.append((j["arm"], j["eta"], j["seed"], j, h))
order = {"uniform": 0, "holes": 1, "frozen": 2, "living": 3, "floor": 4}
print("arm eta seed | half at | gone at | at the halving: travel + / - | dead near now / near start | live share near now / "
      "near start | mean K near now / near start | dead at the end | live deficit at the halving and at the end")
for arm, eta, seed, j, h in sorted(rows, key=lambda r: (order[r[0]], -r[1], r[2])):
    fin = j["final"]
    if h is not None and "sep" in h:
        sh = ("- / -" if h["live_share_now"] is None else f"{h['live_share_now']:.2f} / {h['live_share_start']:.2f}")
        mid = (f"{h['travel_plus']:.1f} / {h['travel_minus']:.1f} | {h['dead_near_now']} / {h['dead_near_start']} | "
               f"{sh} | {h['mean_K_now']:.2f} / {h['mean_K_start']:.2f}")
        if h.get("K_median") is not None and h.get("live_K_now") is not None:
            lb = h.get("live_K_behind")
            mid += (f" || live bonds: near the cores {h['live_K_now'] / h['K_median']:.3f} of the median, behind "
                    + ("-" if lb is None else f"{lb / h['K_median']:.3f}") + f"; dead behind {h.get('dead_behind')}")
        ld = f"{h['live_deficit']:.1f}"
    else:
        mid, ld = "- | - | - | -", "-"
    end_def = fin.get("live_deficit")
    print(f"{arm} {eta} s{seed} | {j['half_at_step']} | {j['zero_at_step']} | {mid} | {fin['n_dead']} | {ld} and "
          + (f"{end_def:.1f}" if end_def is not None else f"K_mean {fin['K_mean']:.3f}"))
