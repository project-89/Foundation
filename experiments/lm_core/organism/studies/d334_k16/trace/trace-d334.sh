#!/bin/bash
# d334 diagnosis (development): bit-identical replays of F2 K = 8 seeds 111 (slow start) and 109 (fast), 384 per combination
cd /Users/parzival/workspace/foundation-runs/run-d9f1b3ef8/experiments/lm_core/organism/studies/d331_hybrid_scale
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
$PY trace_k8.py 111 8 ../d334_k16/results/kworld/F2_K8_111.json ../d334_k16/trace/F2_K8_111.json > ../d334_k16/trace/F2_K8_111.log 2>&1 &
$PY trace_k8.py 109 8 ../d334_k16/results/kworld/F2_K8_109.json ../d334_k16/trace/F2_K8_109.json > ../d334_k16/trace/F2_K8_109.log 2>&1 &
wait
echo "$(date '+%F %T') traces done" >> ../d334_k16/trace/done.log
