#!/bin/bash
# c2_launch.sh: pause the ladder worker that started most recently (running, strict argv match), run C2 (anscap 3 from
# the fresh P0 organism, path 0) under the power guard, and resume the worker when C2 exits.
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$S/c2/c2_launch.log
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
kill -STOP "$W" && echo "$(date '+%T') paused $W: $(echo $c | awk '{print $6}')" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 ANSCAP=3.0
unset CONT_STOP
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { kill -CONT "$W"; exit 1; }
$PY $S/cont/run_probe.py $S/c2/org_P0.pkl anscap 0 $S/c2/C2_P0_anscap_p0.json > $S/c2/C2.log 2>&1 &
P=$!
echo "$(date '+%T') C2 pid $P" >> $LOG
nohup /Users/parzival/workspace/foundation-runs/power_guard.sh $P > $S/c2/power_guard_C2.log 2>&1 &
wait $P
echo "$(date '+%T') C2 exited $?: $(tail -1 $S/c2/C2.log | cut -c1-100)" >> $LOG
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$W" && echo "$(date '+%T') resumed $W" >> $LOG; else echo "$(date '+%T') on battery: $W left to the power guard" >> $LOG; fi
