#!/bin/bash
# d379 (DESIGN 11.147): the learned write gate through d376's battery, a development screen on the EXACT kernel
# (ORGANISM_SPARSE=0), dev seeds 105-108. X2 = d376's X1 (FS4RXOST + recency_period 6) + write_gate "successor"
# (succ_rate 0.2, write_floor 0). X1's runs are d376's (studies/d376_recency/results: the same seeds, worlds and budgets;
# the organism code since d376's snapshot changes nothing with the new options off: d376_recency/probes/bitid_x1.txt).
# Run from a git-archive snapshot. Machine-wide cap from the file $CAPF (default 8 organism processes). The Gate first
# (life and controls, workers = cap), then the queue, longest first. judge_d379.py reads results/ and d376's results.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d379}
SEEDS="105 106 107 108"
HW=../d369_history/history_world.py
KW=../d326_context_scale/context_world_k.py
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { pgrep -f "^$PY (\.\./d369_history/history_world|\.\./d326_context_scale/context_world_k)\.py" | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 15; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X2="$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\""
mkdir -p results/gate
echo "$(date '+%F %T') d379 starting (cap $(cap)); the Gate first"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0'   # d368's Gate config (run_d368.sh), as d376
CJ="{\"X2\": {$CORE, $CTX, $X2}}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs X2 --parts life,controls --seeds ${SEEDS// /,} \
  --workers "$(cap)" --out results/gate > results/gate.log 2>&1
for c in X2; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds ${SEEDS// /,} --out results/gate; done > results/gate_score.txt 2>&1
echo "$(date '+%F %T') the Gate done: $(grep -c 'PASSES (all seeds)' results/gate_score.txt) of 5 rungs pass on every seed"
run() {  # KIND SEED : one X2 job in the background, after a free slot
  local kind=$1 s=$2 out=results/X2_$1_$2.json
  [ -f "$out" ] && return
  slot
  case $kind in
    H*) $PY $HW $s 8 ${kind#H} $out 384 "{$X2, \"registers\": 64, \"bank\": 384}" > ${out%.json}.log 2>&1 & ;;
    K32) $PY $KW $s 32 $out 512 "{$X2, \"registers\": 128, \"bank\": 768}" > ${out%.json}.log 2>&1 & ;;
    K8) $PY $KW $s 8 $out 384 "{$X2, \"registers\": 64, \"bank\": 384}" > ${out%.json}.log 2>&1 & ;;
  esac
  echo "$(date '+%F %T') started X2 $kind $s"
  sleep 3
}
for s in $SEEDS; do run K32 $s; done
for s in $SEEDS; do run H8 $s; done
for s in $SEEDS; do run H6 $s; done
for s in $SEEDS; do run H4 $s; done
for s in $SEEDS; do run H2 $s; done
for s in $SEEDS; do run K8 $s; done
wait
echo "$(date '+%F %T') queue done"
$PY judge_d379.py results ../d376_recency/results > results/judge_d379.txt 2>&1
echo "$(date '+%F %T') d379 finished: $(tail -1 results/judge_d379.txt)"
