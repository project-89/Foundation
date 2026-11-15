#!/bin/bash
# 11.272: the hole test on fresh seeds. Sequential, niced, one thread (numpy only). Writes d1271/fresh and d1271/fresh48.
# usage: run_fresh.sh    (start only after DESIGN 11.272 is committed)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
ST=/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d1271_hole2d
R=/Users/parzival/workspace/foundation-runs/d1271
mkdir -p $R/fresh $R/fresh48
nice -n 15 $PY -B $ST/judge_hole.py repro $R/dev2 > $R/hc1.txt 2>&1
[ "$(tail -1 $R/hc1.txt)" = "H-C1 HOLDS" ] || { echo "H-C1 does not hold: stops"; exit 1; }
echo "$(date '+%F %T') H-C1 holds: the fresh seeds start"
for s in 11 12 13 14 15 16 17 18; do
  for spec in "uniform 1.0" "holes 1.0" "frozen 1.0" "living 0.3" "living 0.1" "living 0.05" "living 0.03" "living 0.02" "living 0.01"; do
    set -- $spec
    [ -s "$R/fresh/$1_eta$2_s$s.json" ] || nice -n 15 $PY -B $ST/hole2d.py $1 32 0.1 $2 60000 $s "$R/fresh/$1_eta$2_s$s.json" > /dev/null
  done
done
for s in 11 12 13 14 15 16 17 18; do
  for spec in "uniform 1.0" "living 0.1" "living 0.03"; do
    set -- $spec
    [ -s "$R/fresh48/$1_eta$2_s$s.json" ] || nice -n 15 $PY -B $ST/hole2d.py $1 48 0.1 $2 60000 $s "$R/fresh48/$1_eta$2_s$s.json" > /dev/null
  done
done
echo "$(date '+%F %T') 11.272 done"
