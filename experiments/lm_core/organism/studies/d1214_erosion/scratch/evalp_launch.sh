#!/bin/bash
# evalp_launch.sh WORKER_PID: when the diagnostic has pickled P 208, pause one ladder worker and run the frozen-transient
# evaluations on the diagnostic's pickles (P 160 as is = validity against the checkpoint's 0.9453, P 160 noavoid,
# P 208 as is, noavoid, sure), then resume the worker.
W=$1
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$S/evalp.log
until grep -q "P 208" $S/diag/diag.log 2>/dev/null && [ -s $S/diag/org_P208.pkl ]; do
  kill -0 16212 2>/dev/null || { echo "$(date '+%T') diagnostic gone before P 208" >> $LOG; exit 1; }
  sleep 20
done
sleep 10
c=$(ps -o command= -p "$W")
case "$c" in *d1213_law/run_probe.py*) ;; *) echo "$(date '+%T') $W is not a ladder worker: $c" >> $LOG; exit 1 ;; esac
kill -STOP "$W" && echo "$(date '+%T') paused $W" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { kill -CONT "$W"; exit 1; }
for job in "160 asis" "160 noavoid" "208 asis" "208 noavoid" "208 sure"; do
  set -- $job
  $PY $S/cont/eval_pickle.py $S/diag/org_P$1.pkl $2 $S/cont/evalp_P$1_$2.json >> $LOG 2>&1
done
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$W" && echo "$(date '+%T') resumed $W" >> $LOG; else echo "$(date '+%T') on battery: $W left to the power guard" >> $LOG; fi
