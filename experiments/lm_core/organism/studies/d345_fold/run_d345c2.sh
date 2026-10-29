#!/bin/bash
# d345c amendment (DESIGN 11.117): development, no claim. FG with answer rewrites recorded (2 workers).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results_d345c
run() { $PY diag_k.py $2 $3 results_d345c/$1 $4 "$5" > results_d345c/$1.log 2>&1; }
echo "$(date '+%F %T') d345c2 starting"
run FG_K32_106 106 32 128 "{$BASE, $X, \"registers\": 128, \"bank\": 768}" &
run FG_K8_105 105 8 384 "{$BASE, $X, \"registers\": 64, \"bank\": 384}" &
wait
echo "$(date '+%F %T') d345c2 finished"
