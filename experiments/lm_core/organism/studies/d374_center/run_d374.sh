#!/bin/bash
# d374 (DESIGN 11.143; development): the centered-row screen. One arm, C32: d367's organism (FS4RXOST, no claim bells;
# the organism string of run_d369.sh) with row_center 32, at the built read exponent (1), in d372's worlds and lines:
# the K = 32 world (context_world_k.py, 128 registers, bank 768, per_combo 512) and d369's world at DEPTH 8 6 4 2 1,
# seeds 105-108. Step 0: row_center 0 given explicitly reproduces d369's step-0
# run exactly. One queue at cap-d374 (8), the longest runs first.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
HW=../d369_history/history_world.py
KW=../d326_context_scale/context_world_k.py
SEEDS="105 106 107 108"
ARMS="C32:32.0"
CAPF=${CAPF:-$R/cap-d374}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
echo "$(date '+%F %T') d374 starting {$PHYS} + row_center"
mkdir -p results check
$PY $HW 105 8 1 check/h1_c0.json 4 "{$PHYS, \"row_center\": 0.0, \"registers\": 64, \"bank\": 384}" > check/h1_c0.log 2>&1
$PY - > check/identity.txt 2>&1 <<'PYEOF'
import json
a, b = json.load(open("../d369_history/check/h1.json")), json.load(open("check/h1_c0.json"))
diff = sorted(k for k in set(a) | set(b) if k not in ("seconds", "extra") and a.get(k) != b.get(k))
print("step 0: row_center 0 reproduces d369's step-0 run exactly" if not diff else f"step 0: DIFFERS in {diff}")
PYEOF
cat check/identity.txt
for a in $ARMS; do n=${a%%:*}; t=${a##*:}; for s in $SEEDS; do slot
  $PY $KW $s 32 results/${n}_K32_$s.json 512 "{$PHYS, \"row_center\": $t, \"registers\": 128, \"bank\": 768}" > results/${n}_K32_$s.log 2>&1 &
  echo "$(date '+%F %T') started $n K32 seed $s"; sleep 2
done; done
for d in 8 6 4 2 1; do for a in $ARMS; do n=${a%%:*}; t=${a##*:}; for s in $SEEDS; do slot
  $PY $HW $s 8 $d results/${n}_d${d}_$s.json 384 "{$PHYS, \"row_center\": $t, \"registers\": 64, \"bank\": 384}" > results/${n}_d${d}_$s.log 2>&1 &
  echo "$(date '+%F %T') started $n depth $d seed $s"; sleep 2
done; done; done
wait
{ cat check/identity.txt; $PY judge_d374.py results; } > judge.out 2>&1
cat judge.out
echo "$(date '+%F %T') d374 finished"
