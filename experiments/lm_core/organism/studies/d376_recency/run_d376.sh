#!/bin/bash
# d376 (DESIGN 11.146): the recency window in the cue's own time, a development screen on the EXACT kernel
# (ORGANISM_SPARSE=0), dev seeds 105-108. X0 = d367's organism (FS4RXOST) as built; X1 = X0 + recency_period 6.
# Run from a git-archive snapshot. Machine-wide cap from the file $CAPF (default 8 organism processes).
# Results in results/ (copied back to the repository after the run). judge_d376.py reads them.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d376}
SEEDS="105 106 107 108"
HW=../d369_history/history_world.py
KW=../d326_context_scale/context_world_k.py
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { pgrep -f "^$PY (history_world|\.\./d369_history/history_world|\.\./d326_context_scale/context_world_k)\.py" | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 15; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X0="$BASE, $EXTRA"
X1="$BASE, $EXTRA, \"recency_period\": 6"
mkdir -p results/gate
run() {  # ARM KIND SEED : one job in the background, after a free slot
  local arm=$1 kind=$2 s=$3 x out
  [ "$arm" = X0 ] && x=$X0 || x=$X1
  out=results/${arm}_${kind}_$s.json
  [ -f "$out" ] && return
  slot
  case $kind in
    H*) $PY $HW $s 8 ${kind#H} $out 384 "{$x, \"registers\": 64, \"bank\": 384}" > ${out%.json}.log 2>&1 & ;;
    K32) $PY $KW $s 32 $out 512 "{$x, \"registers\": 128, \"bank\": 768}" > ${out%.json}.log 2>&1 & ;;
    K8) $PY $KW $s 8 $out 384 "{$x, \"registers\": 64, \"bank\": 384}" > ${out%.json}.log 2>&1 & ;;
  esac
  echo "$(date '+%F %T') started $arm $kind $s"
  sleep 3
}
echo "$(date '+%F %T') d376 starting (cap $(cap))"
for s in $SEEDS; do run X1 H6 $s; done
for s in $SEEDS; do run X1 K32 $s; run X0 K32 $s; done
for s in $SEEDS; do run X1 H8 $s; run X0 H8 $s; done
for s in $SEEDS; do run X1 H4 $s; run X0 H4 $s; done
for s in $SEEDS; do run X1 H2 $s; run X0 H2 $s; done
for s in $SEEDS; do run X1 K8 $s; run X0 K8 $s; done
for s in $SEEDS; do [ -f results/X0_H6_$s.json ] || echo "$(date '+%F %T') X0 H6 $s: from 11.144's probe (copied in when done)"; done
wait
echo "$(date '+%F %T') queue done; the Gate"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0'   # d368's Gate config (run_d368.sh)
CJ="{\"X0\": {$CORE, $CTX, $X0}, \"X1\": {$CORE, $CTX, $X1}}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs X0,X1 --parts life,controls --seeds ${SEEDS// /,} \
  --workers "$(cap)" --out results/gate > results/gate.log 2>&1
for c in X0 X1; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds ${SEEDS// /,} --out results/gate; done > results/gate_score.txt 2>&1
echo "$(date '+%F %T') d376 finished"
