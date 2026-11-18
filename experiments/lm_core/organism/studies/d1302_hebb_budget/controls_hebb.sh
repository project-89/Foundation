#!/bin/bash
# 11.302 code-path controls, all bit for bit, 20,000 steps each. usage: controls_hebb.sh OUTDIR
#  H-C1  the static, plain and budget arms of form_hebb.py against form_budget.py (11.295).
#  H-C2  the scale control. The Hebbian budget rule has no scale of its own: the run (K, T, eta, dt) and the run
#        (2K, 2T, 4 eta, dt / 2) must give the same phases and exactly doubled couplings at every step.
#        The Bessel-gain budget arm must NOT pass the same comparison (R0(2K) is not R0(K)); it is run as the contrast.
#  H-C4  hebb against hebbfloor where no coupling comes near zero: the same numbers.
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
OUT=$1; mkdir -p "$OUT"
FH=$HERE/form_hebb.py; FB=$HERE/../d1295_budget/form_budget.py
run() { nice -n 10 $PY -B "$@" >> $OUT/controls.log 2>&1; }
: > $OUT/controls.log
run $FH plain ordered 24 0.8 0.1 kb 0.02 20000 31 $OUT/c1p_new.json
run $FB plain ordered 24 0.8 0.1 kb 0.02 20000 31 $OUT/c1p_ref.json
run $FH static ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c1s_new.json
run $FB static ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c1s_ref.json
run $FH budget ordered 24 1.5 0.1 kb 0.02 20000 31 $OUT/c1b_new.json
run $FB budget ordered 24 1.5 0.1 kb 0.02 20000 31 $OUT/c1b_ref.json
run $FH hebb ordered 24 1.3422 0.01 1.5 0.04 20000 31 $OUT/c2h_one.json
run $FH hebb ordered 24 2.6844 0.04 3.0 0.02 20000 31 $OUT/c2h_two.json
run $FH budget ordered 24 1.3422 0.01 1.5 0.04 20000 31 $OUT/c2b_one.json
run $FH budget ordered 24 2.6844 0.04 3.0 0.02 20000 31 $OUT/c2b_two.json
run $FH hebb ordered 24 1.014 0.1 1.5 0.02 20000 31 $OUT/c4_hebb.json
run $FH hebbfloor ordered 24 1.014 0.1 1.5 0.02 20000 31 $OUT/c4_floor.json
$PY -B - "$OUT" <<'PYEOF'
import json, sys
import numpy as np
out = sys.argv[1]
def word(ok):
    return "HOLDS" if ok else "FAILS"
for tag, name in (("c1p", "plain"), ("c1s", "static"), ("c1b", "budget")):
    a, b = json.load(open(f"{out}/{tag}_new.json")), json.load(open(f"{out}/{tag}_ref.json"))
    same_half = all(a["half"][k] == b["half"][k] for k in b["half"])
    za, zb = np.load(f"{out}/{tag}_new.npz"), np.load(f"{out}/{tag}_ref.npz")
    same_arr = all(np.array_equal(za[k], zb[k]) for k in zb.files)
    print(f"H-C1 {name} arm: {word(same_half and same_arr)} (second-half numbers equal {same_half}; final phases and couplings equal {same_arr})")
def scaled(tag):
    one, two = np.load(f"{out}/{tag}_one.npz"), np.load(f"{out}/{tag}_two.npz")
    return (bool(np.array_equal(one["th"], two["th"])),
            bool(np.array_equal(2.0 * one["Kx"], two["Kx"]) and np.array_equal(2.0 * one["Ky"], two["Ky"])),
            float(max(np.abs(2.0 * one["Kx"] - two["Kx"]).max(), np.abs(2.0 * one["Ky"] - two["Ky"]).max())))
th, kk, gap = scaled("c2h")
moved = float(np.abs(np.load(f"{out}/c2h_one.npz")["Kx"] - 1.5).max())
print(f"H-C2 scale control, Hebbian arm: {word(th and kk and moved > 1e-3)} (phases equal {th}; couplings exactly doubled {kk}; "
      f"largest move of a coupling from its start {moved:.4f})")
th, kk, gap = scaled("c2b")
print(f"H-C2 contrast, Bessel-gain arm: {word(not (th and kk))} (it must differ: phases equal {th}; couplings doubled {kk}; "
      f"largest gap {gap:.3e})")
a, b = json.load(open(f"{out}/c4_hebb.json")), json.load(open(f"{out}/c4_floor.json"))
za, zb = np.load(f"{out}/c4_hebb.npz"), np.load(f"{out}/c4_floor.npz")
same = all(np.array_equal(za[k], zb[k]) for k in zb.files) and all(a["half"][k] == b["half"][k] for k in b["half"])
print(f"H-C4 hebb against hebbfloor: {word(same and a['K_min_seen'] > 0)} (same numbers {same}; smallest coupling seen {a['K_min_seen']:.3f})")
PYEOF
