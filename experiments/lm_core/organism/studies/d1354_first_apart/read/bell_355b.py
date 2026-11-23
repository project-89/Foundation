"""Post hoc, stored files only (attributes of stored organisms; no run): per-home quantities that could make a home's
slow bells weak. For every context home of the life (from the stored trace): the slow average of its bells in the two
slowest bands; the bank's per-home attributes; the size of its key and of its own couplings.
usage: bell_355b.py SNAPSHOT_ORGANISM_DIR RUNS_DIR NAME"""
import json, os, pickle, sys
from collections import Counter
import numpy as np
snap, runs, name = sys.argv[1:4]
sys.path[:0] = [os.path.join(snap, "studies", "d1213_law")]
import run_probe  # noqa: F401,E402
org = pickle.load(open(f"{runs}/{name}.final.pkl", "rb"))
sub, body, fil = org.substrate, org.body, org.filing
nr = len(org.bank_rates); R = body.registers
pres = np.load(f"{runs}/{name}.json.trace.npz")["pres"]; ctx = pres[pres[:, 1] == 0]
main = {k: Counter(ctx[ctx[:, 2] == k, 3].tolist()).most_common(1)[0][0] for k in sorted(set(ctx[:, 2].tolist()))}
mean = np.asarray(sub.amp_mean, float).reshape(nr, -1)
print(name, "; bank_rates", np.round(np.asarray(org.bank_rates, float), 5), "; bank_strike", getattr(org, "bank_strike", None), "; bank_source", getattr(org, "bank_source", None),
      "; bank_copies", getattr(org, "bank_copies", None))
for a in ("bank_in", "bank_scale", "bank_cap", "bank_resource", "bank_channel", "bank_slot", "bank_rate", "bank_reads_hidden"):
    v = getattr(sub, a, None)
    print(f"   substrate.{a}:", (np.asarray(v).shape, np.asarray(v).dtype) if hasattr(v, "__len__") else v)
first, per = body.first_hidden, len(body.register_units(0))
C = np.asarray(body.C)
kw = np.asarray(getattr(body, "key_weight", np.zeros(R)), float)
print("   context: home; slow average bands 5 and 6; key size |C[home units, senses]|; own |C[home, home]|; column to the mouth; key_weight; confidence; cue_period")
mouth = np.asarray(org._mouth_units)
n_sense = first if first <= 64 + len(mouth) else 64
for k, h in main.items():
    u = np.asarray(body.register_units(h))
    key = float(np.linalg.norm(C[np.ix_(u, np.arange(0, 64))]))
    own = float(np.linalg.norm(C[np.ix_(u, u)]))
    tom = float(np.linalg.norm(C[np.ix_(mouth, u)]))
    cp = np.asarray(getattr(body, "cue_period", np.zeros(R)), float)[h]
    print(f"   context {k}: home {h}; {mean[4, h]:.2f} {mean[5, h]:.2f}; key {key:.3f}; own {own:.3f}; mouth {tom:.3f}; key_weight {kw[h] if kw.ndim == 1 else float(np.linalg.norm(kw[h])):.3f}; "
          f"confidence {float(fil.confidence[h]):.2f}; cue_period {cp:.1f}")
# all homes in use: distribution of the slowest band's slow average, to see how unusual a low value is
used = np.flatnonzero(np.asarray(fil.in_use, bool))
uses = Counter(pres[:, 3].tolist())
low = [(int(h), round(float(mean[5, h]), 2), uses.get(int(h), 0)) for h in used if uses.get(int(h), 0) >= 256 and mean[5, h] < 2.0]
print("   homes with at least 256 presentations and a slowest-band slow average below 2.0 (home, average, presentations):", low)
big = [round(float(mean[5, h]), 2) for h in used if uses.get(int(h), 0) >= 256]
print("   slowest-band slow average over homes with at least 256 presentations: n", len(big), "min", min(big), "median", float(np.median(big)), "max", max(big))
