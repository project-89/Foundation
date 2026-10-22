#!/bin/sh
# 11.48 (PREREGISTERED in DESIGN 11.48 before this run): the Gate, lived with the beat that follows the cue.
# R = FEMSGR2 on the audit seeds 189-196 and fresh 217-224, every part, bandit. G = FEMSG on 217-224 (the matched null;
# d256 is FEMSG on 189-196). repro189 = FEMSG life + chain on 189, which must equal d256's job files in every field.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d262_gate_own_beat
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
$PY gate_life.py --seeds 189,190,191,192,193,194,195,196,217,218,219,220,221,222,223,224 --teach bandit \
    --variant lv-resC-cal-L4-MV583-FEMSGR2 --workers 5 --out $OUT/R > $OUT/R/run.log 2>&1 &
$PY gate_life.py --seeds 217,218,219,220,221,222,223,224 --teach bandit --variant lv-resC-cal-L4-MV583-FEMSG \
    --workers 2 --out $OUT/G > $OUT/G/run.log 2>&1 &
$PY gate_life.py --seeds 189 --teach bandit --parts life,chain --variant lv-resC-cal-L4-MV583-FEMSG --workers 1 \
    --out $OUT/repro189 > $OUT/repro189/run.log 2>&1 &
wait
$PY gate_life.py --score --seeds 189,190,191,192,193,194,195,196 --out $OUT/R > $OUT/R/score_audit.txt 2>&1
$PY gate_life.py --score --seeds 217,218,219,220,221,222,223,224 --out $OUT/R > $OUT/R/score_fresh.txt 2>&1
$PY gate_life.py --score --seeds 217,218,219,220,221,222,223,224 --out $OUT/G > $OUT/G/score_fresh.txt 2>&1
$PY derive_selfmoving.py --part 9 > $OUT/claims.txt 2>&1
echo done > $OUT/done.flag
