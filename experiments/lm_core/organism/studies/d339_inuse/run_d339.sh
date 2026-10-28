#!/bin/bash
# d339 (DESIGN 11.115): development, no claim. FG with in_use_source "trace" (FGT) on the K-context world, K = 16,
# 64 registers, 768 pairs per combination, seeds 105-108: compared with d338's FG at the same K (the flag). Worker cap as
# d335 (cap file).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
X='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false, "context_mode": "gain", "gain_split": "crossing", "gain_rule": "distance", "imprint": "recruited", "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3, "failure_home": "gate", "in_use_source": "trace"'
mkdir -p results/kworld
echo "$(date '+%F %T') d339 starting"
for s in 105 106 107 108; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 16 results/kworld/FGT_K16_$s.json 768 "{$X}" > results/kworld/FGT_K16_$s.log 2>&1 &
  sleep 2
done
wait
$PY - <<'PY'
import glob, json
import numpy as np
for f in sorted(glob.glob("results/kworld/*.json")):
    r = json.load(open(f)); c = np.array(r["train_curve"], float); n = len(c); w = max(1, n // 16)
    m = np.convolve(c, np.ones(w) / w, mode="valid"); h = np.flatnonzero(m >= 0.9)
    print(f.split("/")[-1], "targets", round(r["eval"]["target"], 3), "pairs to 0.9",
          round((h[0] + w) / (2 * r["K"])) if len(h) else "never", "memories", sum(r["memories_per_target"].values()),
          "in use", r["in_use"], "stats", {k: r["stats"].get(k, 0) for k in ("context_splits", "in_use_cache_mismatch", "in_use_checked")})
PY
echo "$(date '+%F %T') d339 finished"
