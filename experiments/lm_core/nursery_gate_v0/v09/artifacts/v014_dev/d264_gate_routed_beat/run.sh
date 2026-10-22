#!/bin/sh
# 11.50 (PREREGISTERED in DESIGN 11.50 before this run): the Gate with the routed beat. R3 = FEMSGR3, G = FEMSG (the
# matched null); every gate_life part, bandit, 96 per cue, fresh seeds 241-256 (halves 241-248 and 249-256).
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d264_gate_routed_beat
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SEEDS=241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256
$PY gate_life.py --seeds $SEEDS --teach bandit --variant lv-resC-cal-L4-MV583-FEMSGR3 --workers 4 --out $OUT/R3 \
    > $OUT/R3/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --variant lv-resC-cal-L4-MV583-FEMSG --workers 4 --out $OUT/G \
    > $OUT/G/run.log 2>&1 &
wait
for ARM in R3 G; do
  $PY gate_life.py --score --seeds 241,242,243,244,245,246,247,248 --out $OUT/$ARM > $OUT/$ARM/score_241-248.txt 2>&1
  $PY gate_life.py --score --seeds 249,250,251,252,253,254,255,256 --out $OUT/$ARM > $OUT/$ARM/score_249-256.txt 2>&1
done
$PY derive_selfmoving.py --part 12 > $OUT/claims.txt 2>&1
echo done > $OUT/done.flag
