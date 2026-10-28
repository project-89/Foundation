#!/bin/bash
# d340 (DESIGN 11.115): development, no claim. Does the active-set simulation (ORGANISM_SPARSE=reduced) reproduce FG's
# development results? FG under "reduced" (FGsr) on d335's FG workloads: the K-context world K = 8, 384 per
# combination, seeds 105, 106, 111, 112; stage 2's own world, seeds 105-108; the Gate, seeds 101-104 (life, controls).
# Compared with d335's exact FG by check_d340.py. Worker cap as d335 (cap file).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world|run_experiments' | wc -l | tr -d ' '; }
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld results/world results/gate
echo "$(date '+%F %T') d340 starting (ORGANISM_SPARSE=$ORGANISM_SPARSE): {$BASE, $X}"
for s in 111 112 105 106; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 8 results/kworld/FGsr_K8_$s.json 384 "{$BASE, $X}" > results/kworld/FGsr_K8_$s.log 2>&1 &
  sleep 2
done
for s in 105 106 107 108; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $W $s 5.0 results/world/FGsr_$s.json -0.3 192 0.0 "{$BASE, $X}" > results/world/FGsr_$s.log 2>&1 &
  sleep 2
done
wait
echo "$(date '+%F %T') worlds done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"FGsr\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $X}}"
echo "$CJ" > results/gate.config.json
while [ "$(busy)" -ge 3 ]; do sleep 10; done
$PY ../../run_experiments.py --config-json "$CJ" --configs FGsr --parts life,controls --seeds 101,102,103,104 --workers 4 --out results/gate
$PY ../../run_experiments.py --config-json "$CJ" --score --configs FGsr --seeds 101,102,103,104 --out results/gate
$PY check_d340.py results
echo "$(date '+%F %T') d340 finished"
