#!/bin/bash
# d353 (DESIGN 11.125): the fresh-seed CLAIMS for claim bells (the shared class state as physics). Seeds 421-428,
# never used. Part A: the transfer world (../d348_transfer/transfer_world.py), K = 8, 384 per trained combination, both
# partitions, arms.txt (the claim arm and the same organism without claim bells). Part G: the Gate's life and controls
# (../../run_experiments.py), the same arms, d346's Gate organism. Then judge_d353.py. Cap in $CAPF (default 8).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d353}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
SEEDS="421 422 423 424 425 426 427 428"
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/transfer results/gate
echo "$(date '+%F %T') d353 starting"
for s in $SEEDS; do for p in same other; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $TW $s 8 results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > results/transfer/${arm}_${p}_$s.log 2>&1 &
  echo "$(date '+%F %T') started TW $arm $p $s"; sleep 2
done < arms.txt; done; done
wait
echo "$(date '+%F %T') transfer done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{"; names=""
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  CJ="$CJ\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
  names="$names$arm,"
done < arms.txt
CJ="${CJ%,}}"; names="${names%,}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds ${SEEDS// /,} --workers "$(cap)" --out results/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds ${SEEDS// /,} --out results/gate; done
echo "== the claims (DESIGN 11.125)"
$PY judge_d353.py results
echo "$(date '+%F %T') d353 finished"
