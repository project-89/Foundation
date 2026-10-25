#!/bin/bash
# d285 (DESIGN 11.64): race-decided familiarity and maturity from the trace, development (no claim).
#   The d283 Hebbian arm + familiarity="race", maturity="trace", write_target="lit", A96, 448 registers: seeds 101-104 and the shuffled null
#   (101); the race alone with the presentation count (seeds 101-102); race + trace on A24 (seed 101).
#   TIMING: extra measure.py flags for the trial's phase lengths, chosen from d284 (empty = v15's timing).
# Run from a snapshot, under power_guard.sh. pool_cap.sh starts each job only while fewer than 8 simulation workers
# run machine-wide, so it can start while another study finishes.
# usage: run_d285.sh "TIMING FLAGS" [PID to wait for]
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
M=../d280_selection_scale/measure.py
TIMING="$1"
mkdir -p logs
if [ -n "$2" ]; then
  until ! kill -0 "$2" 2>/dev/null; do sleep 30; done
fi
echo "$(date '+%F %T') d285 starting (timing flags: '$TIMING')"
T="train --selection physical --gap decoupled --gap-every --feedback 0 --tuning hebbian $TIMING"
cat > logs/d285.jobs <<EOJ
$PY $M $T --familiarity race --maturity trace --write-target lit --seed 101 --cues 96 > logs/d285_rt_A96_101.log 2>&1
$PY $M $T --familiarity race --maturity trace --write-target lit --seed 102 --cues 96 > logs/d285_rt_A96_102.log 2>&1
$PY $M $T --familiarity race --maturity trace --write-target lit --seed 103 --cues 96 > logs/d285_rt_A96_103.log 2>&1
$PY $M $T --familiarity race --maturity trace --write-target lit --seed 104 --cues 96 > logs/d285_rt_A96_104.log 2>&1
$PY $M $T --familiarity race --maturity trace --write-target lit --shuffled --seed 101 --cues 96 > logs/d285_rt_null_A96_101.log 2>&1
$PY $M $T --familiarity race --seed 101 --cues 96 > logs/d285_r_A96_101.log 2>&1
$PY $M $T --familiarity race --seed 102 --cues 96 > logs/d285_r_A96_102.log 2>&1
$PY $M $T --familiarity race --maturity trace --write-target lit --seed 101 --cues 24 > logs/d285_rt_A24_101.log 2>&1
EOJ
../pool_cap.sh 8 logs/d285.jobs
echo "$(date '+%F %T') d285 done"
grep -h ": done " logs/d285_*.log
