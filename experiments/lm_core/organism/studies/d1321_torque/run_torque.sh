#!/bin/bash
# 11.321 runner: the jobs of jobs_torque.txt one at a time, niced and single-threaded. usage: run_torque.sh OUTDIR
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
OUT=$1; mkdir -p "$OUT"
grep -v '^#' "$HERE/jobs_torque.txt" | while read -r name n args; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  CHAIN_N=$n nice -n 10 $PY -B "$HERE/../d1317_conserve_step/chain1d_fine.py" $args "$OUT/$name.json" >> "$OUT/stdout.log" 2>&1 || echo "FAILED $name"
done
echo "$(date '+%Y-%m-%d %H:%M:%S') 11.321 done: $(ls "$OUT"/*.json 2>/dev/null | wc -l | tr -d ' ') outputs"
