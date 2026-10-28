#!/bin/bash
# d345a (DESIGN 11.117): development, no claim. Traces of the K-context world with FG, 384 per combination:
# K = 32 (128 registers, bank 768) seed 105 exact, seeds 105 and 106 active-set; K = 16 and K = 8 (64, 384) seed 105
# active-set. Five workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results
echo "$(date '+%F %T') d345a starting"
run() {   # tag sparse K registers bank seed
  local env="ORGANISM_SPARSE=0"; [ "$2" = 1 ] && env="ORGANISM_SPARSE=reduced"
  env $env $PY trace_k.py $6 $3 results/$1 384 "{$BASE, $X, \"registers\": $4, \"bank\": $5}" > results/$1.log 2>&1 &
  sleep 2
}
run FG_K32_105_exact 0 32 128 768 105
run FG_K32_105 1 32 128 768 105
run FG_K32_106 1 32 128 768 106
run FG_K16_105 1 16 64 384 105
run FG_K8_105 1 8 64 384 105
wait
echo "$(date '+%F %T') d345a finished"
