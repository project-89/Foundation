#!/bin/sh
# 11.47: the beat that follows the cue (the canon's whole condition), derived lived on held-out seeds 225-232 (bandit, parts life and chain).
# R = FEMSGR2 (the beat on from birth, gated by both halves of the condition), G = FEMSG (the matched control). Rule in DESIGN 11.47.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d261_own_beat
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SEEDS=225,226,227,228,229,230,231,232
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,chain --variant lv-resC-cal-L4-MV583-FEMSGR2 --workers 4 \
    --out $OUT/R > $OUT/R/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,chain --variant lv-resC-cal-L4-MV583-FEMSG --workers 3 \
    --out $OUT/G > $OUT/G/run.log 2>&1 &
wait
$PY gate_life.py --score --seeds $SEEDS --out $OUT/R > $OUT/R/score.txt 2>&1
$PY gate_life.py --score --seeds $SEEDS --out $OUT/G > $OUT/G/score.txt 2>&1
echo done > $OUT/done.flag
