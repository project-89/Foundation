#!/bin/bash
# d288 (DESIGN 11.68): the failure rule clears the answer when the evidence gate opens (development, no claim).
#   phys_full (d286) with failure_rule="clear_when_open", mouth not quieted / mouth_gap="gap"; Gate life; dev seeds 101-104.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "failure_rule": "clear_when_open"'
CJ="{\"full_clear\": {$BASE}, \"full_clear_mg\": {$BASE, \"mouth_gap\": \"gap\"}}"
echo "$(date '+%F %T') d288 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs full_clear,full_clear_mg --parts life --seeds 101,102,103,104 --workers 8 --out results
echo "$(date '+%F %T') d288 finished"
