#!/bin/bash
# d303 (DESIGN 11.81): exploration heat + surprise boost on the physical gate (development, no claim). Gate life and controls,
#   64 registers, width 64, v15 timing, dev seeds 105-120. 7 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "explore_heat": 3.0, "surprise_boost": 5.0, "boost_writes": 3'
CJ="{\"conf_boost\": {$BASE, \"mouth_gap\": \"gap\", \"heat_rule\": \"confidence\"}, \"surp_boost\": {$BASE, \"mouth_gap\": \"gap\", \"heat_rule\": \"surprise\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d303 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs conf_boost,surp_boost --parts life,controls --seeds $SEEDS --workers 7 --out results
for c in conf_boost surp_boost; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d303 finished"
