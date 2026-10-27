#!/bin/bash
# d326 (DESIGN 11.106): stage 2 at scale, calibration on development seeds; no claim.
# (1) The K-context world (context_world_k.py, 96 pairs per combination) for CTRL (d325's organism) and S1 (the gain
# mode), K = 2, 3, 4, 8, seeds 105-108, at most 8 processes (the longest first). (2) S1 on the Gate, seeds 101-104.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
CTRL="{$BASE, \"context_rule\": \"leaky\", \"context_leak\": 0.7, \"context_consistency\": 0.0}"
S1="{$BASE, \"context_mode\": \"gain\", \"context_consistency\": 0.0}"
mkdir -p results/world results/gate
echo "$(date '+%F %T') d326 starting"
# the d325 seed-370 trace (diagnosis only) runs as one of the 8 processes
$PY ../d325_stage2_physical/trace370.py 370 ../d325_stage2_physical/trace/trace_370.json > ../d325_stage2_physical/trace/trace_370.log 2>&1 &
todo=()
for K in 8 4 3 2; do for s in 105 106 107 108; do todo+=("S1|$K|$s" "CTRL|$K|$s"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r arm K s <<< "$j"
  if [ "$arm" = S1 ]; then js="$S1"; else js="$CTRL"; fi
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY context_world_k.py $s $K results/world/${arm}_K${K}_$s.json 96 "$js" > results/world/${arm}_K${K}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') K-context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"S1\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, $BASE, \"context_mode\": \"gain\", \"context_consistency\": 0.0}}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs S1 --parts life,controls --seeds 101,102,103,104 --workers 8 --out results/gate
$PY ../../run_experiments.py --config-json "$CJ" --score --configs S1 --seeds 101,102,103,104 --out results/gate
echo "$(date '+%F %T') d326 finished"
