#!/bin/bash
# DESIGN 11.152 development probes (no claim), from the snapshot SNAP, exact kernel, PER_COMBO 96, seed 105 (Gate lives
# 106-108). Runs beside 11.150 now; cap-d377 5 meanwhile; the machine kept at <= 8 organism processes. Two lanes:
#  A: twin suite (11.152's options off = as built); P1 DEPTH 16 long world X1 + POOL (no gate; probe_trace2);
#     P3 DEPTH 8 d369 world X1 + POOL (no gate)
#  B: P2 DEPTH 16 X1 + gate + POOL (probe_trace2); the recency fix (recency_break clip) on the Gate lives X2-106,
#     X1-108, X1-107 (r5_routes.py: routes of the revised cue); then the routes of X1-106 and X2-106 as built
# POOL = read_pool 2, read_floor 3, read_floor_source thermal, read_value hard, read_pool_prior 0.5. 11.150's parent driver was stopped
# (its two lanes, 58503 and 58504, run on) so that this driver alone owns cap-d377: back to 8 once no development job
# is left.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
CAP=/Users/parzival/workspace/foundation-runs/cap-d377
echo 5 > $CAP; echo "$(date '+%T') 11.152 starting; cap-d377 5"
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 15; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X1="$BASE, $EXTRA, \"recency_period\": 6"
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0'
G='"write_gate": "successor"'
CLIP='"recency_break": "clip"'
lane_a() {
  gate_slot; echo "$(date '+%T') A: twin suite"
  (cd /Users/parzival/workspace/foundation-organism/experiments && /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $OUT/twin_pool.log 2>&1)
  echo "$(date '+%T') A: twin (11.152 options off): $(tail -1 $OUT/twin_pool.log)"
  gate_slot; echo "$(date '+%T') A: P1 pool_x1_d16"
  (cd $O/d378_long && $PY -u probe_trace2.py 105 16 $OUT/pool_x1_d16.json 96 "{$X1, $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/pool_x1_d16.log 2>&1)
  echo "$(date '+%T') A: P1 done: $(grep -E '^eval' $OUT/pool_x1_d16.log | cut -c1-70)"
  gate_slot; echo "$(date '+%T') A: P3 pool_x1_d8"
  (cd $O/d369_history && $PY -u history_world.py 105 8 8 $OUT/pool_x1_d8.json 96 "{$X1, $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/pool_x1_d8.log 2>&1)
  echo "$(date '+%T') A: P3 done: $(grep -E '^eval' $OUT/pool_x1_d8.log | cut -c1-70)"
}
lane_b() {
  sleep 30; gate_slot; echo "$(date '+%T') B: P2 pool_wg_d16"
  (cd $O/d378_long && $PY -u probe_trace2.py 105 16 $OUT/pool_wg_d16.json 96 "{$X1, $G, $POOL, \"registers\": 64, \"bank\": 384}" > $OUT/pool_wg_d16.log 2>&1)
  echo "$(date '+%T') B: P2 done: $(grep -E '^eval' $OUT/pool_wg_d16.log | cut -c1-70)"
  for job in "X2c 106 {$CORE, $CTX, $X1, $G, $CLIP}" "X1c 108 {$CORE, $CTX, $X1, $CLIP}" "X1c 107 {$CORE, $CTX, $X1, $CLIP}" \
             "X1 106 {$CORE, $CTX, $X1}" "X2 106 {$CORE, $CTX, $X1, $G}"; do
    set -- $job; name=$1; seed=$2; shift 2; cfg="$*"
    gate_slot
    (cd $O/d379_write_gate && $PY -u probes/r5_routes.py $seed $OUT/routes_${name}_$seed.json "$cfg" > $OUT/routes_${name}_$seed.log 2>&1)
    echo "$(date '+%T') B: routes $name $seed: $(tail -1 $OUT/routes_${name}_$seed.log | cut -c1-260)"
  done
}
lane_a & lane_b & wait
echo "$(date '+%T') 11.152 lanes done; waiting for every development job (11.150's lanes too) before cap-d377 8"
dev() { echo $(( $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
until [ "$(dev)" -eq 0 ] && ! ps -p 58503,58504 > /dev/null 2>&1; do sleep 30; done
echo 8 > $CAP; echo "$(date '+%T') 11.152 done; cap-d377 8"
