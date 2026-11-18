#!/bin/bash
# 11.304 runner: one list of jobs, one at a time, niced and single-threaded. usage: run_list_sizes.sh LIST OUTDIR
# a job line: ARM START L T ETA KINIT DT STEPS SEED NAME   (@HERE@ in START is this folder)
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
LIST=$1; OUT=$2; mkdir -p "$OUT"
while read -r arm start L T eta k dt steps seed name; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  start=${start//@HERE@/$HERE}
  nice -n 10 $PY -B "$HERE/form_hebb2.py" $arm "$start" $L $T $eta $k $dt $steps $seed "$OUT/$name.json" >> "$OUT/stdout_$(basename "$LIST" .txt).log" 2>&1 || echo "FAILED $name"
done < "$LIST"
echo "$(date '+%Y-%m-%d %H:%M:%S') list $(basename "$LIST") done"
