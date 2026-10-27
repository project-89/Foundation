#!/bin/bash
# d331 (DESIGN 11.110): stage 2 at scale, way (b) step 1, development; no claim. The hybrid d329's rule chose (HA if
# none qualified), as is (HX) and with contrastive rows (HC), on the K-context world (d326's context_world_k.py, 96
# pairs per combination), K = 8, 4, 3, 2, seeds 105-108, at most 8 processes (the longest first).
# usage: run_d331.sh CHOSEN_JSON
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
K_WORLD=../d326_context_scale/context_world_k.py
EXTRA=$($PY -c "
import json, sys
c = json.load(open(sys.argv[1]))
e = c['extra'] if c.get('chosen') else {'context_mode': 'gain', 'gain_split': 'crossing', 'gain_rule': 'distance', 'imprint': 'recruited', 'context_gain': 0.5, 'context_leak': 0.7, 'gain_dead': 0.4}
print(json.dumps(e)[1:-1])" "$1")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
HX="{$BASE, $EXTRA}"
HC="{$BASE, $EXTRA, \"row_rule\": \"contrastive\"}"
mkdir -p results/world
echo "$(date '+%F %T') d331 starting: HX = $HX"
todo=()
for K in 8 4 3 2; do for s in 105 106 107 108; do todo+=("HX|$K|$s" "HC|$K|$s"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r arm K s <<< "$j"
  if [ "$arm" = HX ]; then js="$HX"; else js="$HC"; fi
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY $K_WORLD $s $K results/world/${arm}_K${K}_$s.json 96 "$js" > results/world/${arm}_K${K}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') d331 finished"
