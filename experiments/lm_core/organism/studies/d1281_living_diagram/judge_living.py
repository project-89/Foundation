"""11.282: the living runs against the predictions written from the fixed-lattice table (pred.json). Judge once.
usage: judge_living.py PRED.json LIVING_DIR TABLE_DIR

Lines (11.282):
  V-C0     every planned run has an output; no run failed.
  V-DEAD   every run called dead ends with at least 0.99 of its bonds dead.
  V-ALIVE  every run called alive ends with at most 0.01 of its bonds dead (second-half mean and last record).
  V-K      for every run called alive and settled, the second-half mean live coupling lies inside the band
           [K_lo (1 - 0.01), K_hi (1 + 0.01)] (the table's alignment moved by -+DU, and 1% for the finite rate).
  V-TWIN   for the same runs, the alignment is within 0.006, and the stiffness over T within the larger of 5% and
           0.10, of the fixed-lattice table read at the run's own K/T and K dt.
  V-EDGE   for each r whose living branch has a KT edge before the fold: both seeds 4% above the edge have
           stiffness/T < 2/pi with at most 0.01 dead, and both seeds 4% below have stiffness/T > 2/pi.
  V-STIFF  for each r without such an edge: both seeds at 0.95 of the fold have stiffness/T > 2/pi.
Reported, no line: runs called open; the window runs; winding counts; time to death; unsettled runs."""
import json
import os
import sys

import numpy as np

import predict

TWO_PI = 2 / np.pi


def settled(rec):
    q = rec[(3 * len(rec)) // 4:]
    return abs(q[-1]["dead_frac"] - q[0]["dead_frac"]) < 0.01 and abs(q[-1]["K_live"] - q[0]["K_live"]) < 0.02


def death_step(rec):
    for x in rec:
        if x["dead_frac"] >= 0.99:
            return x["step"]
    return None


def main():
    pj = json.load(open(sys.argv[1]))
    live_dir = sys.argv[2]
    cells, _ = predict.load(sys.argv[3])
    tab = predict.Table(cells)
    fails = {k: [] for k in ("V-C0", "V-DEAD", "V-ALIVE", "V-K", "V-TWIN", "V-EDGE", "V-STIFF")}
    counts = {k: 0 for k in fails}
    for rk, pr in pj["pred"].items():
        r, dt, fd, kt = pr["r"], pr["dt"], pr["fold"], pr["kt_edge"]
        print(f"\nr {r:g} (dt {dt}): predicted fold T {fd['T']:.4f} K {fd['K']:.3f}; KT edge "
              + (f"T {kt['T']:.4f}" if kt else "none before the fold"))
        print(f"  {'run':30s} {'call':5s} {'dead':>5s} {'K live':>7s} {'band':>15s} {'align':>6s} {'table':>6s} "
              f"{'stiff/T':>7s} {'table':>6s} {'wind':>7s} {'table':>7s} {'settled':>7s} {'dies at':>8s}")
        rows = {}
        for q in pr["runs"]:
            p = os.path.join(live_dir, q["name"] + ".json")
            counts["V-C0"] += 1
            if not os.path.exists(p):
                fails["V-C0"].append(q["name"])
                continue
            d = json.load(open(p))
            h, rec = d["half"], d["records"]
            st, dead, last_dead = settled(rec), h["dead_frac"], rec[-1]["dead_frac"]
            K = h["K_live"]
            tw = None
            if K > 0 and last_dead < 0.5:
                b, x = K / q["T"], K * dt
                tw = dict(u=tab.get("u", b, x), yT=tab.get("yT", b, x), v=tab.get("v", b, x))
            rows[(q["tag"], q["seed"])] = dict(q=q, h=h, st=st, last_dead=last_dead)
            bandtxt = "-" if q["K_lo"] is None and q["K_hi"] is None else \
                f"{q['K_lo'] if q['K_lo'] else 0:.3f}-{q['K_hi'] if q['K_hi'] else 0:.3f}"
            ds = death_step(rec)
            print(f"  {q['name']:30s} {q['call']:5s} {last_dead:5.2f} {K:7.3f} {bandtxt:>15s} {h['cos_live']:6.3f} "
                  + (f"{tw['u']:6.3f}" if tw else "     -") + f" {h['upsilon_over_T']:7.3f} "
                  + (f"{tw['yT']:6.3f}" if tw else "     -") + f" {h['v_live_per_plaquette']:7.4f} "
                  + (f"{tw['v']:7.4f}" if tw else "      -") + f" {str(st):>7s} {str(int(ds * dt)) if ds else '-':>8s}")
            if q["call"] == "dead":
                counts["V-DEAD"] += 1
                if last_dead < 0.99:
                    fails["V-DEAD"].append(q["name"])
            if q["call"] == "alive":
                counts["V-ALIVE"] += 1
                if last_dead > 0.01 or dead > 0.01:
                    fails["V-ALIVE"].append(q["name"])
                elif st:
                    counts["V-K"] += 1
                    hi = q["K_hi"] if q["K_hi"] is not None else float("inf")
                    if not (q["K_lo"] * 0.99 <= K <= hi * 1.01):
                        fails["V-K"].append(q["name"])
                    counts["V-TWIN"] += 1
                    if abs(h["cos_live"] - tw["u"]) > 0.006 or \
                            abs(h["upsilon_over_T"] - tw["yT"]) > max(0.10, 0.05 * tw["yT"]):
                        fails["V-TWIN"].append(q["name"])
        if kt is not None and ("e1.04", 11) in rows:
            for seed in (11, 12):
                counts["V-EDGE"] += 1
                a, b = rows.get(("e1.04", seed)), rows.get(("e0.96", seed))
                ok = a and b and a["h"]["upsilon_over_T"] < TWO_PI and a["last_dead"] <= 0.01 and \
                    b["h"]["upsilon_over_T"] > TWO_PI
                if not ok:
                    fails["V-EDGE"].append(f"r{r:g}_s{seed}")
        elif kt is None:
            for seed in (11, 12):
                counts["V-STIFF"] += 1
                a = rows.get(("f0.95", seed))
                if not (a and a["h"]["upsilon_over_T"] > TWO_PI):
                    fails["V-STIFF"].append(f"r{r:g}_s{seed}")
    print("\nLINES")
    for k in fails:
        n, f = counts[k], fails[k]
        print(f"  {k:8s} {'HOLDS' if not f else 'FAILS'}  ({n - len(f)} of {n})" + (("  failing: " + ", ".join(f)) if f else ""))


if __name__ == "__main__":
    main()
