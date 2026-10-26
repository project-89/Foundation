#!/bin/bash
# d305 (DESIGN 11.83): the teaching signal's size (nudge) on the heat + boost stack (development, no claim). Gate life and
#   controls, 64 registers, width 64, v15 timing, dev seeds 105-120. 7 workers. Baseline: d303 conf_boost (nudge 1).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap"'
CB="$CORE, \"explore_heat\": 3.0, \"surprise_boost\": 5.0, \"boost_writes\": 3, \"heat_rule\": \"confidence\""
CJ="{\"n4_cb\": {$CB, \"nudge\": 4.0}, \"n8_cb\": {$CB, \"nudge\": 8.0}, \"n8_plain\": {$CORE, \"nudge\": 8.0}}"
SEEDS=$(seq -s, 105 120)
echo "$(date '+%F %T') d305 starting"
$PY ../../run_experiments.py --config-json "$CJ" --configs n8_cb,n4_cb,n8_plain --parts life,controls --seeds $SEEDS --workers 7 --out results
for c in n8_cb n4_cb n8_plain; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SEEDS --out results; done
echo "$(date '+%F %T') d305 finished"
