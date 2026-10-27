#!/bin/bash
# d324 (DESIGN 11.104): calibration of the fully physical stage-2 organism; development seeds, no claim.
# usage: run_d324.sh ARMS_FILE   (one arm per line: NAME|CONSISTENCY|EXTRA_JSON_INSIDE_BRACES)
# (1) the context world on 105-112 for every arm, at most 8 processes; (2) the Gate's life and controls on 101-104.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
ARMS=(); while IFS= read -r line; do [ -n "$line" ] && ARMS+=("$line"); done < "$1"   # bash 3.2: no mapfile
mkdir -p results/world results/gate
echo "$(date '+%F %T') d324 starting: ${#ARMS[@]} arms"
todo=()
for a in "${ARMS[@]}"; do for s in 105 106 107 108 109 110 111 112; do todo+=("$a|$s"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r name cons js s <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY $W $s 5.0 results/world/${name}_$s.json -0.3 192 $cons "{$js}" > results/world/${name}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{"; NAMES=""
for a in "${ARMS[@]}"; do
  IFS='|' read -r name cons js <<< "$a"
  CJ="$CJ\"$name\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": $cons, $js}, "
  NAMES="$NAMES$name,"
done
CJ="${CJ%, }}"; NAMES="${NAMES%,}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs $NAMES --parts life,controls --seeds 101,102,103,104 --workers 8 --out results/gate
for c in $(echo $NAMES | tr ',' ' '); do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds 101,102,103,104 --out results/gate; done
echo "$(date '+%F %T') d324 finished"
