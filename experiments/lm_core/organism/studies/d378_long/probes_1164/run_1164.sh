#!/bin/bash
# DESIGN 11.164: the re-screen of XPSR (X1 + POOL + write_gate "bells" + gate_sharpness 4 + recency_break "clip" +
# drift_step "rate") from the snapshot run-93e686910, the exact kernel, the noise thread (bit-identical). The four runs
# that failed under the explicit step first, then the rest. Starts each job when my organism processes (the Gate's
# pool counted as 2) are under 8; the Gate waits for two free lanes.
SNAP=/Users/parzival/workspace/foundation-runs/run-93e686910
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
slot() { until [ "$(mine)" -lt "${1:-8}" ]; do sleep 30; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$ST/d377_exact_claims/decision_d377.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
XPSR="$BASE, $EXTRA, $POOL, \"write_gate\": \"bells\", \"gate_sharpness\": 4.0, \"recency_break\": \"clip\", \"drift_step\": \"rate\""
echo "$(date '+%T') 11.164 starting: {$XPSR}"
cd $ST/d377_exact_claims
hist() {  # DEPTH SEED
  slot; echo "$(date '+%T') H$1 $2"
  ( $PY ../d369_history/history_world.py $2 8 $1 $OUT/XPSR_H$1_$2.json 384 "{$XPSR, \"registers\": 64, \"bank\": 384}" > $OUT/XPSR_H$1_$2.log 2>&1; echo "$(date '+%T') H$1 $2 done: $(grep -E '^eval' $OUT/XPSR_H$1_$2.log | cut -c1-80)" ) &
  sleep 20
}
long() {  # SEED (DEPTH 16, full training, through run_probe.py for the trace and the counters)
  slot; echo "$(date '+%T') L16 $1"
  ( $PY -u $OUT/../p1156/run_probe.py $ST $OUT/XPSR_L16_$1.stats.json $1 16 $OUT/XPSR_L16_$1.json 384 "{$XPSR, \"registers\": 64, \"bank\": 384}" > $OUT/XPSR_L16_$1.log 2>&1; echo "$(date '+%T') L16 $1 done: $(grep -E '^eval' $OUT/XPSR_L16_$1.log | cut -c1-80)" ) &
  sleep 20
}
kworld() {  # K SEED
  slot; echo "$(date '+%T') K$1 $2"
  if [ "$1" = 32 ]; then RB='"registers": 128, "bank": 768'; PC=512; else RB='"registers": 64, "bank": 384'; PC=384; fi
  ( $PY ../d326_context_scale/context_world_k.py $2 $1 $OUT/XPSR_K$1_$2.json $PC "{$XPSR, $RB}" > $OUT/XPSR_K$1_$2.log 2>&1; echo "$(date '+%T') K$1 $2 done" ) &
  sleep 20
}
hist 4 108; hist 4 106; long 107; kworld 32 105
for s in 106 107 108; do kworld 32 $s; done
long 105; long 106
for s in 105 107; do hist 4 $s; done
for d in 2 6 8; do for s in 105 106 107 108; do hist $d $s; done; done
for s in 105 106 107 108; do kworld 8 $s; done
slot 7; echo "$(date '+%T') the Gate (2 workers)"
CJ=$(cat $OUT/gate.config.json)
( $PY ../../run_experiments.py --config-json "$CJ" --configs XPSR --parts life,controls --seeds 105,106,107,108 --workers 2 --out $OUT/gate > $OUT/gate.log 2>&1; $PY ../../run_experiments.py --config-json "$CJ" --score --configs XPSR --seeds 105,106,107,108 --out $OUT/gate > $OUT/gate_score.txt 2>&1; echo "$(date '+%T') the Gate done" ) &
wait
echo "$(date '+%T') 11.164 done"
