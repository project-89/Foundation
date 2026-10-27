#!/bin/bash
# d320 Gate check (DESIGN 11.100; development, dev seeds only, no claim). usage: run_gate.sh TAG "NAME=EXTRA_JSON;..." "SEEDS" [with_ctx0]
# The Gate's life and controls for each named arm: d319's ctx5ac organism (w 5, bar -0.3, consistency 2) plus the
# arm's extra options (inside the braces, without them: e.g. "elig=\"context_learning\": \"eligibility\""), 8 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TAG=$1; ARMS=$2; SEEDS=$3; WITH0=$4
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 2.0'
CJ="{"; NAMES=""
if [ -n "$WITH0" ]; then CJ="$CJ\"ctx0\": {$CORE}, "; NAMES="ctx0,"; fi
IFS=';' read -ra A <<< "$ARMS"
for a in "${A[@]}"; do name=${a%%=*}; js=${a#*=}; CJ="$CJ\"$name\": {$CORE, $CTX, $js}, "; NAMES="$NAMES$name,"; done
CJ="${CJ%, }}"; NAMES="${NAMES%,}"
echo "$CJ" > results_$TAG.config.json
mkdir -p results/$TAG
echo "$(date '+%F %T') $TAG starting: $NAMES"
$PY ../../run_experiments.py --config-json "$CJ" --configs $NAMES --parts life,controls --seeds $(echo $SEEDS | tr ' ' ',') --workers 8 --out results/$TAG
for c in $(echo $NAMES | tr ',' ' '); do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $(echo $SEEDS | tr ' ' ',') --out results/$TAG; done
echo "$(date '+%F %T') $TAG finished"
