#!/bin/bash
# DESIGN 11.158 (c): S1's configuration (gate_sharpness 4, DEPTH 32) on seeds 106 and 107, from run-43565183e via
# run_probe.py, with the noise thread (bit-identical).
SNAP=/Users/parzival/workspace/foundation-runs/run-43565183e
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') 11.158c starting"
for s in 106 107; do
  until [ "$(mine)" -lt 7 ]; do sleep 15; done          # keep one lane for the lock-in's tests
  echo "$(date '+%T') sharp_d32_$s"
  ($PY -u $OUT/../p1156/run_probe.py $O $OUT/sharp_d32_$s.stats.json $s 32 $OUT/sharp_d32_$s.json 96 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"bells\", \"gate_sharpness\": 4.0, $POOL, \"registers\": 128, \"bank\": 768}" > $OUT/sharp_d32_$s.log 2>&1; echo "$(date '+%T') sharp_d32_$s done: $(grep -E '^eval' $OUT/sharp_d32_$s.log | cut -c1-70)") &
  sleep 20
done
wait
echo "$(date '+%T') 11.158c done"
