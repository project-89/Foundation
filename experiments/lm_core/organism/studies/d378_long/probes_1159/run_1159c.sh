#!/bin/bash
# DESIGN 11.159 (c): the diagnostics KP (X1 + POOL) and KB (X1 + the physical gate) on seed 105 in the K = 32 world,
# then XPB in the K = 8 world (seeds 105-108) and XPB's Gate (life and controls, 2 workers), from the snapshot SNAP.
# Starts each job when my organism processes (the Gate's pool counted as 2) are under 8.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
slot() { until [ "$(mine)" -lt "${1:-8}" ] && { ! pgrep -x ffmpeg >/dev/null || [ "$(sysctl -n vm.loadavg | awk '{print int($2)}')" -lt 20 ]; }; do sleep 30; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPB="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\""
KP="$BASE, $EXTRA, $POOL"
KB="$BASE, $EXTRA, \"write_gate\": \"bells\""
echo "$(date '+%T') 11.159 (c) starting"
cd $ST/d377_exact_claims
for arm in KP KB; do
  slot; echo "$(date '+%T') $arm 105 (K = 32)"
  eval "C=\$$arm"
  ( $PY ../d326_context_scale/context_world_k.py 105 32 $OUT/${arm}_K32_105.json 512 "{$C, \"registers\": 128, \"bank\": 768}" > $OUT/${arm}_K32_105.log 2>&1; echo "$(date '+%T') $arm K32 105 done" ) &
  sleep 20
done
for s in 105 106 107 108; do
  slot; echo "$(date '+%T') K8 $s"
  ( $PY ../d326_context_scale/context_world_k.py $s 8 $OUT/XPB_K8_$s.json 384 "{$XPB, \"registers\": 64, \"bank\": 384}" > $OUT/XPB_K8_$s.log 2>&1; echo "$(date '+%T') K8 $s done" ) &
  sleep 20
done
slot 7; echo "$(date '+%T') the Gate (2 workers)"
CJ=$(cat $OUT/gate.config.json)
( cd $ST/d377_exact_claims && $PY ../../run_experiments.py --config-json "$CJ" --configs XPB --parts life,controls --seeds 105,106,107,108 --workers 2 --out $OUT/gate > $OUT/gate.log 2>&1; $PY ../../run_experiments.py --config-json "$CJ" --score --configs XPB --seeds 105,106,107,108 --out $OUT/gate > $OUT/gate_score.txt 2>&1; echo "$(date '+%T') the Gate done" ) &
wait
echo "$(date '+%T') 11.159 (c) done"
