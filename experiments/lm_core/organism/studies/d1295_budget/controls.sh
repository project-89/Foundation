#!/bin/bash
# 11.295 code-path controls B-C1 and B-C2: the plain and static arms of form_budget.py against form2d.py, bit for bit.
# usage: controls.sh OUTDIR
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
OUT=$1; mkdir -p "$OUT"
F2=$HERE/../d1277_form2d/form2d.py
nice -n 10 $PY -B $HERE/form_budget.py plain ordered 24 0.8 0.1 kb 0.02 20000 31 $OUT/c1_new.json > $OUT/controls.log 2>&1
nice -n 10 $PY -B $F2 living ordered 24 0.8 0.1 kb 0.02 20000 31 $OUT/c1_ref.json >> $OUT/controls.log 2>&1
nice -n 10 $PY -B $HERE/form_budget.py static ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c2_new.json >> $OUT/controls.log 2>&1
nice -n 10 $PY -B $F2 static ordered 24 1.9 0.1 kb 0.02 20000 31 $OUT/c2_ref.json >> $OUT/controls.log 2>&1
$PY -B - "$OUT" <<'PYEOF'
import json, sys
import numpy as np
out = sys.argv[1]
for tag, name in (("c1", "B-C1 plain arm"), ("c2", "B-C2 static arm")):
    a, b = json.load(open(f"{out}/{tag}_new.json")), json.load(open(f"{out}/{tag}_ref.json"))
    same_half = all(a["half"][k] == b["half"][k] for k in b["half"])
    za, zb = np.load(f"{out}/{tag}_new.npz"), np.load(f"{out}/{tag}_ref.npz")
    same_arr = all(np.array_equal(za[k], zb[k]) for k in zb.files)
    print(f"{name}: {'HOLDS' if same_half and same_arr else 'FAILS'} (second-half numbers equal {same_half}; final phases and couplings equal {same_arr})")
PYEOF
