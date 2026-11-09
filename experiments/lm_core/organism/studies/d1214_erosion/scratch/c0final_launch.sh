#!/bin/bash
# c0final_launch.sh: when C0 has finished VALID (its log says it reproduces the original) and pickled its trained
# organism, pause one ladder worker and evaluate that organism as is (must equal the original's 0.8099), with the
# avoidance cleared, and "sure"; then resume the worker. The worker is chosen at that time: the running ladder run that
# started most recently (least sunk time).
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$S/c0final.log
PKL=$S/cont/C0_P160_asbuilt_p0.json.final.pkl
until grep -q "CONTINUATION REPRODUCES\|CONTINUATION DIFFERS" $S/cont/C0.log 2>/dev/null; do sleep 30; done
if ! grep -q "CONTINUATION REPRODUCES" $S/cont/C0.log || [ ! -s $PKL ]; then
  echo "$(date '+%T') C0 not valid or no final pickle: no evaluation" >> $LOG; exit 0; fi
W=$($PY - <<'PYEOF'
import subprocess
out = subprocess.run(["ps", "-ax", "-o", "pid=,etime=,command="], capture_output=True, text=True).stdout
best = None
for line in out.splitlines():
    f = line.split()
    if len(f) < 4 or not f[2].endswith("/python3") or not f[3].endswith("d1213_law/run_probe.py"):
        continue
    pid, et = f[:2]
    days, _, hms = et.rpartition("-")
    parts = [int(x) for x in hms.split(":")]
    secs = sum(v * 60 ** k for k, v in enumerate(reversed(parts))) + (int(days) * 86400 if days else 0)
    if best is None or secs < best[0]:
        best = (secs, pid)
print(best[1] if best else "")
PYEOF
)
c=$(ps -o command= -p "$W")
case "$c" in *d1213_law/run_probe.py*) ;; *) echo "$(date '+%T') no ladder worker to pause ($W)" >> $LOG; exit 1 ;; esac
kill -STOP "$W" && echo "$(date '+%T') paused $W" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { kill -CONT "$W"; exit 1; }
for v in asis noavoid sure; do
  $PY $S/cont/eval_pickle.py $PKL $v $S/cont/evalp_P256_$v.json >> $LOG 2>&1
done
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$W" && echo "$(date '+%T') resumed $W" >> $LOG; else echo "$(date '+%T') on battery: $W left to the power guard" >> $LOG; fi
