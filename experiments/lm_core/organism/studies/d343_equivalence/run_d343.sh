#!/bin/bash
# d343 (DESIGN 11.116): development, no claim. A matched-control equivalence test of the active-set simulation on seeds
# FG has not run: FG exact (noise tag 0), FG exact with another noise stream (FGx1, noise tag 1: the same body and world
# sequence, different internal noise) and FG under ORGANISM_SPARSE=reduced (FGsr). The K-context world, K = 8, 384 per
# combination, seeds 109-112; stage 2's own world, 192 per combination, seeds 109-112. Then check_d343.py. Worker cap
# as d335 (cap file).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld results/world
echo "$(date '+%F %T') d343 starting"
launch() {   # arm sparse tag kind seed
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  local env=""; [ "$2" = 1 ] && env="ORGANISM_SPARSE=reduced"
  if [ "$4" = K ]; then
    env $env $PY $KW $5 8 results/kworld/$1_K8_$5.json 384 "{$BASE, $X, \"noise_tag\": $3}" > results/kworld/$1_K8_$5.log 2>&1 &
  else
    env $env $PY $W $5 5.0 results/world/$1_$5.json -0.3 192 0.0 "{$BASE, $X, \"noise_tag\": $3}" > results/world/$1_$5.log 2>&1 &
  fi
  sleep 2
}
for s in 109 110 111 112; do launch FG 0 0 K $s; launch FGx1 0 1 K $s; launch FGsr 1 0 K $s; done
for s in 109 110 111 112; do launch FG 0 0 W $s; launch FGx1 0 1 W $s; launch FGsr 1 0 W $s; done
wait
$PY check_d343.py results
echo "$(date '+%F %T') d343 finished"
