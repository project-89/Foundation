#!/bin/bash
# d381 (DESIGN 11.165): the fresh-seed claims with XPSR (X1 + the pooled free-energy reading + the physical write gate,
# sharpened + the recency fix + the rate step), chosen by choose_d381.py from 11.164's re-screen under its lines, on
# the EXACT kernel. FRESH seeds, never used before:
#   Part S (stage 2, as d368/d377): K = 32 and K = 8 context worlds, d318's world, the Gate (context on and off), 701-708
#   Part C (the shared context, d355's protocol): 711-718
#   Part G (the gap, d361's trace; the control is the arm without the gap's mechanisms and the recency): 721-728
#   Part H (the history world, d369/d370): DEPTH 2, 4, 6, 8 and the no-history learner at DEPTH 2: 731-738
# Machine-wide cap from $CAPF (8). The longest runs first. Judged by judge_d381.sh at the end. Exits at once unless
# decision_d381.json says go.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
TW=../d348_transfer/transfer_world.py
TR=../d361_gap/trace_seq.py
HW=../d369_history/history_world.py
SS="701 702 703 704 705 706 707 708"
CS="711 712 713 714 715 716 717 718"
GS="721 722 723 724 725 726 727 728"
HS="731 732 733 734 735 736 737 738"
CAPF=${CAPF:-$R/cap-d381}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 15; done; }
ARM=$($PY -c "import json; print(json.load(open('decision_d381.json'))['arm'])")
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('decision_d381.json'))['extra'])[1:-1])")
XEXTRA=$($PY -c "import json; e = json.load(open('decision_d381.json'))['extra']; [e.pop(k, None) for k in ('born_open', 'first_sure', 'surprise_tau', 'recency_period', 'recency_break')]; print(json.dumps(e)[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
CBP='"claim_bells": 0.15, "claim_center": "population"'
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
O1='{"registers": 64, "bank": 384, "context_weight": 0.0, "evidence_address": "lit", "merge": false, "born_open": true, "surprise_tau": 8.0, "drift_step": "rate"}'
[ "$($PY -c "import json; print(json.load(open('decision_d381.json'))['go'])")" = "True" ] || { echo "decision_d381.json: no go"; exit 1; }
echo "$(date '+%F %T') d381 starting: $ARM {$PHYS}"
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
CJ="{\"ctx0\": {$CORE, \"drift_step\": \"rate\"}, \"$ARM\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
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
bash judge_d381.sh > judge.out 2>&1
echo "$(date '+%F %T') d381 finished"
