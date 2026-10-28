#!/bin/bash
# d335 (DESIGN 11.114): home-gated failure, calibration on development seeds; no claim. Arms FG and FGS (arms.txt).
# (1) The K-context world, K = 8, 384 per combination, seeds 111, 112, 105, 106. (2) Stage 2's own world (d318's
# context_world.py, 192 per combination), seeds 105-108. (3) The Gate, seeds 101-104 (life, controls). Then the
# preregistered rule (choose_d335.py) writes chosen.json. Worker cap: the number in $CAPF (default 6), counted over
# every context-world process on the machine.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld results/world results/gate
echo "$(date '+%F %T') d335 starting"
todo=()
for s in 111 112 105 106; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K|$arm|$s|$extra"); done < arms.txt; done
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("W|$arm|$s|$extra"); done < arms.txt; done
for j in "${todo[@]}"; do
  IFS='|' read -r kind arm s extra <<< "$j"
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  if [ "$kind" = K ]; then
    $PY $KW $s 8 results/kworld/${arm}_K8_$s.json 384 "{$BASE, $extra}" > results/kworld/${arm}_K8_$s.log 2>&1 &
  else
    $PY $W $s 5.0 results/world/${arm}_$s.json -0.3 192 0.0 "{$BASE, $extra}" > results/world/${arm}_$s.log 2>&1 &
  fi
  sleep 2
done
wait
echo "$(date '+%F %T') worlds done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{"; names=""
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  CJ="$CJ\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
  names="$names$arm,"
done < arms.txt
CJ="${CJ%,}}"; names="${names%,}"
echo "$CJ" > results/gate.config.json
while [ "$(busy)" -gt 0 ]; do sleep 10; done
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds 101,102,103,104 --workers "$(cap)" --out results/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds 101,102,103,104 --out results/gate; done
echo "== the choice rule (DESIGN 11.114)"
$PY choose_d335.py results
echo "$(date '+%F %T') d335 finished"
