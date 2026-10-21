#!/bin/sh
# d253 (DESIGN 11.36): the between-item clear. FEMSG-W and FEMS-W against FEMSG and FEMS. One runner at a time, 8 workers.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d253_clear
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
V=lv-resC-cal-L4-MV583
DEV=101,102,103,104,105,106,107,108
FRESH=181,182,183,184,185,186,187,188
mkdir -p $OUT/dev $OUT/fresh
$PY test_minimal_scaffold.py --seeds $DEV --suites retain,memorize,ladder --variants $V-FEMSGW,$V-FEMSW --workers 8 \
    --out $OUT/dev > $OUT/dev.log 2>&1
$PY test_minimal_scaffold.py --seeds $FRESH --suites retain,memorize --variants $V-FEMSGW,$V-FEMSG,$V-FEMSW,$V-FEMS \
    --workers 8 --out $OUT/fresh > $OUT/fresh.log 2>&1
echo done > $OUT/done.flag
