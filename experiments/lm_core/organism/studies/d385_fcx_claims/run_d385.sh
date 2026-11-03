#!/bin/bash
# d385 (DESIGN 11.189): the fresh-seed claims with FCX (XPSR + family credit), chosen by choose_d385.py from 11.184's and
# 11.185's development runs under 11.164's lines. FRESH seeds, never used before (d381's blocks, carried over unrun, and a
# new one):
#   Part S (stage 2, as d381): K = 32 and K = 8 context worlds, d318's world, the Gate (context on and off), 701-708
#   Part H (the history world, as d381): DEPTH 2, 4, 6, 8 and the no-history learner at DEPTH 2: 731-738
#   Part L (long range, new): DEPTH 16 at the full training, and DEPTH 32 at a quarter with the as-built arm beside it on
#          the same seeds: 741-748
# d381's Parts C (the transfer) and G (the gap) are not run: they are other stages' claims, not long range's.
# Shared machine-wide cap of 8 (every runner's workers counted; a Gate with 2 workers counts 2). Longest runs first.
# Judged by judge_d385.sh at the end. Exits at once unless decision_d385.json says go.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
HW=../d369_history/history_world.py
LW=../d378_long/history_world_long.py
SS="701 702 703 704 705 706 707 708"
HS="731 732 733 734 735 736 737 738"
LS="741 742 743 744 745 746 747 748"
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
slot() { until [ "$(mine)" -lt "${1:-8}" ]; do sleep 30; done; }
ARM=$($PY -c "import json; print(json.load(open('decision_d385.json'))['arm'])")
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('decision_d385.json'))['extra'])[1:-1])")
XPSR_EXTRA=$($PY -c "import json; e = json.load(open('decision_d385.json'))['extra']; e.pop('family_credit'); print(json.dumps(e)[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
XPHYS="$BASE, $XPSR_EXTRA"
CORE=$(grep "^CORE=" ../d381_xpsr_claims/run_d381.sh | sed "s/^CORE='//; s/'$//")
O1='{"registers": 64, "bank": 384, "context_weight": 0.0, "evidence_address": "lit", "merge": false, "born_open": true, "surprise_tau": 8.0, "drift_step": "rate"}'
[ "$($PY -c "import json; print(json.load(open('decision_d385.json'))['go'])")" = "True" ] || { echo "decision_d385.json: no go"; exit 1; }
echo "$(date '+%F %T') d385 starting: $ARM {$PHYS}"
mkdir -p S/kworld S/world S/gate H L
go() { slot; "$@" & sleep 20; }
for s in $LS; do go sh -c "$PY $LW $s 8 16 L/${ARM}_L16_$s.json 384 '{$PHYS, \"registers\": 64, \"bank\": 384}' > L/${ARM}_L16_$s.log 2>&1"; echo "$(date '+%F %T') started L16 $s"; done
for s in $SS; do go sh -c "$PY $KW $s 32 S/kworld/${ARM}_K32_$s.json 512 '{$PHYS, \"registers\": 128, \"bank\": 768}' > S/kworld/${ARM}_K32_$s.log 2>&1"; echo "$(date '+%F %T') started K32 $s"; done
for s in $LS; do
  go sh -c "$PY $LW $s 8 32 L/${ARM}_L32_$s.json 96 '{$PHYS, \"registers\": 128, \"bank\": 768}' > L/${ARM}_L32_$s.log 2>&1"
  go sh -c "$PY $LW $s 8 32 L/XPSR_L32_$s.json 96 '{$XPHYS, \"registers\": 128, \"bank\": 768}' > L/XPSR_L32_$s.log 2>&1"
  echo "$(date '+%F %T') started L32 $s"
done
for d in 8 6 4 2; do for s in $HS; do go sh -c "$PY $HW $s 8 $d H/H_d${d}_$s.json 384 '{$PHYS, \"registers\": 64, \"bank\": 384}' > H/H_d${d}_$s.log 2>&1"; echo "$(date '+%F %T') started H depth $d $s"; done; done
for s in $HS; do go sh -c "$PY $HW $s 8 2 H/O1_d2_$s.json 384 '$O1' > H/O1_d2_$s.log 2>&1"; echo "$(date '+%F %T') started O1 $s"; done
for s in $SS; do go sh -c "$PY $KW $s 8 S/kworld/${ARM}_K8_$s.json 384 '{$PHYS, \"registers\": 64, \"bank\": 384}' > S/kworld/${ARM}_K8_$s.log 2>&1"; echo "$(date '+%F %T') started K8 $s"; done
for s in $SS; do go sh -c "$PY $W $s 5.0 S/world/${ARM}_$s.json -0.3 192 0.0 '{$PHYS}' > S/world/${ARM}_$s.log 2>&1"; echo "$(date '+%F %T') started W $s"; done
CJ="{\"ctx0\": {$CORE, \"drift_step\": \"rate\"}, \"$ARM\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > S/gate.config.json
slot 7; echo "$(date '+%F %T') the Gates (2 workers)"
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,$ARM --parts life,controls --seeds ${SS// /,} --workers 2 --out S/gate > S/gate.log 2>&1 &
wait
bash judge_d385.sh > judge.out 2>&1
echo "$(date '+%F %T') d385 finished"
