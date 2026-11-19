#!/bin/bash
# 11.319 runner: one list of jobs through the fast kernel's wrapper, one at a time, niced and single-threaded.
# usage: run_list_fast.sh LIST OUTDIR PARENTS KERNEL
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
LIST=$1; OUT=$2; PARENTS=$3; export FAST_KERNEL=$4; mkdir -p "$OUT"
while read -r name args; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  args=${args//@P@/$PARENTS}; args=${args//@O@/$OUT}
  nice -n 10 $PY -B "$HERE/../../fast_lattice/fast_hebb.py" $args "$OUT/$name.json" >> "$OUT/stdout_$(basename "$LIST" .txt).log" 2>&1 || echo "FAILED $name"
done < "$LIST"
echo "$(date '+%Y-%m-%d %H:%M:%S') list $(basename "$LIST") done"
