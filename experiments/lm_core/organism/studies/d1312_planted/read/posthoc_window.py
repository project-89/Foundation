"""POST HOC look at 11.312's stored outputs (written after both judges were run; nothing here is a registered line).
usage: posthoc_window.py OUT
Prints, for every run: the time (in learning times) at which the width last changed by a row or more, the width and
weak share at the end, the price 2 lam x 2T at the end (mean of the last ten records), the largest coupling, and the
mean alignment. Then the window of widths that lasted at each side."""
import glob
import json
import os
import re
import sys

import numpy as np

OUT = sys.argv[1]
rows = []
for f in sorted(glob.glob(os.path.join(OUT, "[PW]_*.json"))):
    j = json.load(open(f))
    name, L, rec = os.path.basename(f)[:-5], j["L"], j["records"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    t = np.array([r["step"] for r in rec]) * j["dt"] * j["eta"]
    lam = np.array([np.nan if r["lam"] is None else r["lam"] for r in rec])
    end = float(w[-10:].mean())
    far = np.nonzero(np.abs(w - end) >= 1.0)[0]
    last = float(t[far[-1] + 1]) if len(far) and far[-1] + 1 < len(t) else (0.0 if not len(far) else float(t[-1]))
    m = re.match(r"P_L\d+_w(\d+)_s(\d+)", name)
    rows.append(dict(name=name, L=L, plant=int(m.group(1)) if m else 0, seed=j["seed"], end=end, share=end / (2 * L), last=last,
                     price=float(np.nanmean(lam[-10:]) * 4 * j["T"]), kmax=rec[-1]["K_max"], cos=float(np.mean([r["cos"] for r in rec[-10:]])),
                     klive=rec[-1]["K_live"], rate=float((w[-10:].mean() - w[-110:-100].mean()) / (t[-5] - t[-105]) * 600)))
print("run: plant; width and weak share at the end; last learning time at which the width was a row or more from its end value;")
print("     change of width over the last 600 learning times; 2 lam x 2T; mean alignment; largest coupling")
for r in rows:
    print(f"  {r['name']:16s} {r['plant']:2d}; {r['end']:5.2f} {r['share']:.3f}; {r['last']:6.0f}; {r['rate']:+5.2f}; {r['price']:.3f}; {r['cos']:.4f}; {r['kmax']:.3f}")
print("\nwindow of widths at the end, by side (bands only): lowest, highest, in rows and as a share; price range by class")
for L in sorted({r["L"] for r in rows}):
    g = [r for r in rows if r["L"] == L and r["plant"]]
    up = [r for r in g if r["end"] - r["plant"] >= 2]
    dn = [r for r in g if r["plant"] - r["end"] >= 2]
    st = [r for r in g if abs(r["end"] - r["plant"]) < 2]
    e = [r["end"] for r in g]
    rng = lambda q: "none" if not q else f"{min(x['price'] for x in q):.3f} to {max(x['price'] for x in q):.3f} (widths {min(x['end'] for x in q):.1f} to {max(x['end'] for x in q):.1f})"
    print(f"  side {L}: {min(e):.1f} to {max(e):.1f} rows, share {min(e) / (2 * L):.3f} to {max(e) / (2 * L):.3f}")
    print(f"     widened {len(up)}: price {rng(up)}; stayed {len(st)}: {rng(st)}; narrowed {len(dn)}: {rng(dn)}")
wh = [r for r in rows if not r["plant"]]
print("\nwhole starts: " + "; ".join(f"{r['name']} price {r['price']:.3f}, alignment {r['cos']:.4f}, largest coupling {r['kmax']:.3f}" for r in wh))
