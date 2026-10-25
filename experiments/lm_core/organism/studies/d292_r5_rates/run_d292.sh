#!/bin/bash
# d292 (DESIGN 11.71): R5 pass rates on 16 dev seeds per arm (105-120; development, no claim). Gate life at 64 registers,
#   width 64: phys_full (d286), + clear_when_open (d288), and d290's best arm (+ accept + open_until_success + quiet
#   mouth). 6 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit"'
CJ="{\"full\": {$BASE}, \"full_clear\": {$BASE, \"failure_rule\": \"clear_when_open\"}, \"full_open_mg\": {$BASE, \"collision_test\": \"accept\", \"failure_rule\": \"clear_when_open\", \"gate_rule\": \"open_until_success\", \"mouth_gap\": \"gap\"}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d292 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs full,full_clear,full_open_mg --parts life,controls --seeds $SEEDS --workers 6 --out results
for c in full full_clear full_open_mg; do
  echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results
done
echo "$(date '+%F %T') d292 finished"
