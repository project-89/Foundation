#!/bin/bash
# d310 (DESIGN 11.88): systematic exploration (avoidance coupling) on clean writes (nudge 4), counted or graded boost
#   (development, no claim). Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120. 7 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "explore_heat": 3.0, "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "mouth_avoid": 1.0, "avoid_keep": 0.8'
CJ="{\"n4_cb_av\": {$CORE, \"boost_rule\": \"count\"}, \"n4_gr_av\": {$CORE, \"boost_rule\": \"confidence\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d310 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n4_cb_av,n4_gr_av --parts life,controls --seeds $SEEDS --workers 7 --out results
for c in n4_cb_av n4_gr_av; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d310 finished"
