#!/bin/bash
# d358 screen (DESIGN 11.130): FS4R + recruit_exclude "marked" (X), + deep_floor (D), + both, against FS4R's dead
# classes. Part T: the transfer world "same", K = 8, 384 per trained combination, seeds 105-108, no claim bells. Part K:
# the K-context world, K = 8 (64 registers, bank 384, 384 per combination), seeds 431 434 435 437 (d347's, now seen).
# Then judge_d358.py. Cap in $CAPF (default 8).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
KW=../d326_context_scale/context_world_k.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d358}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/T results/K
echo "$(date '+%F %T') d358 starting"
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  for s in 105 106 107 108; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $TW $s 8 results/T/${arm}_same_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" same > results/T/${arm}_same_$s.log 2>&1 &
    echo "$(date '+%F %T') started T $arm $s"; sleep 2
  done
  for s in 431 434 435 437; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $KW $s 8 results/K/${arm}_K8_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" > results/K/${arm}_K8_$s.log 2>&1 &
    echo "$(date '+%F %T') started K $arm $s"; sleep 2
  done
done < arms.txt
wait
echo "$(date '+%F %T') runs done"
$PY judge_d358.py results
echo "$(date '+%F %T') d358 finished"
