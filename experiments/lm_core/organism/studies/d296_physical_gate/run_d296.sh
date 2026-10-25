#!/bin/bash
# d296 (DESIGN 11.74): the evidence gate as physics (development, no claim). Gate life and controls, 64 registers,
#   width 64, v15 timing, dev seeds 105-120: the full stack + evidence="physical", with and without the quiet mouth.
#   4 workers (4 of d294's are paused meanwhile).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical"'
CJ="{\"phys\": {$BASE}, \"phys_mg\": {$BASE, \"mouth_gap\": \"gap\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d296 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs phys,phys_mg --parts life,controls --seeds $SEEDS --workers 4 --out results
for c in phys phys_mg; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d296 finished"
