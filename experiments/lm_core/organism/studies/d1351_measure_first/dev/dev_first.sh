#!/bin/bash
# development only (seed 105, 4 back, 6 per combination): the twin of measure_first and a first look
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
DEV=/Users/parzival/workspace/foundation-scratch/first_dev; S=$DEV/tree/experiments/lm_core/organism/studies; O=$DEV/out
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64"
run() {   # NAME SCRIPT ALWAYS EXTRA
  ( cd "$S/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$O/$1.final.pkl FIRST_ALWAYS=$3
    nice -n 10 $PY -B "$2" 105 8 4 "$O/$1.json" 6 "{$4}" > "$O/$1.log" 2>&1
    echo "$(date '+%T') $1 done rc $?" ) &
  sleep 20
}
run D  ../d1213_law/run_probe.py 0 "$XP"                                      # the code at its defaults (against the stored S_pm)
run A0 ../dev_first/run_first.py 1 "$XP"                                      # as built, every answer rewarded
run M0 ../dev_first/run_first.py 1 "$XP, \"measure_first\": true"             # the option, every answer rewarded
run A1 ../dev_first/run_first.py 0 "$XP"                                      # as built
run M1 ../dev_first/run_first.py 0 "$XP, \"measure_first\": true"             # the option
run T1 ../dev_first/run_first.py 0 "$XP, \"one_turn\": true, \"measure_first\": true"   # the option with one_turn
wait
echo "dev first done"
