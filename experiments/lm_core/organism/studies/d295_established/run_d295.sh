#!/bin/bash
# d295 (DESIGN 11.73): the evidence gate protects only established answers (development, no claim). Gate life and
#   controls, 64 registers, width 64, T1 timing, dev seeds 105-120: the d294 stack, and the d294 stack +
#   gate_protects="established". 4 workers (4 of d294's workers are paused meanwhile).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "collision_test": "accept", "timing": [50, 200, 800, 800, 200, 4, 200]'
CJ="{\"stack\": {$BASE}, \"stack_est\": {$BASE, \"gate_protects\": \"established\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d295 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs stack,stack_est --parts life,controls --seeds $SEEDS --workers 4 --out results
for c in stack stack_est; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d295 finished"
