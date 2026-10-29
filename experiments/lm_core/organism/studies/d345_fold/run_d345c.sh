#!/bin/bash
# d345c (DESIGN 11.117): development, no claim. Why the fold failed: diag_k.py on three lanes (3 workers).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
FB="$(echo "$X" | sed 's/"gain_rule": "distance"/"gain_rule": "bar"/'), \"row_rule\": \"delta\""
M='"merge": true, "merge_context": false, "merge_rows": "sum"'
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results_d345c
run() { $PY diag_k.py $2 $3 results_d345c/$1 $4 "$5" > results_d345c/$1.log 2>&1; }
echo "$(date '+%F %T') d345c starting"
( run FBM_K8_105 105 8 384 "{$BASE, $FB, $M, \"registers\": 64, \"bank\": 384}"
  run FB_K8_105 105 8 384 "{$BASE, $FB, \"registers\": 64, \"bank\": 384}" ) &
run FB_K8_111 111 8 384 "{$BASE, $FB, \"registers\": 64, \"bank\": 384}" &
run FB_K32_106 106 32 128 "{$BASE, $FB, \"registers\": 128, \"bank\": 768}" &
wait
echo "$(date '+%F %T') d345c finished"
