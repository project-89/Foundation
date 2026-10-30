#!/bin/bash
# d373 (DESIGN 11.142; development): the strike depression screen. Arms S75 (read_exponent 0.75 + strike_depression
# 0.5, strike_recovery 50) and S1 (read_exponent 1 + strike_depression 0.5, strike_recovery 50), each d367's organism
# (FS4RXOST, no claim bells; the organism string of run_d369.sh) plus the options, in d372's worlds and lines: the
# K = 32 world (context_world_k.py, 128 registers, bank 768, per_combo 512) and d369's world at DEPTH 8 6 4 2 1, seeds
# 105-108. Step 0: strike_depression 0 given explicitly reproduces d369's step-0 run exactly. One queue at cap-d373 (8),
# the longest runs first.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
HW=../d369_history/history_world.py
KW=../d326_context_scale/context_world_k.py
SEEDS="105 106 107 108"
ARMS="S75:0.75 S1:1.0"
SD='"strike_depression": 0.5, "strike_recovery": 50.0'
CAPF=${CAPF:-$R/cap-d373}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
echo "$(date '+%F %T') d373 starting {$PHYS, $SD}"
mkdir -p results check
$PY $HW 105 8 1 check/h1_s0.json 4 "{$PHYS, \"strike_depression\": 0.0, \"registers\": 64, \"bank\": 384}" > check/h1_s0.log 2>&1
$PY - > check/identity.txt 2>&1 <<'PYEOF'
import json
a, b = json.load(open("../d369_history/check/h1.json")), json.load(open("check/h1_s0.json"))
diff = sorted(k for k in set(a) | set(b) if k not in ("seconds", "extra") and a.get(k) != b.get(k))
print("step 0: strike_depression 0 reproduces d369's step-0 run exactly" if not diff else f"step 0: DIFFERS in {diff}")
PYEOF
cat check/identity.txt
for a in $ARMS; do n=${a%%:*}; e=${a##*:}; for s in $SEEDS; do slot
  $PY $KW $s 32 results/${n}_K32_$s.json 512 "{$PHYS, \"read_exponent\": $e, $SD, \"registers\": 128, \"bank\": 768}" > results/${n}_K32_$s.log 2>&1 &
  echo "$(date '+%F %T') started $n K32 seed $s"; sleep 2
done; done
for d in 8 6 4 2 1; do for a in $ARMS; do n=${a%%:*}; e=${a##*:}; for s in $SEEDS; do slot
  $PY $HW $s 8 $d results/${n}_d${d}_$s.json 384 "{$PHYS, \"read_exponent\": $e, $SD, \"registers\": 64, \"bank\": 384}" > results/${n}_d${d}_$s.log 2>&1 &
  echo "$(date '+%F %T') started $n depth $d seed $s"; sleep 2
done; done; done
wait
{ cat check/identity.txt; $PY judge_d373.py results; } > judge.out 2>&1
cat judge.out
echo "$(date '+%F %T') d373 finished"
