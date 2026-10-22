#!/bin/sh
# 11.39: the baseline audit. FEMSG through the Gate as one organism's life, bandit (the Gate) and supervised (v0.15).
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d256_gate_life
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
$PY gate_life.py --seeds 189,190,191,192,193,194,195,196 --teach bandit,supervised --workers 8 --out $OUT \
    > $OUT/run.log 2>&1
$PY gate_life.py --score --seeds 189,190,191,192,193,194,195,196 --out $OUT > $OUT/score.txt 2>&1
echo done > $OUT/done.flag
