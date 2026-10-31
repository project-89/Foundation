#!/bin/bash
# DESIGN 11.152 (b), development, no claim; from the snapshot SNAP, exact kernel. One lane beside 11.152's two (the
# workflow's synthesis order): P2r DEPTH 16 long world X1 + gate + POOL + row_rpe (probe_trace2); then 11.150's R5
# fragility lives (seed 106, X1 and X2, native noise tags 10, 20, 30; their lane was stopped before they ran).
# The machine kept at <= 8 organism processes; cap-d377 is owned by 11.152's driver.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
O=$SNAP/experiments/lm_core/organism/studies
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) \
  + $(pgrep -f "^$PY -u (probe_trace|probe_trace2|history_world|probes/r5_fragility|probes/r5_routes)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
gate_slot() { until [ "$(total)" -lt 8 ]; do sleep 20; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X1="$BASE, $EXTRA, \"recency_period\": 6"
POOL='"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.5'
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0'
G='"write_gate": "successor"'
echo "$(date '+%T') 11.152b starting"
sleep 45; gate_slot; echo "$(date '+%T') P2r rpe_pool_wg_d16"
(cd $O/d378_long && $PY -u probe_trace2.py 105 16 $OUT/rpe_pool_wg_d16.json 96 "{$X1, $G, $POOL, \"row_rpe\": true, \"registers\": 64, \"bank\": 384}" > $OUT/rpe_pool_wg_d16.log 2>&1)
echo "$(date '+%T') P2r done: $(grep -E '^eval' $OUT/rpe_pool_wg_d16.log | cut -c1-70)"
for arm in X1 X2; do for tag in 10 20 30; do
  [ $arm = X1 ] && cfg="{$CORE, $CTX, $X1}" || cfg="{$CORE, $CTX, $X1, $G}"
  gate_slot
  (cd $O/d379_write_gate && $PY -u probes/r5_fragility.py 106 $tag $OUT/r5_${arm}_t$tag.json "$cfg" > $OUT/r5_${arm}_t$tag.log 2>&1)
  echo "$(date '+%T') R5 $arm tag $tag: $(tail -1 $OUT/r5_${arm}_t$tag.log | cut -c1-200)"
done; done
echo "$(date '+%T') 11.152b done"
