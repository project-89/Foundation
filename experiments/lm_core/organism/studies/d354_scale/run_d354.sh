#!/bin/bash
# d354 (DESIGN 11.126): transfer at scale, development; no claim. The transfer world (../d348_transfer/transfer_world.py)
# at K = 16 (64 registers, bank 384) and K = 32 (128 registers, bank 768), 384 pairs per trained combination, both
# partitions, seeds 105-108, arms.txt (the claim-bell arm and the same organism without). Then judge_d354.py.
# Worker cap in $CAPF (default 8).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d354}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results
echo "$(date '+%F %T') d354 starting"
for K in 32 16; do
  if [ $K = 32 ]; then RB='"registers": 128, "bank": 768'; else RB='"registers": 64, "bank": 384'; fi
  for s in 105 106 107 108; do for p in same other; do while IFS='|' read -r arm extra; do
    [ -z "$arm" ] && continue
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $TW $s $K results/${arm}_K${K}_${p}_$s.json 384 "{$BASE, $extra, $RB}" $p > results/${arm}_K${K}_${p}_$s.log 2>&1 &
    echo "$(date '+%F %T') started $arm K$K $p $s"; sleep 2
  done < arms.txt; done; done
done
wait
echo "== the rule (DESIGN 11.126)"
$PY judge_d354.py results
echo "$(date '+%F %T') d354 finished"
