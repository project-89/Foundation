#!/bin/bash
# d345b (DESIGN 11.117): development, no claim. The fold arms on the K-context world under the active-set simulation.
# Jobs from jobs_d345b.txt: "ARM|K|REGISTERS|BANK|PER_COMBO|SEEDS". Worker cap from the cap file (raised as d345a's
# traces finish; trace_k.py workers are not counted by busy()).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d345}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-3}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
FB="$(echo "$X" | sed 's/"gain_rule": "distance"/"gain_rule": "bar"/'), \"row_rule\": \"delta\""
M='"merge": true, "merge_context": false, "merge_rows": "sum"'
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld
echo "$(date '+%F %T') d345b starting"
while IFS='|' read -r ARM K R B P SEEDS; do
  [ -z "$K" ] && continue
  case $ARM in FB) E="$FB";; FBM) E="$FB, $M";; FGM) E="$X, $M";; esac
  for s in $SEEDS; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $KW $s $K results/kworld/${ARM}_R${R}_K${K}_$s.json $P "{$BASE, $E, \"registers\": $R, \"bank\": $B}" > results/kworld/${ARM}_R${R}_K${K}_$s.log 2>&1 &
    sleep 2
  done
done < jobs_d345b.txt
wait
echo "$(date '+%F %T') d345b finished"
