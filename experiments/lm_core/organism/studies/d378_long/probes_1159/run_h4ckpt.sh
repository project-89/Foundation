#!/bin/bash
# 11.159: replay XPB's DEPTH 4 seed 108 to just past its lock-in, saving the organism before it, from the snapshot
# run-c8deae831 (11.159's), exactly as run_1159.sh ran it. The noise thread is bit-identical.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=/Users/parzival/workspace/foundation-runs/run-c8deae831/experiments/lm_core/organism/studies
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPB="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\""
echo "$(date '+%T') replay H4 108 to its lock-in"
$PY -u $OUT/h4ckpt/probe_trace.py $ST $OUT/h4ckpt $OUT/XPB_H4_108.json 108 8 4 $OUT/h4ckpt/replay.json 384 "{$XPB, \"registers\": 64, \"bank\": 384}" > $OUT/h4ckpt/replay.log 2>&1
echo "$(date '+%T') replay H4 108 done: $(tail -1 $OUT/h4ckpt/replay.log | cut -c1-120)"
