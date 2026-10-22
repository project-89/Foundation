#!/bin/sh
# 11.49: the routed beat (11.48's three fixes), derived lived on held-out seeds 233-240, bandit. Rule in DESIGN 11.49.
# R3 = FEMSGR3 and G = FEMSG (life, chain, G1); R2 = FEMSGR2 and R3F = FEMSGR3F (chain only; reported, decide nothing).
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d263_routed_beat
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SEEDS=233,234,235,236,237,238,239,240
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,chain,G1 --variant lv-resC-cal-L4-MV583-FEMSGR3 --workers 3 \
    --out $OUT/R3 > $OUT/R3/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --parts life,chain,G1 --variant lv-resC-cal-L4-MV583-FEMSG --workers 3 \
    --out $OUT/G > $OUT/G/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --parts chain --variant lv-resC-cal-L4-MV583-FEMSGR2 --workers 1 \
    --out $OUT/R2 > $OUT/R2/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --parts chain --variant lv-resC-cal-L4-MV583-FEMSGR3F --workers 1 \
    --out $OUT/R3F > $OUT/R3F/run.log 2>&1 &
wait
$PY derive_selfmoving.py --part 11 > $OUT/derive_part11.log 2>&1
echo done > $OUT/done.flag
