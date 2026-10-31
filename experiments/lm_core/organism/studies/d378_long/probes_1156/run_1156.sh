#!/bin/bash
# DESIGN 11.156 development probes (no claim): the failure's place judged apart from the row. DEPTH 16, the long world,
# X1 + successor gate + POOL + place_judge "answer", seed 105: J1 PER_COMBO 96, J2 PER_COMBO 384; probe_trace2 from the
# snapshot SNAP. Mine at most 4; with d377's visible jobs at most 8 (its Gate pool, cap 4, is invisible).
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
d377v() { pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l; }
gate_slot() { until [ $(( $(d377v) + $(mine) )) -lt 8 ] && [ "$(mine)" -lt 4 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.156 starting"
run() {  # NAME PER_COMBO
  gate_slot; echo "$(date '+%T') $1 (PER_COMBO $2)"
  ($PY -u $OUT/run_probe.py $O $OUT/$1.stats.json 105 16 $OUT/$1.json $2 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\", $POOL, \"place_judge\": \"answer\", \"registers\": 64, \"bank\": 384}" > $OUT/$1.log 2>&1)
  echo "$(date '+%T') $1 done: $(grep -E '^eval' $OUT/$1.log | cut -c1-70)"
}
run judge_d16_105 96 & sleep 30; run judge_d16_105_full 384 & wait
echo "$(date '+%T') 11.156 done"
