#!/bin/bash
# d294 (DESIGN 11.72): the full physical stack, PREREGISTERED claim on fresh seeds 297-304.
#   1) the Gate's life and controls with the stack (64 registers, width 64, T1 timing), 6 workers;
#   2) A96 at 448 registers: the arm, its shuffled null, and the control (Hebbian, computed familiarity), T1 timing;
#   then score_d294.py claims. Run from a snapshot of the commit holding the preregistration, under power_guard.sh.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
M=../d280_selection_scale/measure.py
mkdir -p logs results
SEEDS=$(seq -s, 297 304)
echo "$(date '+%F %T') d294 part 1 (Gate) starting"
CJ='{"full_stack": {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "collision_test": "accept", "timing": [50, 200, 800, 800, 200, 4, 200]}}'
$PY ../../run_experiments.py --config-json "$CJ" --configs full_stack --parts life,controls --seeds $SEEDS --workers 6 --out results
$PY ../../run_experiments.py --config-json "$CJ" --score --configs full_stack --seeds $SEEDS --out results
echo "$(date '+%F %T') d294 part 2 (A96) starting"
B="train --selection physical --gap decoupled --gap-every --feedback 0 --tuning hebbian --gap-steps 50 --race 200 --cues 96"
F="--familiarity race --maturity trace --write-target lit --collision-test accept"
: > logs/d294.jobs
for s in 297 298 299 300 301 302 303 304; do
  echo "$PY $M $B $F --seed $s > logs/d294_arm_$s.log 2>&1" >> logs/d294.jobs
  echo "$PY $M $B $F --shuffled --seed $s > logs/d294_null_$s.log 2>&1" >> logs/d294.jobs
done
for s in 297 298 299 300 301 302 303 304; do
  echo "$PY $M $B --seed $s > logs/d294_control_$s.log 2>&1" >> logs/d294.jobs
done
../pool_cap.sh 8 logs/d294.jobs
echo "$(date '+%F %T') d294 part 2 done"
$PY score_d294.py report
$PY score_d294.py claims
echo "$(date '+%F %T') d294 finished"
