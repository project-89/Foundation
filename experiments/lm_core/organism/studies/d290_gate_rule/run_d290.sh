#!/bin/bash
# d290 (DESIGN 11.70): the evidence gate stays open until a success (development, no claim). Gate life, 64 registers,
#   width 64, dev seeds 101-104: full stack + collision accept + clear_when_open + gate_rule=open_until_success, with
#   the mouth not quieted and with mouth_gap="gap". 6 workers (d289's two A96 runs hold the other two).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "collision_test": "accept", "failure_rule": "clear_when_open", "gate_rule": "open_until_success"'
CJ="{\"open_clear\": {$BASE}, \"open_clear_mg\": {$BASE, \"mouth_gap\": \"gap\"}}"
echo "$(date '+%F %T') d290 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs open_clear,open_clear_mg --parts life --seeds 101,102,103,104 --workers 6 --out results
echo "$(date '+%F %T') d290 finished"
