#!/bin/bash
# 11.155 (c): replay B8 to just past its collapse, saving the organism before it (ckpt/probe_trace.py), from B8's
# snapshot run-a1c74ae88, when a lane is free. The noise thread is bit-identical; each home is checked against B8's.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
SNAP=/Users/parzival/workspace/foundation-runs/run-a1c74ae88
O=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
until [ "$(mine)" -lt 8 ]; do sleep 20; done
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
echo "$(date '+%T') replay B8 to its collapse"
$PY -u $OUT/ckpt/probe_trace.py $O $OUT/ckpt $OUT/bells_d16_107_full.json.trace.npz 107 16 $OUT/ckpt/replay.json 384 "{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"bells\", $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/ckpt/replay.log 2>&1
echo "$(date '+%T') replay B8 done: $(tail -1 $OUT/ckpt/replay.log | cut -c1-120)"
