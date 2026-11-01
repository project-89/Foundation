#!/bin/bash
# 11.164: replay XPSR's DEPTH 16 seed 105 to just past the start of its late cascade, saving the organism before it,
# from run-93e686910 exactly as run_1164.sh ran it (via probe_trace2's world), each home checked against the run's trace.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=/Users/parzival/workspace/foundation-runs/run-93e686910/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
until [ "$(mine)" -lt 8 ]; do sleep 30; done
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPSR="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\", \"gate_sharpness\": 4.0, \"recency_break\": \"clip\", \"drift_step\": \"rate\""
echo "$(date '+%T') replay XPSR L16 105 to its cascade"
$PY -u $OUT/l16ckpt/probe_trace.py $ST $OUT/l16ckpt $OUT/XPSR_L16_105.json.trace.npz 105 16 $OUT/l16ckpt/replay.json 384 "{$XPSR, \"registers\": 64, \"bank\": 384}" > $OUT/l16ckpt/replay.log 2>&1
echo "$(date '+%T') replay done: $(tail -1 $OUT/l16ckpt/replay.log | cut -c1-120)"
