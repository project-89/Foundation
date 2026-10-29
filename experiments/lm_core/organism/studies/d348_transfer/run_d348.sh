#!/bin/bash
# d348 (DESIGN 11.120): the transfer test's baseline, development; no claim. transfer_world.py at K = 8 (64 registers,
# bank 384, 384 pairs per trained combination), PARTITION same and other, seeds 105-108, arms in arms.txt (FG, the
# closed stage-2 organism; FS9R, the sibling search with the recency guard). Then judge_d348.py (the rule, 11.120).
# Worker cap: the number in $CAPF (default 2), counted over this script's own children.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d348}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-2}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results
echo "$(date '+%F %T') d348 starting"
for s in 105 106 107 108; do for p in same other; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY transfer_world.py $s 8 results/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > results/${arm}_${p}_$s.log 2>&1 &
  echo "$(date '+%F %T') started $arm $p $s"; sleep 2
done < arms.txt; done; done
wait
echo "== the rule (DESIGN 11.120)"
$PY judge_d348.py results
echo "$(date '+%F %T') d348 finished"
