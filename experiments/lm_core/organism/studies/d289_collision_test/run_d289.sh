#!/bin/bash
# d289 (DESIGN 11.69): the evidence gate's collision test "accept" (development, no claim).
#   (1) A96 at 448 registers, full stack + collision_test=accept, T1 timing, seeds 101-102 (2 workers);
#   (2) Gate life at 64 registers, width 64: full stack + accept, and + clear_when_open, dev seeds 101-104 (6 workers).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
M=../d280_selection_scale/measure.py
mkdir -p logs
echo "$(date '+%F %T') d289 starting"
T="train --selection physical --gap decoupled --gap-every --feedback 0 --tuning hebbian --gap-steps 50 --race 200 --familiarity race --maturity trace --write-target lit --collision-test accept --cues 96"
$PY $M $T --seed 101 > logs/d289_A96_101.log 2>&1 &
$PY $M $T --seed 102 > logs/d289_A96_102.log 2>&1 &
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "collision_test": "accept"'
CJ="{\"full_accept\": {$BASE}, \"full_accept_clear\": {$BASE, \"failure_rule\": \"clear_when_open\"}}"
$PY ../../run_experiments.py --config-json "$CJ" --configs full_accept,full_accept_clear --parts life --seeds 101,102,103,104 --workers 6 --out results
echo "$(date '+%F %T') d289 Gate life done"
wait
echo "$(date '+%F %T') d289 finished"
grep -h ": done " logs/d289_A96_*.log
