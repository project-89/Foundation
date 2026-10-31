#!/bin/bash
# DESIGN 11.153 development probes (no claim): the night's winning reading on more seeds, at the full training and at
# DEPTH 32. From the snapshot SNAP, exact kernel, the long world; READ is the reading's options (a JSON fragment, e.g.
# '"read_floor": 3.0' for S1's form), added to X1 + the write gate. Three lanes beside d377 (cap-d377 5, owned by 11.152's
# driver, which restores 8 once no development job is left); the machine kept at <= 8 organism processes:
#  A: DEPTH 16, PER_COMBO 96, seeds 106 then 108 (probe_trace2)
#  B: DEPTH 16, PER_COMBO 96, seed 107 (probe_trace2); then DEPTH 32, 128 registers, bank 768, seed 105 (probe_trace2)
#  C: DEPTH 16, PER_COMBO 384 (the full training), seed 105 (probe_trace2)
SNAP=$1; READ=$2; TAG=$3
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
W="$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\", $READ"
run() {  # NAME SEED DEPTH PER_COMBO REGISTERS BANK
  gate_slot; echo "$(date '+%T') $1 (seed $2, DEPTH $3, PER_COMBO $4, registers $5)"
  (cd $O/d378_long && $PY -u probe_trace2.py $2 $3 $OUT/$1.json $4 "{$W, \"registers\": $5, \"bank\": $6}" > $OUT/$1.log 2>&1)
  echo "$(date '+%T') $1 done: $(grep -E '^eval' $OUT/$1.log | cut -c1-70)"
}
echo "$(date '+%T') 11.153 starting: $TAG {$READ}"
lane_a() { run ${TAG}_d16_106 106 16 96 64 384; run ${TAG}_d16_108 108 16 96 64 384; }
lane_b() { sleep 20; run ${TAG}_d16_107 107 16 96 64 384; run ${TAG}_d32_105 105 32 96 128 768; }
lane_c() { sleep 40; run ${TAG}_d16_105_full 105 16 384 64 384; }
lane_a & lane_b & lane_c & wait
echo "$(date '+%T') 11.153 done"
