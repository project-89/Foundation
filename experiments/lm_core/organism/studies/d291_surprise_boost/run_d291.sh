#!/bin/bash
# d291 (DESIGN 11.71): surprise-raised learning after a gate opening (development, no claim). Gate life, 64 registers,
#   width 64, dev seeds 101-104: d290's best arm (full stack + accept + clear_when_open + open_until_success + quiet
#   mouth) with surprise_boost 3 and 5 (3 boosted writes). 6 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "collision_test": "accept", "failure_rule": "clear_when_open", "gate_rule": "open_until_success", "mouth_gap": "gap"'
CJ="{\"boost3\": {$BASE, \"surprise_boost\": 3.0}, \"boost5\": {$BASE, \"surprise_boost\": 5.0}}"
echo "$(date '+%F %T') d291 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs boost3,boost5 --parts life --seeds 101,102,103,104 --workers 6 --out results
echo "$(date '+%F %T') d291 finished"
