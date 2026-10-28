#!/bin/bash
# d333 (DESIGN 11.112): stage 2 at scale, learning time or capacity? Development, no claim. Arms HX (the closed stage-2
# organism) and F2 (d332's facilitation) on the K-context world (context_world_k.py) at 384 pairs per combination (4x
# d331/d332), K = 8 then 4, seeds 105-108. The script records each training target's outcome and the trials that split.
# At most 8 processes machine-wide (7 while the twin tests on d69cd568a run). Then curve.py.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
TWIN=$(cat /Users/parzival/workspace/foundation-runs/twin-d69cd568a.pid 2>/dev/null)
mkdir -p results/kworld
echo "$(date '+%F %T') d333 starting"
todo=()
for K in 8 4; do for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("$arm|$K|$s|$extra"); done < arms.txt; done; done
for j in "${todo[@]}"; do
  IFS='|' read -r arm K s extra <<< "$j"
  while true; do
    cap=8; [ -n "$TWIN" ] && kill -0 "$TWIN" 2>/dev/null && cap=7
    [ "$(jobs -r | wc -l)" -lt "$cap" ] && break
    sleep 5
  done
  $PY $KW $s $K results/kworld/${arm}_K${K}_$s.json 384 "{$BASE, $extra}" > results/kworld/${arm}_K${K}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') worlds done"
$PY ../d331_hybrid_scale/summarize.py results/kworld
$PY curve.py results/kworld
echo "$(date '+%F %T') d333 finished"
