#!/bin/bash
# DESIGN 11.156 (b): the cascade's channel. P2's configuration (scaffold gate + POOL, seed 105, PER_COMBO 96) with one
# change each: D1 mouth_avoid 0; D2 evidence_address "routed". From the snapshot SNAP through run_probe.py. Each starts
# when mine < 6 and no ffmpeg is running (another session's renders) or the 1-minute load is under 20.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
slot() { until [ "$(mine)" -lt 6 ] && { ! pgrep -x ffmpeg >/dev/null || [ "$(sysctl -n vm.loadavg | awk '{print int($2)}')" -lt 20 ]; }; do sleep 30; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.156b starting"
run() {  # NAME EXTRA_JSON_FRAGMENT
  slot; echo "$(date '+%T') $1 ($2)"
  ($PY -u $OUT/run_probe.py $O $OUT/$1.stats.json 105 16 $OUT/$1.json 96 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\", $POOL, \"registers\": 64, \"bank\": 384, $2}" > $OUT/$1.log 2>&1)
  echo "$(date '+%T') $1 done: $(grep -E '^eval' $OUT/$1.log | cut -c1-70)"
}
run diag_noavoid '"mouth_avoid": 0.0' & sleep 45
run diag_routed '"evidence_address": "routed"' & wait
echo "$(date '+%T') 11.156b done"
