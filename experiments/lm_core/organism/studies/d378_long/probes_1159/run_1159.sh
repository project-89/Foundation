#!/bin/bash
# DESIGN 11.159: the guard screen for XPB (X1 + POOL + write_gate "bells") on d376's protocol, development seeds
# 105-108, the exact kernel; from the snapshot SNAP. The history world first (DEPTH 6 and 8, then 2 and 4), at most 8
# of my organism processes machine-wide; each start also waits while another session's ffmpeg runs with load >= 20.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ] && { ! pgrep -x ffmpeg >/dev/null || [ "$(sysctl -n vm.loadavg | awk '{print int($2)}')" -lt 20 ]; }; do sleep 30; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPB="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\""
echo "$(date '+%T') 11.159 starting: {$XPB}"
cd $ST/d377_exact_claims
for d in 6 8 2 4; do for s in 105 106 107 108; do
  slot; echo "$(date '+%T') H$d $s"
  ( $PY ../d369_history/history_world.py $s 8 $d $OUT/XPB_H${d}_$s.json 384 "{$XPB, \"registers\": 64, \"bank\": 384}" > $OUT/XPB_H${d}_$s.log 2>&1; echo "$(date '+%T') H$d $s done: $(grep -E '^eval|target' $OUT/XPB_H${d}_$s.log | tail -1 | cut -c1-80)" ) &
  sleep 20
done; done
wait
echo "$(date '+%T') 11.159 history done"
