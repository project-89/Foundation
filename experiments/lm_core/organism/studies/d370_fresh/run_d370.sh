#!/bin/bash
# d370 (DESIGN 11.140; claims F1, F2): d369 again on FRESH seeds 491-498. d367's chosen organism (decision_d367.json:
# FS4RXOST, no claim bells; the same organism string as run_d369.sh) in d369's world at DEPTH 4 and DEPTH 2, and the
# no-history learner at DEPTH 2. One queue at cap-d370 (5), the longest runs first.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
HW=../d369_history/history_world.py
SEEDS="491 492 493 494 495 496 497 498"
DEPTHS="4 2"
CAPF=${CAPF:-$R/cap-d370}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-5}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
H="{$PHYS, \"registers\": 64, \"bank\": 384}"
# the no-history learner, as d369's (run_d369.sh)
O1='{"registers": 64, "bank": 384, "context_weight": 0.0, "evidence_address": "lit", "merge": false, "born_open": true, "surprise_tau": 8.0}'
echo "$(date '+%F %T') d370 starting $H"
mkdir -p results
for d in $DEPTHS; do for s in $SEEDS; do slot
  $PY $HW $s 8 $d results/H_d${d}_$s.json 384 "$H" > results/H_d${d}_$s.log 2>&1 &
  echo "$(date '+%F %T') started H depth $d seed $s"; sleep 2
done; done
for s in $SEEDS; do slot
  $PY $HW $s 8 2 results/O1_d2_$s.json 384 "$O1" > results/O1_d2_$s.log 2>&1 &
  echo "$(date '+%F %T') started O1 depth 2 seed $s"; sleep 2
done
wait
$PY judge_d370.py results > judge.out 2>&1
cat judge.out
echo "$(date '+%F %T') d370 finished"
