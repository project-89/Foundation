#!/bin/bash
# d332 (DESIGN 11.111): the hybrid with FACILITATION, calibration on development seeds; no claim. Arms F1 and F2
# (arms.txt). (1) The K-context world (context_world_k.py, 96 pairs per combination), K = 8, 4, 3, 2, seeds 105-108, and
# stage 2's own world (d318's context_world.py, 192 per combination), seeds 105-108; at most 8 processes, the longest
# first. (2) Each arm on the Gate, seeds 101-104 (life, controls).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld results/world results/gate
echo "$(date '+%F %T') d332 starting"
todo=()
for K in 8 4; do for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K|$arm|$K|$s|$extra"); done < arms.txt; done; done
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("W|$arm|0|$s|$extra"); done < arms.txt; done
for K in 3 2; do for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K|$arm|$K|$s|$extra"); done < arms.txt; done; done
for j in "${todo[@]}"; do
  IFS='|' read -r kind arm K s extra <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  if [ "$kind" = K ]; then
    $PY $KW $s $K results/kworld/${arm}_K${K}_$s.json 96 "{$BASE, $extra}" > results/kworld/${arm}_K${K}_$s.log 2>&1 &
  else
    $PY $W $s 5.0 results/world/${arm}_$s.json -0.3 192 0.0 "{$BASE, $extra}" > results/world/${arm}_$s.log 2>&1 &
  fi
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
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds 101,102,103,104 --workers 8 --out results/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds 101,102,103,104 --out results/gate; done
echo "== K-context world"
$PY ../d331_hybrid_scale/summarize.py results/kworld
echo "$(date '+%F %T') d332 finished"
