#!/bin/sh
# 11.38: key-gate candidates on held-out seeds 201-208 against FEMSG and the oracle. One runner, 8 workers.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d255_key_gate
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
V=lv-resC-cal-L4-MV583
mkdir -p $OUT/heldout
$PY test_minimal_scaffold.py --seeds 201,202,203,204,205,206,207,208 --suites retain,memorize,ladder \
    --variants $V-FEMSG,$V-FEMSGO,$V-FEMSGK50,$V-FEMSGKGM --workers 8 --out $OUT/heldout > $OUT/heldout.log 2>&1
echo done > $OUT/heldout.flag
