"""Post hoc, stored files only (attributes of a stored organism; no run): the gate's learned expectation S (body.sup;
write_gate "bells": a home's slower bells conduct 1 - (p S)_home, p the fast bells' recent strikes) for the context
homes: the largest entries of each context home's column (who predicts it), its own diagonal entry, the column's sum.
usage: sup_355.py SNAPSHOT_ORGANISM_DIR RUNS_DIR NAME"""
import os, pickle, sys
from collections import Counter
import numpy as np
snap, runs, name = sys.argv[1:4]
sys.path[:0] = [os.path.join(snap, "studies", "d1213_law")]
import run_probe  # noqa: F401,E402
org = pickle.load(open(f"{runs}/{name}.final.pkl", "rb"))
S = np.real(np.asarray(org.body.sup)); fil = org.filing
pres = np.load(f"{runs}/{name}.json.trace.npz")["pres"]; ctx = pres[pres[:, 1] == 0]
main = {k: Counter(ctx[ctx[:, 2] == k, 3].tolist()).most_common(1)[0][0] for k in sorted(set(ctx[:, 2].tolist()))}
uses = Counter(pres[:, 3].tolist())
role = {}
for pos, lab in ((0, "context"), (32, "target")):
    for h in set(pres[pres[:, 1] == pos, 3].tolist()): role.setdefault(int(h), lab)
print(name, "; S shape", S.shape, "; succ_rate", org.succ_rate, "; write_floor", org.write_floor, "; gate_sharpness", getattr(org, "gate_sharpness", None))
for k, h in main.items():
    col = S[:, h]; top = np.argsort(-col)[:4]
    print(f"   context {k}, home {h}: its own entry S[h,h] {col[h]:.3f}; column sum {col.sum():.2f}; largest: "
          + ", ".join(f"S[{int(i)},h] {col[i]:.3f} ({role.get(int(i), 'filler')}, {uses.get(int(i), 0)} uses)" for i in top))
