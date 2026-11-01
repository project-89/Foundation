#!/bin/bash
# 11.159 (c)/11.164: is K = 32 seed 105's captured class numerical? From the saved state at trial 29,000, 1,000 trials
# on three other noise streams each with the explicit step and with the rate step (k32seeds/probe_trace.py is
# continue_from.py, named so every lane counter sees it). Sequential, one lane, each when a lane is free.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1
export DISSECT_KWORLD=1 DISSECT_K=32 DISSECT_SEED=105 DISSECT_PER_COMBO=512
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
R=/Users/parzival/workspace/foundation-runs/run-c8deae831/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "^$PY ([^ ]*/)?probe_trace\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
for tag in 1 2 3; do for ch in reseed rate_reseed; do
  until [ "$(mine)" -lt 8 ]; do sleep 20; done
  echo "$(date '+%T') $ch tag $tag"
  RESEED=$tag DUMP_HOMES=$OUT/k32seeds/homes_${ch}_$tag.npz $PY -u $OUT/k32seeds/probe_trace.py $R $OUT/k32ckpt/t29000.pkl 1000 $ch $OUT/k32seeds/${ch}_$tag.json > $OUT/k32seeds/${ch}_$tag.log 2>&1
  echo "$(date '+%T') $ch tag $tag done: $(grep -o '"target_acc": [0-9.]*' $OUT/k32seeds/${ch}_$tag.json)"
done; done
echo "$(date '+%T') k32seeds done"
