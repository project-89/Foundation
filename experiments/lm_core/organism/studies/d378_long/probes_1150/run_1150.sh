#!/bin/bash
# DESIGN 11.150 development probes (no claim), from the snapshot SNAP, exact kernel, seed 105/106. Starts when 11.149's
# slot-8 traces are done; holds cap-d377 at 6 and keeps the machine at <= 8 organism processes; two lanes:
#  A: twin suite (read_floor off = as built); S1 DEPTH 16 long world X1+gate+read_floor 3 (trace); S2 DEPTH 8 d369
#     world X1+gate+read_floor 3; then R5 fragility: the Gate's life, seed 106, X1 and X2, native noise tag 10/20/30.
#  B: S3 DEPTH 16 X1+read_floor 3 (no gate; trace); S4 DEPTH 16 X1+gate+read_floor 2 (trace).
# Then cap-d377 back to 8.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
CAP=/Users/parzival/workspace/foundation-runs/cap-d377
until grep -q "slot 8 done" $OUT/../trace/run_slot8.log 2>/dev/null; do sleep 20; done
echo 6 > $CAP; echo "$(date '+%T') 11.150 starting; cap-d377 6"
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|history_world|probes/r5_fragility)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 15; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X1="$BASE, $EXTRA, \"recency_period\": 6"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0'
G='"write_gate": "successor"'
lane_a() {
  gate_slot; echo "$(date '+%T') A: twin suite"
  (cd /Users/parzival/workspace/foundation-organism/experiments && /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $OUT/twin_floor.log 2>&1)
  echo "$(date '+%T') A: twin (read_floor off): $(tail -1 $OUT/twin_floor.log)"
  gate_slot; echo "$(date '+%T') A: S1 sq3_wg_d16"
  (cd $O/d378_long && $PY -u probe_trace.py 105 16 $OUT/sq3_wg_d16.json 96 "{$X1, $G, \"read_floor\": 3.0, \"registers\": 64, \"bank\": 384}" > $OUT/sq3_wg_d16.log 2>&1)
  echo "$(date '+%T') A: S1 done: $(grep -E '^eval' $OUT/sq3_wg_d16.log | cut -c1-70)"
  gate_slot; echo "$(date '+%T') A: S2 sq3_wg_d8"
  (cd $O/d369_history && $PY -u history_world.py 105 8 8 $OUT/sq3_wg_d8.json 96 "{$X1, $G, \"read_floor\": 3.0, \"registers\": 64, \"bank\": 384}" > $OUT/sq3_wg_d8.log 2>&1)
  echo "$(date '+%T') A: S2 done: $(grep -E '^eval' $OUT/sq3_wg_d8.log | cut -c1-70)"
  for arm in X1 X2; do for tag in 10 20 30; do
    [ $arm = X1 ] && cfg="{$CORE, $CTX, $X1}" || cfg="{$CORE, $CTX, $X1, $G}"
    gate_slot
    (cd $O/d379_write_gate && $PY -u probes/r5_fragility.py 106 $tag $OUT/r5_${arm}_t$tag.json "$cfg" > $OUT/r5_${arm}_t$tag.log 2>&1)
    echo "$(date '+%T') A: R5 $arm tag $tag: $(tail -1 $OUT/r5_${arm}_t$tag.log | cut -c1-200)"
  done; done
}
lane_b() {
  sleep 30; gate_slot; echo "$(date '+%T') B: S3 sq3_x1_d16"
  (cd $O/d378_long && $PY -u probe_trace.py 105 16 $OUT/sq3_x1_d16.json 96 "{$X1, \"read_floor\": 3.0, \"registers\": 64, \"bank\": 384}" > $OUT/sq3_x1_d16.log 2>&1)
  echo "$(date '+%T') B: S3 done: $(grep -E '^eval' $OUT/sq3_x1_d16.log | cut -c1-70)"
  gate_slot; echo "$(date '+%T') B: S4 sq2_wg_d16"
  (cd $O/d378_long && $PY -u probe_trace.py 105 16 $OUT/sq2_wg_d16.json 96 "{$X1, $G, \"read_floor\": 2.0, \"registers\": 64, \"bank\": 384}" > $OUT/sq2_wg_d16.log 2>&1)
  echo "$(date '+%T') B: S4 done: $(grep -E '^eval' $OUT/sq2_wg_d16.log | cut -c1-70)"
}
lane_a & lane_b & wait
echo 8 > $CAP; echo "$(date '+%T') 11.150 done; cap-d377 8"
