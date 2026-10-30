#!/bin/bash
# d371 (DESIGN 11.140; development): the trace of d369's runs (trace_d371.py) at DEPTH 8 6 4 2 on seeds 105-106, each
# checked against d369's JSON, then analyze_d371.py. One queue at cap-d371 (2), the longest runs first.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
REF=../d369_history/results
CAPF=${CAPF:-$R/cap-d371}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-2}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
H="{$PHYS, \"registers\": 64, \"bank\": 384}"
echo "$(date '+%F %T') d371 starting $H"
mkdir -p trace
for d in 8 6 4 2; do for s in 105 106; do slot
  $PY trace_d371.py $s $d $REF/H_d${d}_$s.json trace/T_d${d}_$s "$H" > trace/T_d${d}_$s.log 2>&1 &
  echo "$(date '+%F %T') started trace depth $d seed $s"; sleep 2
done; done
wait
grep -h "identity" trace/*.log
$PY analyze_d371.py trace > analysis.out 2>&1
cat analysis.out
echo "$(date '+%F %T') d371 finished"
