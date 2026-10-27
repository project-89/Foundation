#!/bin/bash
# d328 (DESIGN 11.108): stage 2 at scale, calibration on development seeds; no claim.
# (1) The K-context world (context_world_k.py, 96 pairs per combination) for S3 (the gain mode, distance rule, third version)
# K = 2, 3, 4, 8, seeds 105-108, at most 8 processes (the longest first). (2) S3 on the Gate, seeds 101-104.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
S3="{$BASE, \"context_mode\": \"gain\", \"context_consistency\": 0.0, \"gain_rule\": \"distance\", \"mismatch_bar\": 0.8, \"gain_dead\": 0.4, \"imprint\": \"recruited\", \"context_leak\": 0.85}"
mkdir -p results328/world results328/gate
echo "$(date '+%F %T') d328 starting"
todo=()
for K in 8 4 3 2; do for s in 105 106 107 108; do todo+=("S3|$K|$s"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r arm K s <<< "$j"
  js="$S3"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY context_world_k.py $s $K results328/world/${arm}_K${K}_$s.json 96 "$js" > results328/world/${arm}_K${K}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') K-context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"S3\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, $BASE, \"context_mode\": \"gain\", \"context_consistency\": 0.0, \"gain_rule\": \"distance\", \"mismatch_bar\": 0.8, \"gain_dead\": 0.4, \"imprint\": \"recruited\", \"context_leak\": 0.85}}"
echo "$CJ" > results328/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs S3 --parts life,controls --seeds 101,102,103,104 --workers 8 --out results328/gate
$PY ../../run_experiments.py --config-json "$CJ" --score --configs S3 --seeds 101,102,103,104 --out results328/gate
echo "$(date '+%F %T') d328 finished"
