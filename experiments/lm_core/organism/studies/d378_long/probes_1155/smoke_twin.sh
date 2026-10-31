#!/bin/bash
# 11.155 smoke (write_gate "bells", DEPTH 16, seed 105, PER_COMBO 12, from the worktree) and the twin suite (options off),
# each started when the machine has a lane (<= 8 organism processes).
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
W=/Users/parzival/workspace/foundation-organism/experiments
O=$W/lm_core/organism/studies
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.155 smoke+twin starting"
gate_slot; echo "$(date '+%T') smoke (bells, PC 12)"
(cd $O/d378_long && $PY -u probe_trace2.py 105 16 $OUT/smoke_bells.json 12 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"bells\", $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/smoke_bells.log 2>&1; echo "$(date '+%T') smoke done: $(grep -E '^eval' $OUT/smoke_bells.log | cut -c1-70)") &
sleep 40; gate_slot; echo "$(date '+%T') twin suite"
(cd $W && /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $OUT/twin_1155.log 2>&1; echo "$(date '+%T') twin done: $(tail -1 $OUT/twin_1155.log)") &
wait
echo "$(date '+%T') 11.155 smoke+twin done"
