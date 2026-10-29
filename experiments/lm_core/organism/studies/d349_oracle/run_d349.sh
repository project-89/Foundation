#!/bin/bash
# d349 (DESIGN 11.121): the oracle chord, development; no claim. A SCAFFOLD (the harness names the class): it asks
# whether a perfect shared class chord in the reading is enough for the organism to share classes across cues.
# Part A: the transfer world (d348_transfer/transfer_world.py), K = 8, 64 registers, bank 384, 384 per trained
#   combination, PARTITION same and other, seeds 105-108, arms_transfer.txt (FS9R with class_chord 0.5 and 1.0);
#   class_chord 0 is d348's FS9R (the same code path, bit-identical harness).
# Part B: the K-context world (d326_context_scale/context_world_k.py), K = 32, 128 registers, bank 768, 128 per
#   combination, seeds 105-108, arms_k32.txt (FS4R and FS9R with class_chord 0 and 1.0).
# Then judge_d349.py. Worker cap: the number in $CAPF (default 3), counted over this script's own children.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
KW=../d326_context_scale/context_world_k.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d349}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-3}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/transfer results/k32
echo "$(date '+%F %T') d349 starting"
todo=()
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K32|$arm|$s|$extra|-"); done < arms_k32.txt; done
for s in 105 106 107 108; do for p in same other; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("TW|$arm|$s|$extra|$p"); done < arms_transfer.txt; done; done
for j in "${todo[@]}"; do
  IFS='|' read -r kind arm s extra p <<< "$j"
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  case $kind in
    K32) $PY $KW $s 32 results/k32/${arm}_$s.json 128 "{$BASE, $extra, \"registers\": 128, \"bank\": 768}" > results/k32/${arm}_$s.log 2>&1 & ;;
    TW)  $PY $TW $s 8 results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > results/transfer/${arm}_${p}_$s.log 2>&1 & ;;
  esac
  echo "$(date '+%F %T') started $kind $arm $p $s"
  sleep 2
done
wait
echo "== the rule (DESIGN 11.121)"
$PY judge_d349.py results
echo "$(date '+%F %T') d349 finished"
