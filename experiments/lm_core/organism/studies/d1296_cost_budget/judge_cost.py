"""11.296: the cost-budget lattice against the fixed twin and against the square-budget arm of 11.295. Judge once, AFTER
11.295 has been judged. usage: judge_cost.py PRED.json RUNS_11295 RUNS_11296   (PRED.json is 11.295's, unchanged)
Lines (11.296; a development look, the lines are there so that hits and misses can be counted):
  K-C0     every planned cost run has an output, and so has every static and budget run of 11.295 it is read against.
  K-C3     in every cost run, sum W stays within 1e-9 of its starting value at every record.
  K-ALIVE  every cost run at or below T_KT ends with at most 0.01 of its bonds dead (second-half mean, last record).
  K-TWIN   for those runs: alignment within 0.006, and stiffness / T within the larger of 0.05 and 5%, of the fixed
           arm's mean over its two seeds at the same temperature.
  K-PRICE  for those runs: the r read off the state (1 / mean mu) is within 2% of 2 K_b / (u R0(K_b)), u the fixed
           arm's mean alignment at that temperature.
  K-EDGE   the temperature at which stiffness / T (mean of two seeds, linear between ladder points) crosses 2 / pi
           is within 2% for the cost arm and the fixed arm, and the cost arm has at most 0.01 dead bonds at the two
           ladder points round its crossing.
  K-SAME   at every ladder point at or below T_KT where both arms are alive (at most 0.01 dead), the two-seed means
           of the cost arm and of the square-budget arm of 11.295 agree: alignment within 0.006, stiffness / T within
           the larger of 0.05 and 5%, r read within 2%.
Reported, no line: everything above T_KT; the spread of the couplings in both arms; the cost arm's sum K^2 over its
start; windings; the largest coupling seen (a run whose couplings pass 8 is outside the instrument's range)."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1295_budget"))
from judge_budget import TWO_PI, crossing  # noqa: E402


def main():
    pj, out_b, out_c = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
    Kb, R0b = pj["K_b"], pj["R0_at_K_b"]
    fails = {k: [] for k in ("K-C0", "K-C3", "K-ALIVE", "K-TWIN", "K-PRICE", "K-EDGE", "K-SAME")}
    counts = {k: 0 for k in fails}
    data, fr = {}, [r["fraction"] for r in pj["rows"]]
    for f in fr:
        for arm, d, pre in (("static", out_b, "B_static"), ("budget", out_b, "B_budget"), ("cost", out_c, "C_cost")):
            for seed in pj["seeds"]:
                name = f"{pre}_f{f:.2f}_s{seed}"
                counts["K-C0"] += 1
                p = os.path.join(d, name + ".json")
                if not os.path.exists(p):
                    fails["K-C0"].append(name)
                    continue
                data[(arm, f, seed)] = json.load(open(p))
    mean = {}
    for f in fr:
        for arm in ("static", "budget", "cost"):
            ds = [data[(arm, f, s)] for s in pj["seeds"] if (arm, f, s) in data]
            if len(ds) == len(pj["seeds"]):
                rr = [d["half"].get("r_read") for d in ds]
                mean[(arm, f)] = dict(u=float(np.mean([d["half"]["cos_live"] for d in ds])),
                                      y=float(np.mean([d["half"]["upsilon_over_T"] for d in ds])),
                                      dead=float(np.max([max(d["half"]["dead_frac"], d["records"][-1]["dead_frac"]) for d in ds])),
                                      spread=float(np.mean([d["half"]["spread"] for d in ds])),
                                      r=float(np.mean(rr)) if all(rr) else float("nan"))
    print(f"K_b {Kb:.4f}  T_KT {pj['T_KT']:.4f} (fixed lattice at K_b, table)  2/pi {TWO_PI:.4f}")
    print(f"{'run':22s} {'dead':>5s} {'K live':>7s} {'spread':>7s} {'align':>6s} {'Y/T':>7s} {'wind':>7s} {'r read':>7s} "
          f"{'r pred':>7s} {'sum K^2':>8s} {'K seen':>13s}")
    for f in fr:
        rp = 2 * Kb / (mean[("static", f)]["u"] * R0b) if ("static", f) in mean else float("nan")
        for seed in pj["seeds"]:
            d = data.get(("cost", f, seed))
            if d is None:
                continue
            h, last, name = d["half"], d["records"][-1]["dead_frac"], f"C_cost_f{f:.2f}_s{seed}"
            mark = "  OUT OF RANGE (K > 8)" if d["K_max_seen"] > 8.0 else ""
            print(f"{name:22s} {last:5.2f} {h['K_live']:7.3f} {h['spread']:7.4f} {h['cos_live']:6.3f} "
                  f"{h['upsilon_over_T']:7.3f} {h['v_live_per_plaquette']:7.4f} "
                  + (f"{h['r_read']:7.3f}" if h.get("r_read") else "      -") + f" {rp:7.3f} "
                  f"{d['records'][-1]['sum_sq_ratio']:8.4f} {d['K_min_seen']:5.2f}..{d['K_max_seen']:5.2f}{mark}")
            counts["K-C3"] += 1
            if max(abs(r["budget_ratio"] - 1.0) for r in d["records"]) > 1e-9:
                fails["K-C3"].append(name)
            if f <= 1.0:
                counts["K-ALIVE"] += 1
                if last > 0.01 or h["dead_frac"] > 0.01:
                    fails["K-ALIVE"].append(name)
                    continue
                tw = mean.get(("static", f))
                counts["K-TWIN"] += 1
                if tw is None or abs(h["cos_live"] - tw["u"]) > 0.006 or \
                        abs(h["upsilon_over_T"] - tw["y"]) > max(0.05, 0.05 * abs(tw["y"])):
                    fails["K-TWIN"].append(name)
                counts["K-PRICE"] += 1
                if not h.get("r_read") or not abs(h["r_read"] / rp - 1.0) <= 0.02:
                    fails["K-PRICE"].append(name)
    print(f"\n{'fraction':>8s} {'align sq':>9s} {'cost':>7s} {'Y/T sq':>8s} {'cost':>7s} {'r sq':>7s} {'cost':>7s} {'spread sq':>9s} "
          f"{'cost':>7s} {'dead sq':>8s} {'cost':>6s}")
    for f in fr:
        b, c = mean.get(("budget", f)), mean.get(("cost", f))
        if b is None or c is None:
            continue
        print(f"{f:8.2f} {b['u']:9.4f} {c['u']:7.4f} {b['y']:8.3f} {c['y']:7.3f} {b['r']:7.3f} {c['r']:7.3f} {b['spread']:9.4f} "
              f"{c['spread']:7.4f} {b['dead']:8.3f} {c['dead']:6.3f}")
        if f <= 1.0 and b["dead"] <= 0.01 and c["dead"] <= 0.01:
            counts["K-SAME"] += 1
            if abs(c["u"] - b["u"]) > 0.006 or abs(c["y"] - b["y"]) > max(0.05, 0.05 * abs(b["y"])) or \
                    not abs(c["r"] / b["r"] - 1.0) <= 0.02:
                fails["K-SAME"].append(f"f{f:.2f}")
    counts["K-EDGE"] = 1
    xs = {arm: crossing(fr, [mean[(arm, f)]["y"] for f in fr]) for arm in ("static", "cost")
          if all((arm, f) in mean for f in fr)}
    if len(xs) == 2 and xs["static"][0] and xs["cost"][0]:
        (cs, _), (cc, ic) = xs["static"], xs["cost"]
        alive = mean[("cost", fr[ic])]["dead"] <= 0.01 and mean[("cost", fr[ic + 1])]["dead"] <= 0.01
        print(f"\nstiffness / T crosses 2/pi at {cs:.4f} T_KT (fixed arm) and {cc:.4f} T_KT (cost arm); cost arm alive at "
              f"both ladder points round its crossing: {alive}")
        if abs(cc / cs - 1.0) > 0.02 or not alive:
            fails["K-EDGE"].append(f"fixed {cs:.4f} cost {cc:.4f} alive {alive}")
    else:
        fails["K-EDGE"].append("no crossing found in one arm")
    print("\nLINES")
    for k in fails:
        n, fl = counts[k], fails[k]
        word = "NO CASES" if n == 0 else ("HOLDS" if not fl else "FAILS")
        print(f"  {k:8s} {word}  ({n - len(fl)} of {n})" + (("  failing: " + ", ".join(fl)) if fl else ""))


if __name__ == "__main__":
    main()
