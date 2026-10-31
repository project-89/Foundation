#!/bin/bash
# DESIGN 11.159, second half: XPB in the K = 32 and K = 8 context worlds (d376's protocol: PER_COMBO 512 with 128
# registers, 384 with 64) and the Gate (life and controls, run_experiments with 2 workers), development seeds 105-108,
# from the snapshot SNAP. Starts each job when my organism processes (the Gate's pool counted as 2) are under 8.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
slot() { until [ "$(mine)" -lt "${1:-8}" ] && { ! pgrep -x ffmpeg >/dev/null || [ "$(sysctl -n vm.loadavg | awk '{print int($2)}')" -lt 20 ]; }; do sleep 30; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPB="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\""
echo "$(date '+%T') 11.159b starting"
cd $ST/d377_exact_claims
for s in 105 106 107 108; do
  slot; echo "$(date '+%T') K32 $s"
  ( $PY ../d326_context_scale/context_world_k.py $s 32 $OUT/XPB_K32_$s.json 512 "{$XPB, \"registers\": 128, \"bank\": 768}" > $OUT/XPB_K32_$s.log 2>&1; echo "$(date '+%T') K32 $s done" ) &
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
echo "$(date '+%T') 11.159b done"
