#!/bin/bash
# d351b (DESIGN 11.123 addendum): the claim-bell strength sweep, development; no claim. FS9R + claim_bells 0.15 and
# 0.2 on the transfer world (K = 8, 384 per trained combination), PARTITION same, seeds 105-108. Cap in $CAPF.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d351b}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-2}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results_sweep
echo "$(date '+%F %T') d351b starting"
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $TW $s 8 results_sweep/${arm}_same_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" same > results_sweep/${arm}_same_$s.log 2>&1 &
  echo "$(date '+%F %T') started $arm same $s"; sleep 2
done < arms_sweep.txt; done
wait
echo "$(date '+%F %T') d351b finished"
touch /Users/parzival/workspace/foundation-runs/d351b.done
