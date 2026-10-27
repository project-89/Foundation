#!/bin/bash
# d327 (DESIGN 11.107): stage 2 at scale, calibration on development seeds; no claim.
# (1) The K-context world (context_world_k.py, 96 pairs per combination) for S2 (the gain mode, distance rule)
# K = 2, 3, 4, 8, seeds 105-108, at most 8 processes (the longest first). (2) S2 on the Gate, seeds 101-104.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
S2="{$BASE, \"context_mode\": \"gain\", \"context_consistency\": 0.0, \"gain_rule\": \"distance\", \"mismatch_bar\": 0.5}"
mkdir -p results327/world results327/gate
echo "$(date '+%F %T') d327 starting"
todo=()
for K in 8 4 3 2; do for s in 105 106 107 108; do todo+=("S2|$K|$s"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r arm K s <<< "$j"
  js="$S2"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY context_world_k.py $s $K results327/world/${arm}_K${K}_$s.json 96 "$js" > results327/world/${arm}_K${K}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') K-context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"S2\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, $BASE, \"context_mode\": \"gain\", \"context_consistency\": 0.0, \"gain_rule\": \"distance\", \"mismatch_bar\": 0.5}}"
echo "$CJ" > results327/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs S2 --parts life,controls --seeds 101,102,103,104 --workers 8 --out results327/gate
$PY ../../run_experiments.py --config-json "$CJ" --score --configs S2 --seeds 101,102,103,104 --out results327/gate
echo "$(date '+%F %T') d327 finished"
