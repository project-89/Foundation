#!/bin/bash
# 11.277 development runner: one list of jobs, one at a time, niced and single-threaded. usage: run_dev.sh LIST OUTDIR
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
LIST=$1; OUT=$2; mkdir -p "$OUT"
while read -r arm start L T eta k dt steps seed name; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  nice -n 10 $PY -B "$HERE/form2d.py" $arm $start $L $T $eta $k $dt $steps $seed "$OUT/$name.json" || echo "FAILED $name"
done < "$HERE/$LIST"
echo "$(date '+%Y-%m-%d %H:%M:%S') list $LIST done"
