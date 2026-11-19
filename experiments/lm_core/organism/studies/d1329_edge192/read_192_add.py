"""11.332: THE REVIEW'S READING RULES FOR THE SIDE-192 LOOK (11.329), written BEFORE any of its runs has ended.
A development look: it prints, it judges nothing. usage: read_192_add.py OUT
For each kernel run that has ended (measures as read_192.py):
  stopped   the end width is within 0.3 row of the value at three quarters AND of the value at seven eighths;
            otherwise the band is "not stopped" and is let run on before any width is read as a stop
  did not move   a stopped band whose end is within one row of its planted width: not a stop
  e         the edge term its own body point implies: e = 2 L (1 - (K / (T x))^2) - rows, K = 1.5, x the body point
            (the relation of 11.313's addendum; 11.323 found e between 2.3 and 3.3 at nominal 1.00)
A cell (one planted width) is read only if both of its streams stopped and their ends agree within half a row;
otherwise the cell is "undecided". The two cells share their two streams of noise: four runs, two realizations.
What may be said (11.332): the widths 89 or 91 come from the window 1.2539 to 1.2580 frozen on sides 24, 48 and 96;
93 comes from the same relation with the body point near 1.264 and e = 3. So the look asks whether the frozen
window extrapolates, and where the body point and e sit at this side. It does not test "one threshold"."""
import json, os, sys
import numpy as np
OUT = sys.argv[1]
K0, L = 1.5, 192
def info(name):
    j, z = json.load(open(os.path.join(OUT, name + ".json"))), np.load(os.path.join(OUT, name + ".npz"))
    rec, T = j["records"], j["T"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    q, s = (3 * len(w)) // 4, (7 * len(w)) // 8
    kx, ky = z["Kx"], z["Ky"]
    wk = (kx.mean(axis=1) < 0.75) | (ky.mean(axis=1) < 0.75)
    near = wk.copy()
    for d in range(1, 7):
        near |= np.roll(wk, d) | np.roll(wk, -d)
    far = ~near
    x = float(np.median(np.concatenate([kx[far].ravel(), ky[far].ravel()]))) / T
    end, mid, sev = float(w[-10:].mean()), float(w[q - 5:q + 5].mean()), float(w[s - 5:s + 5].mean())
    return dict(start=float(w[0]), end=end, mid=mid, sev=sev, x=x, e=2 * L * (1.0 - (K0 / (T * x)) ** 2) - end,
                stopped=abs(end - mid) < 0.3 and abs(end - sev) < 0.3)
for plant in (77, 85):
    rs = []
    for s in (301, 302):
        n = f"K_L{L}_w{plant}_s{s}"
        if not os.path.exists(os.path.join(OUT, n + ".json")):
            print(f"{n}: not there yet"); continue
        r = info(n); rs.append(r)
        state = "not stopped" if not r["stopped"] else ("did not move" if abs(r["end"] - plant) < 1.0 else "stopped")
        r["state"] = state
        print(f"{n}: end {r['end']:.2f} rows (three quarters {r['mid']:.2f}, seven eighths {r['sev']:.2f}): {state}; body point {r['x']:.4f}; implied edge term e {r['e']:.2f}")
    if len(rs) == 2 and all(r["state"] == "stopped" for r in rs) and abs(rs[0]["end"] - rs[1]["end"]) <= 0.5:
        print(f"cell planted at {plant}: READ: {np.mean([r['end'] for r in rs]):.2f} rows, body point {np.mean([r['x'] for r in rs]):.4f}, e {np.mean([r['e'] for r in rs]):.2f} (kernel only)")
    else:
        print(f"cell planted at {plant}: undecided")
