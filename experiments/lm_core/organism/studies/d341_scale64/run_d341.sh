#!/bin/bash
# d341 (DESIGN 11.116): development, no claim. FG under the active-set simulation (ORGANISM_SPARSE=reduced, adopted for
# development runs by d340) on the K-context world at larger sizes. Jobs from jobs.txt: lines
# "TAG|K|REGISTERS|BANK|PER_COMBO|SEEDS|EXTRA" (EXTRA: more options, a JSON fragment, may be empty).
# Worker cap as d335 (cap file). Then a table.
cd "$(dirname "$0")"
grep -q 'ADOPTED for development runs' ../d340_sparse/d340.log 2>/dev/null || { echo "d340 did not adopt the active-set simulation: d341 does not run"; exit 1; }
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
X=$(sed -n 's/^FG|//p' ../d335_home/arms.txt)
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld
echo "$(date '+%F %T') d341 starting (ORGANISM_SPARSE=$ORGANISM_SPARSE)"
while IFS='|' read -r TAG K R B P SEEDS EXTRA; do
  [ -z "$K" ] && continue
  for s in $SEEDS; do
    while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
    $PY $KW $s $K results/kworld/${TAG}_R${R}_K${K}_$s.json $P "{$BASE, $X, \"registers\": $R, \"bank\": $B${EXTRA:+, $EXTRA}}" > results/kworld/${TAG}_R${R}_K${K}_$s.log 2>&1 &
    sleep 2
  done
done < jobs.txt
wait
echo "$(date '+%F %T') worlds done"
$PY - <<'PY'
import glob, json
import numpy as np
print("| run | targets | pairs per combination to 0.9 | training by eighths | memories for the targets | slots in use | splits | nulls | seconds |")
print("|---|---|---|---|---|---|---|---|---|")
for f in sorted(glob.glob("results/kworld/*.json")):
    r = json.load(open(f))
    c = np.array(r["train_curve"], float); n = len(c); w = max(1, n // 16)
    m = np.convolve(c, np.ones(w) / w, mode="valid"); h = np.flatnonzero(m >= 0.9)
    e8 = [c[i * n // 8:(i + 1) * n // 8].mean() for i in range(8)]
    p = f"{(h[0] + w) / (2 * r['K']):.0f}" if len(h) else "never"
    print(f"| {f.split('/')[-1][:-5]} | {r['eval']['target']:.3f} | {p} | {' '.join(f'{x:.2f}' for x in e8)} | "
          f"{sum(r['memories_per_target'].values())} | {r['in_use']} | {r['stats'].get('context_splits', 0)} | "
          f"{r['shuffled']['target']:.2f}/{r['frozen']['target']:.2f} | {r['seconds']:.0f} |")
PY
echo "$(date '+%F %T') d341 finished"
