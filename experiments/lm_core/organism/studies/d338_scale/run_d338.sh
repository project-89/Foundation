#!/bin/bash
# d338 (DESIGN 11.115): development, no claim. The arm d335's rule chose (../d335_home/chosen.json) on the K-context
# world at K = 16 (64 registers, 768 pairs per combination; comparable with d334's F2) and K = 32 (128 registers, bank
# 768, 512 pairs per combination), seeds 105-108. Worker cap as d335 (cap file). Then curves.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
EXTRA=$($PY -c "import json; c = json.load(open('../d335_home/chosen.json')); print(json.dumps(c['extra'])[1:-1] if c.get('chosen') else '')")
ARM=$($PY -c "import json; print(json.load(open('../d335_home/chosen.json')).get('chosen') or '')")
if [ -z "$EXTRA" ]; then echo "no arm chosen in d335: d338 does not run"; exit 1; fi
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/kworld
echo "$(date '+%F %T') d338 starting: $ARM {$BASE, $EXTRA}"
for s in 105 106 107 108; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 32 results/kworld/${ARM}R128_K32_$s.json 512 "{$BASE, $EXTRA, \"registers\": 128, \"bank\": 768}" > results/kworld/${ARM}R128_K32_$s.log 2>&1 &
  sleep 2
done
for s in 105 106 107 108; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 16 results/kworld/${ARM}_K16_$s.json 768 "{$BASE, $EXTRA}" > results/kworld/${ARM}_K16_$s.log 2>&1 &
  sleep 2
done
wait
echo "$(date '+%F %T') worlds done"
$PY ../d331_hybrid_scale/summarize.py results/kworld
$PY - <<'PY'
import glob, json
import numpy as np
print("| run | targets | pairs per combination to 0.9 | training by eighths | memories for the targets | slots in use | splits | in-use mismatches |")
print("|---|---|---|---|---|---|---|---|")
for f in sorted(glob.glob("results/kworld/*.json")):
    r = json.load(open(f))
    c = np.array(r["train_curve"], float); n = len(c); w = max(1, n // 16)
    m = np.convolve(c, np.ones(w) / w, mode="valid"); h = np.flatnonzero(m >= 0.9)
    e8 = [c[i * n // 8:(i + 1) * n // 8].mean() for i in range(8)]
    p = f"{(h[0] + w) / (2 * r['K']):.0f}" if len(h) else "never"
    print(f"| {f.split('/')[-1][:-5]} | {r['eval']['target']:.3f} | {p} | {' '.join(f'{x:.2f}' for x in e8)} | "
          f"{sum(r['memories_per_target'].values())} | {r['in_use']} | {r['stats'].get('context_splits', 0)} | "
          f"{r['stats'].get('in_use_cache_mismatch', 0)} of {r['stats'].get('in_use_checked', 0)} |")
PY
echo "$(date '+%F %T') d338 finished"
