#!/bin/bash
# d334 (DESIGN 11.113): development, no claim. (1) F2 (11.111) on the K-context world at K = 16, 768 pairs per
# combination, seeds 105-108: the rate (pairs per combination to criterion against K) and the slot budget (64). (2) F2's
# remaining development seeds 109-112: the K-context world at K = 8, 384 per combination, and stage 2's own world
# (d318's context_world.py, 192 per combination). At most 8 processes, the longest first. Then the summaries.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
F2='"context_mode": "gain", "gain_split": "crossing", "gain_rule": "distance", "imprint": "recruited", "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3'
mkdir -p results/kworld results/world
echo "$(date '+%F %T') d334 starting"
todo=()
for s in 105 106 107 108; do todo+=("K|16|$s|768"); done
for s in 109 110 111 112; do todo+=("K|8|$s|384"); done
for s in 109 110 111 112; do todo+=("W|0|$s|192"); done
for j in "${todo[@]}"; do
  IFS='|' read -r kind K s per <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  if [ "$kind" = K ]; then
    $PY $KW $s $K results/kworld/F2_K${K}_$s.json $per "{$BASE, $F2}" > results/kworld/F2_K${K}_$s.log 2>&1 &
  else
    $PY $W $s 5.0 results/world/F2_$s.json -0.3 $per 0.0 "{$BASE, $F2}" > results/world/F2_$s.log 2>&1 &
  fi
done
wait
echo "$(date '+%F %T') worlds done"
$PY ../d331_hybrid_scale/summarize.py results/kworld
$PY ../d333_learning_time/curve.py results/kworld
$PY - <<'PY'
import json
print("| seed | targets | P/Q | SHUFFLED | FROZEN | splits |")
print("|---|---|---|---|---|---|")
for s in (109, 110, 111, 112):
    r = json.load(open(f"results/world/F2_{s}.json"))
    print(f"| {s} | {r['eval']['target']:.3f} | {r['eval']['context']:.3f} | {r['shuffled']['target']:.3f} | "
          f"{r['frozen']['target']:.3f} | {r['splits']} |")
PY
$PY - <<'PY'
import glob, json
for f in sorted(glob.glob("results/kworld/F2_K16_*.json")):
    r = json.load(open(f))
    print(f, "in use", r["in_use"], "memories for the targets", sum(r["memories_per_target"].values()),
          "splits", r["stats"].get("context_splits"), "made room", r["stats"])
PY
echo "$(date '+%F %T') d334 finished"
