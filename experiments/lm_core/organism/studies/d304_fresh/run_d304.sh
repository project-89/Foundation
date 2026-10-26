#!/bin/bash
# d304 (DESIGN 11.82): fresh-seed test of the heat + boost stack (claims in 11.82). Gate life and controls,
#   64 registers, width 64, v15 timing, fresh seeds 305-320. 7 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "explore_heat": 3.0, "surprise_boost": 5.0, "boost_writes": 3'
CJ="{\"conf_boost\": {$BASE, \"mouth_gap\": \"gap\", \"heat_rule\": \"confidence\"}}"
SEEDS=$(seq -s, 305 320)
echo "$(date '+%F %T') d304 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs conf_boost --parts life,controls --seeds $SEEDS --workers 7 --out results
for c in conf_boost; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d304 finished"
