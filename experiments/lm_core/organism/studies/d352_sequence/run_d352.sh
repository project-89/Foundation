#!/bin/bash
# d352 (DESIGN 11.124): many cues, one shared structure (sequence_world.py), development; no claim. K = 16 contexts,
# T = 6 targets, 64 registers, bank 384, target 0 first (256 pairs per context), then targets 1-5 one at a time in
# blocks of one pair per context (at most 12 blocks each, stopping at 0.9), seeds 105-108, arms.txt (FS4R with and
# without the readiness echo). Then judge_d352.py. Worker cap: the number in $CAPF (default 2).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d352}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-2}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results
echo "$(date '+%F %T') d352 starting"
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY sequence_world.py $s 16 6 results/${arm}_$s.json 256 12 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" > results/${arm}_$s.log 2>&1 &
  echo "$(date '+%F %T') started $arm $s"; sleep 2
done < arms.txt; done
wait
echo "== the rule (DESIGN 11.124)"
$PY judge_d352.py results
echo "$(date '+%F %T') d352 finished"
