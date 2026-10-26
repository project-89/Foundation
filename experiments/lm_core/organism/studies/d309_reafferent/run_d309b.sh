#!/bin/bash
# d309b (DESIGN 11.86): the measured (reafferent) failure write with avoidance, against d310's n4_cb_av. Dev seeds 105-120.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "reafferent", "mouth_gap": "gap", "explore_heat": 3.0, "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "mouth_avoid": 1.0, "avoid_keep": 0.8'
CJ="{\"n4_cb_av_reaf\": {$CORE, \"boost_rule\": \"count\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d309b starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n4_cb_av_reaf --parts life,controls --seeds $SEEDS --workers 7 --out results_b
echo "== n4_cb_av_reaf"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs n4_cb_av_reaf --seeds $SEEDS --out results_b
echo "$(date '+%F %T') d309b finished"
