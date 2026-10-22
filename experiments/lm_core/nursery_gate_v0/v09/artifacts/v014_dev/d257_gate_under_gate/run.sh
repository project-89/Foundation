#!/bin/sh
# d257 (DESIGN 11.40): the evidence gate under the Gate. FEMSG, FEMS, FEMSG2 lived reward-only; one runner at a time.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d257_gate_under_gate
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
V=lv-resC-cal-L4-MV583
SEEDS=189,190,191,192,193,194,195,196
mkdir -p $OUT/FEMSG $OUT/FEMS $OUT/FEMSG2
cp ../v09/artifacts/v014_dev/d256_gate_life/bandit_controls_*.json $OUT/FEMSG/
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life --variant $V-FEMSG --workers 8 --out $OUT/FEMSG > $OUT/FEMSG.log 2>&1
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,controls --variant $V-FEMS --workers 8 --out $OUT/FEMS > $OUT/FEMS.log 2>&1
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,controls --variant $V-FEMSG2 --workers 8 --out $OUT/FEMSG2 > $OUT/FEMSG2.log 2>&1
for a in FEMSG FEMS FEMSG2; do echo "#### $a"; $PY gate_life.py --score --seeds $SEEDS --out $OUT/$a; done > $OUT/score.txt 2>&1
echo done > $OUT/done.flag
