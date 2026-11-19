"""11.314 judge, written BEFORE any run of this study; run ONCE. usage: judge_edge.py OUT PARENTS RUNS1304 PREV
(PREV = 11.312's out, read only for the stops of 11.313 in line E-THRESH and for the start of the runs let run on).
Measures (11.312's addendum judge's and 11.313's body reader's, unchanged):
  width      weak_frac x 2 x side, in rows of bonds; at the end = mean of the last ten records; at three quarters =
             mean of the ten records round three quarters; moving = the two differ by more than one row
  one band   the rows that are a quarter weak or more form one unbroken band holding nine in ten of the weak bonds
  body point median coupling of the body's bonds six rows or more from the band, over T; excess = the budget share
             1 - (K0 / k_b)^2 in rows, less the weak rows
Controls: E-C0 every output exists. E-C1 the total is held (1e-9). E-C2 every plant is as meant, and every run let run
on starts from 11.312's stored final state. E-C3 a stored run of 11.304 is given back.
Lines (limits in pred_edge.json):
  E-ROWS32, E-ROWS64          nominal 1.00: every planted band is one band, has stopped, within one row of 13 / 29
  E-BODY                      the bands of those two lines that stopped there: body point inside 1.2545 to 1.2625
  E-T096-48, E-T096-24        nominal 0.96: stopped within one row of 15 (side 48) / 7 (side 24)
  E-T104-48, E-T104-24        nominal 1.04: stopped within one row of 27 (side 48) / 13 (side 24)
  E-THRESH                    one threshold for all: over every band of 11.313 and of this test that widened by two
                              rows or more and stopped, the largest body point two rows short of the stop (computed
                              with the band's own excess) is below the smallest measured body point at a stop
  E-WHOLE32, E-WHOLE64        whole starts: fewer than one row of weak bonds on average over the last quarter
A line of rows is NOT FINISHED if a band of it is still moving and none has closed. Runs let run on are questions,
not lines: the judge prints start, end, the range over the last half, and a class (came down | stopped | moving)."""
import json
import os
import re
import sys

import numpy as np

OUT, PARENTS, RUNS, PREV = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
HERE = os.path.dirname(os.path.abspath(__file__))
PRED = json.load(open(os.path.join(HERE, "pred_edge.json")))
K0, verd = 1.5, {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def unbroken(flags):
    n = int(np.sum(flags))
    return n == 0 or n == len(flags) or int(np.sum(flags & ~np.roll(flags, 1))) == 1


def info(folder, name):
    j, z = json.load(open(os.path.join(folder, name + ".json"))), np.load(os.path.join(folder, name + ".npz"))
    L, rec, T = j["L"], j["records"], j["T"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    lam = np.array([r["lam"] if r["lam"] is not None else np.nan for r in rec])
    q = (3 * len(w)) // 4
    end, mid = float(w[-10:].mean()), float(w[q - 5:q + 5].mean())
    kx, ky = z["Kx"], z["Ky"]
    wx, wy = kx < 0.5 * K0, ky < 0.5 * K0
    ok, tot = False, max(int(wx.sum() + wy.sum()), 1)
    for ax in (1, 0):
        a, b = (wx, wy) if ax == 1 else (wy, wx)
        ra, rb = a.mean(axis=ax) >= 0.25, b.mean(axis=ax) >= 0.25
        inside = (a[ra, :].sum() + b[rb, :].sum()) if ax == 1 else (a[:, ra].sum() + b[:, rb].sum())
        ok |= bool(unbroken(ra) and unbroken(rb) and ra.sum() + rb.sum() > 0 and inside / tot >= 0.9)
    wk = (kx.mean(axis=1) < 0.75) | (ky.mean(axis=1) < 0.75)       # 11.313's body reader, unchanged
    near = wk.copy()
    for d in range(1, 7):
        near |= np.roll(wk, d) | np.roll(wk, -d)
    far = ~near
    if far.sum() == 0:
        kb = float("nan")
    else:
        kb = float(np.median(np.concatenate([kx[far].ravel(), ky[far].ravel()])))
    share = 1 - (K0 / kb) ** 2
    m = re.match(r"[PQN]_L\d+_(?:f\d+_)?w(\d+)_s(\d+)", name)
    planted = int(m.group(1)) if m else 0
    return dict(name=name, L=L, T=T, planted=planted, w=w, end=end, mid=mid, start=float(w[0]), closed=end < 1.0,
                moving=abs(end - mid) > 1.0, one_band=ok or end < 1.0, x=kb / T, excess=share * 2 * L - end,
                lam2T=float(np.nanmean(lam[-10:]) * 4.0 * T), lastq=j["last_quarter"]["weak_frac"] * 2 * L,
                peak=float(w.max()) / (2 * L), half_range=float(w[len(w) // 2:].max() - w[len(w) // 2:].min()),
                hold=max(abs(r["budget_ratio"] - 1.0) for r in rec), j=j)


jobs = [ln.split() for k in range(1, 8) for ln in open(os.path.join(HERE, f"jobs_{k}.txt")) if ln.strip()]
missing = [j[0] for j in jobs if not os.path.exists(os.path.join(OUT, j[0] + ".json"))]
say("E-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing[:6]) if missing else ""))
if missing:
    sys.exit(1)
R = {j[0]: info(OUT, j[0]) for j in jobs if not j[0].startswith("settle_")}
say("E-C1", "HOLDS" if all(r["hold"] <= 1e-9 for r in R.values()) else "FAILS", f"largest departure of the total from its start: {max(r['hold'] for r in R.values()):.1e}")
bad = []
for n, r in R.items():
    if n[0] in "PQ":
        zp = np.load(os.path.join(PARENTS, f"band_L{r['L']}_m{(r['planted'] - 1) // 2}.npz"))
        zs = np.load(os.path.join(OUT, "settle_" + n + ".npz"))
        if abs(r["start"] - r["planted"]) > 1e-9 or not (np.array_equal(zp["Kx"], zs["Kx"]) and np.array_equal(zp["Ky"], zs["Ky"])):
            bad.append(n)
    if n[0] == "N":
        old = "P" + n[1:]
        zo, zc = np.load(os.path.join(PREV, old + ".npz")), np.load(os.path.join(PARENTS, "cont_" + old + ".npz"))
        w0 = float(((zo["Kx"] < 0.75).mean() + (zo["Ky"] < 0.75).mean()) / 2 * 2 * r["L"])
        if not all(np.array_equal(zo[k], zc[k]) for k in ("th", "Kx", "Ky")) or abs(r["start"] - w0) > 1e-9:
            bad.append(n)
say("E-C2", "HOLDS" if not bad else "FAILS", "every plant as meant, every run let run on starts where 11.312 ended" if not bad else ", ".join(bad[:6]))
cn = [n for n in R if n.startswith("C_stored_")]
new, old = R[cn[0]]["j"], json.load(open(os.path.join(RUNS, "S_L24_coolfloor_p32_f1.00_s71.json")))
diff = [k for k in old if k not in ("start", "wall_s") and new.get(k) != old[k]]
say("E-C3", "HOLDS" if not diff else "FAILS", "the stored run of 11.304 is given back, every number" if not diff else "differs in " + ", ".join(diff[:8]))

print("\nplanted bands: plant; width at three quarters and at the end; body point; excess rows; 2 lam x 2T at the end")
for n, r in sorted(R.items()):
    if n[0] in "PQ":
        print(f"  {n}: {r['planted']:2d}; {r['mid']:.2f}, {r['end']:.2f}{', MOVING' if r['moving'] else ''}{'' if r['one_band'] else ', NOT one band'}; "
              f"{r['x']:.4f}; {r['excess']:+.2f}; {r['lam2T']:.3f}")


def rows(line, prefix, target):
    g = [r for n, r in R.items() if n.startswith(prefix)]
    hit = [r for r in g if r["one_band"] and not r["closed"] and not r["moving"] and abs(r["end"] - target) <= PRED["tolerance_rows"]]
    if len(hit) == len(g):
        st = "HOLDS"
    elif any(r["moving"] for r in g) and not any(r["closed"] for r in g):
        st = "NOT FINISHED"
    else:
        st = "FAILS"
    say(line, st, f"predicted {target} rows; ends " + ", ".join(f"{r['planted']} to {r['end']:.1f}{' (moving)' if r['moving'] else ''}" for r in sorted(g, key=lambda r: r["name"])))
    return hit


print()
h32, h64 = rows("E-ROWS32", "P_L32_", PRED["E-ROWS32"]), rows("E-ROWS64", "P_L64_", PRED["E-ROWS64"])
lo, hi = PRED["E-BODY"]
st = [r for r in h32 + h64]
say("E-BODY", "NOT ASSESSABLE" if not st else ("HOLDS" if all(lo <= r["x"] <= hi for r in st) else "FAILS"),
    f"window {lo} to {hi}; body points at the stops: " + ", ".join(f"side {r['L']} {r['x']:.4f}" for r in st))
hits = h32 + h64
for line, prefix in (("E-T096-48", "Q_L48_f096_"), ("E-T096-24", "Q_L24_f096_"), ("E-T104-48", "Q_L48_f104_"), ("E-T104-24", "Q_L24_f104_")):
    hits += rows(line, prefix, PRED[line])
prev = [info(PREV, f[:-5]) for f in sorted(os.listdir(PREV)) if re.match(r"P_L\d+_w\d+_s\d+\.json", f)]


def widened(g):
    return [r for r in g if not r["moving"] and not r["closed"] and r["one_band"] and r["end"] - r["planted"] >= 2.0 and np.isfinite(r["x"])]


def short(r):   # the body point two rows short of the stop, with the band's own excess
    return (K0 / r["T"]) / np.sqrt(1.0 - (r["end"] - 2.0 + r["excess"]) / (2.0 * r["L"]))


old_w, new_w = widened(prev), widened([r for n, r in R.items() if n[0] in "PQ"])
if len(new_w) < 4:
    say("E-THRESH", "NOT ASSESSABLE", f"only {len(new_w)} new bands widened and stopped")
else:
    a0, b0 = max(short(r) for r in old_w), min(r["x"] for r in old_w)
    a1, b1 = max(short(r) for r in old_w + new_w), min(r["x"] for r in old_w + new_w)
    wl, wh = max(old_w + new_w, key=short), min(old_w + new_w, key=lambda r: r["x"])
    say("E-THRESH", "HOLDS" if a1 < b1 else "FAILS", f"11.313 alone ({len(old_w)} bands): threshold between {a0:.4f} and {b0:.4f}; with {len(new_w)} new bands: "
        f"between {a1:.4f} ({wl['name']}) and {b1:.4f} ({wh['name']})")
for line, side in (("E-WHOLE32", 32), ("E-WHOLE64", 64)):
    g = [r for n, r in R.items() if n.startswith(f"W_L{side}_")]
    say(line, "HOLDS" if g and all(r["lastq"] < 1.0 for r in g) else "FAILS", "rows of weak bonds over the last quarter: " + ", ".join(f"{r['lastq']:.3f}" for r in g)
        + "; largest weak share seen: " + ", ".join(f"{r['peak']:.4f}" for r in g))
print("\nruns let run on: start; three quarters; end; range over the last half; body point; 2 lam x 2T; class")
for n, r in sorted(R.items()):
    if n[0] == "N":
        down = PRED["came_down"].get(str(r["L"]))
        cls = "came down" if down is not None and r["end"] <= down else ("stopped" if r["half_range"] <= 1.0 and abs(r["end"] - r["mid"]) <= 0.5 else "moving")
        print(f"  {n}: {r['start']:.2f}; {r['mid']:.2f}; {r['end']:.2f}; {r['half_range']:.2f}; {r['x']:.4f}; {r['lam2T']:.3f}; {cls}")
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
