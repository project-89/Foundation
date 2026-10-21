#!/bin/sh
# d251 (DESIGN 11.34): FEMSG4 against its twins FEMS and FEMSG. One runner at a time, 8 workers at most.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d251_remembered_action
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
V=lv-resC-cal-L4-MV583
DEV=101,102,103,104,105,106,107,108
FRESH=173,174,175,176,177,178,179,180
mkdir -p $OUT/dev $OUT/fresh
$PY test_minimal_scaffold.py --seeds $DEV --suites retain,memorize,ladder --variants $V-FEMSG4 --workers 8 \
    --out $OUT/dev > $OUT/dev.log 2>&1
$PY test_minimal_scaffold.py --seeds $DEV --suites retain --variants $V-FEMS,$V-FEMSG --workers 8 \
    --out $OUT/dev > $OUT/dev_twins.log 2>&1
$PY test_minimal_scaffold.py --seeds $FRESH --suites retain,memorize --variants $V-FEMS,$V-FEMSG,$V-FEMSG4 --workers 8 \
    --out $OUT/fresh > $OUT/fresh.log 2>&1
echo done > $OUT/done.flag
