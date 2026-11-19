#!/bin/bash
# 11.315 runner: the jobs of jobs.txt one at a time, niced and single-threaded. usage: run_jobs.sh OUTDIR
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
OUT=$1; mkdir -p "$OUT"
grep -v '^#' "$HERE/jobs.txt" | while read -r name args; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  nice -n 10 $PY -B "$HERE/chain1d.py" $args "$OUT/$name.json" >> "$OUT/stdout.log" 2>&1 || echo "FAILED $name"
done
echo "$(date '+%Y-%m-%d %H:%M:%S') 11.315 done: $(ls "$OUT"/*.json 2>/dev/null | wc -l | tr -d ' ') outputs"
