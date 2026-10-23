#!/bin/sh
# 11.57 (PREREGISTERED in DESIGN 11.57 before this run): the unified organism on the Gate. U = FEMSGIWSR3,
# R3 = FEMSGR3 (the matched null); every gate_life part, bandit, 96 per cue, fresh seeds 265-280 (halves 265-272,
# 273-280).
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d276_gate_unified
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export NURSERY_KERNEL=1
SEEDS=265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280
mkdir -p $OUT/U $OUT/R3
$PY gate_life.py --seeds $SEEDS --teach bandit --variant lv-resC-cal-L4-MV583-FEMSGIWSR3 --workers 4 --out $OUT/U \
    > $OUT/U/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --variant lv-resC-cal-L4-MV583-FEMSGR3 --workers 3 --out $OUT/R3 \
    > $OUT/R3/run.log 2>&1 &
wait
for ARM in U R3; do
  $PY gate_life.py --score --seeds 265,266,267,268,269,270,271,272 --out $OUT/$ARM > $OUT/$ARM/score_265-272.txt 2>&1
  $PY gate_life.py --score --seeds 273,274,275,276,277,278,279,280 --out $OUT/$ARM > $OUT/$ARM/score_273-280.txt 2>&1
done
$PY unified_claims.py --u $OUT/U --null $OUT/R3 > $OUT/claims.txt 2>&1
echo done > $OUT/done.flag
