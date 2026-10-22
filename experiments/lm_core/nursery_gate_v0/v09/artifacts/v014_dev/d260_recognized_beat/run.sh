#!/bin/sh
# 11.46: the recognized beat, derived lived on held-out seeds 209-216 (bandit, parts life and chain).
# R = FEMSGR (the gated beat on from birth), G = FEMSG (the matched control). Rule in DESIGN 11.46.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d260_recognized_beat
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SEEDS=209,210,211,212,213,214,215,216
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,chain --variant lv-resC-cal-L4-MV583-FEMSGR --workers 4 \
    --out $OUT/R > $OUT/R/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,chain --variant lv-resC-cal-L4-MV583-FEMSG --workers 3 \
    --out $OUT/G > $OUT/G/run.log 2>&1 &
wait
$PY gate_life.py --score --seeds $SEEDS --out $OUT/R > $OUT/R/score.txt 2>&1
$PY gate_life.py --score --seeds $SEEDS --out $OUT/G > $OUT/G/score.txt 2>&1
echo done > $OUT/done.flag
