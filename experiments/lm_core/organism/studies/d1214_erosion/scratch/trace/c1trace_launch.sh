#!/bin/bash
# c1trace_launch.sh: after C1 has finished (its log has the final evaluation line) and the trace launcher is done,
# pause the ladder worker that started most recently, run the recall trace on C1's trained organism (the cap applied,
# before its evaluation), then resume the worker.
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$S/trace/c1trace.log
PKL=$S/cont/C1_P160_anscap_p0.json.final.pkl
until grep -q "^eval " $S/cont/C1.log 2>/dev/null || grep -q "Traceback\|Error" $S/cont/C1.log 2>/dev/null; do sleep 30; done
until grep -q "resumed \|on battery" $S/trace/trace.log 2>/dev/null; do sleep 20; done
if [ ! -s $PKL ]; then echo "$(date '+%T') no C1 final pickle" >> $LOG; exit 0; fi
W=$($PY - <<'PYEOF'
import subprocess
out = subprocess.run(["ps", "-ax", "-o", "pid=,etime=,stat=,command="], capture_output=True, text=True).stdout
best = None
for line in out.splitlines():
    f = line.split()
    if len(f) < 5 or "T" in f[2] or not f[3].endswith("/python3") or not f[4].endswith("d1213_law/run_probe.py"):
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
$PY $S/trace/recall_trace.py $PKL $S/trace/trace_C1final.npz 106 8 16 >> $LOG 2>&1
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$W" && echo "$(date '+%T') resumed $W" >> $LOG; else echo "$(date '+%T') on battery: $W left to the power guard" >> $LOG; fi
