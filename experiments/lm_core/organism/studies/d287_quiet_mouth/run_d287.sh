#!/bin/bash
# d287 (DESIGN 11.67): the quiet mouth on the Gate's life (development, no claim). phys_full (d286) with
#   mouth_gap="gap" and "gap_race"; parts life; dev seeds 101-104; v15 timing. Compare with d286's phys_full.
# usage: run_d287.sh
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit"'
CJ="{\"full_mg_gap\": {$BASE, \"mouth_gap\": \"gap\"}, \"full_mg_gap_race\": {$BASE, \"mouth_gap\": \"gap_race\"}}"
echo "$(date '+%F %T') d287 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs full_mg_gap,full_mg_gap_race --parts life --seeds 101,102,103,104 --workers 8 --out results
for c in full_mg_gap full_mg_gap_race; do
  echo "== $c"
  $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds 101,102,103,104 --out results
done
echo "$(date '+%F %T') d287 finished"
