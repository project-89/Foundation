#!/bin/bash
# cont_smoke.sh WORKER_PID: pause one ladder worker, smoke-test the continuation (as built, path 0) at the diagnostic's
# smoke setting from org_P8.pkl, resume.
W=$1
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
c=$(ps -o command= -p "$W")
case "$c" in *d1213_law/run_probe.py*) ;; *) echo "PID $W is not a ladder worker: $c"; exit 1 ;; esac
kill -STOP "$W" && echo "$(date '+%T') paused $W"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 CONT_SMOKE=1
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { kill -CONT "$W"; exit 1; }
for v in ${VARIANTS:-asbuilt percut}; do
  $PY $S/cont/run_probe.py $S/diag/smoke/org_P8.pkl $v 0 $S/cont/smoke_$v.json > $S/cont/smoke_$v.log 2>&1
  echo "$(date '+%T') $v exited $?"; tail -3 $S/cont/smoke_$v.log
done
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$W" && echo "$(date '+%T') resumed $W"; else echo "$(date '+%T') on battery: $W left to the power guard"; fi
