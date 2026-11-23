"""Post hoc, stored files only (attributes of stored organisms and stored traces; no run): in every stored life with
these settings, for each context's main home: the slow average of its slowest bell (amp_mean, band 6) at the end of
the life, the mean share of the reading's energy on that home at its targets' onset (stored for every fourth sequence),
and the first block in which the targets after that context reach 0.90 in training. Then every home with at least 256
presentations whose slowest bell's slow average is below 2.0.
usage: bell_scan_355.py SNAPSHOT_ORGANISM_DIR D1354 D1352 D1256"""
import glob, json, os, pickle, sys
from collections import Counter
import numpy as np
snap = sys.argv[1]; r54, r52, r56 = (a + "/runs" for a in sys.argv[2:5])
sys.path[:0] = [os.path.join(snap, "studies", "d1213_law")]
import run_probe  # noqa: F401,E402
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)} | {f"F107_t{t}": r52 for t in (0, 1, 2)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
L |= {os.path.basename(p)[:-len(".json.law.json")]: r56 for p in sorted(glob.glob(r56 + "/PM32_*.json.law.json"))}
arm = lambda n: n.split("107")[0] if "107" in n else "PM32"
order = sorted(L, key=lambda n: (["B", "PM32", "F", "FK", "PK"].index(arm(n)), n))
pts = []
for n in order:
    org = pickle.load(open(f"{L[n]}/{n}.final.pkl", "rb")); sub = org.substrate
    nr = len(org.bank_rates); mean = np.asarray(sub.amp_mean, float).reshape(nr, -1)
    z = np.load(f"{L[n]}/{n}.json.trace.npz"); pres = z["pres"]; tc = np.array(json.load(open(f"{L[n]}/{n}.json"))["train_curve"])
    ctx = pres[pres[:, 1] == 0]; c = ctx[:, 2]; blk = np.arange(4096) // 256
    uses = Counter(pres[:, 3].tolist())
    tt, rd, roles = z["train_tgt"], z["train_reading"].astype(float), z["train_roles"]
    line = []
    for k in range(8):
        h = Counter(ctx[c == k, 3].tolist()).most_common(1)[0][0]
        acc = [tc[(blk == b) & (c == k)].mean() for b in range(16)]
        fb = next((b + 1 for b in range(16) if acc[b] >= 0.90), None)
        rows = np.flatnonzero(tt[:, 1] == k)
        en = float(np.mean([(rd[i].reshape(nr, -1)[:, h] ** 2).sum() for i in rows])) if len(rows) else float("nan")
        line.append(f"{k}:{mean[nr - 1, h]:.1f}/{en:.2f}/{'-' if fb is None else fb}")
        pts.append((n, arm(n), k, int(h), float(mean[nr - 1, h]), en, 17 if fb is None else fb))
    used = np.flatnonzero(np.asarray(org.filing.in_use, bool))
    weak = [(int(h), round(float(mean[nr - 1, h]), 2), uses.get(int(h), 0)) for h in used if uses.get(int(h), 0) >= 256 and mean[nr - 1, h] < 2.0]
    print(f"   {n}: " + "  ".join(line) + (f"   WEAK: {weak}" if weak else ""))
print("(context: slowest bell's slow average / share of the reading's energy on the home / first block at 0.90)")
P = np.array([(p[4], p[5], p[6]) for p in pts])
print(f"all {len(pts)} contexts: slowest bell's slow average min {P[:, 0].min():.2f}, 5th percentile {np.percentile(P[:, 0], 5):.2f}, median {np.median(P[:, 0]):.2f}; "
      f"reading share min {P[:, 1].min():.3f}, 5th percentile {np.percentile(P[:, 1], 5):.3f}, median {np.median(P[:, 1]):.3f}")
low = [p for p in pts if p[5] < 0.04]
print("contexts whose home has less than 0.04 of the reading's energy:", [(p[0], f"context {p[2]}", f"home {p[3]}", round(p[4], 2), round(p[5], 3), p[6]) for p in low])
late = [p for p in pts if p[6] >= 12]
print("contexts first at 0.90 in block 12 or later:", [(p[0], f"context {p[2]}", round(p[4], 2), round(p[5], 3), p[6]) for p in late])
