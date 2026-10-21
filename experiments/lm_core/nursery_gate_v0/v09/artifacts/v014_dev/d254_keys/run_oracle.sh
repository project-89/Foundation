#!/bin/sh
# 11.37 oracle diagnostic: FEMSG-O on dev 101-108 (7 workers) beside FEMSG's bit-identity check under the _true_cue
# hook (1 worker); then the manipulation check (derive_keys on FEMSG-O, held-out 201-208). At most 8 workers.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d254_keys
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
V=lv-resC-cal-L4-MV583
mkdir -p $OUT/oracle $OUT/bitcheck
$PY test_minimal_scaffold.py --seeds 101 --suites retain --variants $V-FEMSG --workers 1 --out $OUT/bitcheck \
    > $OUT/bitcheck.log 2>&1 &
$PY test_minimal_scaffold.py --seeds 101,102,103,104,105,106,107,108 --suites retain,memorize,ladder \
    --variants $V-FEMSGO --workers 7 --out $OUT/oracle > $OUT/oracle.log 2>&1
wait
$PY derive_keys.py --part 2 --workers 8 --variant $V-FEMSGO > $OUT/derive_keys_part2_FEMSGO.log 2>&1
echo done > $OUT/done.flag
