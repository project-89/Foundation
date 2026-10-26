#!/bin/bash
# d312 (DESIGN 11.91): strong avoidance (3) with less exploration heat (1, 0) (development, no claim). Gate life and
#   controls, 64 registers, width 64, v15 timing, dev seeds 105-120. 7 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8'
CJ="{\"n4_av3_h1\": {$CORE, \"explore_heat\": 1.0}, \"n4_av3_h0\": {$CORE, \"explore_heat\": 0.0}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d312 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n4_av3_h1,n4_av3_h0 --parts life,controls --seeds $SEEDS --workers 7 --out results
for c in n4_av3_h1 n4_av3_h0; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d312 finished"
