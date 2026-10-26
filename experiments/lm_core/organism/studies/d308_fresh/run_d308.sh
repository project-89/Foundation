#!/bin/bash
# d308 (DESIGN 11.87): fresh-seed test (321-336) of clean writes (nudge 4) on the heat + boost stack; R5 claimed.
#   Gate life and controls, 64 registers, width 64, v15 timing. 7 workers. Runs on the d305 code (commit 75f07cffc).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap"'
CB="$CORE, \"explore_heat\": 3.0, \"surprise_boost\": 5.0, \"boost_writes\": 3, \"heat_rule\": \"confidence\""
CJ="{\"n4_cb\": {$CB, \"nudge\": 4.0}}"
SEEDS=$(seq -s, 321 336)
echo "$(date '+%F %T') d308 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n4_cb --parts life,controls --seeds $SEEDS --workers 7 --out results
echo "== n4_cb"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs n4_cb --seeds $SEEDS --out results
echo "$(date '+%F %T') d308 finished"
