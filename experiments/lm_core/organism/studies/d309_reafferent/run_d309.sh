#!/bin/bash
# d309 (DESIGN 11.86): the failure write measured in the body (failure_write "reafferent") on the arm taken forward (n4_cb,
#   11.87), against d305's n4_cb (directional). Development, no claim. Gate life and controls, dev seeds 105-120. 7 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "reafferent", "mouth_gap": "gap"'
CB="$CORE, \"explore_heat\": 3.0, \"surprise_boost\": 5.0, \"boost_writes\": 3, \"heat_rule\": \"confidence\""
CJ="{\"n4_cb_reaf\": {$CB, \"nudge\": 4.0}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d309 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n4_cb_reaf --parts life,controls --seeds $SEEDS --workers 7 --out results
echo "== n4_cb_reaf"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs n4_cb_reaf --seeds $SEEDS --out results
echo "$(date '+%F %T') d309 finished"
