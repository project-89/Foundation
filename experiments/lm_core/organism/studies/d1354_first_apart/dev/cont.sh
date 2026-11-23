#!/bin/bash
# development only: continue the stored grown organisms of 11.352 for 256 sequences (keep_recall, second version)
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE FIRST_ALWAYS
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
DEV=/Users/parzival/workspace/foundation-scratch/keep_dev; S=$DEV/tree/experiments/lm_core/organism/studies; O=$DEV/cont
R=/Users/parzival/workspace/foundation-runs/d1352/runs
run() {   # NAME PICKLE ALWAYS OPTIONS
  ( cd "$S/d388_vocab" || exit 1
    export FIRST_ALWAYS=$3
    nice -n 10 $PY -B "$DEV/continue_life.py" "$R/$2.final.pkl" 107 8 32 256 "$4" "$O/$1.json" > "$O/$1.log" 2>&1
    echo "$(date '+%T') $1 done rc $?" ) &
  sleep 8
}
run B0_asbuilt   B107_t0 0 '{}'
run B0_keep      B107_t0 0 '{"keep_recall": true}'
run B0A_asbuilt  B107_t0 1 '{}'
run B0A_both     B107_t0 1 '{"measure_first": true, "keep_recall": true}'
run B0A_peek     B107_t0 1 '{"measure_first": "peek", "keep_recall": true}'
run B0_both      B107_t0 0 '{"measure_first": true, "keep_recall": true}'
run B0_peek      B107_t0 0 '{"measure_first": "peek", "keep_recall": true}'
run F0_both      F107_t0 0 '{"keep_recall": true}'
wait
echo "cont done"
