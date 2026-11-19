"""11.329 reader (a development look: it prints, it judges nothing). Written BEFORE any run.
usage: read_192.py OUT
For every run of the lists that has ended: the band's width in rows of weak bonds at each eighth of the run, the end
width (mean of the last ten records), whether it was still moving (the end more than a row from the value at three
quarters), the body point (median far coupling over T) and the price (2 lam x 2T over the last quarter), as
11.324's and 11.325's judges measure them. Beside them: the threshold rule's 89 or 91 rows and the shorthand's 93."""
import json, os, sys
import numpy as np
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
def info(name):
    j, z = json.load(open(os.path.join(OUT, name + ".json"))), np.load(os.path.join(OUT, name + ".npz"))
    L, rec, T = j["L"], j["records"], j["T"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    lam = np.array([r["lam"] if r["lam"] is not None else np.nan for r in rec])
    q = (3 * len(w)) // 4
    kx, ky = z["Kx"], z["Ky"]
    wk = (kx.mean(axis=1) < 0.75) | (ky.mean(axis=1) < 0.75)
    near = wk.copy()
    for d in range(1, 7):
        near |= np.roll(wk, d) | np.roll(wk, -d)
    far = ~near
    kb = float(np.median(np.concatenate([kx[far].ravel(), ky[far].ravel()]))) if far.sum() else float("nan")
    eighths = [float(w[max(0, (k * len(w)) // 8 - 5):(k * len(w)) // 8 + 5].mean()) for k in range(1, 8)]
    return dict(start=float(w[0]), eighths=eighths, end=float(w[-10:].mean()), mid=float(w[q - 5:q + 5].mean()), x=kb / T,
                price=float(np.nanmean(lam[q:]) * 4.0 * T), hold=max(abs(r["budget_ratio"] - 1.0) for r in rec),
                wall=j.get("wall_s"), rows_weak=int(wk.sum()))
names = [ln.split()[0] for f in sorted(os.listdir(HERE)) if f.startswith("jobs_") for ln in open(os.path.join(HERE, f)) if ln.strip()]
names = [n for n in names if not n.startswith("settle_")]
print("predictions for side 192 at nominal 1.00: threshold rule 89 or 91 rows; shorthand side/2 - 3 = 93 rows")
for n in names:
    if not os.path.exists(os.path.join(OUT, n + ".json")):
        print(f"{n}: not there yet"); continue
    r = info(n)
    print(f"{n}: start {r['start']:.2f}; at each eighth " + ", ".join(f"{v:.2f}" for v in r["eighths"]) + f"; end {r['end']:.2f} rows"
          + (" (STILL MOVING: three quarters " + f"{r['mid']:.2f})" if abs(r["end"] - r["mid"]) > 1 else " (within a row of its value at three quarters)")
          + f"; rows of weak bonds in the final state {r['rows_weak']}; body point {r['x']:.4f}; price {r['price']:.4f}; total held to {r['hold']:.1e}; wall {r['wall']} s")
