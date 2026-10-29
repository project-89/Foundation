#!/bin/bash
# d350 (DESIGN 11.122): the readiness echo, development; no claim. Arms in arms_*.txt (written with the prereg).
# Part A: the transfer world (../d348_transfer/transfer_world.py), K = 8, 64 registers, bank 384, 384 per trained
#   combination, PARTITION same and other, seeds 105-108 (d348's and d349's), arms_transfer.txt.
# Part B: the K-context world (../d326_context_scale/context_world_k.py), K = 32, 128 registers, bank 768, 128 per
#   combination, seeds 105-108, arms_k32.txt (compared with d349's chord 0 and chord 1.0 runs).
# Part C: a new cue (newcue_world.py): K = 8, 64 registers, bank 384, stage 1 A and B 256 per combination, then C in
#   BLOCKS blocks of one pair per context (A and B interleaved), seeds 105-108, arms_newcue.txt (with and without).
# Then judge_d350.py. Worker cap: the number in $CAPF (default 3), counted over this script's own children.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
KW=../d326_context_scale/context_world_k.py
NC=newcue_world.py
BLOCKS=${BLOCKS:-12}
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d350}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-3}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/transfer results/k32 results/newcue
echo "$(date '+%F %T') d350 starting"
todo=()
for s in 105 106 107 108; do for p in same other; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("TW|$arm|$s|$extra|$p"); done < arms_transfer.txt; done; done
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("NC|$arm|$s|$extra|-"); done < arms_newcue.txt; done
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K32|$arm|$s|$extra|-"); done < arms_k32.txt; done
for j in "${todo[@]}"; do
  IFS='|' read -r kind arm s extra p <<< "$j"
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  case $kind in
    TW)  $PY $TW $s 8 results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > results/transfer/${arm}_${p}_$s.log 2>&1 & ;;
    NC)  $PY $NC $s 8 results/newcue/${arm}_$s.json 256 $BLOCKS "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" > results/newcue/${arm}_$s.log 2>&1 & ;;
    K32) $PY $KW $s 32 results/k32/${arm}_$s.json 128 "{$BASE, $extra, \"registers\": 128, \"bank\": 768}" > results/k32/${arm}_$s.log 2>&1 & ;;
  esac
  echo "$(date '+%F %T') started $kind $arm $p $s"
  sleep 2
done
wait
echo "== the rule (DESIGN 11.122)"
$PY judge_d350.py results
echo "$(date '+%F %T') d350 finished"
