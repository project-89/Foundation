#!/bin/bash
# DESIGN 11.155 development probes (no claim): the gate's physical form. DEPTH 16, the long world, X1 + POOL +
# write_gate "bells", PER_COMBO 96, probe_trace2, seeds 105 (B1) and 106 (B2), from the snapshot SNAP; the machine kept
# at <= 8 organism processes.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u (probe_trace|probe_trace2)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
d377v() { pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l; }
gate_slot() { until [ $(( $(d377v) + $(mine) )) -lt 8 ] && [ "$(mine)" -lt 4 ]; do sleep 20; done; }   # d377's Gate pool (cap 4) is invisible
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.155 starting"
run() {  # NAME SEED
  gate_slot; echo "$(date '+%T') $1 (seed $2)"
  (cd $O/d378_long && $PY -u probe_trace2.py $2 16 $OUT/$1.json 96 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"bells\", $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/$1.log 2>&1)
  echo "$(date '+%T') $1 done: $(grep -E '^eval' $OUT/$1.log | cut -c1-70)"
}
run bells_d16_105 105 & sleep 30; run bells_d16_106 106 & wait
echo "$(date '+%T') 11.155 done"
