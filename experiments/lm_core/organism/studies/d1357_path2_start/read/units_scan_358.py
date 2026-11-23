"""Post hoc, after the one read of 11.357; stored organisms and traces only (no run): over every stored life with these
settings, for each context's main home: the alignment of its two units' keys (a = Re<k1,k2>/(|k1||k2|), k_u the unit's
couplings from the 64 senses; -1: opposite), the share of the reading's energy on the home at its targets' onset
(stored for every fourth sequence), and the first block at which the targets after that context reach 0.90.
Then the same alignment for all homes with at least 64 presentations: how many are near opposition.
usage: units_scan_358.py SNAPSHOT_ORGANISM_DIR D1354 D1352 D1256"""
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
def al(a, b):
    return float(np.real(np.vdot(a, b)) / max(np.linalg.norm(a) * np.linalg.norm(b), 1e-300))
pts, allh = [], []
for n in order:
    org = pickle.load(open(f"{L[n]}/{n}.final.pkl", "rb")); body = org.body; C = np.asarray(body.C)
    nr = len(org.bank_rates)
    z = np.load(f"{L[n]}/{n}.json.trace.npz"); pres = z["pres"]; tc = np.array(json.load(open(f"{L[n]}/{n}.json"))["train_curve"])
    ctx = pres[pres[:, 1] == 0]; c = ctx[:, 2]; blk = np.arange(4096) // 256
    tt, rd = z["train_tgt"], z["train_reading"].astype(float)
    uses = Counter(pres[:, 3].tolist()); line = []
    def a_of(h):
        u = np.asarray(body.register_units(int(h))); return al(C[u[0], :64], C[u[1], :64])
    for k in range(8):
        h = Counter(ctx[c == k, 3].tolist()).most_common(1)[0][0]
        acc = [tc[(blk == b) & (c == k)].mean() for b in range(16)]
        fb = next((b + 1 for b in range(16) if acc[b] >= 0.90), None)
        rows = np.flatnonzero(tt[:, 1] == k)
        en = float(np.mean([(rd[i].reshape(nr, -1)[:, h] ** 2).sum() for i in rows]))
        a = a_of(h)
        pts.append((n, arm(n), k, int(h), a, en, 17 if fb is None else fb))
        line.append(f"{k}:{a:+.3f}/{en:.2f}/{'-' if fb is None else fb}")
    for h, m in uses.items():
        if m >= 64:
            allh.append((n, arm(n), int(h), a_of(h), m))
    print(f"   {n}: " + "  ".join(line))
print("(context: alignment of the two units' keys / share of the reading on the home / first block at 0.90)")
A = np.array([p[4] for p in pts]); E = np.array([p[5] for p in pts])
for lo, hi in ((-1.01, -0.9995), (-0.9995, -0.998), (-0.998, -0.99), (-0.99, -0.9), (-0.9, 0.0), (0.0, 1.01)):
    S = [p for p in pts if lo < p[4] <= hi]
    if S:
        fb = [p[6] for p in S]
        print(f"   context homes with alignment in ({lo:+.4f}, {hi:+.4f}]: {len(S)}; reading share min {min(p[5] for p in S):.3f}, median {np.median([p[5] for p in S]):.3f}, "
              f"max {max(p[5] for p in S):.3f}; first block at 0.90: median {np.median(fb):.1f}, 12 or later {sum(x >= 12 for x in fb)}")
print("context homes with alignment below -0.99:", [(p[0], f"context {p[2]}", f"home {p[3]}", round(p[4], 4), round(p[5], 3), p[6]) for p in sorted(pts, key=lambda p: p[4]) if p[4] < -0.99])
AH = np.array([h[3] for h in allh])
print(f"all homes with at least 64 presentations: {len(allh)}; alignment below -0.998: {int((AH < -0.998).sum())}; below -0.99: {int((AH < -0.99).sum())}; "
      f"below -0.9: {int((AH < -0.9).sum())}; above 0.9: {int((AH > 0.9).sum())}; above 0: {int((AH > 0).sum())}")
h, _ = np.histogram(AH, bins=np.linspace(-1, 1, 11)); print("   histogram of the alignment in ten bins from -1 to 1:", h.tolist())
reg = Counter((h[2]) for h in allh if h[3] < -0.998 and h[1] in ("B", "F", "FK", "PK")); print("   seed 107, homes below -0.998, by register (count of lives):", dict(reg))
reg2 = Counter((h[0][:8], h[2]) for h in allh if h[3] < -0.998 and h[1] == "PM32"); print("   the six of 11.267, homes below -0.998:", dict(reg2))
