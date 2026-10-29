#!/bin/bash
# d360 (DESIGN 11.132): FRESH claims with d359's chosen arm (chosen_d359.json, written by choose_d359.py and committed
# before this runs). Part S, the stage-2 re-closure, seeds 451-458: 11.127's claims exactly as d347 (the K-context world
# at K = 32 and K = 8, stage 2's world, the Gate with the context on and off; judges S32, S8, C1-C5, and C6 with the
# arm's physical forms, judge_c6x.py). Part C, the shared context, seeds 441-448, only if chosen_d359.json says
# "shared": d355's protocol, the arm with the repaired claim bells (k 0.15, claim_center "population") against itself
# without (judge_d353.py with d353's counts on 8 seeds). Caps: cap-d360S and cap-d360C (8 together).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
TW=../d348_transfer/transfer_world.py
SEEDS="451 452 453 454 455 456 457 458"
CSEEDS="441 442 443 444 445 446 447 448"
ARM=$($PY -c "import json; print(json.load(open('chosen_d359.json'))['chosen'] or '')")
SHARED=$($PY -c "import json; print(int(json.load(open('chosen_d359.json'))['shared']))")
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('chosen_d359.json'))['extra'])[1:-1])")
if [ -z "$ARM" ]; then echo "no arm chosen in d359: d360 does not run"; exit 1; fi
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
echo "$(date '+%F %T') d360 starting: $ARM (shared-context part: $SHARED) {$PHYS}"

partC() {
  cap() { c=$(cat $R/cap-d360C 2>/dev/null); echo "${c:-3}"; }
  busy() { jobs -rp | wc -l | tr -d ' '; }
  mkdir -p C/results/transfer C/results/gate
  printf '%s_CBP|%s, "claim_bells": 0.15, "claim_center": "population"\n%s|%s\n' "$ARM" "$EXTRA" "$ARM" "$EXTRA" > C/arms.txt
  cp ../d355_repair/judge_d353.py C/
  for s in $CSEEDS; do for p in same other; do while IFS='|' read -r arm extra; do
    [ -z "$arm" ] && continue
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $TW $s 8 C/results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > C/results/transfer/${arm}_${p}_$s.log 2>&1 &
    echo "$(date '+%F %T') started TW $arm $p $s"; sleep 2
  done < C/arms.txt; done; done
  wait
  CJ="{"; names=""
  while IFS='|' read -r arm extra; do
    [ -z "$arm" ] && continue
    CJ="$CJ\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
    names="$names$arm,"
  done < C/arms.txt
  CJ="${CJ%,}}"; names="${names%,}"
  echo "$CJ" > C/results/gate.config.json
  $PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds ${CSEEDS// /,} --workers "$(cap)" --out C/results/gate
  for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds ${CSEEDS// /,} --out C/results/gate; done
  echo "== the rule (DESIGN 11.132 Part C: d353's C1-C6 on 8 seeds)"
  PYTHONPATH=$(cd ../../../.. && pwd) $PY C/judge_d353.py C/results "$CSEEDS" "$CSEEDS"
  echo "$(date '+%F %T') part C finished"
}

partS() {
  cap() { c=$(cat $R/cap-d360S 2>/dev/null); echo "${c:-5}"; }
  busy() { jobs -rp | wc -l | tr -d ' '; }
  mkdir -p S/kworld S/world S/gate
  for s in $SEEDS; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $KW $s 32 S/kworld/ctxH_K32_$s.json 512 "{$PHYS, \"registers\": 128, \"bank\": 768}" > S/kworld/ctxH_K32_$s.log 2>&1 &
    echo "$(date '+%F %T') started K32 $s"; sleep 2
  done
  for s in $SEEDS; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $KW $s 8 S/kworld/ctxH_K8_$s.json 384 "{$PHYS, \"registers\": 64, \"bank\": 384}" > S/kworld/ctxH_K8_$s.log 2>&1 &
    echo "$(date '+%F %T') started K8 $s"; sleep 2
  done
  for s in $SEEDS; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $W $s 5.0 S/world/ctxH_$s.json -0.3 192 0.0 "{$PHYS}" > S/world/ctxH_$s.log 2>&1 &
    echo "$(date '+%F %T') started W $s"; sleep 2
  done
  wait
  CJ="{\"ctx0\": {$CORE}, \"ctxH\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
  echo "$CJ" > S/gate.config.json
  $PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctxH --parts life,controls --seeds ${SEEDS// /,} --workers "$(cap)" --out S/gate
  for c in ctx0 ctxH; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds ${SEEDS// /,} --out S/gate; done
  echo "== judge S32 (DESIGN 11.127's claims, 11.132)"
  $PY ../d346_sibling/judge_s32.py S/kworld ctxH ${SEEDS// /,}
  echo "== judge S8 (d336's S1)"
  $PY ../d335_home/judge_s1.py S/kworld ctxH ${SEEDS// /,}
  echo "== judge C1-C5 (DESIGN 11.99's claims)"
  $PY ../d320_eligibility/judge.py S/world ctxH S/gate ctxH ${SEEDS// /,}
  echo "== judge C6 (the physical audit with the chosen arm's forms)"
  $PY judge_c6x.py S/world ctxH S/gate ctxH ${SEEDS// /,}
  echo "$(date '+%F %T') part S finished"
}

if [ "$SHARED" = 1 ]; then (partC > C.log 2>&1; echo 8 > $R/cap-d360S) & fi
partS > S.log 2>&1
wait
echo "$(date '+%F %T') d360 finished"
