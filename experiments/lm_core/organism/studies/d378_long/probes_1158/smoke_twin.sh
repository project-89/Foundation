#!/bin/bash
# 11.158 twin (options off) and smoke (write_gate "bells", gate_sharpness 4, seed 105, PER_COMBO 12, the worktree).
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
W=/Users/parzival/workspace/foundation-organism/experiments
O=$W/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.158 twin+smoke starting"
gate_slot; echo "$(date '+%T') twin suite"
(cd $W && /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $OUT/twin_1158.log 2>&1; echo "$(date '+%T') twin done: $(tail -1 $OUT/twin_1158.log)") &
sleep 40; gate_slot; echo "$(date '+%T') smoke (bells, sharpness 4, PC 12)"
($PY -u $OUT/../p1156/run_probe.py $O $OUT/smoke_sharp.stats.json 105 16 $OUT/smoke_sharp.json 12 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"bells\", \"gate_sharpness\": 4.0, $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/smoke_sharp.log 2>&1; echo "$(date '+%T') smoke done: $(grep -E '^eval' $OUT/smoke_sharp.log | cut -c1-70)") &
wait
echo "$(date '+%T') 11.158 twin+smoke done"
