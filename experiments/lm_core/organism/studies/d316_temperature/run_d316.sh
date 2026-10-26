#!/bin/bash
# d316 (DESIGN 11.95): how much noise does the organism need? d312's n4_av3_h0 (= d313's organism) at 1/2, 1/4 and 1/16
#   of v15's temperature (0.05; d312 is the baseline, same seeds, bit-identical code). Development, no claim. Gate life
#   and controls, 64 registers, width 64, v15 timing, dev seeds 105-120. 5 workers (d315 runs 3 beside it).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0'
CJ="{\"t025\": {$CORE, \"temperature\": 0.025}, \"t0125\": {$CORE, \"temperature\": 0.0125}, \"t003\": {$CORE, \"temperature\": 0.003125}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d316 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs t025,t0125,t003 --parts life,controls --seeds $SEEDS --workers 5 --out results
for c in t025 t0125 t003; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d316 finished"
