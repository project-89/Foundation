#!/bin/bash
# 11.296 code-path controls K-C1 and K-C2: the budget and static arms of form_cost.py against the registered
# form_budget.py (11.295), bit for bit, 20,000 steps at L 24. usage: controls.sh OUTDIR
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
OUT=$1; mkdir -p "$OUT"
FB=$HERE/../d1295_budget/form_budget.py
nice -n 10 $PY -B $HERE/form_cost.py budget ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c1_new.json > $OUT/controls.log 2>&1
nice -n 10 $PY -B $FB budget ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c1_ref.json >> $OUT/controls.log 2>&1
nice -n 10 $PY -B $HERE/form_cost.py static ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c2_new.json >> $OUT/controls.log 2>&1
nice -n 10 $PY -B $FB static ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c2_ref.json >> $OUT/controls.log 2>&1
$PY -B - "$OUT" <<'PYEOF'
import json, sys
import numpy as np
out = sys.argv[1]
for tag, name in (("c1", "K-C1 budget arm"), ("c2", "K-C2 static arm")):
    a, b = json.load(open(f"{out}/{tag}_new.json")), json.load(open(f"{out}/{tag}_ref.json"))
    same_half = all(a["half"][k] == b["half"][k] for k in b["half"])
    za, zb = np.load(f"{out}/{tag}_new.npz"), np.load(f"{out}/{tag}_ref.npz")
    same_arr = all(np.array_equal(za[k], zb[k]) for k in zb.files)
    print(f"{name}: {'HOLDS' if same_half and same_arr else 'FAILS'} (second-half numbers equal {same_half}; final phases and couplings equal {same_arr})")
PYEOF
