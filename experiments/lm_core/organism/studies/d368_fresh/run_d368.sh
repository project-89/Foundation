#!/bin/bash
# d368 (DESIGN 11.138): FRESH claims with d367's chosen arm (decision_d367.json, written by choose_d367.py and committed
# before this runs). One queue at cap-d368 (8): Part S (the stage-2 re-closure, seeds 461-468: 11.127's claims as d347/d360,
# judges S32, S8, C1-C5, and C6 with the arm's forms, judge_c6o.py); Part C (the shared context, seeds 471-478, only if
# the decision says "shared": d355's protocol, the arm with the repaired claim bells against itself, judge_d353.py with
# d353's counts on 8 seeds); Part G (the gap, seeds 481-488: d352's many-cues world through d361's trace, <arm>_CBP
# against the matched control FS4RX_CBP, judge_g.py). Long jobs first; the Gates after the queue, at the full cap.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
TW=../d348_transfer/transfer_world.py
TR=../d361_gap/trace_seq.py
SS="461 462 463 464 465 466 467 468"
CS="471 472 473 474 475 476 477 478"
GS="481 482 483 484 485 486 487 488"
CAPF=${CAPF:-$R/cap-d368}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done; }
ARM=$($PY -c "import json; print(json.load(open('decision_d367.json'))['arm'] or '')")
SHARED=$($PY -c "import json; print(int(json.load(open('decision_d367.json'))['shared']))")
if [ -z "$ARM" ]; then echo "no arm chosen in d367: d368 does not run"; exit 1; fi
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('decision_d367.json'))['extra'])[1:-1])")
XEXTRA=$($PY -c "import json; e = json.load(open('decision_d367.json'))['extra']; [e.pop(k, None) for k in ('born_open', 'first_sure', 'surprise_tau')]; print(json.dumps(e)[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
CBP='"claim_bells": 0.15, "claim_center": "population"'
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
echo "$(date '+%F %T') d368 starting: $ARM (shared-context part: $SHARED) {$PHYS}"
mkdir -p S/kworld S/world S/gate G/trace
for s in $SS; do slot
  $PY $KW $s 32 S/kworld/ctxH_K32_$s.json 512 "{$PHYS, \"registers\": 128, \"bank\": 768}" > S/kworld/ctxH_K32_$s.log 2>&1 &
  echo "$(date '+%F %T') started K32 $s"; sleep 2; done
for s in $GS; do
  slot; $PY $TR $s "{$PHYS, $CBP, \"registers\": 64, \"bank\": 384}" G/trace/${ARM}_CBP_$s.json > G/trace/${ARM}_CBP_$s.log 2>&1 &
  echo "$(date '+%F %T') started G ${ARM}_CBP $s"; sleep 2
  slot; $PY $TR $s "{$BASE, $XEXTRA, $CBP, \"registers\": 64, \"bank\": 384}" G/trace/FS4RX_CBP_$s.json > G/trace/FS4RX_CBP_$s.log 2>&1 &
  echo "$(date '+%F %T') started G FS4RX_CBP $s"; sleep 2
done
if [ "$SHARED" = 1 ]; then
  mkdir -p C/results/transfer C/results/gate
  printf '%s_CBP|%s, %s\n%s|%s\n' $ARM "$EXTRA" "$CBP" $ARM "$EXTRA" > C/arms.txt
  cp ../d355_repair/judge_d353.py C/
  for s in $CS; do for p in same other; do while IFS='|' read -r arm extra; do
    [ -z "$arm" ] && continue
    slot; $PY $TW $s 8 C/results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > C/results/transfer/${arm}_${p}_$s.log 2>&1 &
    echo "$(date '+%F %T') started TW $arm $p $s"; sleep 2
  done < C/arms.txt; done; done
fi
for s in $SS; do slot
  $PY $KW $s 8 S/kworld/ctxH_K8_$s.json 384 "{$PHYS, \"registers\": 64, \"bank\": 384}" > S/kworld/ctxH_K8_$s.log 2>&1 &
  echo "$(date '+%F %T') started K8 $s"; sleep 2; done
for s in $SS; do slot
  $PY $W $s 5.0 S/world/ctxH_$s.json -0.3 192 0.0 "{$PHYS}" > S/world/ctxH_$s.log 2>&1 &
  echo "$(date '+%F %T') started W $s"; sleep 2; done
wait
echo "$(date '+%F %T') queue done; the Gates"
CJ="{\"ctx0\": {$CORE}, \"ctxH\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > S/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctxH --parts life,controls --seeds ${SS// /,} --workers "$(cap)" --out S/gate > S/gate.log 2>&1
if [ "$SHARED" = 1 ]; then
  CC="{"; names=""
  while IFS='|' read -r arm extra; do
    [ -z "$arm" ] && continue
    CC="$CC\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
    names="$names$arm,"
  done < C/arms.txt
  CC="${CC%,}}"; names="${names%,}"
  echo "$CC" > C/results/gate.config.json
  $PY ../../run_experiments.py --config-json "$CC" --configs $names --parts life,controls --seeds ${CS// /,} --workers "$(cap)" --out C/results/gate > C/gate.log 2>&1
fi
{
  for c in ctx0 ctxH; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds ${SS// /,} --out S/gate; done
  echo "== judge S32 (DESIGN 11.127's claims, 11.138)"
  $PY ../d346_sibling/judge_s32.py S/kworld ctxH ${SS// /,}
  echo "== judge S8 (d336's S1)"
  $PY ../d335_home/judge_s1.py S/kworld ctxH ${SS// /,}
  echo "== judge C1-C5 (DESIGN 11.99's claims)"
  $PY ../d320_eligibility/judge.py S/world ctxH S/gate ctxH ${SS// /,}
  echo "== judge C6 (the physical audit with the arm's forms)"
  $PY judge_c6o.py S/world ctxH S/gate ctxH ${SS// /,}
} > S.log 2>&1
if [ "$SHARED" = 1 ]; then
  {
    for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CC" --score --configs $a --seeds ${CS// /,} --out C/results/gate; done
    echo "== the rule (DESIGN 11.138 Part C: d353's C1-C6 on 8 seeds)"
    PYTHONPATH=$(cd ../../../.. && pwd) $PY C/judge_d353.py C/results "$CS" "$CS"
  } > C.log 2>&1
fi
echo "== the rule (DESIGN 11.138 Part G)" > G.log
$PY judge_g.py G/trace "$GS" ${ARM}_CBP >> G.log 2>&1
echo "$(date '+%F %T') d368 finished"
