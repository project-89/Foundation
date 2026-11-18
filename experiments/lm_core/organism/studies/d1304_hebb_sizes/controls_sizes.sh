#!/bin/bash
# 11.304 code-path controls, bit for bit. usage: controls_sizes.sh OUTDIR
#  S-C1  every arm of form_hebb2.py with START ordered or random against form_hebb.py (11.302), 20,000 steps each.
#  S-C2  the new start: a hebb run of 2,000 steps is stored; a static run started from that file must keep the
#        stored couplings bit for bit, hold the stored total, and count at its first record the weak share and
#        the smallest coupling of the stored state (a stored state is one update past its run's last record).
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
OUT=$1; mkdir -p "$OUT"
F2=$HERE/form_hebb2.py; F1=$HERE/../d1302_hebb_budget/form_hebb.py
run() { nice -n 10 $PY -B "$@" >> $OUT/controls.log 2>&1; }
: > $OUT/controls.log
for spec in "static ordered 1.9 kb" "plain ordered 0.8 kb" "budget ordered 1.5 kb" "hebb ordered 1.37 1.5" "hebbfloor ordered 1.6443 1.5" "hebb random 1.37 1.5"; do
  set -- $spec
  tag=${1}_${2}
  run $F2 $1 $2 24 $3 0.1 $4 0.02 20000 41 $OUT/c1_${tag}_new.json
  run $F1 $1 $2 24 $3 0.1 $4 0.02 20000 41 $OUT/c1_${tag}_ref.json
done
run $F2 hebb ordered 24 1.6443 0.1 1.5 0.02 2000 41 $OUT/c2_parent.json
run $F2 static file:$OUT/c2_parent.npz 24 1.6443 0.1 1.5 0.02 400 42 $OUT/c2_child.json
$PY -B - "$OUT" <<'PYEOF'
import json, sys
import numpy as np
out = sys.argv[1]
def word(ok):
    return "HOLDS" if ok else "FAILS"
for tag in ("static_ordered", "plain_ordered", "budget_ordered", "hebb_ordered", "hebbfloor_ordered", "hebb_random"):
    a, b = json.load(open(f"{out}/c1_{tag}_new.json")), json.load(open(f"{out}/c1_{tag}_ref.json"))
    same_half = all(a["half"][k] == b["half"][k] for k in b["half"])
    same_rec = a["records"] == b["records"]
    za, zb = np.load(f"{out}/c1_{tag}_new.npz"), np.load(f"{out}/c1_{tag}_ref.npz")
    same_arr = all(np.array_equal(za[k], zb[k]) for k in zb.files)
    print(f"S-C1 {tag}: {word(same_half and same_rec and same_arr)} (second-half numbers equal {same_half}; records equal {same_rec}; final phases and couplings equal {same_arr})")
p, c = json.load(open(f"{out}/c2_parent.json")), json.load(open(f"{out}/c2_child.json"))
zp, zc = np.load(f"{out}/c2_parent.npz"), np.load(f"{out}/c2_child.npz")
same_k = bool(np.array_equal(zp["Kx"], zc["Kx"]) and np.array_equal(zp["Ky"], zc["Ky"]))
tot = float((zp["Kx"] ** 2).sum() + (zp["Ky"] ** 2).sum())
same_tot = c["budget"] == tot
allk = np.concatenate([zp["Kx"].ravel(), zp["Ky"].ravel()])
same_weak = c["records"][0]["weak_frac"] == float(np.mean(allk < 0.5 * c["kinit"])) and c["records"][0]["K_min"] == float(allk.min())
moved = not np.array_equal(zp["th"], zc["th"])
print(f"S-C2 start from a stored state: {word(same_k and same_tot and same_weak and moved)} (couplings kept {same_k}; total held is the stored one {same_tot}; "
      f"first record's weak share and smallest coupling are the stored state's {same_weak}; phases moved on {moved})")
PYEOF
