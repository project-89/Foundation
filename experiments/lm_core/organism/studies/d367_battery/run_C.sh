#!/bin/bash
# d367 Part C (DESIGN 11.138) for one arm folder C_<arm> (its arms.txt: <arm>_CBP, the arm with the repaired claim bells
# (k 0.15, claim_center "population"), then <arm>; its own copy of judge_d353.py): d355's protocol (11.128). The
# transfer world, K = 8, 384 per trained combination, both partitions, seeds TSEEDS; the Gate's life and controls,
# seeds GSEEDS; then judge_d353.py (C1-C6, counts scaled to 4 seeds). Cap in $CAPF.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
D=$1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d367C}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-2}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
TSEEDS=${TSEEDS:-"105 106 107 108"}
GSEEDS=${GSEEDS:-"101 102 103 104"}
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p $D/results/transfer $D/results/gate
echo "$(date '+%F %T') part C $D starting"
for s in $TSEEDS; do for p in same other; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $TW $s 8 $D/results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > $D/results/transfer/${arm}_${p}_$s.log 2>&1 &
  echo "$(date '+%F %T') started TW $arm $p $s"; sleep 2
done < $D/arms.txt; done; done
wait
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{"; names=""
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  CJ="$CJ\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
  names="$names$arm,"
done < $D/arms.txt
CJ="${CJ%,}}"; names="${names%,}"
echo "$CJ" > $D/results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds ${GSEEDS// /,} --workers "$(cap)" --out $D/results/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds ${GSEEDS// /,} --out $D/results/gate; done
echo "== the rule (DESIGN 11.138, d353's lines)"
PYTHONPATH=$(cd ../../../.. && pwd) $PY $D/judge_d353.py $D/results "$TSEEDS" "$GSEEDS"
echo "$(date '+%F %T') part C $D finished"
