#!/bin/bash
# 11.162 twin (options off) and smoke (bell_omega with band 0 a quarter turn per presentation, gate_phase, write_gate
# "bells", X1 + POOL, DEPTH 32, seed 105, PER_COMBO 12, 128 registers; the worktree), each when a lane is free.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
W=/Users/parzival/workspace/foundation-organism/experiments
O=$W/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.162 smoke+twin starting"
slot; echo "$(date '+%T') twin suite"
(cd $W && /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $OUT/twin_1162.log 2>&1; echo "$(date '+%T') twin done: $(tail -1 $OUT/twin_1162.log)") &
sleep 40; slot; echo "$(date '+%T') smoke (phase-told gate, DEPTH 32, PC 12)"
($PY -u $OUT/../p1156/run_probe.py $O $OUT/smoke_phase.stats.json 105 32 $OUT/smoke_phase.json 12 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"bells\", \"bell_omega\": [0.0952, 0.0, 0.0, 0.0, 0.0, 0.0], \"gate_phase\": true, $POOL, \"registers\": 128, \"bank\": 768}" > $OUT/smoke_phase.log 2>&1; echo "$(date '+%T') smoke done: $(grep -E '^eval' $OUT/smoke_phase.log | cut -c1-70)") &
wait
echo "$(date '+%T') 11.162 smoke+twin done"
