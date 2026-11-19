"""11.319 judge, written BEFORE any run; run ONCE. usage: judge_qual.py OUT PREV CHECKFILE
OUT the fast kernel's outputs; PREV 11.312's outputs (the Python instrument, seeds 81 and 82); CHECKFILE the text
check_kernel.py printed in the driver (step-for-step agreement on a toy lattice).
Measures are 11.314's judge's (width at the end = mean of the last ten records; moving = more than a row from the
value at three quarters; body point = median far coupling over T; 2 lam x 2T at the end).
Lines:
  Q-C0     every output exists          Q-C1  the total is held (1e-9)
  Q-STEP   check_kernel.py: final phases and couplings within 1e-9 of form_hebb2.py's after 4,000 steps, same noise
  Q-WIDTH  every planted band ends within one row of an end width 11.312 gave in the same cell (for the two wide
           plants of side 48, where 11.312 gave 27 and 29, within one row of 27 to 29); a band still moving makes
           the line NOT FINISHED
  Q-BODY   body point within 0.004 of the range 11.312 gave for bands of the same side that ended at the same width
           (within half a row); a band with no such partner is left out
  Q-PRICE  2 lam x 2T over the last quarter of the records within 0.004 of the range of the same partners
  Q-WHOLE  whole starts of side 48: fewer than one row of weak bonds over the last quarter; price over the last
           quarter within 0.004 of 11.312's two whole runs"""
import json
import os
import re
import sys

import numpy as np

OUT, PREV, CHECK = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))
K0, verd = 1.5, {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def info(folder, name):
    j, z = json.load(open(os.path.join(folder, name + ".json"))), np.load(os.path.join(folder, name + ".npz"))
    L, rec, T = j["L"], j["records"], j["T"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    lam = np.array([r["lam"] if r["lam"] is not None else np.nan for r in rec])
    q = (3 * len(w)) // 4
    end, mid = float(w[-10:].mean()), float(w[q - 5:q + 5].mean())
    kx, ky = z["Kx"], z["Ky"]
    wk = (kx.mean(axis=1) < 0.75) | (ky.mean(axis=1) < 0.75)
    near = wk.copy()
    for d in range(1, 7):
        near |= np.roll(wk, d) | np.roll(wk, -d)
    far = ~near
    kb = float(np.median(np.concatenate([kx[far].ravel(), ky[far].ravel()]))) if far.sum() else float("nan")
    return dict(L=L, end=end, moving=abs(end - mid) > 1.0, x=kb / T, lam2T=float(np.nanmean(lam[q:]) * 4.0 * T),
                lastq=j["last_quarter"]["weak_frac"] * 2 * L, hold=max(abs(r["budget_ratio"] - 1.0) for r in rec))


jobs = [ln.split()[0] for k in range(1, 9) for ln in open(os.path.join(HERE, f"jobs_{k}.txt")) if ln.strip()]
missing = [n for n in jobs if not os.path.exists(os.path.join(OUT, n + ".json"))]
say("Q-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing[:6]) if missing else ""))
if missing:
    sys.exit(1)
R = {n: info(OUT, n) for n in jobs if not n.startswith("settle_")}
say("Q-C1", "HOLDS" if all(r["hold"] <= 1e-9 for r in R.values()) else "FAILS", f"largest departure of the total from its start: {max(r['hold'] for r in R.values()):.1e}")
txt = open(CHECK).read() if os.path.exists(CHECK) else ""
m = re.search(r"final phases ([0-9.e+-]+), couplings ([0-9.e+-]+)", txt)
ok = bool(m) and float(m.group(1)) < 1e-9 and float(m.group(2)) < 1e-9
say("Q-STEP", "HOLDS" if ok else "FAILS", txt.strip().split("\n")[0] if txt else "no check file")
print("\ncell: 11.312's two runs (end width, body point, price) | the fast kernel's two runs")
wid, body, price, moving = [], [], [], False
ALLOLD = [info(PREV, f[:-5]) for f in sorted(os.listdir(PREV)) if re.match(r"P_L(24|48)_w\d+_s\d+\.json", f)]
for cell in sorted({re.match(r"(P_L\d+_w\d+)_s", n).group(1) for n in R if n.startswith("P_")}):
    old = [info(PREV, f"{cell}_s{s}") for s in (81, 82)]
    new = [R[n] for n in sorted(R) if n.startswith(cell + "_s")]
    ow = [r["end"] for r in old]
    lo, hi = (27.0, 29.0) if cell in ("P_L48_w33", "P_L48_w41") else (min(ow), max(ow))
    for r in new:
        moving |= r["moving"]
        wid.append(lo - 1.0 <= r["end"] <= hi + 1.0 and not r["moving"])
        mates = [o for o in ALLOLD if o["L"] == r["L"] and abs(o["end"] - r["end"]) <= 0.5]
        if mates and not r["moving"]:
            body.append(min(o["x"] for o in mates) - 0.004 <= r["x"] <= max(o["x"] for o in mates) + 0.004)
            price.append(min(o["lam2T"] for o in mates) - 0.004 <= r["lam2T"] <= max(o["lam2T"] for o in mates) + 0.004)
    print(f"  {cell}: " + "; ".join(f"{o['end']:.2f}, {o['x']:.4f}, {o['lam2T']:.4f}" for o in old) + " | "
          + "; ".join(f"{r['end']:.2f}{' MOVING' if r['moving'] else ''}, {r['x']:.4f}, {r['lam2T']:.4f}" for r in new))
say("Q-WIDTH", "HOLDS" if all(wid) else ("NOT FINISHED" if moving else "FAILS"), f"{sum(wid)} of {len(wid)} bands end within one row of 11.312's end widths")
say("Q-BODY", "NOT ASSESSABLE" if not body else ("HOLDS" if all(body) else "FAILS"), f"{sum(body)} of {len(body)} body points within 0.004 of 11.312's bands of the same side and width")
say("Q-PRICE", "NOT ASSESSABLE" if not price else ("HOLDS" if all(price) else "FAILS"), f"{sum(price)} of {len(price)} prices within 0.004 of 11.312's bands of the same side and width")
ow = [info(PREV, f"W_L48_s{s}") for s in (81, 82)]
nw = [R[n] for n in sorted(R) if n.startswith("W_")]
okw = all(r["lastq"] < 1.0 and min(o["lam2T"] for o in ow) - 0.004 <= r["lam2T"] <= max(o["lam2T"] for o in ow) + 0.004 for r in nw)
say("Q-WHOLE", "HOLDS" if okw else "FAILS", "weak rows over the last quarter " + ", ".join(f"{r['lastq']:.3f}" for r in nw) + "; price " + ", ".join(f"{r['lam2T']:.4f}" for r in nw)
    + " (11.312: " + ", ".join(f"{o['lam2T']:.4f}" for o in ow) + ")")
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
