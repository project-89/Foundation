#!/bin/bash
# d369 (DESIGN 11.139): Michael's sequences as a history-depth sweep (development, no claim). d367's chosen organism
# (decision_d367.json: FS4RXOST, no claim bells, as the battery's K = 8 line) in d326's K = 8 world with DEPTH - 1 shared
# fillers between the context and the target: DEPTH 1 2 3 4 6 8 on seeds 105-108, and the no-history learner (O1 below)
# at DEPTH 2. Step 0: DEPTH 1 must reproduce context_world_k.py exactly (a short run, per_combo 4). One queue at cap-d369
# (8), the longest runs first.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
R=/Users/parzival/workspace/foundation-runs
KW=../d326_context_scale/context_world_k.py
SEEDS="105 106 107 108"
DEPTHS="8 6 4 3 2 1"
CAPF=${CAPF:-$R/cap-d369}
cap() { c=$(cat $CAPF 2>/dev/null); echo "${c:-8}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
slot() { while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done; }
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
H="{$PHYS, \"registers\": 64, \"bank\": 384}"
# the no-history learner: the organism without the context (context_weight 0) and so without every option that rides on
# it (they read the context's own state); the arm's two mechanisms that need no context kept (born open, the leak)
O1='{"registers": 64, "bank": 384, "context_weight": 0.0, "evidence_address": "lit", "merge": false, "born_open": true, "surprise_tau": 8.0}'
echo "$(date '+%F %T') d369 starting $H"
mkdir -p results check
$PY $KW 105 8 check/kw.json 4 "$H" > check/kw.log 2>&1
$PY history_world.py 105 8 1 check/h1.json 4 "$H" > check/h1.log 2>&1
$PY - > check/identity.txt 2>&1 <<'EOF'
import json
a, b = json.load(open("check/kw.json")), json.load(open("check/h1.json"))
keys = ("training", "eval", "shuffled", "frozen", "registers", "memories_per_target", "in_use", "stats", "train_curve",
        "split_trials")
diff = [k for k in keys if a.get(k) != b.get(k)]
print("step 0: DEPTH 1 reproduces context_world_k.py exactly" if not diff else f"step 0: DEPTH 1 DIFFERS in {diff}")
EOF
cat check/identity.txt
for d in $DEPTHS; do for s in $SEEDS; do slot
  $PY history_world.py $s 8 $d results/H_d${d}_$s.json 384 "$H" > results/H_d${d}_$s.log 2>&1 &
  echo "$(date '+%F %T') started H depth $d seed $s"; sleep 2
done; done
for s in $SEEDS; do slot
  $PY history_world.py $s 8 2 results/O1_d2_$s.json 384 "$O1" > results/O1_d2_$s.log 2>&1 &
  echo "$(date '+%F %T') started O1 depth 2 seed $s"; sleep 2
done
wait
{ cat check/identity.txt; $PY judge_d369.py results; } > judge.out 2>&1
cat judge.out
echo "$(date '+%F %T') d369 finished"
