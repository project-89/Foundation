#!/bin/bash
# d366 (DESIGN 11.137): the surprise unit leaking in time (surprise_tau 8), development, in d352's many-cues world (K = 16, T = 6, target 0
# first at 256 pairs per context, at most 12 blocks per new target), 64 registers, bank 384, seeds 109-116, arms.txt (the comparators are d365's runs, archived: trace-archive/d365);
# run with d361's trace (a trace reproduces sequence_world.py's run and records every new-target trial). Worker cap in
# $CAPF (default 0: wait until raised).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d366}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-0}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
SH='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false, "registers": 64, "bank": 384'
mkdir -p trace
echo "$(date '+%F %T') d366 starting"
for s in 109 110 111 112 113 114 115 116; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY ../d361_gap/trace_seq.py $s "{$SH, $extra}" trace/${arm}_$s.json > trace/${arm}_$s.log 2>&1 &
  echo "$(date '+%F %T') started $arm $s"; sleep 2
done < arms.txt; done
wait
echo "== the readings (DESIGN 11.137)"
$PY judge_d366.py trace /Users/parzival/workspace/foundation-runs/trace-archive/d365
echo "$(date '+%F %T') d366 finished"
