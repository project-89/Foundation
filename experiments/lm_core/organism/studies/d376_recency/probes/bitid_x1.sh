#!/bin/bash
# X1 at DEPTH 2, PER_COMBO 8, seed 105, from d376's snapshot and from batch 4's (= today's organism code): must match.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
for snap in run-4cf0c3960 run-2dbe59f56; do
  O=/Users/parzival/workspace/foundation-runs/$snap/experiments/lm_core/organism/studies
  EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
  BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
  X1="{$BASE, $EXTRA, \"recency_period\": 6, \"registers\": 64, \"bank\": 384}"
  (cd $O/d369_history && $PY -u history_world.py 105 8 2 $OUT/x1_$snap.json 8 "$X1" > $OUT/x1_$snap.log 2>&1) &
done
wait
$PY - "$OUT/x1_run-4cf0c3960.json" "$OUT/x1_run-2dbe59f56.json" <<'PYEOF'
import json, sys
a, b = (json.load(open(p)) for p in sys.argv[1:3])
a.pop("seconds", None); b.pop("seconds", None)
diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
print("IDENTICAL" if not diff else f"DIFFER in {diff}", "| targets", a.get("target_acc", a.get("targets")), "| keys", len(a))
PYEOF
