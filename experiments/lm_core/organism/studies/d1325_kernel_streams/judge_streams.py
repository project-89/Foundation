"""11.325 judge, written BEFORE any run; run ONCE. usage: judge_streams.py OUT
Measures as 11.324's judge: end width = mean of the last ten records; body point = median far coupling over T;
price = 2 lam x 2T over the last quarter of the records. For each cell and each measure: the eight Python streams
and the eight kernel streams, their means and standard errors.
Lines: S-C0 every output exists. S-C1 the total held (1e-9).
  S-SAME  in each of the six comparisons (two cells; width, body point, price) the two means differ by at most
          three standard errors of their difference; if that standard error is below 1e-9 (every stream identical),
          by at most 0.25 row, 0.002 or 0.002.
Also printed, not judged: how many streams of each instrument end at each width."""
import json, os, re, sys
import numpy as np
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
K0, verd = 1.5, {}
def say(line, state, text):
    verd[line] = state; print(f"{line}: {state} ({text})")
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
    return dict(end=float(w[-10:].mean()), mid=float(w[q - 5:q + 5].mean()), x=kb / T, price=float(np.nanmean(lam[q:]) * 4.0 * T),
                hold=max(abs(r["budget_ratio"] - 1.0) for r in rec))
jobs = [ln.split()[0] for a in "KY" for k in range(1, 9) for ln in open(os.path.join(HERE, f"jobs_{a}_{k}.txt")) if ln.strip()]
missing = [n for n in jobs if not os.path.exists(os.path.join(OUT, n + ".json"))]
say("S-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing[:6]) if missing else ""))
if missing:
    sys.exit(1)
R = {n: info(n) for n in jobs if not n.startswith("settle_")}
say("S-C1", "HOLDS" if all(r["hold"] <= 1e-9 for r in R.values()) else "FAILS", f"largest departure of the total: {max(r['hold'] for r in R.values()):.1e}")
ok = []
for cell in ("L48_w15", "L24_w09"):
    py = [R[n] for n in sorted(R) if n.startswith("Y_" + cell)]
    ke = [R[n] for n in sorted(R) if n.startswith("K_" + cell)]
    print(f"\ncell {cell}: end widths, Python: " + ", ".join(f"{r['end']:.2f}" for r in py) + " | kernel: " + ", ".join(f"{r['end']:.2f}" for r in ke))
    print("  moving at the end (more than a row from the value at three quarters): Python " + str(sum(abs(r['end'] - r['mid']) > 1 for r in py)) + ", kernel " + str(sum(abs(r['end'] - r['mid']) > 1 for r in ke)))
    for key, floor, unit in (("end", 0.25, "rows"), ("x", 0.002, ""), ("price", 0.002, "")):
        a, b = np.array([r[key] for r in py]), np.array([r[key] for r in ke])
        se = float(np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
        d = float(b.mean() - a.mean())
        good = abs(d) <= (3 * se if se >= 1e-9 else floor)
        ok.append(bool(good))
        print(f"  {key}: Python {a.mean():.4f} (sd {a.std(ddof=1):.4f}), kernel {b.mean():.4f} (sd {b.std(ddof=1):.4f}); difference {d:+.4f}, standard error {se:.4f}{'' if good else '  <-- beyond three standard errors'}")
say("S-SAME", "HOLDS" if all(ok) else "FAILS", f"{sum(ok)} of {len(ok)} comparisons within three standard errors")
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
