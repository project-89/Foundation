#!/bin/bash
# d297 (DESIGN 11.74): the physical evidence gate at 448 registers, A96 (development, no claim). v15 timing.
#   The full stack (physical selection, Hebbian keys, race familiarity, trace maturity, lit writes) + evidence=physical:
#   seeds 101-104 and the shuffled null (101); + the quiet mouth: seeds 101-102. pool_cap keeps the machine at 8 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
M=../d280_selection_scale/measure.py
mkdir -p logs
S="train --selection physical --gap decoupled --gap-every --feedback 0 --tuning hebbian --familiarity race --maturity trace --write-target lit --evidence physical --cues 96"
cat > logs/d297.jobs <<EOJ
$PY $M $S --seed 101 > logs/d297_101.log 2>&1
$PY $M $S --seed 102 > logs/d297_102.log 2>&1
$PY $M $S --seed 103 > logs/d297_103.log 2>&1
$PY $M $S --seed 104 > logs/d297_104.log 2>&1
$PY $M $S --shuffled --seed 101 > logs/d297_null_101.log 2>&1
$PY $M $S --mouth-gap gap --seed 101 > logs/d297_mg_101.log 2>&1
$PY $M $S --mouth-gap gap --seed 102 > logs/d297_mg_102.log 2>&1
EOJ
echo "$(date '+%F %T') d297 starting"
../pool_cap.sh 8 logs/d297.jobs
echo "$(date '+%F %T') d297 finished"
grep -h ": done " logs/d297_*.log
