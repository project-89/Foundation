#!/bin/bash
# development only (seed 105, 4 back, 6 per combination): the twins of keep_address (DESIGN 11.353, step K0)
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
DEV=/Users/parzival/workspace/foundation-scratch/keep_dev; S=$DEV/tree/experiments/lm_core/organism/studies; O=$DEV/out
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64"
run() {   # NAME SCRIPT ALWAYS EXTRA
  ( cd "$S/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$O/$1.final.pkl FIRST_ALWAYS=$3
    nice -n 10 $PY -B "$2" 105 8 4 "$O/$1.json" 6 "{$4}" > "$O/$1.log" 2>&1
    echo "$(date '+%T') $1 done rc $?" ) &
  sleep 12
}
run D   ../d1213_law/run_probe.py 0 "$XP"                                                       # the patched code at its defaults
run A1  ../dev_first/run_first.py 0 "$XP"                                                       # as built, ordinary life
run K1  ../dev_first/run_first.py 0 "$XP, \"keep_recall\": true"                                # keep_recall alone, ordinary life
run A0  ../dev_first/run_first.py 1 "$XP"                                                       # as built, every answer rewarded
run MK0 ../dev_first/run_first.py 1 "$XP, \"measure_first\": true, \"keep_recall\": true"       # both, every answer rewarded
run PK0 ../dev_first/run_first.py 1 "$XP, \"measure_first\": \"peek\", \"keep_recall\": true"   # the control, every answer rewarded
run M1  ../dev_first/run_first.py 0 "$XP, \"measure_first\": true"                              # measure_first alone, ordinary life
run MK1 ../dev_first/run_first.py 0 "$XP, \"measure_first\": true, \"keep_recall\": true"       # both, ordinary life
wait
echo "dev keep done"
