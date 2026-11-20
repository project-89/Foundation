"""11.334 reader for the side-192 bands let run on. Written BEFORE any run of this folder. A development look,
kernel only: it prints, it judges nothing. usage: read_on.py OUT1 OUT2   (OUT1: 11.329's outputs; OUT2: this look's)
Measures are read_192_add.py's (11.332), applied to the second leg alone:
  stopped   the leg's end width (mean of its last ten records) is within 0.3 row of its value at three quarters AND
            of its value at seven eighths; otherwise "still moving", with its drift over the last quarter
  stayed    a band that was stopped after the first leg, is stopped again, and ends within 0.3 row of its first end
  e         the edge term its body point implies: e = 2 L (1 - (K / (T x))^2) - rows
Checks: N-C0 four outputs and the total held to 1e-10; N-C1 each second leg starts within 0.2 row of the last
record of its first leg (the state was carried over).
A cell (one planted width) is READ only if both streams are stopped and end within half a row of each other; both
stopped but farther apart is "two stops"; otherwise "undecided". There is no third leg in this look."""
import json, os, sys
import numpy as np
OUT1, OUT2 = sys.argv[1], sys.argv[2]
K0, L = 1.5, 192
def info(out, name):
    j, z = json.load(open(os.path.join(out, name + ".json"))), np.load(os.path.join(out, name + ".npz"))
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
    eighths = [float(w[max(0, (k * len(w)) // 8 - 5):(k * len(w)) // 8 + 5].mean()) for k in range(1, 8)]
    return dict(first=float(w[0]), last=float(w[-1]), eighths=eighths, end=end, mid=mid, sev=sev, x=x,
                e=2 * L * (1.0 - (K0 / (T * x)) ** 2) - end, stopped=abs(end - mid) < 0.3 and abs(end - sev) < 0.3,
                hold=max(abs(r["budget_ratio"] - 1.0) for r in rec), seed=j["seed"], steps=j["steps"])
ok0 = ok1 = True
for plant in (77, 85):
    rs = []
    for s in (301, 302):
        n1, n2 = f"K_L{L}_w{plant}_s{s}", f"N_L{L}_w{plant}_s{s}"
        if not os.path.exists(os.path.join(OUT2, n2 + ".json")):
            print(f"{n2}: not there"); ok0 = False; continue
        a, b = info(OUT1, n1), info(OUT2, n2)
        ok0 &= b["hold"] < 1e-10; ok1 &= abs(b["first"] - a["last"]) < 0.2
        drift = (b["end"] - b["mid"]) / 1.2          # rows per 1,000 learning times over the leg's last quarter
        state = "still moving" if not b["stopped"] else ("stayed" if a["stopped"] and abs(b["end"] - a["end"]) < 0.3 else "stopped")
        b["state"] = state; rs.append(b)
        print(f"{n2} (stream {b['seed']}): first leg ended {a['end']:.2f} ({'stopped' if a['stopped'] else 'not stopped'}); second leg starts {b['first']:.2f}; "
              "at each eighth " + ", ".join(f"{v:.2f}" for v in b["eighths"]) + f"; end {b['end']:.2f} rows (three quarters {b['mid']:.2f}, seven eighths {b['sev']:.2f}): "
              f"{state}; drift over the last quarter {drift:+.2f} rows per 1,000 learning times; body point {b['x']:.4f}; implied edge term e {b['e']:.2f}; total held to {b['hold']:.1e}")
    if len(rs) == 2 and all(r["stopped"] for r in rs):
        gap = abs(rs[0]["end"] - rs[1]["end"])
        if gap <= 0.5:
            print(f"cell planted at {plant}: READ: {np.mean([r['end'] for r in rs]):.2f} rows, body point {np.mean([r['x'] for r in rs]):.4f}, e {np.mean([r['e'] for r in rs]):.2f} (kernel only)")
        else:
            print(f"cell planted at {plant}: two stops, {rs[0]['end']:.2f} and {rs[1]['end']:.2f} rows ({gap:.2f} apart; kernel only)")
    else:
        print(f"cell planted at {plant}: undecided")
print(f"N-C0 (outputs, total held): {'holds' if ok0 else 'FAILS'}; N-C1 (state carried over): {'holds' if ok1 else 'FAILS'}")
