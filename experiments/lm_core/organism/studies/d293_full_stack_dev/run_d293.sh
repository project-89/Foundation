#!/bin/bash
# d293 (DESIGN 11.69): the full physical stack + collision accept, completing its development set (no claim).
#   T1 timing: seeds 103, 104 and the shuffled null (101); v15 timing: seeds 101, 102 (the timing proposed for a claim).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
M=../d280_selection_scale/measure.py
mkdir -p logs
S="train --selection physical --gap decoupled --gap-every --feedback 0 --tuning hebbian --familiarity race --maturity trace --write-target lit --collision-test accept --cues 96"
T1="--gap-steps 50 --race 200"
cat > logs/d293.jobs <<EOJ
$PY $M $S $T1 --seed 103 > logs/d293_T1_103.log 2>&1
$PY $M $S $T1 --seed 104 > logs/d293_T1_104.log 2>&1
$PY $M $S $T1 --shuffled --seed 101 > logs/d293_T1_null_101.log 2>&1
$PY $M $S --seed 101 > logs/d293_v15_101.log 2>&1
$PY $M $S --seed 102 > logs/d293_v15_102.log 2>&1
EOJ
echo "$(date '+%F %T') d293 starting"
../pool_cap.sh 8 logs/d293.jobs
echo "$(date '+%F %T') d293 finished"
grep -h ": done " logs/d293_*.log
