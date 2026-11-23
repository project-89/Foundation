#!/bin/bash
# development only: is a life with the probe's checkpoints the same life as one without? (4 back, 6 per combination)
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE FIRST_ALWAYS
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
DEV=/Users/parzival/workspace/foundation-scratch/keep_dev; S=$DEV/tree/experiments/lm_core/organism/studies; O=$DEV/out
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64"
cd "$S/d388_vocab" || exit 1
export PROBE_FINAL_PKL=$O/Dc.final.pkl
nice -n 10 $PY -B ../d1213_law/run_probe.py 105 8 4 "$O/Dc.json" 6 "{$XP}" "2,4" > "$O/Dc.log" 2>&1
echo "$(date '+%T') Dc done rc $?"
echo "dev ck done"
