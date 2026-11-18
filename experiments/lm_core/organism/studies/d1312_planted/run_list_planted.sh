#!/bin/bash
# 11.312 runner: one list of jobs, one at a time and in order, niced and single-threaded.
# usage: run_list_planted.sh LIST OUTDIR PARENTS      a job line: NAME then form_hebb2.py's arguments without the output
# A planted run is two lines in a row (settle_NAME, then NAME from the settled state); if the first fails the second
# fails too, since its start file is missing, and both are reported.
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
LIST=$1; OUT=$2; PARENTS=$3; mkdir -p "$OUT"
while read -r name args; do
  [ -z "$name" ] && continue
  [ -s "$OUT/$name.json" ] && continue
  args=${args//@P@/$PARENTS}; args=${args//@O@/$OUT}; args=${args//@H@/$HERE/../d1304_hebb_sizes/parents}
  nice -n 10 $PY -B "$HERE/../d1304_hebb_sizes/form_hebb2.py" $args "$OUT/$name.json" >> "$OUT/stdout_$(basename "$LIST" .txt).log" 2>&1 || echo "FAILED $name"
done < "$LIST"
echo "$(date '+%Y-%m-%d %H:%M:%S') list $(basename "$LIST") done"
