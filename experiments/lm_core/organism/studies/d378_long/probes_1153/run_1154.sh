#!/bin/bash
# DESIGN 11.154 development probes (no claim): the echo against the rows' step. Starts when 11.153's driver reports done.
# DEPTH 16, the long world, X1 + gate + POOL, seed 105, PER_COMBO 96, probe_trace2, row_rate 0.2 and 0.1 (as built 0.5),
# from the snapshot SNAP; the machine kept at <= 8 organism processes.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
until grep -q "11.153 done" $OUT/../p1153/run_1153.log 2>/dev/null; do sleep 30; done
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.154 starting"
run() {  # NAME ROW_RATE
  gate_slot; echo "$(date '+%T') $1 (row_rate $2)"
  (cd $O/d378_long && $PY -u probe_trace2.py 105 16 $OUT/$1.json 96 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\", $POOL, \"row_rate\": $2, \"registers\": 64, \"bank\": 384}" > $OUT/$1.log 2>&1)
  echo "$(date '+%T') $1 done: $(grep -E '^eval' $OUT/$1.log | cut -c1-70)"
}
run pool_wg_d16_rr02 0.2 & sleep 30; run pool_wg_d16_rr01 0.1 & wait
echo "$(date '+%T') 11.154 done"
