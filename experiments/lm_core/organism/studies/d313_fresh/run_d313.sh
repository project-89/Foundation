#!/bin/bash
# d313 (DESIGN 11.92): fresh-seed test (337-352) of systematic exploration without heat (d312 n4_av3_h0). Gate life and
#   controls, 64 registers, width 64, v15 timing. 7 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8'
CJ="{\"n4_av3_h0\": {$CORE, \"explore_heat\": 0.0}}"
SEEDS=$(seq -s, 337 352)
echo "$(date '+%F %T') d313 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n4_av3_h0 --parts life,controls --seeds $SEEDS --workers 7 --out results
echo "== n4_av3_h0"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs n4_av3_h0 --seeds $SEEDS --out results
echo "$(date '+%F %T') d313 finished"
