#!/bin/bash
# DESIGN 11.152 (c), development, no claim: P1 at 128 registers (11.152 (b)'s rule: P1 ended with 63 of 64 slots in use
# and recruit_none 61). DEPTH 16, the long world, X1 + POOL without the gate, seed 105, PER_COMBO 96, bank 768,
# probe_trace2, from the snapshot SNAP; the machine kept at <= 8 organism processes.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.152c starting"
gate_slot; echo "$(date '+%T') P1b pool_x1_d16_r128"
(cd $O/d378_long && $PY -u probe_trace2.py 105 16 $OUT/pool_x1_d16_r128.json 96 "{$BASE, $EXTRA, \"recency_period\": 6, $POOL, \"registers\": 128, \"bank\": 768}" > $OUT/pool_x1_d16_r128.log 2>&1)
echo "$(date '+%T') P1b done: $(grep -E '^eval' $OUT/pool_x1_d16_r128.log | cut -c1-70)"
