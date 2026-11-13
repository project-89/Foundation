R=/Users/parzival/workspace/foundation-runs/d1235/smoke; ST=/Users/parzival/workspace/foundation-runs/run-e26a50dc3/experiments/lm_core/organism/studies
export ORGANISM_SPARSE=0 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /tmp
for pair in "S_old S_new" "S_new S_exact" "S_new S_new"; do set -- $pair; echo "== $1 vs $2"; nice -n 10 /Users/parzival/.pyenv/versions/3.11.2/bin/python3 -B /Users/parzival/workspace/foundation-runs/d1256_build/twin_run.py $ST $R $1 $R $2 2>&1 | cut -c1-160 | tail -5; done
