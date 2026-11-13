#!/bin/bash
# The floor control of DESIGN 11.257: G2 with the default kick and with no kick, seeds 42, 1, 2; one run at a time.
# A byte copy of the corpus's gauge_skyrmion.py is run from this folder; outputs land in kick/out and nokick/out.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
G=/Users/parzival/workspace/foundation-runs/research_2026-11-13/g2_floor
say() { echo "$(date '+%F %T') $*"; }
for seed in 42 1 2; do
  for arm in nokick kick; do
    k=1.0; [ $arm = nokick ] && k=0
    f=$G/$arm/out/gauge_skyrmion_G2_L12_bg2.0_s$seed.json
    [ -s "$f" ] && { say "$arm seed $seed exists: skipped"; continue; }
    say "$arm seed $seed starts"
    ( cd $G/$arm && nice -n 15 $PY -B $G/gauge_skyrmion.py --protocol G2 --L 12 --seed $seed --kick_strength $k --quiet > $G/$arm/s$seed.log 2>&1 )
    say "$arm seed $seed done rc $?"
  done
done
say "floor control done"
