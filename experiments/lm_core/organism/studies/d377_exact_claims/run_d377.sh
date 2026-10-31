#!/bin/bash
# d377 (DESIGN 11.148): the claims on the EXACT kernel (ORGANISM_SPARSE=0) with the organism d376's and d379's outcomes
# choose (decision_d377.json: "arm" and "extra", written by choose_d377.py from judge_d376.py's output and
# judge_d379.py's verdict, under rules committed before either was known). This is also 11.144's owed re-run of the
# claims on the full simulation. FRESH seeds, never used before:
#   Part S (stage 2, as d368): K = 32 and K = 8 context worlds, d318's world, the Gate (context on and off), 521-528
#   Part C (the shared context, d355's protocol, as d368): 531-538
#   Part G (the gap, d361's trace, the arm with claim bells against FS4RX_CBP, as d368): 541-548
#   Part H (the history world, d369/d370): DEPTH 2, 4, 6, 8 at 1x and the no-history learner at DEPTH 2: 551-558
# Machine-wide cap from $CAPF (8). The longest runs first. Judged by judge_d377.sh at the end.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
TW=../d348_transfer/transfer_world.py
TR=../d361_gap/trace_seq.py
HW=../d369_history/history_world.py
SS="521 522 523 524 525 526 527 528"
CS="531 532 533 534 535 536 537 538"
GS="541 542 543 544 545 546 547 548"
HS="551 552 553 554 555 556 557 558"
CAPF=${CAPF:-$R/cap-d377}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 15; done; }
ARM=$($PY -c "import json; print(json.load(open('decision_d377.json'))['arm'])")
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('decision_d377.json'))['extra'])[1:-1])")
XEXTRA=$($PY -c "import json; e = json.load(open('decision_d377.json'))['extra']; [e.pop(k, None) for k in ('born_open', 'first_sure', 'surprise_tau', 'recency_period', 'write_gate')]; print(json.dumps(e)[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
CBP='"claim_bells": 0.15, "claim_center": "population"'
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
O1='{"registers": 64, "bank": 384, "context_weight": 0.0, "evidence_address": "lit", "merge": false, "born_open": true, "surprise_tau": 8.0}'
echo "$(date '+%F %T') d377 starting: $ARM {$PHYS}"
mkdir -p S/kworld S/world S/gate G/trace C/results/transfer C/results/gate H
go() { slot; "$@" & sleep 3; }
for s in $SS; do go sh -c "$PY $KW $s 32 S/kworld/${ARM}_K32_$s.json 512 '{$PHYS, \"registers\": 128, \"bank\": 768}' > S/kworld/${ARM}_K32_$s.log 2>&1"; echo "$(date '+%F %T') started K32 $s"; done
for d in 8 6; do for s in $HS; do go sh -c "$PY $HW $s 8 $d H/H_d${d}_$s.json 384 '{$PHYS, \"registers\": 64, \"bank\": 384}' > H/H_d${d}_$s.log 2>&1"; echo "$(date '+%F %T') started H depth $d $s"; done; done
for s in $GS; do
  go sh -c "$PY $TR $s '{$PHYS, $CBP, \"registers\": 64, \"bank\": 384}' G/trace/${ARM}_CBP_$s.json > G/trace/${ARM}_CBP_$s.log 2>&1"
  go sh -c "$PY $TR $s '{$BASE, $XEXTRA, $CBP, \"registers\": 64, \"bank\": 384}' G/trace/FS4RX_CBP_$s.json > G/trace/FS4RX_CBP_$s.log 2>&1"
  echo "$(date '+%F %T') started G $s"
done
printf '%s_CBP|%s, %s\n%s|%s\n' $ARM "$EXTRA" "$CBP" $ARM "$EXTRA" > C/arms.txt
cp ../d355_repair/judge_d353.py C/
for s in $CS; do for p in same other; do while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  go sh -c "$PY $TW $s 8 C/results/transfer/${arm}_${p}_$s.json 384 '{$BASE, $extra, \"registers\": 64, \"bank\": 384}' $p > C/results/transfer/${arm}_${p}_$s.log 2>&1"
  echo "$(date '+%F %T') started TW $arm $p $s"
done < C/arms.txt; done; done
for d in 4 2; do for s in $HS; do go sh -c "$PY $HW $s 8 $d H/H_d${d}_$s.json 384 '{$PHYS, \"registers\": 64, \"bank\": 384}' > H/H_d${d}_$s.log 2>&1"; echo "$(date '+%F %T') started H depth $d $s"; done; done
for s in $HS; do go sh -c "$PY $HW $s 8 2 H/O1_d2_$s.json 384 '$O1' > H/O1_d2_$s.log 2>&1"; echo "$(date '+%F %T') started O1 $s"; done
for s in $SS; do go sh -c "$PY $KW $s 8 S/kworld/${ARM}_K8_$s.json 384 '{$PHYS, \"registers\": 64, \"bank\": 384}' > S/kworld/${ARM}_K8_$s.log 2>&1"; echo "$(date '+%F %T') started K8 $s"; done
for s in $SS; do go sh -c "$PY $W $s 5.0 S/world/${ARM}_$s.json -0.3 192 0.0 '{$PHYS}' > S/world/${ARM}_$s.log 2>&1"; echo "$(date '+%F %T') started W $s"; done
wait
echo "$(date '+%F %T') queue done; the Gates"
CJ="{\"ctx0\": {$CORE}, \"$ARM\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > S/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,$ARM --parts life,controls --seeds ${SS// /,} --workers "$(cap)" --out S/gate > S/gate.log 2>&1
CC="{"; names=""
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  CC="$CC\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
  names="$names$arm,"
done < C/arms.txt
CC="${CC%,}}"; names="${names%,}"
echo "$CC" > C/results/gate.config.json
$PY ../../run_experiments.py --config-json "$CC" --configs $names --parts life,controls --seeds ${CS// /,} --workers "$(cap)" --out C/results/gate > C/gate.log 2>&1
bash judge_d377.sh > judge.out 2>&1
echo "$(date '+%F %T') d377 finished"
