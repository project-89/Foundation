#!/bin/bash
# 11.284 runner: the kink runs one at a time, niced and single-threaded. usage: run_kink.sh LIST OUTDIR
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
LIST=$1; OUT=$2; mkdir -p "$OUT"
while read -r arm par h v0 T name; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  nice -n 10 $PY -B "$HERE/kink1d.py" $arm $par $h $v0 $T "$OUT/$name.json" >> "$OUT/stdout_kink.log" 2>&1 || echo "FAILED $name"
done < "$LIST"
echo "$(date '+%Y-%m-%d %H:%M:%S') list $(basename "$LIST") done"
