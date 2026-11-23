"""Post hoc, stored files only (no run; a stored organism is unpickled and its attributes read): the bells of the
context homes at the end of a life. For chosen homes: per band |bank_state|, the slow average amp_mean, the read
weight context_read; and the filing's confidence, in_use, presentations.
usage: bell_355.py SNAPSHOT_ORGANISM_DIR PKL HOME..."""
import os, pickle, sys
import numpy as np
snap = sys.argv[1]
sys.path[:0] = [os.path.join(snap, "studies", "d1213_law")]
import run_probe  # noqa: F401,E402  (puts the organism's modules on the path, as pm_report.py does)
org = pickle.load(open(sys.argv[2], "rb"))
if isinstance(org, dict):
    print("pickle is a dict with keys", list(org)[:8]); org = org.get("org", org.get("organism"))
homes = [int(x) for x in sys.argv[3:]]
sub, body, fil = org.substrate, org.body, org.filing
R = body.registers; nr = len(org.bank_rates)
amp = np.abs(sub.bank_state[0]).reshape(nr, -1); mean = np.asarray(sub.amp_mean, float).reshape(nr, -1)
cr = np.asarray(sub.context_read, float).reshape(nr, -1)
print(os.path.basename(sys.argv[2]), "registers", R, "bands", nr, "bank shape", sub.bank_state.shape, "read_pool", getattr(org, "read_pool", None),
      "read_floor", getattr(org, "read_floor", None), "read_value", getattr(org, "read_value", None))
try:
    tsd = org._thermal_sd(); print("thermal sd per band:", np.round(np.asarray(tsd, float), 4))
except Exception as e:
    print("thermal sd not read:", type(e).__name__, e)
used = np.asarray(fil.in_use, bool)
print("in use:", int(used.sum()), "; amp_mean over homes in use, per band: median", np.round(np.median(mean[:, used], axis=1), 4), "max", np.round(mean[:, used].max(axis=1), 4))
for h in homes:
    print(f"  home {h}: in_use {bool(used[h])}; confidence {float(fil.confidence[h]):.3f}; "
          + "; ".join(f"{name} {float(np.asarray(getattr(fil, name))[h]):.3g}" for name in ("surprise", "last_used", "presentations", "uses") if hasattr(fil, name)))
    print("     |bell| per band:   ", np.round(amp[:, h], 4))
    print("     slow average:      ", np.round(mean[:, h], 4))
    print("     read weight:       ", np.round(cr[:, h], 4))
for name in ("bank_gate", "bell_gate", "bank_drive", "bank_mask", "bell_mask", "bank_in", "bank_couple"):
    if hasattr(sub, name) or hasattr(org, name):
        print("has attribute", name)
print("substrate attributes with 'bank' or 'bell':", [a for a in vars(sub) if "bank" in a or "bell" in a or "amp" in a])
print("organism attributes with 'bank' or 'bell':", [a for a in vars(org) if "bank" in a or "bell" in a][:30])
