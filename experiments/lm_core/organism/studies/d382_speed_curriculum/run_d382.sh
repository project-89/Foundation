#!/bin/bash
# DESIGN 11.167 (shorter read windows) and 11.168 (a curriculum for 32 back), from a snapshot of their commit (SNAP),
# after 11.166 has launched its last job; each job when my organism processes are under 8. The noise thread.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=${2:-$(cd "$(dirname "$0")"; pwd)}
ST=$SNAP/experiments/lm_core/organism/studies
WAITLOG=${3:-}
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 30; done; }
[ -n "$WAITLOG" ] && until grep -q "XPSR_L16_108$" "$WAITLOG" 2>/dev/null; do sleep 60; done
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPSR="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\", \"gate_sharpness\": 4.0, \"recency_break\": \"clip\", \"drift_step\": \"rate\""
TSHORT="$XPSR, \"timing\": [50, 200, 400, 800, 200, 4, 200]"
echo "$(date '+%T') d382 starting"
cd $ST/d377_exact_claims
for s in 105 106 107; do
  slot; echo "$(date '+%T') CURR 32 $s"
  ( $PY -u ../d382_speed_curriculum/curriculum_world.py $s 8 32 $OUT/CURR_D32_$s.json 96 "{$XPSR, \"registers\": 128, \"bank\": 768}" 48 > $OUT/CURR_D32_$s.log 2>&1; echo "$(date '+%T') CURR 32 $s done: $(grep -E '^eval' $OUT/CURR_D32_$s.log | cut -c1-80)" ) &
  sleep 20
done
for d in 4 8; do for s in 105 106 107 108; do
  slot; echo "$(date '+%T') TSHORT H$d $s"
  ( $PY ../d369_history/history_world.py $s 8 $d $OUT/TSHORT_H${d}_$s.json 384 "{$TSHORT, \"registers\": 64, \"bank\": 384}" > $OUT/TSHORT_H${d}_$s.log 2>&1; echo "$(date '+%T') TSHORT H$d $s done: $(grep -E '^eval' $OUT/TSHORT_H${d}_$s.log | cut -c1-80)" ) &
  sleep 20
done; done
wait
echo "$(date '+%T') d382 done"
