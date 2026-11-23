"""Post hoc, after the one read of 11.357; stored organisms only (attributes read; no run): do a home's two units
hear its cue in the same phase? For every home with at least 64 presentations: the alignment of its two units' keys,
a = Re<k1, k2> / (|k1| |k2|), k_u the unit's couplings from the 64 senses (+1: the same key; -1: opposite keys);
the same for their couplings to the mouth; the coupling between the two units; and the slow average of the home's
slowest bell. Context homes are marked.
usage: units_358.py SNAPSHOT_ORGANISM_DIR RUNS_DIR NAME [HOME...]"""
import os, pickle, sys
from collections import Counter
import numpy as np
snap, runs, name = sys.argv[1:4]; show = [int(x) for x in sys.argv[4:]]
sys.path[:0] = [os.path.join(snap, "studies", "d1213_law")]
import run_probe  # noqa: F401,E402
org = pickle.load(open(f"{runs}/{name}.final.pkl", "rb"))
sub, body = org.substrate, org.body
C = np.asarray(body.C); nr = len(org.bank_rates); mean = np.asarray(sub.amp_mean, float).reshape(nr, -1)
pres = np.load(f"{runs}/{name}.json.trace.npz")["pres"]; uses = Counter(pres[:, 3].tolist())
ctx_home = {int(h) for h in set(pres[pres[:, 1] == 0, 3].tolist())}
mouth = np.asarray(org._mouth_units)
def al(a, b):
    return float(np.real(np.vdot(a, b)) / max(np.linalg.norm(a) * np.linalg.norm(b), 1e-300))
rows = []
for h in sorted(uses):
    if uses[h] < 64: continue
    u = np.asarray(body.register_units(h))
    k1, k2 = C[u[0], :64], C[u[1], :64]
    rows.append((h, uses[h], al(k1, k2), al(C[mouth, u[0]], C[mouth, u[1]]), abs(C[u[0], u[1]]), float(np.angle(C[u[0], u[1]])) if abs(C[u[0], u[1]]) > 0 else 0.0,
                 float(mean[nr - 1, h]), h in ctx_home))
A = np.array([r[2] for r in rows])
print(f"{name}: {len(rows)} homes with at least 64 presentations; key alignment of the two units: min {A.min():+.3f}, 5th percentile {np.percentile(A, 5):+.3f}, "
      f"median {np.median(A):+.3f}, max {A.max():+.3f}; below 0.9: {[(r[0], round(r[2], 3)) for r in rows if r[2] < 0.9]}")
print("   home: presentations; key alignment; mouth-column alignment; |C between the two units| (angle); slowest bell's slow average; context home")
for r in rows:
    if r[0] in show or r[2] < 0.9 or (r[7] and not show):
        print(f"   {r[0]}: {r[1]}; {r[2]:+.3f}; {r[3]:+.3f}; {r[4]:.4f} ({r[5]:+.2f}); {r[6]:.2f}; {'context' if r[7] else ''}")
