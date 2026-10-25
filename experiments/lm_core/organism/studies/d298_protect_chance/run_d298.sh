#!/bin/bash
# d298 (DESIGN 11.75): the physical gate protecting better-than-chance registers (development, no claim). Gate life and
#   controls, 64 registers, width 64, v15 timing, dev seeds 105-120; with and without the quiet mouth. 4 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance"'
CJ="{\"chance\": {$BASE}, \"chance_mg\": {$BASE, \"mouth_gap\": \"gap\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d298 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs chance,chance_mg --parts life,controls --seeds $SEEDS --workers 4 --out results
for c in chance chance_mg; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d298 finished"
