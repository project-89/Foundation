"""11.295: the budget lattice against its fixed twin and the plain rule. Judge once. usage: judge_budget.py PRED.json OUTDIR
Lines (11.295; a development look, the lines are there so that hits and misses can be counted):
  B-C0     every planned run has an output.
  B-C3     in every budget run, sum K^2 stays within 1e-9 of its starting value at every record.
  B-C4     the plain rule (r = 6) is alive (at most 0.01 dead) at 0.25 T_KT and dead (at least 0.99) at 0.60 and 1.00.
  B-ALIVE  every budget run at or below T_KT ends with at most 0.01 of its bonds dead (second-half mean, last record).
  B-TWIN   for those runs: alignment within 0.006, and stiffness / T within the larger of 0.05 and 5%, of the fixed
           arm's mean over its two seeds at the same temperature.
  B-PRICE  for those runs: the r read off the state (1 / mean lam) is within 2% of 2 K_b / (u R0(K_b)), u the fixed
           arm's mean alignment at that temperature.
  B-EDGE   the temperature at which stiffness / T (mean of two seeds, linear between ladder points) crosses 2 / pi
           is within 2% for the budget arm and the fixed arm, and the budget arm has at most 0.01 dead bonds at the
           two ladder points round its crossing.
Reported, no line: everything above T_KT; the spread of the couplings; windings; the largest coupling seen (a run
whose couplings pass 8 is outside the instrument's range and is marked)."""
import json
import os
import sys

import numpy as np

TWO_PI = 2 / np.pi


def crossing(fr, y):
    for i in range(len(fr) - 1):
        if y[i] >= TWO_PI > y[i + 1]:
            return fr[i] + (y[i] - TWO_PI) / (y[i] - y[i + 1]) * (fr[i + 1] - fr[i]), i
    return None, None


def main():
    pj, out = json.load(open(sys.argv[1])), sys.argv[2]
    Kb, R0b = pj["K_b"], pj["R0_at_K_b"]
    fails = {k: [] for k in ("B-C0", "B-C3", "B-C4", "B-ALIVE", "B-TWIN", "B-PRICE", "B-EDGE")}
    counts = {k: 0 for k in fails}
    data = {}
    for row in pj["rows"]:
        f = row["fraction"]
        arms = ("static", "budget") + (("plain",) if f in pj["plain_fractions"] else ())
        for arm in arms:
            for seed in pj["seeds"]:
                name = f"B_{arm}_f{f:.2f}_s{seed}"
                counts["B-C0"] += 1
                p = os.path.join(out, name + ".json")
                if not os.path.exists(p):
                    fails["B-C0"].append(name)
                    continue
                data[(arm, f, seed)] = json.load(open(p))
    print(f"K_b {Kb:.4f}  T_KT {pj['T_KT']:.4f} (fixed lattice at K_b, table)  2/pi {TWO_PI:.4f}")
    print(f"{'run':24s} {'dead':>5s} {'K live':>7s} {'spread':>7s} {'align':>6s} {'Y/T':>7s} {'wind':>7s} {'r read':>7s} "
          f"{'r pred':>7s} {'K seen':>13s}")
    mean = {}
    for row in pj["rows"]:
        f = row["fraction"]
        for arm in ("static", "budget", "plain"):
            ds = [data[(arm, f, s)] for s in pj["seeds"] if (arm, f, s) in data]
            if not ds:
                continue
            mean[(arm, f)] = dict(u=float(np.mean([d["half"]["cos_live"] for d in ds])),
                                  y=float(np.mean([d["half"]["upsilon_over_T"] for d in ds])),
                                  dead=float(np.max([max(d["half"]["dead_frac"], d["records"][-1]["dead_frac"]) for d in ds])))
        for arm in ("static", "budget", "plain"):
            for seed in pj["seeds"]:
                d = data.get((arm, f, seed))
                if d is None:
                    continue
                h, last = d["half"], d["records"][-1]["dead_frac"]
                rp = 2 * Kb / (mean[("static", f)]["u"] * R0b) if ("static", f) in mean else float("nan")
                mark = "  OUT OF RANGE (K > 8)" if d["K_max_seen"] > 8.0 else ""
                print(f"B_{arm}_f{f:.2f}_s{seed:<8d} {last:5.2f} {h['K_live']:7.3f} {h['spread']:7.4f} {h['cos_live']:6.3f} "
                      f"{h['upsilon_over_T']:7.3f} {h['v_live_per_plaquette']:7.4f} "
                      + (f"{h['r_read']:7.3f}" if h.get("r_read") else "      -") + f" {rp:7.3f} "
                      f"{d['K_min_seen']:5.2f}..{d['K_max_seen']:5.2f}{mark}")
                name = f"B_{arm}_f{f:.2f}_s{seed}"
                if arm == "budget":
                    counts["B-C3"] += 1
                    if max(abs(r["budget_ratio"] - 1.0) for r in d["records"]) > 1e-9:
                        fails["B-C3"].append(name)
                    if f <= 1.0:
                        counts["B-ALIVE"] += 1
                        if last > 0.01 or h["dead_frac"] > 0.01:
                            fails["B-ALIVE"].append(name)
                            continue
                        tw = mean.get(("static", f))
                        counts["B-TWIN"] += 1
                        if tw is None or abs(h["cos_live"] - tw["u"]) > 0.006 or \
                                abs(h["upsilon_over_T"] - tw["y"]) > max(0.05, 0.05 * abs(tw["y"])):
                            fails["B-TWIN"].append(name)
                        counts["B-PRICE"] += 1
                        if not h.get("r_read") or abs(h["r_read"] / rp - 1.0) > 0.02:
                            fails["B-PRICE"].append(name)
                if arm == "plain":
                    counts["B-C4"] += 1
                    okc = (last <= 0.01 and h["dead_frac"] <= 0.01) if f == 0.25 else last >= 0.99
                    if not okc:
                        fails["B-C4"].append(name)
    fr = [r["fraction"] for r in pj["rows"]]
    counts["B-EDGE"] = 1
    xs = {}
    for arm in ("static", "budget"):
        if all((arm, f) in mean for f in fr):
            xs[arm] = crossing(fr, [mean[(arm, f)]["y"] for f in fr])
    if len(xs) == 2 and xs["static"][0] and xs["budget"][0]:
        (cs, _), (cb, ib) = xs["static"], xs["budget"]
        alive = mean[("budget", fr[ib])]["dead"] <= 0.01 and mean[("budget", fr[ib + 1])]["dead"] <= 0.01
        print(f"\nstiffness / T crosses 2/pi at {cs:.4f} T_KT (fixed arm) and {cb:.4f} T_KT (budget arm); budget arm alive "
              f"at both ladder points round its crossing: {alive}")
        if abs(cb / cs - 1.0) > 0.02 or not alive:
            fails["B-EDGE"].append(f"fixed {cs:.4f} budget {cb:.4f} alive {alive}")
    else:
        fails["B-EDGE"].append("no crossing found in one arm")
    print("\nLINES")
    for k in fails:
        n, fl = counts[k], fails[k]
        word = "NO CASES" if n == 0 else ("HOLDS" if not fl else "FAILS")
        print(f"  {k:8s} {word}  ({n - len(fl)} of {n})" + (("  failing: " + ", ".join(fl)) if fl else ""))


if __name__ == "__main__":
    main()
